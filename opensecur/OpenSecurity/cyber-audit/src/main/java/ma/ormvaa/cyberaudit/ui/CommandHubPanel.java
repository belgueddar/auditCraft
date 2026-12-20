package ma.ormvaa.cyberaudit.ui;

import com.formdev.flatlaf.FlatClientProperties;
import ma.ormvaa.cyberaudit.i18n.I18n;
import ma.ormvaa.cyberaudit.model.CommandExecutionResult;
import ma.ormvaa.cyberaudit.model.OsCommandCategory;
import ma.ormvaa.cyberaudit.model.OsCommandSpec;
import ma.ormvaa.cyberaudit.model.OsPlatform;
import ma.ormvaa.cyberaudit.service.CommandExecutionService;
import ma.ormvaa.cyberaudit.service.OsCommandCatalog;

import javax.swing.AbstractAction;
import javax.swing.BorderFactory;
import javax.swing.Box;
import javax.swing.BoxLayout;
import javax.swing.DefaultListCellRenderer;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JComponent;
import javax.swing.JLabel;
import javax.swing.JList;
import javax.swing.JPanel;
import javax.swing.JProgressBar;
import javax.swing.JScrollPane;
import javax.swing.JSplitPane;
import javax.swing.JTable;
import javax.swing.JTextArea;
import javax.swing.JTextField;
import javax.swing.KeyStroke;
import javax.swing.ListSelectionModel;
import javax.swing.RowFilter;
import javax.swing.SwingUtilities;
import javax.swing.event.DocumentEvent;
import javax.swing.event.DocumentListener;
import javax.swing.table.DefaultTableModel;
import javax.swing.table.TableRowSorter;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Component;
import java.awt.Dimension;
import java.awt.FlowLayout;
import java.awt.Font;
import java.awt.Toolkit;
import java.awt.datatransfer.StringSelection;
import java.awt.event.ActionEvent;
import java.awt.event.KeyEvent;
import java.util.List;
import java.util.Locale;
import java.util.concurrent.Executors;
import java.util.concurrent.Semaphore;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.regex.Pattern;

/**
 * First-class embedded 20-Command Diagnostic Hub panel with metadata card,
 * dark monospace output terminal, single run, and Virtual-Thread Loom Burst.
 */
public class CommandHubPanel extends JPanel {

    private static final Pattern ANSI_PATTERN = Pattern.compile("\\u001B\\[[;\\d]*[ -/]*[@-~]");
    private static final int MAX_TERMINAL_CHARS = 512_000;

    private final CommandExecutionService executionService;
    private final List<OsCommandSpec> commands = OsCommandCatalog.allCommands();

    private final JLabel headerTitle = new JLabel();
    private final JTextField searchField = new JTextField(18);
    private final JComboBox<Object> categoryCombo = new JComboBox<>();

    private DefaultTableModel tableModel;
    private JTable commandTable;
    private TableRowSorter<DefaultTableModel> sorter;

    private final JLabel metaTitleLabel = new JLabel();
    private final JLabel metaRefsLabel = new JLabel();
    private final JTextField metaCmdField = new JTextField();
    private final JLabel metaIndicatorsLabel = new JLabel();
    private final JLabel metaRemediationLabel = new JLabel();

    private final JTextArea terminalArea = new JTextArea();
    private final JProgressBar burstProgress = new JProgressBar(0, commands.size());
    private final JLabel summaryLabel = new JLabel(" ");

    private final JButton runSingleBtn = new JButton();
    private final JButton runAllBtn = new JButton();
    private final JButton copyBtn = new JButton();
    private final JButton clearBtn = new JButton();

    private boolean refreshingI18n = false;

    public CommandHubPanel(CommandExecutionService executionService) {
        this.executionService = executionService;
        setLayout(new BorderLayout(12, 12));
        setOpaque(false);
        initUi();
        refreshTheme();
        refreshI18n();
        if (!commands.isEmpty()) {
            commandTable.setRowSelectionInterval(0, 0);
        }
    }

