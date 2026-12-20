package ma.ormvaa.cyberaudit.ui;

import javax.swing.BorderFactory;
import javax.swing.JComponent;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JLayeredPane;
import javax.swing.SwingUtilities;
import javax.swing.Timer;
import java.awt.Color;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.Graphics;
import java.awt.Graphics2D;
import java.awt.RenderingHints;
import java.awt.Window;

/**
 * Non-blocking bottom-right toast overlay mounted on JFrame's JLayeredPane.
 * Replaces any in-flight toast cleanly to avoid overlapping semi-transparent layers.
 */
public final class ToastManager {

    private static final String ACTIVE_TOAST_KEY = "opencyber.activeToast";
    private static final String ACTIVE_TIMER_KEY = "opencyber.activeToastTimer";

    private ToastManager() {
    }

    public static void show(JComponent anchor, String message) {
        if (anchor == null) {
            return;
        }
        Window w = SwingUtilities.getWindowAncestor(anchor);
        if (w instanceof JFrame frame) {
            show(frame, message);
        }
    }

    public static void show(JFrame frame, String message) {
        if (frame == null || message == null || message.isBlank()) {
            return;
        }
        JLayeredPane layered = frame.getLayeredPane();
        if (layered.getClientProperty(ACTIVE_TIMER_KEY) instanceof Timer prevTimer) {
            prevTimer.stop();
        }
        if (layered.getClientProperty(ACTIVE_TOAST_KEY) instanceof JComponent prevToast) {
            layered.remove(prevToast);
        }

        JLabel toast = new JLabel(message) {
            @Override
            protected void paintComponent(Graphics g) {
                Graphics2D g2 = (Graphics2D) g.create();
                g2.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
                g2.setColor(new Color(0x0F, 0x17, 0x2A, 240));
                g2.fillRoundRect(0, 0, getWidth(), getHeight(), 12, 12);
                g2.setColor(new Color(0x33, 0x41, 0x55));
                g2.drawRoundRect(0, 0, getWidth() - 1, getHeight() - 1, 12, 12);
                g2.dispose();
                super.paintComponent(g);
            }
        };
        toast.setOpaque(false);
        toast.setForeground(new Color(0xF8, 0xFA, 0xFC));
        toast.setFont(ThemeManager.uiFont(12.5f, Font.BOLD));
        toast.setBorder(BorderFactory.createEmptyBorder(10, 16, 10, 16));

        Dimension pref = toast.getPreferredSize();
        int x = Math.max(16, layered.getWidth() - pref.width - 24);
        int y = Math.max(16, layered.getHeight() - pref.height - 24);
        toast.setBounds(x, y, pref.width, pref.height);

        layered.add(toast, JLayeredPane.POPUP_LAYER);
        layered.putClientProperty(ACTIVE_TOAST_KEY, toast);
        layered.repaint();

        Timer timer = new Timer(2300, _ -> {
            layered.remove(toast);
            if (layered.getClientProperty(ACTIVE_TOAST_KEY) == toast) {
                layered.putClientProperty(ACTIVE_TOAST_KEY, null);
                layered.putClientProperty(ACTIVE_TIMER_KEY, null);
            }
            layered.repaint();
        });
        timer.setRepeats(false);
        layered.putClientProperty(ACTIVE_TIMER_KEY, timer);
        timer.start();
    }
}
