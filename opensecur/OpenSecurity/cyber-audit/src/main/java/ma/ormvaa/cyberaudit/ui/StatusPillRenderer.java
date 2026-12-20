package ma.ormvaa.cyberaudit.ui;

import ma.ormvaa.cyberaudit.i18n.I18n;
import ma.ormvaa.cyberaudit.model.CheckResult;

import javax.swing.JPanel;
import javax.swing.JTable;
import javax.swing.table.TableCellRenderer;
import java.awt.Component;
import java.awt.Font;
import java.awt.FontMetrics;
import java.awt.Graphics;
import java.awt.Graphics2D;
import java.awt.RenderingHints;

/**
 * Renders a rounded capsule pill badge inside JTable cells.
 */
public class StatusPillRenderer extends JPanel implements TableCellRenderer {

    private CheckResult currentResult;

    public StatusPillRenderer() {
        setOpaque(true);
    }

    @Override
    public Component getTableCellRendererComponent(JTable table, Object value, boolean isSelected,
            boolean hasFocus, int row, int column) {
        this.currentResult = (value instanceof CheckResult cr) ? cr : null;
        setBackground(isSelected ? table.getSelectionBackground() : table.getBackground());
        return this;
    }

    @Override
    protected void paintComponent(Graphics g) {
        super.paintComponent(g);
        if (currentResult == null) {
            return;
        }
        Graphics2D g2 = (Graphics2D) g.create();
        g2.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        g2.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_ON);

        String glyph = switch (currentResult) {
            case CheckResult.Success _        -> "● ";
            case CheckResult.Warning _        -> "▲ ";
            case CheckResult.Failure _        -> "✕ ";
            case CheckResult.ExecutionError _ -> "! ";
        };
        String text = glyph + I18n.get(currentResult.statusKey());

        g2.setFont(ThemeManager.uiFont(11f, Font.BOLD));
        FontMetrics fm = g2.getFontMetrics();
        int maxPillW = Math.max(24, getWidth() - 8);
        int pillW = Math.min(maxPillW, fm.stringWidth(text) + 20);
        int pillH = 22;
        int px = (getWidth() - pillW) / 2;
        int py = (getHeight() - pillH) / 2;

        g2.setColor(ThemeManager.statusBg(currentResult));
        g2.fillRoundRect(px, py, pillW, pillH, pillH, pillH);

        g2.setColor(ThemeManager.statusFg(currentResult));
        int tx = px + Math.max(6, (pillW - fm.stringWidth(text)) / 2);
        int ty = py + (pillH - fm.getHeight()) / 2 + fm.getAscent();
        g2.setClip(px + 4, py, Math.max(0, pillW - 8), pillH);
        g2.drawString(text, tx, ty);
        g2.dispose();
    }
}