    private void initUi() {
        // Header + Controls
        JPanel top = new JPanel(new BorderLayout(10, 8));
        top.setOpaque(false);

        headerTitle.setFont(ThemeManager.uiFont(18f, Font.BOLD));

        JPanel controls = new JPanel(new FlowLayout(FlowLayout.RIGHT, 8, 0));
        controls.setOpaque(false);
        searchField.putClientProperty(FlatClientProperties.TEXT_FIELD_SHOW_CLEAR_BUTTON, true);
        searchField.putClientProperty(FlatClientProperties.PLACEHOLDER_TEXT, "CMD_01..CMD_20");
        searchField.putClientProperty(FlatClientProperties.TEXT_FIELD_LEADING_ICON, ThemeManager.adaptiveIcon("icons/search.svg", 14, 14));
        searchField.getDocument().addDocumentListener(new DocumentListener() {
            public void insertUpdate(DocumentEvent e)  { applyFilter(); }
            public void removeUpdate(DocumentEvent e)  { applyFilter(); }
            public void changedUpdate(DocumentEvent e) { applyFilter(); }
        });
        categoryCombo.setRenderer(new DefaultListCellRenderer() {
            @Override
            public Component getListCellRendererComponent(JList<?> list, Object value, int index,
                    boolean isSelected, boolean cellHasFocus) {
                Object label = (value instanceof OsCommandCategory cat) ? I18n.get(cat.getI18nKey()) : value;
                return super.getListCellRendererComponent(list, label, index, isSelected, cellHasFocus);
            }
        });
        categoryCombo.addActionListener(_ -> applyFilter());

        runSingleBtn.setFocusPainted(false);
        runSingleBtn.addActionListener(_ -> runSelectedCommand());

        runAllBtn.setFocusPainted(false);
        runAllBtn.setIcon(ThemeManager.rawIcon("icons/scan.svg", 13, 13));
        runAllBtn.addActionListener(_ -> runAllBurst());

        controls.add(searchField);
        controls.add(categoryCombo);
        controls.add(runSingleBtn);
        controls.add(runAllBtn);

        top.add(headerTitle, BorderLayout.WEST);
        top.add(controls, BorderLayout.EAST);
        add(top, BorderLayout.NORTH);

        // Left: Commands Table inside Rounded Card
        tableModel = new DefaultTableModel(new String[]{"ID", "Command", "Category", "Priv"}, 0) {
            @Override public boolean isCellEditable(int row, int col) { return false; }
        };
        commandTable = new JTable(tableModel);
        commandTable.setSelectionMode(ListSelectionModel.SINGLE_SELECTION);
        commandTable.getTableHeader().setReorderingAllowed(false);
        sorter = new TableRowSorter<>(tableModel);
        commandTable.setRowSorter(sorter);
        commandTable.getColumnModel().getColumn(0).setMaxWidth(78);
        commandTable.getColumnModel().getColumn(3).setMaxWidth(76);
        commandTable.getSelectionModel().addListSelectionListener(e -> {
            if (!e.getValueIsAdjusting()) {
                updateMetadataCard();
            }
        });
        bindTableJkNavigation(commandTable);

        JScrollPane tableScroll = new JScrollPane(commandTable);
        tableScroll.setBorder(BorderFactory.createEmptyBorder());
        RoundedCardPanel tableCard = new RoundedCardPanel(new BorderLayout(), 14, 4, 4);
        tableCard.add(tableScroll, BorderLayout.CENTER);
        tableCard.setMinimumSize(new Dimension(380, 300));

        // Right: Metadata Card + Dark Terminal Card
        JPanel rightPanel = new JPanel(new BorderLayout(0, 10));
        rightPanel.setOpaque(false);

        RoundedCardPanel metaCard = new RoundedCardPanel(new BorderLayout(), 14, 14, 16);
        JPanel metaStack = new JPanel();
        metaStack.setLayout(new BoxLayout(metaStack, BoxLayout.Y_AXIS));
        metaStack.setOpaque(false);
        metaTitleLabel.setFont(ThemeManager.uiFont(14.5f, Font.BOLD));
        metaRefsLabel.setFont(ThemeManager.monoFont(11.5f));
        metaCmdField.setEditable(false);
        metaCmdField.setFont(ThemeManager.monoFont(12f));
        metaCmdField.setMaximumSize(new Dimension(Integer.MAX_VALUE, 32));
        metaIndicatorsLabel.setFont(ThemeManager.uiFont(12f, Font.PLAIN));
        metaRemediationLabel.setFont(ThemeManager.uiFont(12f, Font.PLAIN));

        metaStack.add(metaTitleLabel);
        metaStack.add(Box.createVerticalStrut(4));
        metaStack.add(metaRefsLabel);
        metaStack.add(Box.createVerticalStrut(8));
        metaStack.add(metaCmdField);
        metaStack.add(Box.createVerticalStrut(8));
        metaStack.add(metaIndicatorsLabel);
        metaStack.add(Box.createVerticalStrut(4));
        metaStack.add(metaRemediationLabel);
        metaCard.add(metaStack, BorderLayout.CENTER);

        // Terminal Card
        RoundedCardPanel termCard = new RoundedCardPanel(new BorderLayout(0, 8), 14, 12, 12);
        termCard.setCustomBackground(ThemeManager.bgTerminal());

        JPanel termTop = new JPanel(new BorderLayout(8, 0));
        termTop.setOpaque(false);
        burstProgress.setPreferredSize(new Dimension(180, 6));
        summaryLabel.setFont(ThemeManager.monoFont(11f));
        summaryLabel.setForeground(new Color(0x94, 0xA3, 0xB8));

        JPanel termActions = new JPanel(new FlowLayout(FlowLayout.RIGHT, 6, 0));
        termActions.setOpaque(false);
        copyBtn.putClientProperty(FlatClientProperties.BUTTON_TYPE, FlatClientProperties.BUTTON_TYPE_BORDERLESS);
        copyBtn.setForeground(new Color(0xCB, 0xD5, 0xE1));
        copyBtn.addActionListener(_ -> {
            String txt = terminalArea.getText();
            if (!txt.isBlank()) {
                Toolkit.getDefaultToolkit().getSystemClipboard().setContents(new StringSelection(txt), null);
                ToastManager.show(this, I18n.get("toast.copied"));
            }
        });
        clearBtn.putClientProperty(FlatClientProperties.BUTTON_TYPE, FlatClientProperties.BUTTON_TYPE_BORDERLESS);
        clearBtn.setForeground(new Color(0xCB, 0xD5, 0xE1));
        clearBtn.addActionListener(_ -> {
            terminalArea.setText("");
            summaryLabel.setText(" ");
            burstProgress.setValue(0);
        });
        termActions.add(copyBtn);
        termActions.add(clearBtn);

        JPanel termLeft = new JPanel(new FlowLayout(FlowLayout.LEFT, 8, 2));
        termLeft.setOpaque(false);
        termLeft.add(burstProgress);
        termLeft.add(summaryLabel);
        termTop.add(termLeft, BorderLayout.WEST);
        termTop.add(termActions, BorderLayout.EAST);

        terminalArea.setEditable(false);
        terminalArea.setBackground(ThemeManager.bgTerminal());
        terminalArea.setForeground(ThemeManager.fgTerminal());
        terminalArea.setFont(ThemeManager.monoFont(12f));
        terminalArea.setLineWrap(true);
        terminalArea.setWrapStyleWord(true);
        terminalArea.setBorder(BorderFactory.createEmptyBorder(4, 4, 4, 4));
        JScrollPane termScroll = new JScrollPane(terminalArea);
        termScroll.setBorder(BorderFactory.createEmptyBorder());
        termScroll.getViewport().setBackground(ThemeManager.bgTerminal());

        termCard.add(termTop, BorderLayout.NORTH);
        termCard.add(termScroll, BorderLayout.CENTER);

        rightPanel.add(metaCard, BorderLayout.NORTH);
        rightPanel.add(termCard, BorderLayout.CENTER);

        JSplitPane split = new JSplitPane(JSplitPane.HORIZONTAL_SPLIT, tableCard, rightPanel);
        split.setBorder(BorderFactory.createEmptyBorder());
        split.setDividerLocation(440);
        split.setResizeWeight(0.42);
        add(split, BorderLayout.CENTER);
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

    public void selectCommandById(String cmdId) {
        for (int i = 0; i < commands.size(); i++) {
            if (commands.get(i).id().equalsIgnoreCase(cmdId)) {
                int viewRow = commandTable.convertRowIndexToView(i);
                if (viewRow < 0) {
                    searchField.setText("");
                    if (categoryCombo.getItemCount() > 0) {
                        categoryCombo.setSelectedIndex(0);
                    }
                    applyFilter();
                    viewRow = commandTable.convertRowIndexToView(i);
                }
                if (viewRow >= 0) {
                    commandTable.setRowSelectionInterval(viewRow, viewRow);
                    commandTable.scrollRectToVisible(commandTable.getCellRect(viewRow, 0, true));
                }
                break;
            }
        }
    }

    public void refreshTheme() {
        headerTitle.setForeground(ThemeManager.textPrimary());
        metaTitleLabel.setForeground(ThemeManager.textPrimary());
        metaRefsLabel.setForeground(ThemeManager.accent());
        metaIndicatorsLabel.setForeground(ThemeManager.textSecondary());
        metaRemediationLabel.setForeground(ThemeManager.textSecondary());
        runAllBtn.setBackground(ThemeManager.accentButtonBg());
        runAllBtn.setForeground(Color.WHITE);
        burstProgress.setForeground(ThemeManager.accent());
        repaint();
    }

    public final void refreshI18n() {
        headerTitle.setText(I18n.get("cmdhub.title"));
        runSingleBtn.setText(I18n.get("cmdhub.run_single"));
        runAllBtn.setText(I18n.get("cmdhub.run_all"));
        copyBtn.setText(I18n.get("cmdhub.copy_output"));
        clearBtn.setText(I18n.get("cmdhub.clear_output"));

        int selectedModelRow = commandTable.getSelectedRow() >= 0
                ? commandTable.convertRowIndexToModel(commandTable.getSelectedRow()) : -1;

        refreshingI18n = true;
        try {
            Object prevCat = categoryCombo.getSelectedItem();
            categoryCombo.removeAllItems();
            categoryCombo.addItem(I18n.get("cmdhub.all_categories"));
            for (OsCommandCategory c : OsCommandCategory.values()) {
                categoryCombo.addItem(c);
            }
            if (prevCat instanceof OsCommandCategory) {
                categoryCombo.setSelectedItem(prevCat);
            }
        } finally {
            refreshingI18n = false;
        }

        AuditDashboardFrame.updateColumnHeaders(commandTable, new String[]{
                I18n.get("cmdhub.col.id"),
                I18n.get("cmdhub.col.title"),
                I18n.get("cmdhub.col.cat"),
                I18n.get("cmdhub.col.priv")
        });
        tableModel.setRowCount(0);
        for (OsCommandSpec spec : commands) {
            tableModel.addRow(new Object[]{
                    spec.id(),
                    I18n.get(spec.titleKey()),
                    I18n.get(spec.category().getI18nKey()),
                    spec.requiresElevation() ? "ADMIN" : "USER"
            });
        }
        commandTable.getColumnModel().getColumn(0).setMaxWidth(78);
        commandTable.getColumnModel().getColumn(3).setMaxWidth(76);
        applyFilter();
        if (selectedModelRow >= 0 && selectedModelRow < tableModel.getRowCount()) {
            int vr = commandTable.convertRowIndexToView(selectedModelRow);
            if (vr >= 0) {
                commandTable.setRowSelectionInterval(vr, vr);
            }
        }
        updateMetadataCard();
    }

    private void applyFilter() {
        if (refreshingI18n || sorter == null) {
            return;
        }
        String query = searchField.getText().trim().toLowerCase(Locale.ROOT);
        Object catSel = categoryCombo.getSelectedItem();
        String expectedCat = (catSel instanceof OsCommandCategory c) ? I18n.get(c.getI18nKey()) : null;

        sorter.setRowFilter(new RowFilter<>() {
            @Override
            public boolean include(Entry<? extends DefaultTableModel, ? extends Integer> entry) {
                String id = String.valueOf(entry.getValue(0)).toLowerCase(Locale.ROOT);
                String title = String.valueOf(entry.getValue(1)).toLowerCase(Locale.ROOT);
                String cat = String.valueOf(entry.getValue(2));
                return (query.isEmpty() || id.contains(query) || title.contains(query))
                        && (expectedCat == null || expectedCat.equals(cat));
            }
        });
    }

    private OsCommandSpec getSelectedSpec() {
        int vr = commandTable.getSelectedRow();
        return vr < 0 ? null : commands.get(commandTable.convertRowIndexToModel(vr));
    }

    private void updateMetadataCard() {
        OsCommandSpec spec = getSelectedSpec();
        if (spec == null) {
            return;
        }
        metaTitleLabel.setText(spec.id() + " — " + I18n.get(spec.titleKey()));
        metaRefsLabel.setText(I18n.get("cmdhub.meta.refs", spec.cisRef(), spec.dgssiRef(), spec.requiresElevation()));
        metaCmdField.setText(OsPlatform.current() == OsPlatform.WINDOWS
                ? spec.windowsDisplayCmd() : spec.linuxDisplayCmd());
        metaIndicatorsLabel.setText(I18n.get("cmdhub.meta.indicators", String.join(", ", spec.criticalIndicators())));
        metaRemediationLabel.setText(I18n.get("cmdhub.meta.remediation", spec.remediationSnippet()));
    }

    private void runSelectedCommand() {
        OsCommandSpec spec = getSelectedSpec();
        if (spec == null) {
            return;
        }
        setButtonsEnabled(false);
        Thread.ofVirtual().name("cmdhub-single-" + spec.id()).start(() -> {
            try {
                CommandExecutionResult res = executionService.executeById(spec.id());
                SwingUtilities.invokeLater(() -> appendResult(res));
            } catch (Exception e) {
                SwingUtilities.invokeLater(() -> terminalArea.append(
                        "\n[ERROR] " + spec.id() + ": " + e.getMessage() + "\n"));
            } finally {
                SwingUtilities.invokeLater(() -> setButtonsEnabled(true));
            }
        });
    }

    private void runAllBurst() {
        setButtonsEnabled(false);
        burstProgress.setValue(0);
        terminalArea.setText("");
        AtomicInteger done = new AtomicInteger(0);
        AtomicInteger exitZero = new AtomicInteger(0);
        AtomicInteger exitNonZero = new AtomicInteger(0);
        AtomicInteger anomalyCount = new AtomicInteger(0);

        Thread.ofVirtual().name("cmdhub-loom-burst").start(() -> {
            int maxParallel = (OsPlatform.current() == OsPlatform.WINDOWS) ? 4 : 8;
            Semaphore limiter = new Semaphore(maxParallel, true);
            List<java.util.concurrent.Future<CommandExecutionResult>> futures = List.of();
            try (var pool = Executors.newVirtualThreadPerTaskExecutor()) {
                futures = commands.stream()
                        .map(spec -> pool.submit(() -> {
                            limiter.acquire();
                            CommandExecutionResult r;
                            try {
                                r = executionService.executeById(spec.id());
                            } finally {
                                limiter.release();
                            }
                            int c = done.incrementAndGet();
                            if (r.exitCode() == 0) exitZero.incrementAndGet();
                            else exitNonZero.incrementAndGet();
                            anomalyCount.addAndGet(r.detectedAnomalies().size());
                            SwingUtilities.invokeLater(() -> {
                                burstProgress.setValue(Math.max(burstProgress.getValue(), c));
                                appendResult(r);
                            });
                            return r;
                        }))
                        .toList();
                for (var f : futures) {
                    f.get();
                }
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                SwingUtilities.invokeLater(() -> terminalArea.append("\n[INTERRUPTED] Burst cancelled\n"));
            } catch (Exception e) {
                SwingUtilities.invokeLater(() -> terminalArea.append("\n[ERROR] " + e.getMessage() + "\n"));
            } finally {
                for (var f : futures) {
                    if (!f.isDone()) {
                        f.cancel(true);
                    }
                }
                SwingUtilities.invokeLater(() -> {
                    burstProgress.setValue(Math.max(burstProgress.getValue(), done.get()));
                    summaryLabel.setText(I18n.get("cmdhub.summary",
                            commands.size(), exitZero.get(), exitNonZero.get(), anomalyCount.get()));
                    setButtonsEnabled(true);
                });
            }
        });
    }

    private void appendResult(CommandExecutionResult r) {
        StringBuilder sb = new StringBuilder();
        sb.append("────────────────────────────────────────────────────────────────────────\n");
        sb.append("[").append(r.commandId()).append("] $ ").append(r.executedCommand()).append('\n');
        sb.append("Exit=").append(r.exitCode())
                .append("  |  ").append(r.durationMs()).append(" ms");
        if (r.timedOut()) {
            sb.append("  |  TIMED OUT");
        }
        sb.append("  |  Anomalies=").append(r.detectedAnomalies()).append('\n');
        if (!r.stdout().isBlank()) {
            sb.append(stripAnsi(r.stdout())).append('\n');
        }
        if (!r.stderr().isBlank()) {
            sb.append("[STDERR]\n").append(stripAnsi(r.stderr())).append('\n');
        }
        terminalArea.append(sb.toString());
        int len = terminalArea.getDocument().getLength();
        if (len > MAX_TERMINAL_CHARS) {
            try {
                terminalArea.getDocument().remove(0, len - MAX_TERMINAL_CHARS);
            } catch (Exception ignored) {
            }
        }
        terminalArea.setCaretPosition(terminalArea.getDocument().getLength());
    }

    private void setButtonsEnabled(boolean enabled) {
        runSingleBtn.setEnabled(enabled);
        runAllBtn.setEnabled(enabled);
    }

    public static String stripAnsi(String input) {
        return input == null ? "" : ANSI_PATTERN.matcher(input).replaceAll("");
    }
}
