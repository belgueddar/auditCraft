package ma.ormvaa.cyberaudit.ui;

import com.formdev.flatlaf.FlatClientProperties;
import ma.ormvaa.cyberaudit.i18n.I18n;

import javax.swing.BorderFactory;
import javax.swing.DefaultListCellRenderer;
import javax.swing.DefaultListModel;
import javax.swing.JComponent;
import javax.swing.JDialog;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JList;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTextField;
import javax.swing.KeyStroke;
import javax.swing.ListSelectionModel;
import javax.swing.event.DocumentEvent;
import javax.swing.event.DocumentListener;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Component;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.GraphicsDevice;
import java.awt.GraphicsEnvironment;
import java.awt.Rectangle;
import java.awt.event.KeyAdapter;
import java.awt.event.KeyEvent;
import java.awt.event.MouseAdapter;
import java.awt.event.MouseEvent;
import java.util.List;
import java.util.Locale;

/**
 * Floating Ctrl+K Command Palette for jumping across Rules, 20 Commands, Views, and Actions.
 */
public class CommandPaletteDialog extends JDialog {

    public record PaletteItem(String group, String title, String subtitle, String badge, Runnable action) {
    }

    private final List<PaletteItem> allItems;
    private final DefaultListModel<PaletteItem> listModel = new DefaultListModel<>();
    private final JList<PaletteItem> resultList = new JList<>(listModel);
    private final JTextField queryField = new JTextField();

