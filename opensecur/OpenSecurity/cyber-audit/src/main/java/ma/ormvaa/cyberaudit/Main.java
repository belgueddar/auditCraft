package ma.ormvaa.cyberaudit;

import ma.ormvaa.cyberaudit.i18n.I18n;
import ma.ormvaa.cyberaudit.model.AuditReport;
import ma.ormvaa.cyberaudit.model.OsPlatform;
import ma.ormvaa.cyberaudit.nativehost.NativeMessagingHost;
import ma.ormvaa.cyberaudit.probe.DefaultOsProbeExecutor;
import ma.ormvaa.cyberaudit.probe.OsProbeExecutor;
import ma.ormvaa.cyberaudit.service.AuditEvaluatorService;
import ma.ormvaa.cyberaudit.service.AuditReportGeneratorService;
import ma.ormvaa.cyberaudit.service.BrowserExtensionAuditService;
import ma.ormvaa.cyberaudit.service.CommandExecutionService;
import ma.ormvaa.cyberaudit.service.EndpointTelemetryService;
import ma.ormvaa.cyberaudit.service.ParallelAuditScannerService;
import ma.ormvaa.cyberaudit.ui.AuditDashboardFrame;
import ma.ormvaa.cyberaudit.ui.ThemeManager;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import javax.swing.SwingUtilities;
import java.awt.GraphicsEnvironment;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Locale;

/**
 * Unified entry point supporting:
 * 1. Chrome Native Messaging Host mode (`--native-host` or `chrome-extension://...`)
 * 2. Headless CLI scan mode (`--scan --format json|html|sarif --out <path> [--locale en|fr]`)
 * 3. Cross-platform HiDPI Swing + FlatLaf 3.8 Desktop Dashboard mode
 */
public final class Main {

    private Main() {
    }

    public static void main(String[] args) {
        if (isNativeHostInvocation(args)) {
            // Isolate binary stdout stream BEFORE SLF4J/Logback or any library initializes
            InputStream nativeIn = System.in;
            OutputStream nativeOut = System.out;
            System.setOut(System.err);
            configureWritableLogDir();
            runNativeHostMode(nativeIn, nativeOut);
            return;
        }
        configureWritableLogDir();

        if (hasFlag(args, "--help") || hasFlag(args, "-h")) {
            printUsage();
            return;
        }
        if (hasFlag(args, "--scan")) {
            int code = runCliScanMode(args);
            System.exit(code);
            return;
        }
        runDesktopGuiMode();
    }

    private static Logger log() {
        return LoggerFactory.getLogger(Main.class);
    }

    static void configureWritableLogDir() {
        if (System.getProperty("opencyber.log.dir") != null) {
            return;
        }
        Path preferred;
        if (OsPlatform.current() == OsPlatform.WINDOWS) {
            String localAppData = System.getenv("LOCALAPPDATA");
            preferred = (localAppData != null && !localAppData.isBlank())
                    ? Path.of(localAppData, "OpenCyber", "logs")
                    : Path.of(System.getProperty("user.home", "."), ".ormvaa-audit", "logs");
        } else {
            String xdgState = System.getenv("XDG_STATE_HOME");
            preferred = (xdgState != null && !xdgState.isBlank())
                    ? Path.of(xdgState, "opencyber", "logs")
                    : Path.of(System.getProperty("user.home", "/tmp"), ".ormvaa-audit", "logs");
        }

        if (ensureWritableDir(preferred)) {
            System.setProperty("opencyber.log.dir", preferred.toAbsolutePath().toString());
            return;
        }
        Path fallback = createPrivateTempLogDir();
        if (fallback != null) {
            System.setProperty("opencyber.log.dir", fallback.toAbsolutePath().toString());
        }
    }

