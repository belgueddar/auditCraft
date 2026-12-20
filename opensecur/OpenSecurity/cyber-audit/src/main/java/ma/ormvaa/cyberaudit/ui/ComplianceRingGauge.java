package ma.ormvaa.cyberaudit.ui;

import ma.ormvaa.cyberaudit.model.RiskLevel;

import javax.swing.JPanel;
import javax.swing.Timer;
import java.awt.BasicStroke;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.FontMetrics;
import java.awt.Graphics;
import java.awt.Graphics2D;
import java.awt.RenderingHints;
import java.awt.geom.Arc2D;

/**
 * Antialiased circular compliance ring gauge with smooth 60fps ease-out animation.
 */
public class ComplianceRingGauge extends JPanel {

    private int targetScore = -1;
    private double displayScore = 0.0;
    private RiskLevel riskLevel = RiskLevel.MODERATE;
    private String riskText = "—";
    private String readyText = "READY";
    private final Timer animTimer;

    public ComplianceRingGauge() {
        setOpaque(false);
        setPreferredSize(new Dimension(126, 126));
        setMinimumSize(new Dimension(112, 112));

        animTimer = new Timer(16, e -> {
            if (targetScore < 0) {
                ((Timer) e.getSource()).stop();
                return;
            }
            double diff = targetScore - displayScore;
            if (Math.abs(diff) < 0.35) {
                displayScore = targetScore;
                ((Timer) e.getSource()).stop();
            } else {
                displayScore += diff * 0.18;
            }
            repaint();
        });
    }

    public void setReadyLabel(String localizedReadyLabel) {
        if (localizedReadyLabel != null && !localizedReadyLabel.isBlank()) {
            this.readyText = localizedReadyLabel;
            repaint();
        }
    }

    public void setScore(int score, RiskLevel risk, String localizedRiskLabel) {
        this.targetScore = Math.max(0, Math.min(100, score));
        this.riskLevel = risk;
        this.riskText = localizedRiskLabel;
        if (!animTimer.isRunning()) {
            animTimer.start();
        }
        repaint();
    }

    public void reset() {
        this.targetScore = -1;
        this.displayScore = 0.0;
        this.riskText = "—";
        animTimer.stop();
        repaint();
    }

    @Override
    protected void paintComponent(Graphics g) {
        super.paintComponent(g);
        Graphics2D g2 = (Graphics2D) g.create();
        g2.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        g2.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_ON);
        g2.setRenderingHint(RenderingHints.KEY_STROKE_CONTROL, RenderingHints.VALUE_STROKE_PURE);

        int size = Math.min(getWidth(), getHeight()) - 14;
        int x = (getWidth() - size) / 2;
        int y = (getHeight() - size) / 2;

        g2.setStroke(new BasicStroke(9f, BasicStroke.CAP_ROUND, BasicStroke.JOIN_ROUND));
        g2.setColor(ThemeManager.borderSubtle());
        g2.draw(new Arc2D.Double(x, y, size, size, 90, -360, Arc2D.OPEN));

        if (targetScore >= 0) {
            double sweep = -(displayScore / 100.0) * 360.0;
            g2.setColor(ThemeManager.riskAccent(riskLevel));
            g2.draw(new Arc2D.Double(x, y, size, size, 90, sweep, Arc2D.OPEN));
        }

        String scoreStr = targetScore < 0 ? "—" : String.valueOf((int) Math.round(displayScore));
        g2.setFont(ThemeManager.uiFont(28f, Font.BOLD));
        g2.setColor(ThemeManager.textPrimary());
        FontMetrics fmScore = g2.getFontMetrics();
        int sx = (getWidth() - fmScore.stringWidth(scoreStr)) / 2;
        int sy = getHeight() / 2 + fmScore.getAscent() / 3;
        g2.drawString(scoreStr, sx, sy);

        String sub = targetScore < 0 ? readyText : riskText;
        g2.setFont(ThemeManager.uiFont(10f, Font.BOLD));
        g2.setColor(targetScore < 0 ? ThemeManager.textSecondary() : ThemeManager.riskAccent(riskLevel));
        FontMetrics fmSub = g2.getFontMetrics();
        int rx = (getWidth() - fmSub.stringWidth(sub)) / 2;
        g2.drawString(sub, rx, sy + 18);

        g2.dispose();
    }
}
