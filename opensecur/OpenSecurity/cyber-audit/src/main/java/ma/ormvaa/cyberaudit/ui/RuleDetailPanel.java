package ma.ormvaa.cyberaudit.ui;

import com.formdev.flatlaf.FlatClientProperties;
import ma.ormvaa.cyberaudit.i18n.I18n;
import ma.ormvaa.cyberaudit.model.AuditRuleDefinition;
import ma.ormvaa.cyberaudit.model.AuditRuleEvaluation;
import ma.ormvaa.cyberaudit.model.CheckResult;
import ma.ormvaa.cyberaudit.model.OsPlatform;
import ma.ormvaa.cyberaudit.model.RuleId;

import javax.swing.BorderFactory;
import javax.swing.Box;
import javax.swing.BoxLayout;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTextArea;
import javax.swing.JTextField;
import javax.swing.SwingConstants;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Component;
import java.awt.Container;
import java.awt.Dimension;
import java.awt.FlowLayout;
import java.awt.Font;
import java.awt.Graphics;
import java.awt.Graphics2D;
import java.awt.Insets;
import java.awt.RenderingHints;
import java.awt.Toolkit;
import java.awt.datatransfer.StringSelection;
import java.awt.event.ComponentAdapter;
import java.awt.event.ComponentEvent;

/**
 * 2026 Inspector panel featuring rounded pill status badge, dark evidence well,
 * copy-with-toast actions, and progressive-disclosure collapsible auditor override drawer.
 */
public class RuleDetailPanel extends RoundedCardPanel {

    @FunctionalInterface
    public interface OverrideCallback {
        void onOverride(RuleId ruleId, CheckResult newResult, String reason);
    }

    private final OverrideCallback overrideCallback;
    private AuditRuleEvaluation currentEvaluation;
    private boolean hostElevated;
    private boolean overrideExpanded = false;

    private final JLabel titleLabel = new JLabel();
    private final JLabel statusBadge = new JLabel("", SwingConstants.CENTER) {
        @Override
        protected void paintComponent(Graphics g) {
            Graphics2D g2 = (Graphics2D) g.create();
            g2.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
            g2.setColor(getBackground());
            g2.fillRoundRect(0, 0, getWidth(), getHeight(), getHeight(), getHeight());
            g2.dispose();
            super.paintComponent(g);
        }
    };
    private final JLabel standardsLabel = new JLabel();
    private final JLabel privWarningLabel = new JLabel();
    private final JTextArea descriptionArea = new JTextArea(2, 30);

    private final JLabel evidenceHeader = new JLabel();
    private final JButton copyEvidenceButton = new JButton();
    private final JTextArea evidenceArea = new JTextArea(9, 30);

    private final JLabel remediationHeader = new JLabel();
    private final JTextArea remediationArea = new JTextArea(3, 30);
    private final JTextField commandHintField = new JTextField();
    private final JButton copyCmdButton = new JButton();

    private final JPanel overrideSection = new JPanel(new BorderLayout(0, 6));
    private final JButton overrideToggleBtn = new JButton();
    private final JPanel overrideBody = new JPanel();
    private final JPanel chipsRow = new JPanel(new WrapFlowLayout(FlowLayout.LEFT, 6, 4));
    private final JButton[] presetChipBtns = {new JButton(), new JButton(), new JButton()};
    private final JComboBox<String> overrideStatusCombo = new JComboBox<>(new String[]{"PASS", "WARN", "FAIL"});
    private final JTextField overrideReasonField = new JTextField();
    private final JButton applyOverrideButton = new JButton();

    public RuleDetailPanel(OverrideCallback overrideCallback) {
        super(new BorderLayout(0, 12), 14, 16, 16);
        this.overrideCallback = overrideCallback;
        initComponents();
        refreshTheme();
        refreshI18n();
        showEvaluation(null, false);
        addComponentListener(new ComponentAdapter() {
            @Override
            public void componentResized(ComponentEvent e) {
                if (overrideExpanded) {
                    chipsRow.revalidate();
                }
            }
        });
    }

