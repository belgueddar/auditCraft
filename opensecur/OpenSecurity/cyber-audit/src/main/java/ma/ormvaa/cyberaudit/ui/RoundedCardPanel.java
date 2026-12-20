package ma.ormvaa.cyberaudit.ui;

import javax.swing.BorderFactory;
import javax.swing.JPanel;
import java.awt.BasicStroke;
import java.awt.Color;
import java.awt.Cursor;
import java.awt.Graphics;
import java.awt.Graphics2D;
import java.awt.LayoutManager;
import java.awt.RenderingHints;
import java.awt.event.MouseAdapter;
import java.awt.event.MouseEvent;
import java.awt.geom.RoundRectangle2D;

/**
 * Antialiased 2026 card surface with crisp 1px border, optional hover tint, and active accent ring.
 */
public class RoundedCardPanel extends JPanel {

    private final int arc;
    private boolean interactive;
    private boolean hovered;
    private boolean active;
    private boolean hoverListenerAttached;
    private Color customBackground;

    public RoundedCardPanel(LayoutManager layout, int arc, int padV, int padH) {
        super(layout);
        this.arc = arc;
        setOpaque(false);
        setBorder(BorderFactory.createEmptyBorder(padV, padH, padV, padH));
    }

    public void setCustomBackground(Color color) {
        this.customBackground = color;
        repaint();
    }

    public void setInteractive(boolean interactive) {
        this.interactive = interactive;
        setCursor(interactive ? Cursor.getPredefinedCursor(Cursor.HAND_CURSOR) : Cursor.getDefaultCursor());
        if (interactive && !hoverListenerAttached) {
            hoverListenerAttached = true;
            addMouseListener(new MouseAdapter() {
                @Override
                public void mouseEntered(MouseEvent e) {
                    if (RoundedCardPanel.this.interactive) {
                        hovered = true;
                        repaint();
                    }
                }

                @Override
                public void mouseExited(MouseEvent e) {
                    hovered = false;
                    repaint();
                }
            });
        } else if (!interactive) {
            hovered = false;
            repaint();
        }
    }

    public void setActive(boolean active) {
        this.active = active;
        repaint();
    }

    @Override
    protected void paintComponent(Graphics g) {
        Graphics2D g2 = (Graphics2D) g.create();
        g2.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);

        float strokeW = active ? 1.8f : 1f;
        float inset = strokeW / 2f;
        var shape = new RoundRectangle2D.Float(inset, inset, getWidth() - strokeW, getHeight() - strokeW, arc, arc);

        Color fill;
        if (customBackground != null) {
            fill = customBackground;
        } else if (active) {
            fill = ThemeManager.accentSoftBg();
        } else if (interactive && hovered) {
            fill = ThemeManager.bgHover();
        } else {
            fill = ThemeManager.bgSurface();
        }

        g2.setColor(fill);
        g2.fill(shape);

        g2.setColor(active ? ThemeManager.accent() : ThemeManager.borderSubtle());
        g2.setStroke(new BasicStroke(strokeW));
        g2.draw(shape);
        g2.dispose();

        super.paintComponent(g);
    }
}