    public CommandPaletteDialog(JFrame owner, List<PaletteItem> items) {
        super(owner, true);
        this.allItems = List.copyOf(items);
        setUndecorated(true);
        enableSafeTransparentWindowCorners();
        setSize(600, 430);
        setLocationRelativeTo(owner);

        RoundedCardPanel root = new RoundedCardPanel(new BorderLayout(0, 8), 16, 14, 14);
        root.setActive(true);
        root.setCustomBackground(ThemeManager.bgSurface());

        queryField.setBackground(ThemeManager.bgSurface());
        queryField.setForeground(ThemeManager.textPrimary());
        queryField.putClientProperty(FlatClientProperties.PLACEHOLDER_TEXT, I18n.get("palette.placeholder"));
        queryField.putClientProperty(FlatClientProperties.TEXT_FIELD_SHOW_CLEAR_BUTTON, true);
        queryField.putClientProperty(FlatClientProperties.TEXT_FIELD_LEADING_ICON, ThemeManager.adaptiveIcon("icons/search.svg", 16, 16));
        queryField.putClientProperty(FlatClientProperties.STYLE, "font: +1; borderWidth: 0; focusWidth: 0");
        queryField.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createMatteBorder(0, 0, 1, 0, ThemeManager.borderSubtle()),
                BorderFactory.createEmptyBorder(6, 4, 10, 4)));

        resultList.setSelectionMode(ListSelectionModel.SINGLE_SELECTION);
        resultList.setFixedCellHeight(50);
        resultList.setBackground(ThemeManager.bgSurface());
        resultList.setCellRenderer(new PaletteCellRenderer());

        JScrollPane scroll = new JScrollPane(resultList);
        scroll.setBorder(BorderFactory.createEmptyBorder());
        scroll.getViewport().setBackground(ThemeManager.bgSurface());

        JLabel hint = new JLabel(I18n.get("palette.hint"));
        hint.setFont(ThemeManager.uiFont(11f, Font.PLAIN));
        hint.setForeground(ThemeManager.textSecondary());
        hint.setBorder(BorderFactory.createEmptyBorder(4, 6, 0, 6));

        root.add(queryField, BorderLayout.NORTH);
        root.add(scroll, BorderLayout.CENTER);
        root.add(hint, BorderLayout.SOUTH);
        setContentPane(root);

        queryField.getDocument().addDocumentListener(new DocumentListener() {
            public void insertUpdate(DocumentEvent e)  { filter(); }
            public void removeUpdate(DocumentEvent e)  { filter(); }
            public void changedUpdate(DocumentEvent e) { filter(); }
        });

        queryField.addKeyListener(new KeyAdapter() {
            @Override
            public void keyPressed(KeyEvent e) {
                int size = listModel.size();
                if (e.getKeyCode() == KeyEvent.VK_DOWN && size > 0) {
                    int next = (resultList.getSelectedIndex() + 1) % size;
                    resultList.setSelectedIndex(next);
                    resultList.ensureIndexIsVisible(next);
                    e.consume();
                } else if (e.getKeyCode() == KeyEvent.VK_UP && size > 0) {
                    int prev = (resultList.getSelectedIndex() - 1 + size) % size;
                    resultList.setSelectedIndex(prev);
                    resultList.ensureIndexIsVisible(prev);
                    e.consume();
                } else if (e.getKeyCode() == KeyEvent.VK_ENTER) {
                    executeSelected();
                    e.consume();
                }
            }
        });

        resultList.addMouseListener(new MouseAdapter() {
            @Override
            public void mouseClicked(MouseEvent e) {
                int idx = resultList.locationToIndex(e.getPoint());
                Rectangle bounds = idx >= 0 ? resultList.getCellBounds(idx, idx) : null;
                if (bounds != null && bounds.contains(e.getPoint()) && e.getClickCount() >= 1) {
                    resultList.setSelectedIndex(idx);
                    executeSelected();
                }
            }
        });

        getRootPane().registerKeyboardAction(_ -> dispose(),
                KeyStroke.getKeyStroke(KeyEvent.VK_ESCAPE, 0),
                JComponent.WHEN_IN_FOCUSED_WINDOW);

        filter();
    }

    private void enableSafeTransparentWindowCorners() {
        try {
            if (!GraphicsEnvironment.isHeadless()) {
                GraphicsDevice gd = GraphicsEnvironment.getLocalGraphicsEnvironment().getDefaultScreenDevice();
                if (gd != null && gd.isWindowTranslucencySupported(GraphicsDevice.WindowTranslucency.PERPIXEL_TRANSLUCENT)) {
                    setBackground(new Color(0, 0, 0, 0));
                }
            }
        } catch (Exception ignored) {
            // Non-composited X11 fallback: keep standard window background
        }
    }

    private void filter() {
        String q = queryField.getText().trim().toLowerCase(Locale.ROOT);
        listModel.clear();
        for (PaletteItem item : allItems) {
            if (q.isEmpty()
                    || item.title().toLowerCase(Locale.ROOT).contains(q)
                    || item.subtitle().toLowerCase(Locale.ROOT).contains(q)
                    || item.group().toLowerCase(Locale.ROOT).contains(q)
                    || item.badge().toLowerCase(Locale.ROOT).contains(q)) {
                listModel.addElement(item);
            }
        }
        if (!listModel.isEmpty()) {
            resultList.setSelectedIndex(0);
        }
    }

    private void executeSelected() {
        PaletteItem item = resultList.getSelectedValue();
        if (item != null) {
            dispose();
            item.action().run();
        }
    }

    private static final class PaletteCellRenderer extends DefaultListCellRenderer {
        @Override
        public Component getListCellRendererComponent(JList<?> list, Object value, int index,
                boolean isSelected, boolean cellHasFocus) {
            PaletteItem item = (PaletteItem) value;
            JPanel row = new JPanel(new BorderLayout(8, 2));
            row.setBorder(BorderFactory.createEmptyBorder(6, 10, 6, 10));
            row.setBackground(isSelected ? ThemeManager.accentSoftBg() : ThemeManager.bgSurface());

            JLabel title = new JLabel(item.title());
            title.setFont(ThemeManager.uiFont(13f, Font.BOLD));
            title.setForeground(ThemeManager.textPrimary());

            JLabel sub = new JLabel(item.group() + "  ·  " + item.subtitle());
            sub.setFont(ThemeManager.uiFont(11.5f, Font.PLAIN));
            sub.setForeground(ThemeManager.textSecondary());

            JLabel badge = new JLabel(item.badge());
            badge.setFont(ThemeManager.monoFont(11f).deriveFont(Font.BOLD));
            badge.setForeground(ThemeManager.accent());

            JPanel left = new JPanel(new BorderLayout(0, 2));
            left.setOpaque(false);
            left.add(title, BorderLayout.NORTH);
            left.add(sub, BorderLayout.SOUTH);

            row.add(left, BorderLayout.CENTER);
            row.add(badge, BorderLayout.EAST);
            row.setPreferredSize(new Dimension(540, 48));
            return row;
        }
    }
}
