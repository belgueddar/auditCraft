package ma.ormvaa.cyberaudit.ui;

import ma.ormvaa.cyberaudit.i18n.I18n;
import ma.ormvaa.cyberaudit.model.AuditReport;
import ma.ormvaa.cyberaudit.model.CheckResult;
import ma.ormvaa.cyberaudit.model.RiskLevel;
import ma.ormvaa.cyberaudit.model.RuleId;
import ma.ormvaa.cyberaudit.model.SimulationPreset;
import ma.ormvaa.cyberaudit.probe.OsProbeExecutor;
import ma.ormvaa.cyberaudit.service.AuditEvaluatorService;
import ma.ormvaa.cyberaudit.service.BrowserExtensionAuditService;
import ma.ormvaa.cyberaudit.service.CommandExecutionService;
import ma.ormvaa.cyberaudit.service.EndpointTelemetryService;
import ma.ormvaa.cyberaudit.service.ParallelAuditScannerService;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;
import org.mockito.Mockito;

import javax.swing.JTable;
import javax.swing.table.DefaultTableModel;
import java.awt.Graphics2D;
import java.awt.image.BufferedImage;
import java.util.Locale;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

class UiDesignSystemTest {

    @AfterEach
    void resetDefaults() {
        I18n.setLocale(Locale.ENGLISH);
        ThemeManager.setupInitialTheme(false);
    }

    @Test
    void themeManagerLoadsAllVectorIconsAndSwitchesLightAndDarkPalettes() {
        ThemeManager.setupInitialTheme(false);
        assertFalse(ThemeManager.isDark());
        assertNotNull(ThemeManager.adaptiveIcon("icons/search.svg", 16, 16));
        assertNotNull(ThemeManager.adaptiveIcon("icons/sun.svg", 16, 16));
        assertNotNull(ThemeManager.adaptiveIcon("icons/moon.svg", 16, 16));
        assertNotNull(ThemeManager.navIcon("icons/shield.svg", 16, 16));
        assertNotNull(ThemeManager.navIcon("icons/terminal.svg", 16, 16));
        assertNotNull(ThemeManager.navIcon("icons/history.svg", 16, 16));
        assertNotNull(ThemeManager.navIcon("icons/network.svg", 16, 16));
        assertNotNull(ThemeManager.rawIcon("icons/scan.svg", 13, 13));

        var lightCanvas = ThemeManager.bgCanvas();
        ThemeManager.toggleTheme();
        assertTrue(ThemeManager.isDark());
        assertNotEquals(lightCanvas, ThemeManager.bgCanvas());
        assertEquals(new java.awt.Color(0x0F, 0x76, 0x6E), ThemeManager.accentButtonBg());
    }

    @Test
    void customGraphics2dPrimitivesRenderCleanlyInBothThemes() {
        BufferedImage surface = new BufferedImage(320, 160, BufferedImage.TYPE_INT_ARGB);
        Graphics2D g2 = surface.createGraphics();
        try {
            ComplianceRingGauge gauge = new ComplianceRingGauge();
            gauge.setSize(126, 126);
            gauge.setReadyLabel(I18n.get("gauge.ready"));
            gauge.paint(g2);
            gauge.setScore(88, RiskLevel.EXCELLENT, I18n.get(RiskLevel.EXCELLENT.getI18nKey()));
            gauge.paint(g2);
            gauge.reset();

            RoundedCardPanel card = new RoundedCardPanel(new java.awt.BorderLayout(), 14, 12, 12);
            card.setSize(240, 120);
            card.setInteractive(true);
            card.setActive(true);
            card.paint(g2);

            StatusPillRenderer pillRenderer = new StatusPillRenderer();
            JTable table = new JTable(new DefaultTableModel(1, 1));
            for (CheckResult cr : new CheckResult[]{
                    new CheckResult.Success("ok", "ev"),
                    new CheckResult.Warning("warn", "ev", "fix"),
                    new CheckResult.Failure("fail", "ev", "fix"),
                    new CheckResult.ExecutionError("ERR", "err", "ev", "fix")
            }) {
                var comp = pillRenderer.getTableCellRendererComponent(table, cr, false, false, 0, 0);
                comp.setSize(116, 38);
                comp.paint(g2);
            }
        } finally {
            g2.dispose();
        }
    }

