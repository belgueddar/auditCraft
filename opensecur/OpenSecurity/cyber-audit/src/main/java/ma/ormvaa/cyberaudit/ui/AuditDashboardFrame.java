package ma.ormvaa.cyberaudit.ui;

import com.formdev.flatlaf.FlatClientProperties;
import com.formdev.flatlaf.util.SystemFileChooser;
import ma.ormvaa.cyberaudit.i18n.I18n;
import ma.ormvaa.cyberaudit.model.AuditReport;
import ma.ormvaa.cyberaudit.model.AuditRuleDefinition;
import ma.ormvaa.cyberaudit.model.AuditRuleEvaluation;
import ma.ormvaa.cyberaudit.model.CheckResult;
import ma.ormvaa.cyberaudit.model.EndpointProfile;
import ma.ormvaa.cyberaudit.model.NetworkInterfaceInfo;
import ma.ormvaa.cyberaudit.model.OsCommandSpec;
import ma.ormvaa.cyberaudit.model.OsPlatform;
import ma.ormvaa.cyberaudit.model.RuleCategory;
import ma.ormvaa.cyberaudit.model.RuleId;
import ma.ormvaa.cyberaudit.model.ScanHistoryEntry;
import ma.ormvaa.cyberaudit.model.ScanProgressEvent;
import ma.ormvaa.cyberaudit.model.SimulationPreset;
import ma.ormvaa.cyberaudit.probe.LinuxUserContext;
import ma.ormvaa.cyberaudit.service.AuditReportGeneratorService;
import ma.ormvaa.cyberaudit.service.AuditRuleCatalog;
import ma.ormvaa.cyberaudit.service.CommandExecutionService;
import ma.ormvaa.cyberaudit.service.EndpointTelemetryService;
import ma.ormvaa.cyberaudit.service.OsCommandCatalog;
import ma.ormvaa.cyberaudit.service.ParallelAuditScannerService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import javax.imageio.ImageIO;
import javax.swing.AbstractAction;
import javax.swing.BorderFactory;
import javax.swing.Box;
import javax.swing.BoxLayout;
import javax.swing.ButtonGroup;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JComponent;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JMenuItem;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JPopupMenu;
import javax.swing.JProgressBar;
import javax.swing.JScrollPane;
import javax.swing.JSplitPane;
import javax.swing.JTable;
import javax.swing.JTextField;
import javax.swing.JToggleButton;
import javax.swing.KeyStroke;
import javax.swing.ListSelectionModel;
import javax.swing.RowFilter;
import javax.swing.SwingConstants;
import javax.swing.SwingUtilities;
import javax.swing.WindowConstants;
import javax.swing.event.DocumentEvent;
import javax.swing.event.DocumentListener;
import javax.swing.table.DefaultTableCellRenderer;
import javax.swing.table.DefaultTableModel;
import javax.swing.table.TableRowSorter;
import java.awt.BorderLayout;
import java.awt.CardLayout;
import java.awt.Color;
import java.awt.Component;
import java.awt.Desktop;
import java.awt.Dimension;
import java.awt.FlowLayout;
import java.awt.Font;
import java.awt.GridLayout;
import java.awt.Image;
import java.awt.Toolkit;
import java.awt.datatransfer.StringSelection;
import java.awt.event.ActionEvent;
import java.awt.event.KeyEvent;
import java.awt.event.MouseAdapter;
import java.awt.event.MouseEvent;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;
import java.io.IOException;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.EnumMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;
import java.util.concurrent.TimeUnit;
import java.util.function.Consumer;

/**
 * 2026 Modern Left-Rail Desktop Workspace for AuditCraft (Java 25 LTS + FlatLaf 3.8).
 */
public class AuditDashboardFrame extends JFrame {

    private static final Logger LOG = LoggerFactory.getLogger(AuditDashboardFrame.class);
    private static final DateTimeFormatter TS_FMT = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss")
            .withZone(ZoneId.systemDefault());

    private static final String VIEW_POSTURE  = "POSTURE";
    private static final String VIEW_COMMANDS = "COMMANDS";
    private static final String VIEW_HISTORY  = "HISTORY";
    private static final String VIEW_ENDPOINT = "ENDPOINT";

    private static final String MATRIX_EMPTY   = "EMPTY";
    private static final String MATRIX_RESULTS = "RESULTS";

    private final ParallelAuditScannerService scannerService;
    private final EndpointTelemetryService telemetryService;
    private final AuditReportGeneratorService reportGenerator;
    private final CommandExecutionService commandService;
    private final Consumer<Boolean> themeListener = _ -> onThemeChanged();
    private final Runnable localeListener = () -> SwingUtilities.invokeLater(this::refreshI18n);
    private final Consumer<ScanProgressEvent> progressListener = this::onScanProgress;

    private AuditReport currentReport;
    private EndpointProfile currentEndpointProfile;
    private final List<ScanHistoryEntry> historyEntries = new ArrayList<>();
    private boolean scanInProgress = false;
    private boolean refreshingI18n = false;
    private RuleCategory selectedCategoryFilter = null;
    private StatusFilterChoice statusFilter = StatusFilterChoice.ALL;
    private String activeView = VIEW_POSTURE;

    // Sidebar Rail
    private final JPanel sidebarPanel = new JPanel(new BorderLayout(0, 12));
    private final JLabel brandTitleLabel = new JLabel("AuditCraft");
    private final JLabel brandVersionLabel = new JLabel("v2.1.0");
    private final JButton navPostureBtn = new JButton();
    private final JButton navCommandsBtn = new JButton();
    private final JButton navHistoryBtn = new JButton();
    private final JButton navEndpointBtn = new JButton();
    private final JButton quickJumpBtn = new JButton();
    private final JLabel privilegeBadge = new JLabel();
    private final JButton themeToggleBtn = new JButton();
    private final JButton langToggleBtn = new JButton();

    // Main Card Workspace
    private final CardLayout workspaceCards = new CardLayout();
    private final JPanel workspacePanel = new JPanel(workspaceCards);
    private final JLabel simWatermarkBanner = new JLabel("", SwingConstants.CENTER);

    // Posture View
    private final JLabel postureHeaderTitle = new JLabel();
    private final JComboBox<PresetOption> presetCombo = new JComboBox<>();
    private final JButton scanButton = new JButton();
    private final JButton exportMenuButton = new JButton();
    private final JProgressBar scanProgressBar = new JProgressBar(0, AuditRuleCatalog.allRules().size());
    private final ComplianceRingGauge ringGauge = new ComplianceRingGauge();
    private final JLabel passCountLbl = new JLabel("—");
    private final JLabel warnCountLbl = new JLabel("—");
    private final JLabel failCountLbl = new JLabel("—");
    private final JLabel durationLbl = new JLabel("");

    private final Map<RuleCategory, RoundedCardPanel> domainCards = new EnumMap<>(RuleCategory.class);
    private final Map<RuleCategory, JLabel> domainTitles = new EnumMap<>(RuleCategory.class);
    private final Map<RuleCategory, JLabel> domainValues = new EnumMap<>(RuleCategory.class);
    private final Map<RuleCategory, JProgressBar> domainBars = new EnumMap<>(RuleCategory.class);

    private final JTextField searchField = new JTextField(18);
    private final JToggleButton segAllBtn = new JToggleButton("All", true);
    private final JToggleButton segPassBtn = new JToggleButton("PASS");
    private final JToggleButton segWarnBtn = new JToggleButton("WARN");
    private final JToggleButton segFailBtn = new JToggleButton("FAIL / ERR");
    private final JButton activeCatChip = new JButton();
    private final JLabel progressCaption = new JLabel();

    private final CardLayout matrixAreaCards = new CardLayout();
    private final JPanel matrixAreaPanel = new JPanel(matrixAreaCards);
    private final JLabel emptyTitleLbl = new JLabel("", SwingConstants.CENTER);
    private final JLabel emptySubLbl = new JLabel("", SwingConstants.CENTER);
    private final JButton emptyCtaBtn = new JButton();

    private DefaultTableModel auditTableModel;
    private JTable auditTable;
    private TableRowSorter<DefaultTableModel> auditSorter;
    private RuleDetailPanel detailPanel;

    // Embedded Command Hub View
    private CommandHubPanel commandHubPanel;

    // History View
    private final JLabel historyHeaderTitle = new JLabel();
    private DefaultTableModel historyTableModel;
    private JTable historyTable;
    private final JButton loadSnapshotBtn = new JButton();
    private final JButton exportHistBtn = new JButton();
    private final JButton clearHistoryBtn = new JButton();

    // Endpoint View
    private final JLabel endpointHeaderTitle = new JLabel();
    private final JLabel hostCardTitle = new JLabel();
    private final JLabel hostCardBody = new JLabel();
    private final JLabel hwCardTitle = new JLabel();
    private final JLabel hwCardBody = new JLabel();
    private final JLabel fpCardTitle = new JLabel();
    private final JLabel fpCardBody = new JLabel();
    private final JButton copyFpBtn = new JButton();
    private final JTextField nicSearchField = new JTextField(20);
    private DefaultTableModel nicTableModel;
    private JTable nicTable;
    private TableRowSorter<DefaultTableModel> nicSorter;

    private enum PresetChoice { LIVE, HARDENED, PARTIAL, COMPROMISED }
    private record PresetOption(PresetChoice choice, String label) {
        @Override public String toString() { return label; }
    }
    private enum StatusFilterChoice { ALL, PASS, WARN, FAIL_OR_ERROR }