    private static boolean ensureWritableDir(Path dir) {
        try {
            if (Files.exists(dir, java.nio.file.LinkOption.NOFOLLOW_LINKS)
                    && Files.isSymbolicLink(dir)) {
                return false;
            }
            if (OsPlatform.current() != OsPlatform.WINDOWS) {
                var ownerPerms = java.nio.file.attribute.PosixFilePermissions.fromString("rwx------");
                Files.createDirectories(dir, java.nio.file.attribute.PosixFilePermissions.asFileAttribute(ownerPerms));
                try {
                    Files.setPosixFilePermissions(dir, ownerPerms);
                } catch (UnsupportedOperationException | SecurityException ignored) {
                }
            } else {
                Files.createDirectories(dir);
            }
            return Files.isDirectory(dir, java.nio.file.LinkOption.NOFOLLOW_LINKS)
                    && Files.isWritable(dir);
        } catch (Exception ignored) {
            return false;
        }
    }

    private static Path createPrivateTempLogDir() {
        try {
            if (OsPlatform.current() != OsPlatform.WINDOWS) {
                var perms = java.nio.file.attribute.PosixFilePermissions.fromString("rwx------");
                return Files.createTempDirectory("opencyber-logs-",
                        java.nio.file.attribute.PosixFilePermissions.asFileAttribute(perms));
            }
            return Files.createTempDirectory("opencyber-logs-");
        } catch (Exception ignored) {
            return null;
        }
    }

    static boolean isNativeHostInvocation(String[] args) {
        if (args == null) {
            return false;
        }
        for (String arg : args) {
            if ("--native-host".equalsIgnoreCase(arg)
                    || (arg != null && arg.startsWith("chrome-extension://"))) {
                return true;
            }
        }
        return false;
    }

    static boolean hasFlag(String[] args, String flag) {
        if (args == null) {
            return false;
        }
        for (String arg : args) {
            if (flag.equalsIgnoreCase(arg)) {
                return true;
            }
        }
        return false;
    }

    static String getArgValue(String[] args, String key, String defaultValue) {
        if (args == null) {
            return defaultValue;
        }
        for (int i = 0; i < args.length; i++) {
            String arg = args[i];
            if (arg == null) {
                continue;
            }
            if (arg.equalsIgnoreCase(key) && i + 1 < args.length && args[i + 1] != null) {
                return args[i + 1];
            }
            if (arg.toLowerCase(Locale.ROOT).startsWith(key.toLowerCase(Locale.ROOT) + "=")) {
                return arg.substring(key.length() + 1);
            }
        }
        return defaultValue;
    }

    static int runCliScanMode(String[] args) {
        String format = getArgValue(args, "--format", "json").toLowerCase(Locale.ROOT);
        String outArg = getArgValue(args, "--out", "");
        String localeArg = getArgValue(args, "--locale", "en");
        if ("fr".equalsIgnoreCase(localeArg)) {
            I18n.setLocale(Locale.FRENCH);
        } else {
            I18n.setLocale(Locale.ENGLISH);
        }

        if (!"json".equals(format) && !"html".equals(format) && !"sarif".equals(format)) {
            System.err.println("Unsupported --format '" + format + "'. Expected 'json', 'html', or 'sarif'.");
            return 2;
        }

        try {
            OsProbeExecutor probeExecutor = new DefaultOsProbeExecutor();
            BrowserExtensionAuditService browserAuditService = new BrowserExtensionAuditService(probeExecutor);
            EndpointTelemetryService telemetryService = new EndpointTelemetryService(probeExecutor);
            AuditEvaluatorService evaluatorService = new AuditEvaluatorService(probeExecutor, browserAuditService);
            ParallelAuditScannerService scannerService = new ParallelAuditScannerService(evaluatorService, telemetryService);
            AuditReportGeneratorService reportGenerator = new AuditReportGeneratorService();

            AuditReport report = scannerService.runLiveScan();
            String output = switch (format) {
                case "html" -> reportGenerator.generateHtmlReport(report);
                case "sarif" -> reportGenerator.generateSarifReport(report);
                default -> reportGenerator.generateJsonReport(report);
            };

            if (outArg != null && !outArg.isBlank()) {
                Path outPath = Path.of(outArg);
                String exportOwner = (probeExecutor.currentPlatform() == OsPlatform.LINUX && probeExecutor.isElevated())
                        ? probeExecutor.resolveSudoUser().orElse(null)
                        : null;
                AuditReportGeneratorService.writeSecureReport(outPath, output, exportOwner);
                System.err.println("AuditCraft CLI audit report written to: " + outPath.toAbsolutePath());
            } else {
                System.out.println(output);
            }
            return 0;
        } catch (Exception e) {
            log().error("Headless CLI scan failed: {}", e.getMessage(), e);
            System.err.println("ERROR: " + e.getMessage());
            return 1;
        }
    }