    @Test
    void ruleDetailPanelAndCommandHubPanelSupportI18nThemeAndFilterResetJumps() {
        ThemeManager.setupInitialTheme(false);

        EndpointTelemetryService telemetry = new EndpointTelemetryService();
        ParallelAuditScannerService scanner = new ParallelAuditScannerService(new AuditEvaluatorService(), telemetry);
        AuditReport simReport = scanner.buildSimulatedReport(SimulationPreset.PARTIAL_WORKSTATION);

        AtomicReference<RuleId> overriddenRule = new AtomicReference<>();
        RuleDetailPanel detail = new RuleDetailPanel((ruleId, newResult, reason) -> overriddenRule.set(ruleId));
        detail.setSize(430, 620);
        detail.showEvaluation(simReport.evaluations().getFirst(), false);

        I18n.setLocale(Locale.FRENCH);
        detail.refreshI18n();
        ThemeManager.setDark(true);
        detail.refreshTheme();
        detail.doLayout();

        OsProbeExecutor mockExec = Mockito.mock(OsProbeExecutor.class);
        BrowserExtensionAuditService mockBrowser = Mockito.mock(BrowserExtensionAuditService.class);
        try (CommandExecutionService cmdSvc = new CommandExecutionService(mockExec, mockBrowser)) {
            CommandHubPanel hub = new CommandHubPanel(cmdSvc);
            hub.setSize(980, 640);
            hub.refreshI18n();
            hub.refreshTheme();
            hub.selectCommandById("CMD_20");
            assertEquals("clean text", CommandHubPanel.stripAnsi("\u001B[31mclean text\u001B[0m"));
        }
        assertNull(overriddenRule.get());
    }

    @Test
    void auditTableHeaderUpdatesPreserveCustomRenderersAndNumericSorters() {
        ThemeManager.setupInitialTheme(false);
        DefaultTableModel model = new DefaultTableModel(
                new String[]{"ID", "Rule", "Category", "Standards", "Weight", "Status", "Time"}, 0);
        JTable table = new JTable(model);
        javax.swing.table.TableRowSorter<DefaultTableModel> sorter = new javax.swing.table.TableRowSorter<>(model);
        table.setRowSorter(sorter);
        AuditDashboardFrame.configureAuditTableColumnsAndSorters(table, sorter);

        // Simulate startup + FR | EN toggles calling updateColumnHeaders()
        for (Locale locale : new Locale[]{Locale.ENGLISH, Locale.FRENCH, Locale.ENGLISH}) {
            I18n.setLocale(locale);
            AuditDashboardFrame.updateColumnHeaders(table, new String[]{
                    I18n.get("table.col.id"), I18n.get("table.col.rule"), I18n.get("table.col.category"),
                    I18n.get("table.col.standards"), I18n.get("table.col.weight"),
                    I18n.get("table.col.status"), I18n.get("table.col.duration")
            });

            assertInstanceOf(StatusPillRenderer.class, table.getColumnModel().getColumn(5).getCellRenderer());
            assertNotNull(table.getColumnModel().getColumn(0).getCellRenderer());
            assertNotNull(table.getColumnModel().getColumn(4).getCellRenderer());
            assertNotNull(table.getColumnModel().getColumn(6).getCellRenderer());

            @SuppressWarnings("unchecked")
            java.util.Comparator<Object> weightCmp = (java.util.Comparator<Object>) sorter.getComparator(4);
            @SuppressWarnings("unchecked")
            java.util.Comparator<Object> timeCmp = (java.util.Comparator<Object>) sorter.getComparator(6);
            assertNotNull(weightCmp, "Weight numeric comparator must survive i18n header updates");
            assertNotNull(timeCmp, "Duration numeric comparator must survive i18n header updates");
            assertTrue(weightCmp.compare("5%", "10%") < 0, "5% must sort numerically before 10%");
            assertTrue(timeCmp.compare("9 ms", "120 ms") < 0, "9 ms must sort numerically before 120 ms");
            assertEquals(I18n.get("table.col.status"), table.getColumnModel().getColumn(5).getHeaderValue());
        }

        if (!java.awt.GraphicsEnvironment.isHeadless()) {
            OsProbeExecutor mockExec = Mockito.mock(OsProbeExecutor.class);
            BrowserExtensionAuditService mockBrowser = Mockito.mock(BrowserExtensionAuditService.class);
            EndpointTelemetryService telemetry = new EndpointTelemetryService(mockExec);
            ParallelAuditScannerService scanner = new ParallelAuditScannerService(
                    new AuditEvaluatorService(mockExec, mockBrowser), telemetry);
            try (CommandExecutionService cmdSvc = new CommandExecutionService(mockExec, mockBrowser)) {
                AuditDashboardFrame frame = new AuditDashboardFrame(
                        scanner, telemetry, new ma.ormvaa.cyberaudit.service.AuditReportGeneratorService(), cmdSvc);
                try {
                    assertInstanceOf(StatusPillRenderer.class,
                            frame.getAuditTable().getColumnModel().getColumn(5).getCellRenderer());
                    assertNotNull(frame.getAuditSorter().getComparator(4));
                    I18n.setLocale(Locale.FRENCH);
                    frame.refreshI18n();
                    assertInstanceOf(StatusPillRenderer.class,
                            frame.getAuditTable().getColumnModel().getColumn(5).getCellRenderer());
                    assertNotNull(frame.getAuditSorter().getComparator(4));
                } finally {
                    frame.dispose();
                }
            }
        }
    }
}