    public AuditDashboardFrame(
            ParallelAuditScannerService scannerService,
            EndpointTelemetryService telemetryService,
            AuditReportGeneratorService reportGenerator,
            CommandExecutionService commandService) {
        this.scannerService = scannerService;
        this.telemetryService = telemetryService;
        this.reportGenerator = reportGenerator;
        this.commandService = commandService;

        setDefaultCloseOperation(WindowConstants.DISPOSE_ON_CLOSE);
        setSize(1380, 880);
        setMinimumSize(new Dimension(1080, 700));
        setLocationRelativeTo(null);
        applyWindowIcons();

        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosed(WindowEvent e) {
                ThemeManager.removeThemeListener(themeListener);
                I18n.removeLocaleChangeListener(localeListener);
                scannerService.removeProgressListener(progressListener);
                commandService.close();
            }
        });

        initUi();
        ThemeManager.addThemeListener(themeListener);
        I18n.addLocaleChangeListener(localeListener);
        scannerService.addProgressListener(progressListener);
        onThemeChanged();
        refreshI18n();
        selectWorkspaceView(VIEW_POSTURE);
        loadInitialEndpointProfileAsync();
    }

    private void applyWindowIcons() {
        List<Image> icons = new ArrayList<>();
        for (String resourcePath : List.of("/icons/app-icon-32.png", "/icons/app-icon.png")) {
            try (InputStream is = AuditDashboardFrame.class.getResourceAsStream(resourcePath)) {
                if (is != null) {
                    Image img = ImageIO.read(is);
                    if (img != null) icons.add(img);
                }
            } catch (IOException ex) {
                LOG.debug("Window icon load skipped {}: {}", resourcePath, ex.getMessage());
            }
        }
        if (!icons.isEmpty()) setIconImages(icons);
    }

    private void initUi() {
        JPanel root = new JPanel(new BorderLayout(0, 0));
        root.setOpaque(true);

        root.add(buildSidebar(), BorderLayout.WEST);

        JPanel rightColumn = new JPanel(new BorderLayout(0, 0));
        rightColumn.setOpaque(false);

        simWatermarkBanner.setOpaque(true);
        simWatermarkBanner.setFont(ThemeManager.uiFont(12.5f, Font.BOLD));
        simWatermarkBanner.setBorder(BorderFactory.createEmptyBorder(7, 14, 7, 14));
        simWatermarkBanner.setVisible(false);
        rightColumn.add(simWatermarkBanner, BorderLayout.NORTH);

        workspacePanel.setOpaque(false);
        workspacePanel.setBorder(BorderFactory.createEmptyBorder(16, 20, 16, 20));
        workspacePanel.add(buildPostureView(), VIEW_POSTURE);
        commandHubPanel = new CommandHubPanel(commandService);
        workspacePanel.add(commandHubPanel, VIEW_COMMANDS);
        workspacePanel.add(buildHistoryView(), VIEW_HISTORY);
        workspacePanel.add(buildEndpointView(), VIEW_ENDPOINT);

        rightColumn.add(workspacePanel, BorderLayout.CENTER);
        root.add(rightColumn, BorderLayout.CENTER);
        setContentPane(root);

        registerKeyboardShortcuts();
    }

    // ==================== LEFT NAVIGATION RAIL ====================

    private JPanel buildSidebar() {
        sidebarPanel.setPreferredSize(new Dimension(228, 700));
        sidebarPanel.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createMatteBorder(0, 0, 0, 1, ThemeManager.borderSubtle()),
                BorderFactory.createEmptyBorder(16, 12, 14, 12)));

        // Brand Lockup
        JPanel brand = new JPanel(new FlowLayout(FlowLayout.LEFT, 10, 4));
        brand.setOpaque(false);
        JLabel logo = new JLabel(ThemeManager.rawIcon("icons/shield.svg", 28, 28));
        JPanel brandText = new JPanel();
        brandText.setLayout(new BoxLayout(brandText, BoxLayout.Y_AXIS));
        brandText.setOpaque(false);
        brandTitleLabel.setFont(ThemeManager.uiFont(16f, Font.BOLD));
        brandVersionLabel.setFont(ThemeManager.monoFont(11f));
        brandText.add(brandTitleLabel);
        brandText.add(brandVersionLabel);
        brand.add(logo);
        brand.add(brandText);

        // Navigation Items
        JPanel navList = new JPanel();
        navList.setLayout(new BoxLayout(navList, BoxLayout.Y_AXIS));
        navList.setOpaque(false);
        navList.setBorder(BorderFactory.createEmptyBorder(12, 0, 0, 0));

        configureNavButton(navPostureBtn, "icons/shield.svg", VIEW_POSTURE);
        configureNavButton(navCommandsBtn, "icons/terminal.svg", VIEW_COMMANDS);
        configureNavButton(navHistoryBtn, "icons/history.svg", VIEW_HISTORY);
        configureNavButton(navEndpointBtn, "icons/network.svg", VIEW_ENDPOINT);

        navList.add(navPostureBtn);
        navList.add(Box.createVerticalStrut(4));
        navList.add(navCommandsBtn);
        navList.add(Box.createVerticalStrut(4));
        navList.add(navHistoryBtn);
        navList.add(Box.createVerticalStrut(4));
        navList.add(navEndpointBtn);
        navList.add(Box.createVerticalGlue());

        // Bottom Utility Dock
        JPanel dock = new JPanel();
        dock.setLayout(new BoxLayout(dock, BoxLayout.Y_AXIS));
        dock.setOpaque(false);

        quickJumpBtn.setIcon(ThemeManager.adaptiveIcon("icons/search.svg", 14, 14));
        quickJumpBtn.setHorizontalAlignment(SwingConstants.LEFT);
        quickJumpBtn.setMaximumSize(new Dimension(Integer.MAX_VALUE, 34));
        quickJumpBtn.setFocusPainted(false);
        quickJumpBtn.addActionListener(_ -> openCommandPalette());

        privilegeBadge.setOpaque(true);
        privilegeBadge.setFont(ThemeManager.uiFont(11f, Font.BOLD));
        privilegeBadge.setBorder(BorderFactory.createEmptyBorder(6, 10, 6, 10));
        privilegeBadge.setAlignmentX(Component.LEFT_ALIGNMENT);
        privilegeBadge.setMaximumSize(new Dimension(Integer.MAX_VALUE, 28));

        JPanel toggles = new JPanel(new GridLayout(1, 2, 6, 0));
        toggles.setOpaque(false);
        toggles.setMaximumSize(new Dimension(Integer.MAX_VALUE, 32));
        themeToggleBtn.setFocusPainted(false);
        themeToggleBtn.addActionListener(_ -> ThemeManager.toggleTheme());
        langToggleBtn.setIcon(ThemeManager.adaptiveIcon("icons/globe.svg", 13, 13));
        langToggleBtn.setFocusPainted(false);
        langToggleBtn.addActionListener(_ -> I18n.toggleLanguage());
        toggles.add(themeToggleBtn);
        toggles.add(langToggleBtn);

        dock.add(quickJumpBtn);
        dock.add(Box.createVerticalStrut(10));
        dock.add(privilegeBadge);
        dock.add(Box.createVerticalStrut(8));
        dock.add(toggles);

        sidebarPanel.add(brand, BorderLayout.NORTH);
        sidebarPanel.add(navList, BorderLayout.CENTER);
        sidebarPanel.add(dock, BorderLayout.SOUTH);
        return sidebarPanel;
    }

    private void configureNavButton(JButton btn, String iconPath, String targetView) {
        btn.setIcon(ThemeManager.navIcon(iconPath, 16, 16));
        btn.setIconTextGap(10);
        btn.setHorizontalAlignment(SwingConstants.LEFT);
        btn.setFont(ThemeManager.uiFont(13f, Font.PLAIN));
        btn.setFocusPainted(false);
        btn.putClientProperty(FlatClientProperties.BUTTON_TYPE, FlatClientProperties.BUTTON_TYPE_BORDERLESS);
        btn.setMaximumSize(new Dimension(Integer.MAX_VALUE, 38));
        btn.setBorder(BorderFactory.createEmptyBorder(8, 12, 8, 12));
        btn.addActionListener(_ -> selectWorkspaceView(targetView));
    }

    private void selectWorkspaceView(String view) {
        this.activeView = view;
        workspaceCards.show(workspacePanel, view);
        styleNavActive(navPostureBtn, VIEW_POSTURE.equals(view));
        styleNavActive(navCommandsBtn, VIEW_COMMANDS.equals(view));
        styleNavActive(navHistoryBtn, VIEW_HISTORY.equals(view));
        styleNavActive(navEndpointBtn, VIEW_ENDPOINT.equals(view));
    }

    private void styleNavActive(JButton btn, boolean active) {
        btn.setOpaque(active);
        btn.setBackground(active ? ThemeManager.accentSoftBg() : ThemeManager.bgSidebar());
        btn.setForeground(active ? ThemeManager.accent() : ThemeManager.textSecondary());
        btn.setFont(ThemeManager.uiFont(13f, active ? Font.BOLD : Font.PLAIN));
    }

    // ==================== VIEW 1: POSTURE & 15-RULE MATRIX ====================

    private JPanel buildPostureView() {
        JPanel view = new JPanel(new BorderLayout(0, 12));
        view.setOpaque(false);

        // Top Stack: Title Bar + Thin Progress + Hero Row + Filter Strip
        JPanel topStack = new JPanel();
        topStack.setLayout(new BoxLayout(topStack, BoxLayout.Y_AXIS));
        topStack.setOpaque(false);

        // 1. Clean 2-Zone Workspace Header
        JPanel headerBar = new JPanel(new BorderLayout(10, 0));
        headerBar.setOpaque(false);
        postureHeaderTitle.setFont(ThemeManager.uiFont(19f, Font.BOLD));

        JPanel rightActions = new JPanel(new FlowLayout(FlowLayout.RIGHT, 8, 0));
        rightActions.setOpaque(false);
        scanButton.setIcon(ThemeManager.rawIcon("icons/scan.svg", 13, 13));
        scanButton.setFocusPainted(false);
        scanButton.addActionListener(_ -> executeSelectedScanOrPreset());

        exportMenuButton.setIcon(ThemeManager.adaptiveIcon("icons/export.svg", 14, 14));
        exportMenuButton.setFocusPainted(false);
        exportMenuButton.addActionListener(_ -> showExportPopup(exportMenuButton, currentReport));

        rightActions.add(presetCombo);
        rightActions.add(scanButton);
        rightActions.add(exportMenuButton);
        headerBar.add(postureHeaderTitle, BorderLayout.WEST);
        headerBar.add(rightActions, BorderLayout.EAST);

        // 2. Thin 5px Progress Bar
        scanProgressBar.setPreferredSize(new Dimension(100, 5));
        scanProgressBar.setMaximumSize(new Dimension(Integer.MAX_VALUE, 5));
        scanProgressBar.setBorderPainted(false);

        // 3. Asymmetric Hero Row: Left Radial Score Card + Right 3x2 Domain Grid
        JPanel heroRow = new JPanel(new BorderLayout(12, 0));
        heroRow.setOpaque(false);

        RoundedCardPanel scoreCard = new RoundedCardPanel(new BorderLayout(10, 0), 14, 12, 14);
        scoreCard.setPreferredSize(new Dimension(280, 152));
        scoreCard.add(ringGauge, BorderLayout.WEST);

        JPanel scoreMetrics = new JPanel();
        scoreMetrics.setLayout(new BoxLayout(scoreMetrics, BoxLayout.Y_AXIS));
        scoreMetrics.setOpaque(false);
        passCountLbl.setFont(ThemeManager.monoFont(12f).deriveFont(Font.BOLD));
        warnCountLbl.setFont(ThemeManager.monoFont(12f).deriveFont(Font.BOLD));
        failCountLbl.setFont(ThemeManager.monoFont(12f).deriveFont(Font.BOLD));
        durationLbl.setFont(ThemeManager.uiFont(11.5f, Font.PLAIN));
        scoreMetrics.add(Box.createVerticalGlue());
        scoreMetrics.add(passCountLbl);
        scoreMetrics.add(Box.createVerticalStrut(6));
        scoreMetrics.add(warnCountLbl);
        scoreMetrics.add(Box.createVerticalStrut(6));
        scoreMetrics.add(failCountLbl);
        scoreMetrics.add(Box.createVerticalStrut(10));
        scoreMetrics.add(durationLbl);
        scoreMetrics.add(Box.createVerticalGlue());
        scoreCard.add(scoreMetrics, BorderLayout.CENTER);

        JPanel domainGrid = new JPanel(new GridLayout(2, 3, 10, 10));
        domainGrid.setOpaque(false);
        for (RuleCategory cat : RuleCategory.values()) {
            RoundedCardPanel card = new RoundedCardPanel(new BorderLayout(4, 6), 12, 10, 12);
            card.setInteractive(true);
            JLabel title = new JLabel();
            title.setFont(ThemeManager.uiFont(11.5f, Font.BOLD));
            JLabel value = new JLabel("—");
            value.setFont(ThemeManager.monoFont(15f).deriveFont(Font.BOLD));
            JProgressBar bar = new JProgressBar(0, 100);
            bar.setPreferredSize(new Dimension(80, 4));
            bar.setBorderPainted(false);
            card.add(title, BorderLayout.NORTH);
            card.add(value, BorderLayout.CENTER);
            card.add(bar, BorderLayout.SOUTH);
            card.addMouseListener(new MouseAdapter() {
                @Override
                public void mouseClicked(MouseEvent e) {
                    selectedCategoryFilter = (selectedCategoryFilter == cat) ? null : cat;
                    updateDomainCardStates();
                    applyAuditFilter();
                }
            });
            domainCards.put(cat, card);
            domainTitles.put(cat, title);
            domainValues.put(cat, value);
            domainBars.put(cat, bar);
            domainGrid.add(card);
        }

        heroRow.add(scoreCard, BorderLayout.WEST);
        heroRow.add(domainGrid, BorderLayout.CENTER);

        // 4. Clean Filter Strip
        JPanel filterStrip = new JPanel(new BorderLayout(10, 0));
        filterStrip.setOpaque(false);

        JPanel filterLeft = new JPanel(new FlowLayout(FlowLayout.LEFT, 6, 0));
        filterLeft.setOpaque(false);
        searchField.putClientProperty(FlatClientProperties.TEXT_FIELD_SHOW_CLEAR_BUTTON, true);
        searchField.putClientProperty(FlatClientProperties.TEXT_FIELD_LEADING_ICON, ThemeManager.adaptiveIcon("icons/search.svg", 14, 14));
        searchField.putClientProperty(FlatClientProperties.PLACEHOLDER_TEXT, "Ctrl+K · R01..R15");
        searchField.getDocument().addDocumentListener(new DocumentListener() {
            public void insertUpdate(DocumentEvent e)  { applyAuditFilter(); }
            public void removeUpdate(DocumentEvent e)  { applyAuditFilter(); }
            public void changedUpdate(DocumentEvent e) { applyAuditFilter(); }
        });

        ButtonGroup segGroup = new ButtonGroup();
        configureSegment(segAllBtn, segGroup, StatusFilterChoice.ALL);
        configureSegment(segPassBtn, segGroup, StatusFilterChoice.PASS);
        configureSegment(segWarnBtn, segGroup, StatusFilterChoice.WARN);
        configureSegment(segFailBtn, segGroup, StatusFilterChoice.FAIL_OR_ERROR);

        activeCatChip.putClientProperty(FlatClientProperties.STYLE, "arc: 999; margin: 2,10,2,10");
        activeCatChip.setVisible(false);
        activeCatChip.addActionListener(_ -> {
            selectedCategoryFilter = null;
            updateDomainCardStates();
            applyAuditFilter();
        });

        filterLeft.add(searchField);
        filterLeft.add(Box.createHorizontalStrut(4));
        filterLeft.add(segAllBtn);
        filterLeft.add(segPassBtn);
        filterLeft.add(segWarnBtn);
        filterLeft.add(segFailBtn);
        filterLeft.add(activeCatChip);

        progressCaption.setFont(ThemeManager.uiFont(11.5f, Font.PLAIN));
        filterStrip.add(filterLeft, BorderLayout.WEST);
        filterStrip.add(progressCaption, BorderLayout.EAST);

        topStack.add(headerBar);
        topStack.add(Box.createVerticalStrut(8));
        topStack.add(scanProgressBar);
        topStack.add(Box.createVerticalStrut(12));
        topStack.add(heroRow);
        topStack.add(Box.createVerticalStrut(12));
        topStack.add(filterStrip);
        view.add(topStack, BorderLayout.NORTH);

        // Center Area: Empty Onboarding State vs 15-Rule Matrix + Inspector
        matrixAreaPanel.setOpaque(false);
        matrixAreaPanel.add(buildEmptyStateCard(), MATRIX_EMPTY);
        matrixAreaPanel.add(buildMatrixSplitPane(), MATRIX_RESULTS);
        matrixAreaCards.show(matrixAreaPanel, MATRIX_EMPTY);

        view.add(matrixAreaPanel, BorderLayout.CENTER);
        return view;
    }

    private void configureSegment(JToggleButton btn, ButtonGroup group, StatusFilterChoice choice) {
        group.add(btn);
        btn.setFocusPainted(false);
        btn.setFont(ThemeManager.uiFont(11.5f, Font.BOLD));
        btn.putClientProperty(FlatClientProperties.STYLE, "arc: 999; margin: 4,10,4,10");
        btn.addActionListener(_ -> {
            statusFilter = choice;
            applyAuditFilter();
        });
    }

    private JPanel buildEmptyStateCard() {
        RoundedCardPanel card = new RoundedCardPanel(new BorderLayout(), 16, 40, 40);
        JPanel stack = new JPanel();
        stack.setLayout(new BoxLayout(stack, BoxLayout.Y_AXIS));
        stack.setOpaque(false);

        JLabel icon = new JLabel(ThemeManager.rawIcon("icons/shield.svg", 54, 54));
        icon.setAlignmentX(Component.CENTER_ALIGNMENT);
        emptyTitleLbl.setFont(ThemeManager.uiFont(18f, Font.BOLD));
        emptyTitleLbl.setAlignmentX(Component.CENTER_ALIGNMENT);
        emptySubLbl.setFont(ThemeManager.uiFont(13f, Font.PLAIN));
        emptySubLbl.setAlignmentX(Component.CENTER_ALIGNMENT);

        emptyCtaBtn.setIcon(ThemeManager.rawIcon("icons/scan.svg", 14, 14));
        emptyCtaBtn.setFont(ThemeManager.uiFont(13.5f, Font.BOLD));
        emptyCtaBtn.setFocusPainted(false);
        emptyCtaBtn.setAlignmentX(Component.CENTER_ALIGNMENT);
        emptyCtaBtn.putClientProperty(FlatClientProperties.STYLE, "margin: 10,22,10,22");
        emptyCtaBtn.addActionListener(_ -> executeSelectedScanOrPreset());

        stack.add(Box.createVerticalGlue());
        stack.add(icon);
        stack.add(Box.createVerticalStrut(14));
        stack.add(emptyTitleLbl);
        stack.add(Box.createVerticalStrut(6));
        stack.add(emptySubLbl);
        stack.add(Box.createVerticalStrut(20));
        stack.add(emptyCtaBtn);
        stack.add(Box.createVerticalGlue());

        card.add(stack, BorderLayout.CENTER);
        return card;
    }

    private JSplitPane buildMatrixSplitPane() {
        auditTableModel = new DefaultTableModel(
                new String[]{"ID", "Rule", "Category", "Standards", "Weight", "Status", "Time"}, 0) {
            @Override public boolean isCellEditable(int row, int col) { return false; }
        };
        auditTable = new JTable(auditTableModel);
        auditTable.setSelectionMode(ListSelectionModel.SINGLE_SELECTION);
        auditTable.getTableHeader().setReorderingAllowed(false);
        auditSorter = new TableRowSorter<>(auditTableModel);
        auditTable.setRowSorter(auditSorter);
        configureAuditTableColumnsAndSorters(auditTable, auditSorter);
        bindTableJkNavigation(auditTable);

        detailPanel = new RuleDetailPanel(this::handleManualOverride);

        auditTable.getSelectionModel().addListSelectionListener(e -> {
            if (!e.getValueIsAdjusting()) {
                int vr = auditTable.getSelectedRow();
                if (vr >= 0 && currentReport != null) {
                    int mr = auditTable.convertRowIndexToModel(vr);
                    if (mr >= 0 && mr < currentReport.evaluations().size()) {
                        detailPanel.showEvaluation(currentReport.evaluations().get(mr), currentReport.endpoint().elevated());
                    }
                }
            }
        });

        JScrollPane scroll = new JScrollPane(auditTable);
        scroll.setBorder(BorderFactory.createEmptyBorder());
        RoundedCardPanel tableCard = new RoundedCardPanel(new BorderLayout(), 14, 4, 4);
        tableCard.add(scroll, BorderLayout.CENTER);

        JSplitPane split = new JSplitPane(JSplitPane.HORIZONTAL_SPLIT, tableCard, detailPanel);
        split.setBorder(BorderFactory.createEmptyBorder());
        split.setDividerLocation(640);
        split.setResizeWeight(0.58);
        return split;
    }

    private static long parseLeadingLong(String text) {
        if (text == null) {
            return 0L;
        }
        long val = 0L;
        boolean found = false;
        for (int i = 0; i < text.length(); i++) {
            char ch = text.charAt(i);
            if (ch >= '0' && ch <= '9') {
                val = val * 10 + (ch - '0');
                found = true;
            } else if (found) {
                break;
            }
        }
        return val;
    }

    private static void bindTableJkNavigation(JTable table) {
        var im = table.getInputMap(JComponent.WHEN_FOCUSED);
        var am = table.getActionMap();
        im.put(KeyStroke.getKeyStroke(KeyEvent.VK_J, 0), "vimNextRow");
        im.put(KeyStroke.getKeyStroke(KeyEvent.VK_K, 0), "vimPrevRow");
        am.put("vimNextRow", new AbstractAction() {
            @Override
            public void actionPerformed(ActionEvent e) {
                int count = table.getRowCount();
                if (count > 0) {
                    int next = Math.min(count - 1, table.getSelectedRow() + 1);
                    table.setRowSelectionInterval(next, next);
                    table.scrollRectToVisible(table.getCellRect(next, 0, true));
                }
            }
        });
        am.put("vimPrevRow", new AbstractAction() {
            @Override
            public void actionPerformed(ActionEvent e) {
                int count = table.getRowCount();
                if (count > 0) {
                    int prev = Math.max(0, table.getSelectedRow() - 1);
                    table.setRowSelectionInterval(prev, prev);
                    table.scrollRectToVisible(table.getCellRect(prev, 0, true));
                }
            }
        });
    }

    // ==================== VIEW 3: HISTORY ====================

    private JPanel buildHistoryView() {
        JPanel view = new JPanel(new BorderLayout(0, 12));
        view.setOpaque(false);

        JPanel top = new JPanel(new BorderLayout());
        top.setOpaque(false);
        historyHeaderTitle.setFont(ThemeManager.uiFont(19f, Font.BOLD));

        JPanel actions = new JPanel(new FlowLayout(FlowLayout.RIGHT, 8, 0));
        actions.setOpaque(false);
        loadSnapshotBtn.addActionListener(_ -> loadSelectedHistorySnapshot());
        exportHistBtn.setIcon(ThemeManager.adaptiveIcon("icons/export.svg", 14, 14));
        exportHistBtn.addActionListener(_ -> {
            int row = historyTable.getSelectedRow();
            AuditReport snap = (row >= 0 && row < historyEntries.size()) ? historyEntries.get(row).snapshot() : null;
            showExportPopup(exportHistBtn, snap);
        });
        clearHistoryBtn.addActionListener(_ -> {
            historyEntries.clear();
            refreshHistoryTable();
        });
        actions.add(loadSnapshotBtn);
        actions.add(exportHistBtn);
        actions.add(clearHistoryBtn);

        top.add(historyHeaderTitle, BorderLayout.WEST);
        top.add(actions, BorderLayout.EAST);
        view.add(top, BorderLayout.NORTH);

        historyTableModel = new DefaultTableModel(
                new String[]{"Timestamp", "Report ID", "Mode", "Score", "Delta", "Risk", "Duration", "Counts"}, 0) {
            @Override public boolean isCellEditable(int r, int c) { return false; }
        };
        historyTable = new JTable(historyTableModel);
        historyTable.setSelectionMode(ListSelectionModel.SINGLE_SELECTION);
        bindTableJkNavigation(historyTable);
        historyTable.addMouseListener(new MouseAdapter() {
            @Override public void mouseClicked(MouseEvent e) {
                if (e.getClickCount() == 2) loadSelectedHistorySnapshot();
            }
        });

        JScrollPane scroll = new JScrollPane(historyTable);
        scroll.setBorder(BorderFactory.createEmptyBorder());
        RoundedCardPanel card = new RoundedCardPanel(new BorderLayout(), 14, 4, 4);
        card.add(scroll, BorderLayout.CENTER);
        view.add(card, BorderLayout.CENTER);
        return view;
    }

    // ==================== VIEW 4: ENDPOINT & NETWORK ====================

    private JPanel buildEndpointView() {
        JPanel view = new JPanel(new BorderLayout(0, 12));
        view.setOpaque(false);

        JPanel top = new JPanel(new BorderLayout());
        top.setOpaque(false);
        endpointHeaderTitle.setFont(ThemeManager.uiFont(19f, Font.BOLD));
        nicSearchField.putClientProperty(FlatClientProperties.TEXT_FIELD_SHOW_CLEAR_BUTTON, true);
        nicSearchField.putClientProperty(FlatClientProperties.TEXT_FIELD_LEADING_ICON, ThemeManager.adaptiveIcon("icons/search.svg", 14, 14));
        nicSearchField.putClientProperty(FlatClientProperties.PLACEHOLDER_TEXT, "eth0, wlan0, IPv4, MAC...");
        nicSearchField.getDocument().addDocumentListener(new DocumentListener() {
            public void insertUpdate(DocumentEvent e)  { applyNicFilter(); }
            public void removeUpdate(DocumentEvent e)  { applyNicFilter(); }
            public void changedUpdate(DocumentEvent e) { applyNicFilter(); }
        });
        top.add(endpointHeaderTitle, BorderLayout.WEST);
        top.add(nicSearchField, BorderLayout.EAST);

        JPanel cards = new JPanel(new GridLayout(1, 3, 12, 0));
        cards.setOpaque(false);
        cards.add(wrapInfoCard(hostCardTitle, hostCardBody, null));
        cards.add(wrapInfoCard(hwCardTitle, hwCardBody, null));
        copyFpBtn.putClientProperty(FlatClientProperties.BUTTON_TYPE, FlatClientProperties.BUTTON_TYPE_BORDERLESS);
        copyFpBtn.setFont(ThemeManager.uiFont(11.5f, Font.BOLD));
        copyFpBtn.addActionListener(_ -> {
            if (currentEndpointProfile != null) {
                Toolkit.getDefaultToolkit().getSystemClipboard()
                        .setContents(new StringSelection(currentEndpointProfile.hardwareFingerprintSha256()), null);
                ToastManager.show(this, I18n.get("toast.copied"));
            }
        });
        cards.add(wrapInfoCard(fpCardTitle, fpCardBody, copyFpBtn));

        JPanel northWrap = new JPanel(new BorderLayout(0, 12));
        northWrap.setOpaque(false);
        northWrap.add(top, BorderLayout.NORTH);
        northWrap.add(cards, BorderLayout.CENTER);
        view.add(northWrap, BorderLayout.NORTH);

        nicTableModel = new DefaultTableModel(
                new String[]{"Interface", "Display Name", "MAC", "IPv4", "IPv6", "MTU", "Speed", "State"}, 0) {
            @Override public boolean isCellEditable(int r, int c) { return false; }
        };
        nicTable = new JTable(nicTableModel);
        nicSorter = new TableRowSorter<>(nicTableModel);
        nicTable.setRowSorter(nicSorter);
        bindTableJkNavigation(nicTable);

        JScrollPane scroll = new JScrollPane(nicTable);
        scroll.setBorder(BorderFactory.createEmptyBorder());
        RoundedCardPanel nicCard = new RoundedCardPanel(new BorderLayout(), 14, 4, 4);
        nicCard.add(scroll, BorderLayout.CENTER);
        view.add(nicCard, BorderLayout.CENTER);
        return view;
    }

    private RoundedCardPanel wrapInfoCard(JLabel title, JLabel body, JButton trailingBtn) {
        RoundedCardPanel card = new RoundedCardPanel(new BorderLayout(0, 8), 14, 14, 16);
        JPanel hdr = new JPanel(new BorderLayout());
        hdr.setOpaque(false);
        title.setFont(ThemeManager.uiFont(12.5f, Font.BOLD));
        hdr.add(title, BorderLayout.WEST);
        if (trailingBtn != null) {
            hdr.add(trailingBtn, BorderLayout.EAST);
        }
        body.setVerticalAlignment(SwingConstants.TOP);
        card.add(hdr, BorderLayout.NORTH);
        card.add(body, BorderLayout.CENTER);
        return card;
    }

    // ==================== COMMAND PALETTE & SHORTCUTS ====================

    private void registerKeyboardShortcuts() {
        var rp = getRootPane();
        int mask = Toolkit.getDefaultToolkit().getMenuShortcutKeyMaskEx();
        var im = rp.getInputMap(JComponent.WHEN_IN_FOCUSED_WINDOW);
        var am = rp.getActionMap();

        bindShortcut(im, am, KeyStroke.getKeyStroke(KeyEvent.VK_K, mask), "palette", this::openCommandPalette);
        bindShortcut(im, am, KeyStroke.getKeyStroke(KeyEvent.VK_R, mask), "scan", this::executeSelectedScanOrPreset);
        bindShortcut(im, am, KeyStroke.getKeyStroke(KeyEvent.VK_F5, 0), "scanF5", this::executeSelectedScanOrPreset);
        bindShortcut(im, am, KeyStroke.getKeyStroke(KeyEvent.VK_T, mask), "theme", ThemeManager::toggleTheme);
        bindShortcut(im, am, KeyStroke.getKeyStroke(KeyEvent.VK_1, mask), "v1", () -> selectWorkspaceView(VIEW_POSTURE));
        bindShortcut(im, am, KeyStroke.getKeyStroke(KeyEvent.VK_2, mask), "v2", () -> selectWorkspaceView(VIEW_COMMANDS));
        bindShortcut(im, am, KeyStroke.getKeyStroke(KeyEvent.VK_3, mask), "v3", () -> selectWorkspaceView(VIEW_HISTORY));
        bindShortcut(im, am, KeyStroke.getKeyStroke(KeyEvent.VK_4, mask), "v4", () -> selectWorkspaceView(VIEW_ENDPOINT));
        bindShortcut(im, am, KeyStroke.getKeyStroke(KeyEvent.VK_ESCAPE, 0), "clearFilters", () -> {
            if (selectedCategoryFilter != null || statusFilter != StatusFilterChoice.ALL || !searchField.getText().isEmpty()) {
                resetAuditFilters();
            }
        });
    }

    private void resetAuditFilters() {
        selectedCategoryFilter = null;
        statusFilter = StatusFilterChoice.ALL;
        segAllBtn.setSelected(true);
        searchField.setText("");
        updateDomainCardStates();
        applyAuditFilter();
    }

    private static void bindShortcut(javax.swing.InputMap im, javax.swing.ActionMap am, KeyStroke ks, String key, Runnable r) {
        im.put(ks, key);
        am.put(key, new AbstractAction() {
            @Override public void actionPerformed(ActionEvent e) { r.run(); }
        });
    }

    private void openCommandPalette() {
        List<CommandPaletteDialog.PaletteItem> items = new ArrayList<>();
        String gViews = I18n.get("palette.group.views");
        String gActions = I18n.get("palette.group.actions");
        String gRules = I18n.get("palette.group.rules");
        String gCmds = I18n.get("palette.group.commands");

        items.add(new CommandPaletteDialog.PaletteItem(gViews, I18n.get("nav.posture"), "CIS v8 / DGSSI Matrix", "Ctrl+1", () -> selectWorkspaceView(VIEW_POSTURE)));
        items.add(new CommandPaletteDialog.PaletteItem(gViews, I18n.get("nav.commands"), "Allowlisted OS Diagnostics", "Ctrl+2", () -> selectWorkspaceView(VIEW_COMMANDS)));
        items.add(new CommandPaletteDialog.PaletteItem(gViews, I18n.get("nav.history"), "Snapshots & Deltas", "Ctrl+3", () -> selectWorkspaceView(VIEW_HISTORY)));
        items.add(new CommandPaletteDialog.PaletteItem(gViews, I18n.get("nav.endpoint"), "OSHI FFM Hardware & NICs", "Ctrl+4", () -> selectWorkspaceView(VIEW_ENDPOINT)));

        items.add(new CommandPaletteDialog.PaletteItem(gActions, I18n.get("btn.scan"), "Virtual Threads Scan", "Ctrl+R", this::executeSelectedScanOrPreset));
        items.add(new CommandPaletteDialog.PaletteItem(gActions, ThemeManager.isDark() ? I18n.get("app.theme.light") : I18n.get("app.theme.dark"), "Switch Light / Dark Mode", "Ctrl+T", ThemeManager::toggleTheme));
        items.add(new CommandPaletteDialog.PaletteItem(gActions, I18n.get("app.lang.toggle"), "Switch FR / EN", "I18N", I18n::toggleLanguage));
        items.add(new CommandPaletteDialog.PaletteItem(gActions, I18n.get("btn.export_html"), "XSS-Safe HTML5 Report", "HTML", () -> exportReportFormat(currentReport, "html")));
        items.add(new CommandPaletteDialog.PaletteItem(gActions, I18n.get("btn.export_json"), "SIEM JSON Report", "JSON", () -> exportReportFormat(currentReport, "json")));
        items.add(new CommandPaletteDialog.PaletteItem(gActions, I18n.get("btn.export_sarif"), "OASIS SARIF 2.1.0", "SARIF", () -> exportReportFormat(currentReport, "sarif")));

        for (AuditRuleDefinition def : AuditRuleCatalog.allRules()) {
            items.add(new CommandPaletteDialog.PaletteItem(
                    gRules,
                    def.id().getCode() + " — " + I18n.get(def.titleKey()),
                    def.cisControlRef() + " · " + def.dgssiRef(),
                    def.weight() + "%",
                    () -> jumpToRule(def.id())));
        }
        for (OsCommandSpec spec : OsCommandCatalog.allCommands()) {
            items.add(new CommandPaletteDialog.PaletteItem(
                    gCmds,
                    spec.id() + " — " + I18n.get(spec.titleKey()),
                    spec.cisRef() + " · " + spec.dgssiRef(),
                    spec.requiresElevation() ? "ADMIN" : "USER",
                    () -> {
                        selectWorkspaceView(VIEW_COMMANDS);
                        commandHubPanel.selectCommandById(spec.id());
                    }));
        }

        new CommandPaletteDialog(this, items).setVisible(true);
    }

    private void jumpToRule(RuleId ruleId) {
        selectWorkspaceView(VIEW_POSTURE);
        if (currentReport == null) {
            ToastManager.show(this, I18n.get("toast.run_scan_first", ruleId.getCode()));
            return;
        }
        for (int i = 0; i < currentReport.evaluations().size(); i++) {
            if (currentReport.evaluations().get(i).definition().id() == ruleId) {
                int vr = auditTable.convertRowIndexToView(i);
                if (vr < 0) {
                    resetAuditFilters();
                    vr = auditTable.convertRowIndexToView(i);
                }
                if (vr >= 0) {
                    auditTable.setRowSelectionInterval(vr, vr);
                    auditTable.scrollRectToVisible(auditTable.getCellRect(vr, 0, true));
                    auditTable.requestFocusInWindow();
                }
                break;
            }
        }
    }

    // ==================== SCANNING, EXPORT & TELEMETRY ====================

    private void loadInitialEndpointProfileAsync() {
        Thread.ofVirtual().name("init-telemetry").start(() -> {
            EndpointProfile profile = telemetryService.collectProfile();
            SwingUtilities.invokeLater(() -> {
                currentEndpointProfile = profile;
                renderEndpointProfile(profile);
            });
        });
    }

    private void executeSelectedScanOrPreset() {
        if (scanInProgress) return;
        PresetOption selected = (PresetOption) presetCombo.getSelectedItem();
        PresetChoice choice = selected != null ? selected.choice() : PresetChoice.LIVE;

        selectWorkspaceView(VIEW_POSTURE);
        scanInProgress = true;
        scanButton.setEnabled(false);
        emptyCtaBtn.setEnabled(false);
        scanButton.setText(I18n.get("btn.scanning"));
        scanProgressBar.setValue(0);

        Thread.ofVirtual().name("audit-scan-runner").start(() -> {
            try {
                AuditReport report = switch (choice) {
                    case LIVE        -> scannerService.runLiveScan();
                    case HARDENED    -> scannerService.buildSimulatedReport(SimulationPreset.ZERO_TRUST_HARDENED);
                    case PARTIAL     -> scannerService.buildSimulatedReport(SimulationPreset.PARTIAL_WORKSTATION);
                    case COMPROMISED -> scannerService.buildSimulatedReport(SimulationPreset.COMPROMISED_ENDPOINT);
                };
                SwingUtilities.invokeLater(() -> {
                    recordAndDisplayReport(report);
                    scanProgressBar.setValue(AuditRuleCatalog.allRules().size());
                    progressCaption.setText(I18n.get("label.progress.done",
                            report.evaluations().size(), report.evaluations().size(), report.scanDurationMs()));
                    ToastManager.show(this, I18n.get("toast.scan_done", report.globalScore()));
                });
            } catch (Exception ex) {
                LOG.error("Audit scan failed: {}", ex.getMessage(), ex);
                SwingUtilities.invokeLater(() -> JOptionPane.showMessageDialog(
                        this, ex.getMessage(), "Audit Error", JOptionPane.ERROR_MESSAGE));
            } finally {
                SwingUtilities.invokeLater(() -> {
                    scanInProgress = false;
                    scanButton.setEnabled(true);
                    emptyCtaBtn.setEnabled(true);
                    scanButton.setText(I18n.get("btn.scan"));
                });
            }
        });
    }

    private void onScanProgress(ScanProgressEvent evt) {
        SwingUtilities.invokeLater(() -> {
            scanProgressBar.setValue(evt.completedRules());
            if (!evt.finished()) {
                String code = evt.currentRule() != null ? evt.currentRule().getCode() : "";
                progressCaption.setText(I18n.get("label.progress.running",
                        evt.completedRules(), evt.totalRules(), evt.elapsedMs(), code));
            }
        });
    }

    private void handleManualOverride(RuleId ruleId, CheckResult newResult, String reason) {
        if (currentReport == null) return;
        AuditReport updated = scannerService.applyManualOverride(currentReport, ruleId, newResult, reason);
        recordAndDisplayReport(updated);
        ToastManager.show(this, I18n.get("toast.override_applied", ruleId.getCode()));
    }

    private static final int MAX_HISTORY_ENTRIES = 50;

    private void recordAndDisplayReport(AuditReport report) {
        Integer delta = historyEntries.isEmpty() ? null : (report.globalScore() - historyEntries.getFirst().score());
        historyEntries.addFirst(new ScanHistoryEntry(
                report.reportId(), report.generatedAt(), report.isSimulated(),
                report.globalScore(), delta, report.riskLevel(), report.scanDurationMs(),
                report.passedCount(), report.warningCount(), report.failedCount(), report.errorCount(), report));
        while (historyEntries.size() > MAX_HISTORY_ENTRIES) {
            historyEntries.removeLast();
        }
        displayReport(report);
        refreshHistoryTable();
    }

    private void displayReport(AuditReport report) {
        this.currentReport = report;
        this.currentEndpointProfile = report.endpoint();
        renderEndpointProfile(report.endpoint());
        matrixAreaCards.show(matrixAreaPanel, MATRIX_RESULTS);

        simWatermarkBanner.setVisible(report.isSimulated());
        if (report.isSimulated()) {
            simWatermarkBanner.setText(I18n.get("app.sim.banner", report.simulationReason()));
        }

        ringGauge.setScore(report.globalScore(), report.riskLevel(), I18n.get(report.riskLevel().getI18nKey()));
        passCountLbl.setText("● " + report.passedCount() + "  " + I18n.get("status.success"));
        warnCountLbl.setText("▲ " + report.warningCount() + "  " + I18n.get("status.warning"));
        failCountLbl.setText("✕ " + (report.failedCount() + report.errorCount()) + "  " + I18n.get("status.failure"));
        durationLbl.setText(I18n.get("label.duration", report.scanDurationMs()));

        int issues = report.failedCount() + report.errorCount();
        navPostureBtn.setText(issues > 0 ? I18n.get("nav.posture") + "  [" + issues + "]" : I18n.get("nav.posture"));

        Map<RuleCategory, double[]> catStats = new EnumMap<>(RuleCategory.class);
        for (RuleCategory cat : RuleCategory.values()) catStats.put(cat, new double[]{0, 0, 0, 0});
        for (AuditRuleEvaluation eval : report.evaluations()) {
            double[] st = catStats.get(eval.definition().category());
            int w = eval.definition().weight();
            st[0] += eval.result().scoreContribution(w);
            st[1] += w;
            if (eval.result().isCompliant()) st[2]++;
            st[3]++;
        }
        for (RuleCategory cat : RuleCategory.values()) {
            double[] st = catStats.get(cat);
            int pct = st[1] == 0 ? 100 : (int) Math.round((st[0] * 100.0) / st[1]);
            domainValues.get(cat).setText(pct + "%  (" + (int) st[2] + "/" + (int) st[3] + ")");
            JProgressBar bar = domainBars.get(cat);
            bar.setValue(pct);
            bar.setForeground(pct >= 85 ? ThemeManager.passFg() : (pct >= 65 ? ThemeManager.warnFg() : ThemeManager.failFg()));
        }

        int selectedModelRow = auditTable.getSelectedRow() >= 0
                ? auditTable.convertRowIndexToModel(auditTable.getSelectedRow()) : -1;
        auditTableModel.setRowCount(0);
        for (AuditRuleEvaluation eval : report.evaluations()) {
            AuditRuleDefinition def = eval.definition();
            auditTableModel.addRow(new Object[]{
                    def.id().getCode(),
                    I18n.get(def.titleKey()),
                    I18n.get(def.category().getI18nKey()),
                    def.cisControlRef(),
                    def.weight() + "%",
                    eval.result(),
                    eval.durationMs() + " ms"
            });
        }
        configureAuditTableWidths();

        if (selectedModelRow >= 0 && selectedModelRow < report.evaluations().size()) {
            int vr = auditTable.convertRowIndexToView(selectedModelRow);
            if (vr >= 0) auditTable.setRowSelectionInterval(vr, vr);
            detailPanel.showEvaluation(report.evaluations().get(selectedModelRow), report.endpoint().elevated());
        } else if (!report.evaluations().isEmpty() && auditTable.getRowCount() > 0) {
            auditTable.setRowSelectionInterval(0, 0);
        }
    }

    private void showExportPopup(Component anchor, AuditReport report) {
        if (report == null) {
            JOptionPane.showMessageDialog(this, I18n.get("dialog.no_scan"));
            return;
        }
        JPopupMenu menu = new JPopupMenu();
        JMenuItem htmlItem = new JMenuItem(I18n.get("btn.export_html"));
        htmlItem.addActionListener(_ -> exportReportFormat(report, "html"));
        JMenuItem jsonItem = new JMenuItem(I18n.get("btn.export_json"));
        jsonItem.addActionListener(_ -> exportReportFormat(report, "json"));
        JMenuItem sarifItem = new JMenuItem(I18n.get("btn.export_sarif"));
        sarifItem.addActionListener(_ -> exportReportFormat(report, "sarif"));
        menu.add(htmlItem);
        menu.add(jsonItem);
        menu.add(sarifItem);
        menu.show(anchor, 0, anchor.getHeight() + 4);
    }

    private void exportReportFormat(AuditReport report, String ext) {
        if (report == null) {
            JOptionPane.showMessageDialog(this, I18n.get("dialog.no_scan"));
            return;
        }
        Path target;
        try {
            SystemFileChooser chooser = new SystemFileChooser();
            chooser.setSelectedFile(new java.io.File(report.reportId() + "." + ext));
            chooser.setFileFilter(new SystemFileChooser.FileNameExtensionFilter(ext.toUpperCase(Locale.ROOT) + " Report", ext));
            if (chooser.showSaveDialog(this) != SystemFileChooser.APPROVE_OPTION) {
                return;
            }
            target = chooser.getSelectedFile().toPath();
        } catch (Throwable portalErr) {
            LOG.debug("SystemFileChooser unavailable, falling back to JFileChooser: {}", portalErr.getMessage());
            javax.swing.JFileChooser fallback = new javax.swing.JFileChooser();
            fallback.setSelectedFile(new java.io.File(report.reportId() + "." + ext));
            if (fallback.showSaveDialog(this) != javax.swing.JFileChooser.APPROVE_OPTION) {
                return;
            }
            target = fallback.getSelectedFile().toPath();
        }
        if (!target.getFileName().toString().toLowerCase(Locale.ROOT).endsWith("." + ext)) {
            target = target.resolveSibling(target.getFileName() + "." + ext);
        }
        final Path finalTarget = target;
        Thread.ofVirtual().name("export-report-" + ext).start(() -> {
            try {
                String content = switch (ext) {
                    case "html"  -> reportGenerator.generateHtmlReport(report);
                    case "sarif" -> reportGenerator.generateSarifReport(report);
                    default      -> reportGenerator.generateJsonReport(report);
                };
                String exportOwner = resolveLinuxSudoSession()
                        .map(LinuxUserContext.DesktopSession::username)
                        .orElse(null);
                AuditReportGeneratorService.writeSecureReport(finalTarget, content, exportOwner);
                SwingUtilities.invokeLater(() -> {
                    ToastManager.show(this, I18n.get("toast.exported", ext.toUpperCase(Locale.ROOT)));
                    int openChoice = JOptionPane.showConfirmDialog(
                            this, I18n.get("dialog.export.success", finalTarget.toAbsolutePath()),
                            I18n.get("dialog.export.title"), JOptionPane.YES_NO_OPTION);
                    if (openChoice == JOptionPane.YES_OPTION) {
                        openFileCrossPlatform(finalTarget);
                    }
                });
            } catch (IOException ex) {
                SwingUtilities.invokeLater(() -> JOptionPane.showMessageDialog(
                        this, "Export error: " + ex.getMessage(),
                        I18n.get("dialog.export.title"), JOptionPane.ERROR_MESSAGE));
            }
        });
    }

    /**
     * Cross-platform file/browser opener with privilege-dropped xdg-open on Linux under sudo
     * (verifying effective UID 0 via /proc/self/status and forwarding X11/Wayland session vars)
     * plus clipboard fallback when headless or unavailable.
     */
    private void openFileCrossPlatform(Path file) {
        Thread.ofVirtual().name("open-report").start(() -> {
            boolean opened = false;
            boolean linuxRoot = OsPlatform.current() == OsPlatform.LINUX && isLinuxEffectiveRoot();

            if (linuxRoot) {
                opened = openFileDroppedFromLinuxRoot(file);
            } else {
                try {
                    if (Desktop.isDesktopSupported()) {
                        Desktop d = Desktop.getDesktop();
                        String lowerName = file.getFileName().toString().toLowerCase(Locale.ROOT);
                        boolean isHtml = lowerName.endsWith(".html") || lowerName.endsWith(".htm");
                        if (isHtml && d.isSupported(Desktop.Action.BROWSE)) {
                            d.browse(file.toUri());
                            opened = true;
                        } else if (d.isSupported(Desktop.Action.OPEN)) {
                            d.open(file.toFile());
                            opened = true;
                        } else if (d.isSupported(Desktop.Action.BROWSE)) {
                            d.browse(file.toUri());
                            opened = true;
                        }
                    }
                } catch (Exception e) {
                    LOG.debug("Desktop open unavailable: {}", e.getMessage());
                }

                if (!opened && OsPlatform.current() == OsPlatform.LINUX) {
                    try {
                        Process p = new ProcessBuilder("xdg-open", file.toAbsolutePath().normalize().toString())
                                .redirectOutput(ProcessBuilder.Redirect.DISCARD)
                                .redirectError(ProcessBuilder.Redirect.DISCARD)
                                .start();
                        p.waitFor(2, TimeUnit.SECONDS);
                        opened = !p.isAlive() ? p.exitValue() == 0 : true;
                    } catch (Exception e) {
                        LOG.debug("xdg-open fallback failed: {}", e.getMessage());
                    }
                }
            }

            if (!opened) {
                SwingUtilities.invokeLater(() -> {
                    int copy = JOptionPane.showConfirmDialog(this, I18n.get("dialog.open.fallback", file.toAbsolutePath()),
                            I18n.get("dialog.export.title"), JOptionPane.YES_NO_OPTION);
                    if (copy == JOptionPane.YES_OPTION) {
                        Toolkit.getDefaultToolkit().getSystemClipboard()
                                .setContents(new StringSelection(file.toAbsolutePath().toString()), null);
                    }
                });
            }
        });
    }

    private static boolean isLinuxEffectiveRoot() {
        try {
            Path status = Path.of("/proc/self/status");
            if (Files.isReadable(status)) {
                for (String line : Files.readAllLines(status, StandardCharsets.UTF_8)) {
                    if (line.startsWith("Uid:")) {
                        String[] parts = line.substring(4).trim().split("\\s+");
                        return parts.length >= 2 && "0".equals(parts[1]);
                    }
                }
            }
        } catch (IOException | SecurityException ignored) {
        }
        return false;
    }

    private static Optional<LinuxUserContext.DesktopSession> resolveLinuxSudoSession() {
        if (OsPlatform.current() != OsPlatform.LINUX || !isLinuxEffectiveRoot()) {
            return Optional.empty();
        }
        String sudoUser = System.getenv("SUDO_USER");
        if (sudoUser == null || sudoUser.isBlank() || "root".equals(sudoUser.trim())) {
            return Optional.empty();
        }
        try {
            return LinuxUserContext.resolve(sudoUser, new ma.ormvaa.cyberaudit.probe.DefaultOsProbeExecutor());
        } catch (Exception e) {
            LOG.debug("Unable to resolve SUDO_USER desktop session: {}", e.getMessage());
            return Optional.empty();
        }
    }

    private static boolean openFileDroppedFromLinuxRoot(Path file) {
        Optional<LinuxUserContext.DesktopSession> session = resolveLinuxSudoSession();
        if (session.isEmpty()) {
            LOG.info("Refusing to launch browser/xdg-open as root without a valid non-root SUDO_USER.");
            return false;
        }
        try {
            List<String> cmd = new ArrayList<>(LinuxUserContext.wrapForDesktopSession(
                    List.of("xdg-open", file.toAbsolutePath().normalize().toString()), session.get()));
            int insertIdx = cmd.indexOf("env");
            if (insertIdx >= 0) {
                int pos = insertIdx + 1;
                for (String var : List.of("DISPLAY", "WAYLAND_DISPLAY", "XAUTHORITY")) {
                    String val = System.getenv(var);
                    if (val != null && !val.isBlank()) {
                        cmd.add(pos++, var + "=" + val);
                    }
                }
            }
            Process p = new ProcessBuilder(cmd)
                    .redirectOutput(ProcessBuilder.Redirect.DISCARD)
                    .redirectError(ProcessBuilder.Redirect.DISCARD)
                    .start();
            p.waitFor(2, TimeUnit.SECONDS);
            return !p.isAlive() ? p.exitValue() == 0 : true;
        } catch (Exception e) {
            LOG.debug("Dropped-privilege xdg-open failed: {}", e.getMessage());
            return false;
        }
    }

    private void renderEndpointProfile(EndpointProfile ep) {
        if (ep == null) return;
        if (ep.elevated()) {
            privilegeBadge.setText(I18n.get("priv.badge.elevated"));
            privilegeBadge.setToolTipText(I18n.get("app.priv.elevated"));
            privilegeBadge.setBackground(ThemeManager.passBg());
            privilegeBadge.setForeground(ThemeManager.passFg());
        } else {
            privilegeBadge.setText(I18n.get("priv.badge.standard"));
            privilegeBadge.setToolTipText(I18n.get("app.priv.standard"));
            privilegeBadge.setBackground(ThemeManager.warnBg());
            privilegeBadge.setForeground(ThemeManager.warnFg());
        }

        hostCardBody.setText(String.format(
                "<html><b>%s:</b> %s<br><b>%s:</b> %s (%s)<br><b>Build:</b> %s<br><b>%s:</b> %s</html>",
                AuditReportGeneratorService.escapeHtml(I18n.get("endpoint.label.host")),
                AuditReportGeneratorService.escapeHtml(ep.hostname()),
                AuditReportGeneratorService.escapeHtml(I18n.get("endpoint.label.os")),
                AuditReportGeneratorService.escapeHtml(ep.osName()),
                AuditReportGeneratorService.escapeHtml(ep.architecture()),
                AuditReportGeneratorService.escapeHtml(ep.osBuild()),
                AuditReportGeneratorService.escapeHtml(I18n.get("endpoint.label.user")),
                AuditReportGeneratorService.escapeHtml(ep.currentUser())));

        String ramGb = String.format(Locale.ROOT, "%.1f GB",
                ep.totalMemoryBytes() / (1024.0 * 1024.0 * 1024.0));
        hwCardBody.setText(String.format(
                "<html><b>%s:</b> %s %s<br><b>%s:</b> %s (%s)<br><b>%s:</b> %s<br><b>%s:</b> %d s</html>",
                AuditReportGeneratorService.escapeHtml(I18n.get("endpoint.label.vendor")),
                AuditReportGeneratorService.escapeHtml(ep.manufacturer()),
                AuditReportGeneratorService.escapeHtml(ep.model()),
                AuditReportGeneratorService.escapeHtml(I18n.get("endpoint.label.cpu")),
                AuditReportGeneratorService.escapeHtml(ep.cpuName()),
                AuditReportGeneratorService.escapeHtml(I18n.get("report.card.cores", ep.logicalCores())),
                AuditReportGeneratorService.escapeHtml(I18n.get("endpoint.label.memory")),
                ramGb,
                AuditReportGeneratorService.escapeHtml(I18n.get("endpoint.label.uptime")),
                ep.uptimeSeconds()));

        String rawFp = ep.hardwareFingerprintSha256() != null ? ep.hardwareFingerprintSha256() : "";
        String wrappedFp = rawFp.length() > 32
                ? AuditReportGeneratorService.escapeHtml(rawFp.substring(0, 32)) + "<br>"
                  + AuditReportGeneratorService.escapeHtml(rawFp.substring(32))
                : AuditReportGeneratorService.escapeHtml(rawFp);

        fpCardBody.setText(String.format(
                "<html><code>%s</code><br><br><b>%s:</b> %s  ·  <b>%s:</b> %d</html>",
                wrappedFp,
                AuditReportGeneratorService.escapeHtml(I18n.get("endpoint.label.elevated")),
                ep.elevated(),
                AuditReportGeneratorService.escapeHtml(I18n.get("endpoint.label.nics")),
                ep.networkInterfaces().size()));

        nicTableModel.setRowCount(0);
        for (NetworkInterfaceInfo nif : ep.networkInterfaces()) {
            nicTableModel.addRow(new Object[]{
                    nif.name(), nif.displayName(), nif.macAddress(),
                    String.join(", ", nif.ipv4Addresses()),
                    String.join(", ", nif.ipv6Addresses()),
                    nif.mtu(), nif.speedMbps(), nif.up() ? "UP" : "DOWN"
            });
        }
    }

    private void refreshHistoryTable() {
        historyTableModel.setRowCount(0);
        for (ScanHistoryEntry e : historyEntries) {
            String deltaStr = e.deltaFromPrevious() == null ? "—"
                    : (e.deltaFromPrevious() >= 0 ? "+" + e.deltaFromPrevious() : String.valueOf(e.deltaFromPrevious()));
            historyTableModel.addRow(new Object[]{
                    TS_FMT.format(e.timestamp()), e.reportId(),
                    e.simulated() ? I18n.get("history.mode.sim") : I18n.get("history.mode.live"),
                    e.score() + "/100", deltaStr,
                    I18n.get(e.riskLevel().getI18nKey()), e.durationMs(),
                    e.passedCount() + " / " + e.warningCount() + " / " + e.failedCount() + " / " + e.errorCount()
            });
        }
    }

    private void loadSelectedHistorySnapshot() {
        int row = historyTable.getSelectedRow();
        if (row < 0 || row >= historyEntries.size()) return;
        ScanHistoryEntry entry = historyEntries.get(row);
        displayReport(entry.snapshot());
        selectWorkspaceView(VIEW_POSTURE);
        ToastManager.show(this, I18n.get("toast.snapshot_loaded", entry.reportId()));
    }

    private void updateDomainCardStates() {
        for (var entry : domainCards.entrySet()) {
            entry.getValue().setActive(entry.getKey() == selectedCategoryFilter);
        }
        if (selectedCategoryFilter != null) {
            activeCatChip.setText("×  " + I18n.get(selectedCategoryFilter.getI18nKey()));
            activeCatChip.setVisible(true);
        } else {
            activeCatChip.setVisible(false);
        }
    }

    private void applyAuditFilter() {
        if (refreshingI18n || auditSorter == null) return;
        String query = searchField.getText().trim().toLowerCase(Locale.ROOT);
        String expectedCat = selectedCategoryFilter != null ? I18n.get(selectedCategoryFilter.getI18nKey()) : null;

        auditSorter.setRowFilter(new RowFilter<>() {
            @Override
            public boolean include(Entry<? extends DefaultTableModel, ? extends Integer> entry) {
                String id = String.valueOf(entry.getValue(0)).toLowerCase(Locale.ROOT);
                String title = String.valueOf(entry.getValue(1)).toLowerCase(Locale.ROOT);
                String catStr = String.valueOf(entry.getValue(2));
                String std = String.valueOf(entry.getValue(3)).toLowerCase(Locale.ROOT);
                if (expectedCat != null && !expectedCat.equals(catStr)) return false;

                if (!query.isEmpty()) {
                    boolean matched = id.contains(query)
                            || title.contains(query)
                            || catStr.toLowerCase(Locale.ROOT).contains(query)
                            || std.contains(query);
                    if (!matched && currentReport != null) {
                        int modelIdx = entry.getIdentifier();
                        if (modelIdx >= 0 && modelIdx < currentReport.evaluations().size()) {
                            AuditRuleEvaluation ev = currentReport.evaluations().get(modelIdx);
                            matched = ev.definition().dgssiRef().toLowerCase(Locale.ROOT).contains(query)
                                    || ev.result().message().toLowerCase(Locale.ROOT).contains(query);
                        }
                    }
                    if (!matched) {
                        return false;
                    }
                }

                Object raw = entry.getValue(5);
                if (!(raw instanceof CheckResult cr)) return true;
                return switch (statusFilter) {
                    case ALL           -> true;
                    case PASS          -> cr instanceof CheckResult.Success;
                    case WARN          -> cr instanceof CheckResult.Warning;
                    case FAIL_OR_ERROR -> cr instanceof CheckResult.Failure || cr instanceof CheckResult.ExecutionError;
                };
            }
        });
    }

    private void applyNicFilter() {
        String q = nicSearchField.getText().trim().toLowerCase(Locale.ROOT);
        nicSorter.setRowFilter(new RowFilter<>() {
            @Override
            public boolean include(Entry<? extends DefaultTableModel, ? extends Integer> entry) {
                if (q.isEmpty()) return true;
                for (int i = 0; i < entry.getValueCount(); i++) {
                    if (String.valueOf(entry.getValue(i)).toLowerCase(Locale.ROOT).contains(q)) return true;
                }
                return false;
            }
        });
    }

    static void configureAuditTableColumnsAndSorters(JTable table, TableRowSorter<DefaultTableModel> sorter) {
        Comparator<Object> leadingNumberComparator = Comparator.comparingLong(o -> parseLeadingLong(String.valueOf(o)));
        sorter.setComparator(4, leadingNumberComparator);
        sorter.setComparator(6, leadingNumberComparator);

        var cols = table.getColumnModel();
        cols.getColumn(0).setCellRenderer(new MonoAccentRenderer());
        cols.getColumn(4).setCellRenderer(new RightAlignMonoRenderer());
        cols.getColumn(5).setCellRenderer(new StatusPillRenderer());
        cols.getColumn(6).setCellRenderer(new RightAlignMonoRenderer());

        cols.getColumn(0).setMaxWidth(58);
        cols.getColumn(2).setPreferredWidth(135);
        cols.getColumn(3).setPreferredWidth(100);
        cols.getColumn(4).setMaxWidth(64);
        cols.getColumn(5).setMinWidth(104);
        cols.getColumn(5).setMaxWidth(124);
        cols.getColumn(6).setMaxWidth(76);
    }

    static void updateColumnHeaders(JTable table, String[] headers) {
        var columnModel = table.getColumnModel();
        int count = Math.min(columnModel.getColumnCount(), headers.length);
        for (int i = 0; i < count; i++) {
            columnModel.getColumn(i).setHeaderValue(headers[i]);
        }
        if (table.getTableHeader() != null) {
            table.getTableHeader().repaint();
        }
    }

    JTable getAuditTable() {
        return auditTable;
    }

    TableRowSorter<DefaultTableModel> getAuditSorter() {
        return auditSorter;
    }

    private void configureAuditTableWidths() {
        var cols = auditTable.getColumnModel();
        cols.getColumn(0).setMaxWidth(58);
        cols.getColumn(2).setPreferredWidth(135);
        cols.getColumn(3).setPreferredWidth(100);
        cols.getColumn(4).setMaxWidth(64);
        cols.getColumn(5).setMinWidth(104);
        cols.getColumn(5).setMaxWidth(124);
        cols.getColumn(6).setMaxWidth(76);
    }

    private void onThemeChanged() {
        getContentPane().setBackground(ThemeManager.bgCanvas());
        sidebarPanel.setBackground(ThemeManager.bgSidebar());
        sidebarPanel.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createMatteBorder(0, 0, 0, 1, ThemeManager.borderSubtle()),
                BorderFactory.createEmptyBorder(16, 12, 14, 12)));

        brandTitleLabel.setForeground(ThemeManager.textPrimary());
        brandVersionLabel.setForeground(ThemeManager.textSecondary());
        postureHeaderTitle.setForeground(ThemeManager.textPrimary());
        historyHeaderTitle.setForeground(ThemeManager.textPrimary());
        endpointHeaderTitle.setForeground(ThemeManager.textPrimary());
        progressCaption.setForeground(ThemeManager.textSecondary());
        emptyTitleLbl.setForeground(ThemeManager.textPrimary());
        emptySubLbl.setForeground(ThemeManager.textSecondary());

        scanButton.setBackground(ThemeManager.accentButtonBg());
        scanButton.setForeground(Color.WHITE);
        emptyCtaBtn.setBackground(ThemeManager.accentButtonBg());
        emptyCtaBtn.setForeground(Color.WHITE);
        scanProgressBar.setForeground(ThemeManager.accent());

        passCountLbl.setForeground(ThemeManager.passFg());
        warnCountLbl.setForeground(ThemeManager.warnFg());
        failCountLbl.setForeground(ThemeManager.failFg());
        durationLbl.setForeground(ThemeManager.textSecondary());

        simWatermarkBanner.setBackground(ThemeManager.warnBg());
        simWatermarkBanner.setForeground(ThemeManager.warnFg());

        for (RuleCategory cat : RuleCategory.values()) {
            domainTitles.get(cat).setForeground(ThemeManager.textSecondary());
            domainValues.get(cat).setForeground(ThemeManager.textPrimary());
        }
        hostCardTitle.setForeground(ThemeManager.accent());
        hwCardTitle.setForeground(ThemeManager.accent());
        fpCardTitle.setForeground(ThemeManager.accent());
        hostCardBody.setForeground(ThemeManager.textPrimary());
        hwCardBody.setForeground(ThemeManager.textPrimary());
        fpCardBody.setForeground(ThemeManager.textPrimary());
        copyFpBtn.setForeground(ThemeManager.accent());

        themeToggleBtn.setIcon(ThemeManager.adaptiveIcon(ThemeManager.isDark() ? "icons/sun.svg" : "icons/moon.svg", 13, 13));
        themeToggleBtn.setText(ThemeManager.isDark() ? I18n.get("app.theme.light") : I18n.get("app.theme.dark"));

        selectWorkspaceView(activeView);
        if (currentEndpointProfile != null) renderEndpointProfile(currentEndpointProfile);
        if (detailPanel != null) detailPanel.refreshTheme();
        if (commandHubPanel != null) commandHubPanel.refreshTheme();
        repaint();
    }

    public final void refreshI18n() {
        setTitle(I18n.get("app.title") + " — " + I18n.get("app.subtitle"));

        navPostureBtn.setText(I18n.get("nav.posture"));
        navCommandsBtn.setText(I18n.get("nav.commands"));
        navHistoryBtn.setText(I18n.get("nav.history"));
        navEndpointBtn.setText(I18n.get("nav.endpoint"));
        quickJumpBtn.setText(I18n.get("nav.quick_jump") + "   Ctrl+K");
        themeToggleBtn.setText(ThemeManager.isDark() ? I18n.get("app.theme.light") : I18n.get("app.theme.dark"));
        langToggleBtn.setText(I18n.get("app.lang.current"));

        postureHeaderTitle.setText(I18n.get("nav.posture"));
        historyHeaderTitle.setText(I18n.get("tab.history"));
        endpointHeaderTitle.setText(I18n.get("tab.endpoint"));

        ringGauge.setReadyLabel(I18n.get("gauge.ready"));
        segAllBtn.setText(I18n.get("seg.all"));
        segPassBtn.setText(I18n.get("seg.pass"));
        segWarnBtn.setText(I18n.get("seg.warn"));
        segFailBtn.setText(I18n.get("seg.fail"));

        scanButton.setText(scanInProgress ? I18n.get("btn.scanning") : I18n.get("btn.scan"));
        exportMenuButton.setText(I18n.get("btn.export_menu"));
        exportHistBtn.setText(I18n.get("btn.export_menu"));
        loadSnapshotBtn.setText(I18n.get("btn.load_snapshot"));
        clearHistoryBtn.setText(I18n.get("btn.clear_history"));
        copyFpBtn.setText(I18n.get("btn.copy"));

        emptyTitleLbl.setText(I18n.get("empty.title"));
        emptySubLbl.setText(I18n.get("empty.subtitle"));
        emptyCtaBtn.setText(I18n.get("empty.cta"));

        hostCardTitle.setText(I18n.get("endpoint.card.host"));
        hwCardTitle.setText(I18n.get("endpoint.card.hardware"));
        fpCardTitle.setText(I18n.get("endpoint.card.fingerprint"));

        for (RuleCategory cat : RuleCategory.values()) {
            domainTitles.get(cat).setText(I18n.get(cat.getI18nKey()));
        }

        refreshingI18n = true;
        try {
            int prevIdx = Math.max(0, presetCombo.getSelectedIndex());
            presetCombo.removeAllItems();
            presetCombo.addItem(new PresetOption(PresetChoice.LIVE, I18n.get("preset.live")));
            presetCombo.addItem(new PresetOption(PresetChoice.HARDENED, I18n.get("preset.hardened")));
            presetCombo.addItem(new PresetOption(PresetChoice.PARTIAL, I18n.get("preset.partial")));
            presetCombo.addItem(new PresetOption(PresetChoice.COMPROMISED, I18n.get("preset.compromised")));
            presetCombo.setSelectedIndex(Math.min(prevIdx, presetCombo.getItemCount() - 1));
        } finally {
            refreshingI18n = false;
        }
        updateDomainCardStates();
        applyAuditFilter();

        updateColumnHeaders(auditTable, new String[]{
                I18n.get("table.col.id"), I18n.get("table.col.rule"), I18n.get("table.col.category"),
                I18n.get("table.col.standards"), I18n.get("table.col.weight"),
                I18n.get("table.col.status"), I18n.get("table.col.duration")
        });
        configureAuditTableWidths();

        updateColumnHeaders(historyTable, new String[]{
                I18n.get("history.col.time"), I18n.get("history.col.id"), I18n.get("history.col.mode"),
                I18n.get("history.col.score"), I18n.get("history.col.delta"),
                I18n.get("history.col.risk"), I18n.get("history.col.duration"), I18n.get("history.col.counts")
        });

        updateColumnHeaders(nicTable, new String[]{
                I18n.get("endpoint.nic.col.name"), I18n.get("endpoint.nic.col.display"),
                I18n.get("endpoint.nic.col.mac"), I18n.get("endpoint.nic.col.ipv4"),
                I18n.get("endpoint.nic.col.ipv6"), I18n.get("endpoint.nic.col.mtu"),
                I18n.get("endpoint.nic.col.speed"), I18n.get("endpoint.nic.col.status")
        });

        if (currentReport != null) {
            displayReport(currentReport);
        } else {
            progressCaption.setText(I18n.get("label.progress.ready"));
            durationLbl.setText(I18n.get("label.duration", 0));
            if (currentEndpointProfile != null) renderEndpointProfile(currentEndpointProfile);
        }

        refreshHistoryTable();
        detailPanel.refreshI18n();
        commandHubPanel.refreshI18n();
    }

    private static final class MonoAccentRenderer extends DefaultTableCellRenderer {
        @Override
        public Component getTableCellRendererComponent(JTable t, Object v, boolean sel, boolean foc, int r, int c) {
            JLabel l = (JLabel) super.getTableCellRendererComponent(t, v, sel, foc, r, c);
            l.setFont(ThemeManager.monoFont(12f).deriveFont(Font.BOLD));
            l.setForeground(ThemeManager.accent());
            return l;
        }
    }

    private static final class RightAlignMonoRenderer extends DefaultTableCellRenderer {
        @Override
        public Component getTableCellRendererComponent(JTable t, Object v, boolean sel, boolean foc, int r, int c) {
            JLabel l = (JLabel) super.getTableCellRendererComponent(t, v, sel, foc, r, c);
            l.setHorizontalAlignment(SwingConstants.RIGHT);
            l.setFont(ThemeManager.monoFont(11.5f));
            l.setForeground(ThemeManager.textSecondary());
            return l;
        }
    }
}