    private static void printUsage() {
        System.out.println("""
                AuditCraft v2.1.0 (Java 25 LTS) — https://auditcraft.dev
                Usage:
                  AuditCraft                                      Launch desktop dashboard GUI
                  ormvaa-native-host                              Run Chrome Native Messaging Host over stdio
                  auditcraft-cli --scan [options]                 Run headless CLI audit (Windows console launcher)
                  AuditCraft --scan [options]                     Run headless CLI audit (Linux / JAR)
                    --format json|html|sarif                      Output format (default: json)
                    --out <path>                                  Write report to file (default: stdout)
                    --locale en|fr                                Report locale (default: en)
                """);
    }

    private static void runNativeHostMode(InputStream nativeIn, OutputStream nativeOut) {
        OsProbeExecutor probeExecutor = new DefaultOsProbeExecutor();
        BrowserExtensionAuditService browserAuditService = new BrowserExtensionAuditService(probeExecutor);
        EndpointTelemetryService telemetryService = new EndpointTelemetryService(probeExecutor);
        AuditEvaluatorService evaluatorService = new AuditEvaluatorService(probeExecutor, browserAuditService);
        ParallelAuditScannerService scannerService = new ParallelAuditScannerService(evaluatorService, telemetryService);

        try (CommandExecutionService commandService = new CommandExecutionService(probeExecutor, browserAuditService)) {
            NativeMessagingHost host = new NativeMessagingHost(
                    nativeIn,
                    nativeOut,
                    telemetryService,
                    browserAuditService,
                    scannerService,
                    commandService);
            host.run();
        } catch (Exception e) {
            log().error("NativeMessagingHost terminated with error: {}", e.getMessage(), e);
            System.exit(1);
        }
    }

    private static void runDesktopGuiMode() {
        if (GraphicsEnvironment.isHeadless()) {
            System.err.println("Headless environment detected (no GUI display available). Use --scan for headless CLI mode.");
            printUsage();
            System.exit(2);
            return;
        }
        if (OsPlatform.current() == OsPlatform.WINDOWS) {
            System.setProperty("flatlaf.useWindowDecorations", "true");
        } else if (System.getProperty("flatlaf.uiScale") == null && System.getProperty("sun.java2d.uiScale") == null) {
            System.setProperty("flatlaf.useWindowDecorations", "false");
        }
        System.setProperty("awt.useSystemAAFontSettings", "on");
        System.setProperty("swing.aatext", "true");

        try {
            ThemeManager.setupInitialTheme(false);
        } catch (Exception e) {
            log().warn("FlatLaf setup fallback: {}", e.getMessage());
        }

        // Share a single OS probe executor (reusing cached elevation checks) and browser auditor,
        // constructed off the Swing EDT so startup never blocks UI painting.
        OsProbeExecutor probeExecutor = new DefaultOsProbeExecutor();
        BrowserExtensionAuditService browserAuditService = new BrowserExtensionAuditService(probeExecutor);
        EndpointTelemetryService telemetryService = new EndpointTelemetryService(probeExecutor);
        AuditEvaluatorService evaluatorService = new AuditEvaluatorService(probeExecutor, browserAuditService);
        ParallelAuditScannerService scannerService = new ParallelAuditScannerService(evaluatorService, telemetryService);
        AuditReportGeneratorService reportGenerator = new AuditReportGeneratorService();
        CommandExecutionService commandService = new CommandExecutionService(probeExecutor, browserAuditService);

        SwingUtilities.invokeLater(() -> {
            AuditDashboardFrame frame = new AuditDashboardFrame(
                    scannerService,
                    telemetryService,
                    reportGenerator,
                    commandService);
            frame.addWindowListener(new WindowAdapter() {
                @Override
                public void windowClosed(WindowEvent e) {
                    System.exit(0);
                }
            });
            frame.setVisible(true);
        });
    }
}