    private void initComponents() {
        // Header stack
        JPanel top = new JPanel();
        top.setLayout(new BoxLayout(top, BoxLayout.Y_AXIS));
        top.setOpaque(false);

        JPanel titleRow = new JPanel(new BorderLayout(8, 0));
        titleRow.setOpaque(false);
        titleLabel.setFont(ThemeManager.uiFont(15.5f, Font.BOLD));
        statusBadge.setOpaque(false);
        statusBadge.setFont(ThemeManager.uiFont(11f, Font.BOLD));
        statusBadge.setBorder(BorderFactory.createEmptyBorder(4, 12, 4, 12));
        titleRow.add(titleLabel, BorderLayout.CENTER);
        titleRow.add(statusBadge, BorderLayout.EAST);

        standardsLabel.setFont(ThemeManager.monoFont(11.5f));

        privWarningLabel.setOpaque(true);
        privWarningLabel.setFont(ThemeManager.uiFont(12f, Font.BOLD));
        privWarningLabel.setBorder(BorderFactory.createEmptyBorder(7, 10, 7, 10));
        privWarningLabel.setVisible(false);

        descriptionArea.setEditable(false);
        descriptionArea.setLineWrap(true);
        descriptionArea.setWrapStyleWord(true);
        descriptionArea.setOpaque(false);
        descriptionArea.setFont(ThemeManager.uiFont(12.5f, Font.PLAIN));
        descriptionArea.setBorder(null);

        top.add(titleRow);
        top.add(Box.createVerticalStrut(4));
        top.add(standardsLabel);
        top.add(Box.createVerticalStrut(8));
        top.add(descriptionArea);
        top.add(Box.createVerticalStrut(8));
        top.add(privWarningLabel);
        add(top, BorderLayout.NORTH);

        // Center: Evidence terminal + Remediation well
        JPanel center = new JPanel();
        center.setLayout(new BoxLayout(center, BoxLayout.Y_AXIS));
        center.setOpaque(false);

        JPanel evHeaderRow = new JPanel(new BorderLayout(6, 0));
        evHeaderRow.setOpaque(false);
        evHeaderRow.setMaximumSize(new Dimension(Integer.MAX_VALUE, 26));
        evidenceHeader.setFont(ThemeManager.uiFont(12f, Font.BOLD));
        copyEvidenceButton.putClientProperty(FlatClientProperties.BUTTON_TYPE, FlatClientProperties.BUTTON_TYPE_BORDERLESS);
        copyEvidenceButton.setFont(ThemeManager.uiFont(11.5f, Font.BOLD));
        copyEvidenceButton.addActionListener(_ -> copyText(evidenceArea.getText()));
        evHeaderRow.add(evidenceHeader, BorderLayout.WEST);
        evHeaderRow.add(copyEvidenceButton, BorderLayout.EAST);

        evidenceArea.setEditable(false);
        evidenceArea.setFont(ThemeManager.monoFont(12f));
        evidenceArea.setLineWrap(true);
        evidenceArea.setWrapStyleWord(true);
        evidenceArea.setBackground(ThemeManager.bgTerminal());
        evidenceArea.setForeground(ThemeManager.fgTerminal());
        evidenceArea.setBorder(BorderFactory.createEmptyBorder(8, 10, 8, 10));
        JScrollPane evScroll = new JScrollPane(evidenceArea);
        evScroll.setBorder(BorderFactory.createEmptyBorder());
        evScroll.getViewport().setBackground(ThemeManager.bgTerminal());
        RoundedCardPanel evWell = new RoundedCardPanel(new BorderLayout(), 10, 4, 4);
        evWell.setCustomBackground(ThemeManager.bgTerminal());
        evWell.setMinimumSize(new Dimension(200, 120));
        evWell.add(evScroll, BorderLayout.CENTER);

        JPanel remHeaderRow = new JPanel(new BorderLayout(6, 0));
        remHeaderRow.setOpaque(false);
        remHeaderRow.setMaximumSize(new Dimension(Integer.MAX_VALUE, 26));
        remediationHeader.setFont(ThemeManager.uiFont(12f, Font.BOLD));
        copyCmdButton.putClientProperty(FlatClientProperties.BUTTON_TYPE, FlatClientProperties.BUTTON_TYPE_BORDERLESS);
        copyCmdButton.setFont(ThemeManager.uiFont(11.5f, Font.BOLD));
        copyCmdButton.addActionListener(_ -> copyText(commandHintField.getText()));
        remHeaderRow.add(remediationHeader, BorderLayout.WEST);
        remHeaderRow.add(copyCmdButton, BorderLayout.EAST);

        remediationArea.setEditable(false);
        remediationArea.setLineWrap(true);
        remediationArea.setWrapStyleWord(true);
        remediationArea.setOpaque(false);
        remediationArea.setFont(ThemeManager.uiFont(12.5f, Font.PLAIN));
        remediationArea.setBorder(BorderFactory.createEmptyBorder(4, 2, 4, 2));

        commandHintField.setEditable(false);
        commandHintField.setFont(ThemeManager.monoFont(11.5f));
        commandHintField.setMaximumSize(new Dimension(Integer.MAX_VALUE, 32));

        center.add(evHeaderRow);
        center.add(Box.createVerticalStrut(4));
        center.add(evWell);
        center.add(Box.createVerticalStrut(12));
        center.add(remHeaderRow);
        center.add(Box.createVerticalStrut(2));
        center.add(remediationArea);
        center.add(Box.createVerticalStrut(6));
        center.add(commandHintField);
        add(center, BorderLayout.CENTER);

        // Collapsible Override Drawer (Progressive Disclosure)
        overrideSection.setOpaque(false);
        overrideSection.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createMatteBorder(1, 0, 0, 0, ThemeManager.borderSubtle()),
                BorderFactory.createEmptyBorder(8, 0, 0, 0)));

        overrideToggleBtn.putClientProperty(FlatClientProperties.BUTTON_TYPE, FlatClientProperties.BUTTON_TYPE_BORDERLESS);
        overrideToggleBtn.setHorizontalAlignment(SwingConstants.LEFT);
        overrideToggleBtn.setFont(ThemeManager.uiFont(12f, Font.BOLD));
        overrideToggleBtn.addActionListener(_ -> {
            overrideExpanded = !overrideExpanded;
            overrideBody.setVisible(overrideExpanded);
            updateOverrideToggleLabel();
            chipsRow.revalidate();
            revalidate();
        });

        overrideBody.setLayout(new BoxLayout(overrideBody, BoxLayout.Y_AXIS));
        overrideBody.setOpaque(false);
        overrideBody.setVisible(false);

        chipsRow.setOpaque(false);
        for (JButton chip : presetChipBtns) {
            chip.setFont(ThemeManager.uiFont(11f, Font.PLAIN));
            chip.putClientProperty(FlatClientProperties.STYLE, "arc: 999; margin: 2,8,2,8");
            chip.addActionListener(_ -> overrideReasonField.setText(chip.getText()));
            chipsRow.add(chip);
        }

        JPanel inputRow = new JPanel(new BorderLayout(6, 0));
        inputRow.setOpaque(false);
        overrideReasonField.putClientProperty(FlatClientProperties.TEXT_FIELD_SHOW_CLEAR_BUTTON, true);
        applyOverrideButton.setFocusPainted(false);
        applyOverrideButton.addActionListener(_ -> applyOverride());
        inputRow.add(overrideStatusCombo, BorderLayout.WEST);
        inputRow.add(overrideReasonField, BorderLayout.CENTER);
        inputRow.add(applyOverrideButton, BorderLayout.EAST);

        overrideBody.add(chipsRow);
        overrideBody.add(Box.createVerticalStrut(6));
        overrideBody.add(inputRow);

        overrideSection.add(overrideToggleBtn, BorderLayout.NORTH);
        overrideSection.add(overrideBody, BorderLayout.CENTER);
        add(overrideSection, BorderLayout.SOUTH);
    }

    private void copyText(String text) {
        if (text == null || text.isBlank()) {
            return;
        }
        Toolkit.getDefaultToolkit().getSystemClipboard().setContents(new StringSelection(text), null);
        ToastManager.show(this, I18n.get("toast.copied"));
    }

    public void refreshTheme() {
        titleLabel.setForeground(ThemeManager.textPrimary());
        standardsLabel.setForeground(ThemeManager.accent());
        descriptionArea.setForeground(ThemeManager.textSecondary());
        evidenceHeader.setForeground(ThemeManager.textPrimary());
        remediationHeader.setForeground(ThemeManager.textPrimary());
        remediationArea.setForeground(ThemeManager.textSecondary());
        copyEvidenceButton.setForeground(ThemeManager.accent());
        copyCmdButton.setForeground(ThemeManager.accent());
        overrideToggleBtn.setForeground(ThemeManager.textSecondary());
        applyOverrideButton.setBackground(ThemeManager.accentButtonBg());
        applyOverrideButton.setForeground(Color.WHITE);
        privWarningLabel.setBackground(ThemeManager.warnBg());
        privWarningLabel.setForeground(ThemeManager.warnFg());
        overrideSection.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createMatteBorder(1, 0, 0, 0, ThemeManager.borderSubtle()),
                BorderFactory.createEmptyBorder(8, 0, 0, 0)));
        if (currentEvaluation != null) {
            statusBadge.setBackground(ThemeManager.statusBg(currentEvaluation.result()));
            statusBadge.setForeground(ThemeManager.statusFg(currentEvaluation.result()));
        }
        repaint();
    }

    public void showEvaluation(AuditRuleEvaluation eval, boolean elevated) {
        this.currentEvaluation = eval;
        this.hostElevated = elevated;
        if (eval == null) {
            titleLabel.setText(I18n.get("detail.empty"));
            statusBadge.setVisible(false);
            standardsLabel.setText("");
            descriptionArea.setText("");
            evidenceArea.setText("");
            remediationArea.setText("");
            commandHintField.setText("");
            privWarningLabel.setVisible(false);
            overrideSection.setVisible(false);
            return;
        }

        AuditRuleDefinition def = eval.definition();
        CheckResult res = eval.result();

        titleLabel.setText(def.id().getCode() + " — " + I18n.get(def.titleKey()));
        statusBadge.setVisible(true);
        statusBadge.setText(I18n.get(res.statusKey()));
        statusBadge.setBackground(ThemeManager.statusBg(res));
        statusBadge.setForeground(ThemeManager.statusFg(res));

        standardsLabel.setText(I18n.get("detail.standards", def.cisControlRef(), def.dgssiRef(), def.weight())
                + "  ·  " + eval.durationMs() + " ms");
        descriptionArea.setText(I18n.get(def.descriptionKey()));

        boolean showPrivWarn = (!elevated && def.requiresElevation())
                || (res instanceof CheckResult.ExecutionError err && "INSUFFICIENT_PRIVILEGES".equals(err.errorCode()));
        privWarningLabel.setVisible(showPrivWarn);

        evidenceArea.setText(res.message() + "\n\n" + res.technicalEvidence());
        evidenceArea.setCaretPosition(0);

        String rem = res.remediationText().isBlank() ? I18n.get(def.remediationKey()) : res.remediationText();
        remediationArea.setText(rem);

        commandHintField.setText(OsPlatform.current() == OsPlatform.WINDOWS
                ? def.windowsCommandHint() : def.linuxCommandHint());

        overrideSection.setVisible(true);
        overrideReasonField.putClientProperty(FlatClientProperties.PLACEHOLDER_TEXT, I18n.get("detail.override_reason_default"));
    }

    public void refreshI18n() {
        evidenceHeader.setText(I18n.get("detail.evidence"));
        remediationHeader.setText(I18n.get("detail.remediation"));
        copyEvidenceButton.setText(I18n.get("btn.copy"));
        copyCmdButton.setText(I18n.get("btn.copy_command"));
        privWarningLabel.setText(I18n.get("detail.priv_warning"));
        applyOverrideButton.setText(I18n.get("btn.apply_override"));
        presetChipBtns[0].setText(I18n.get("override.preset.1"));
        presetChipBtns[1].setText(I18n.get("override.preset.2"));
        presetChipBtns[2].setText(I18n.get("override.preset.3"));
        updateOverrideToggleLabel();
        chipsRow.revalidate();
        showEvaluation(currentEvaluation, hostElevated);
    }

    private void updateOverrideToggleLabel() {
        overrideToggleBtn.setText((overrideExpanded ? "▾  " : "▸  ") + I18n.get("detail.override_box"));
    }

    private void applyOverride() {
        if (currentEvaluation == null || overrideCallback == null) {
            return;
        }
        String selected = (String) overrideStatusCombo.getSelectedItem();
        String reason = overrideReasonField.getText().trim();
        if (reason.isBlank()) {
            reason = I18n.get("detail.override_reason_default");
        }
        String evidence = "Manual override applied by auditor. Reason: " + reason
                + "\nPrevious probe status: " + currentEvaluation.probeStatus();
        CheckResult newResult = switch (selected) {
            case "PASS" -> new CheckResult.Success("[MANUAL OVERRIDE] " + reason, evidence);
            case "WARN" -> new CheckResult.Warning("[MANUAL OVERRIDE] " + reason, evidence,
                    I18n.get(currentEvaluation.definition().remediationKey()));
            default     -> new CheckResult.Failure("[MANUAL OVERRIDE] " + reason, evidence,
                    I18n.get(currentEvaluation.definition().remediationKey()));
        };
        overrideCallback.onOverride(currentEvaluation.definition().id(), newResult, reason);
    }

    /**
     * FlowLayout subclass that computes wrapped multi-row preferred height from parent container width
     * so pill chips never clip inside BoxLayout or narrow split-pane widths.
     */
    private static final class WrapFlowLayout extends FlowLayout {

        WrapFlowLayout(int align, int hgap, int vgap) {
            super(align, hgap, vgap);
        }

        @Override
        public Dimension preferredLayoutSize(Container target) {
            return computeWrapSize(target, true);
        }

        @Override
        public Dimension minimumLayoutSize(Container target) {
            Dimension d = computeWrapSize(target, false);
            d.width = Math.min(d.width, 120);
            return d;
        }

        private Dimension computeWrapSize(Container target, boolean preferred) {
            synchronized (target.getTreeLock()) {
                int targetWidth = target.getSize().width;
                Container c = target;
                while (targetWidth <= 0 && c.getParent() != null) {
                    c = c.getParent();
                    targetWidth = c.getSize().width;
                }
                if (targetWidth <= 0) {
                    targetWidth = 420;
                }
                int hgap = getHgap();
                int vgap = getVgap();
                Insets insets = target.getInsets();
                int horizontalInsetsAndGap = insets.left + insets.right + (hgap * 2);
                int maxWidth = Math.max(80, targetWidth - horizontalInsetsAndGap);

                int totalWidth = 0;
                int totalHeight = insets.top + insets.bottom + vgap * 2;
                int rowWidth = 0;
                int rowHeight = 0;

                int count = target.getComponentCount();
                for (int i = 0; i < count; i++) {
                    Component m = target.getComponent(i);
                    if (m.isVisible()) {
                        Dimension d = preferred ? m.getPreferredSize() : m.getMinimumSize();
                        if (rowWidth > 0 && rowWidth + hgap + d.width > maxWidth) {
                            totalWidth = Math.max(totalWidth, rowWidth);
                            totalHeight += rowHeight + vgap;
                            rowWidth = 0;
                            rowHeight = 0;
                        }
                        if (rowWidth > 0) {
                            rowWidth += hgap;
                        }
                        rowWidth += d.width;
                        rowHeight = Math.max(rowHeight, d.height);
                    }
                }
                totalWidth = Math.max(totalWidth, rowWidth);
                totalHeight += rowHeight;
                return new Dimension(totalWidth + horizontalInsetsAndGap, totalHeight);
            }
        }
    }
}
