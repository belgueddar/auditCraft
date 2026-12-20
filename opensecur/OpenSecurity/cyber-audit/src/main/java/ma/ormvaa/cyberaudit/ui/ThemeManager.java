package ma.ormvaa.cyberaudit.ui;

import com.formdev.flatlaf.FlatDarkLaf;
import com.formdev.flatlaf.FlatLaf;
import com.formdev.flatlaf.FlatLightLaf;
import com.formdev.flatlaf.extras.FlatAnimatedLafChange;
import com.formdev.flatlaf.extras.FlatSVGIcon;
import ma.ormvaa.cyberaudit.model.CheckResult;
import ma.ormvaa.cyberaudit.model.RiskLevel;

import javax.swing.Icon;
import javax.swing.UIManager;
import java.awt.Color;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.Insets;
import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.function.Consumer;

/**
 * Centralized 2026 Daylight & Midnight SOC design system for FlatLaf 3.8.
 * Preserves UI geometry on theme switches, runs smooth animated cross-fades,
 * and dynamically recolors SVG icons.
 */
public final class ThemeManager {

    private static final Color SVG_DARK_STROKE = new Color(0x1E, 0x29, 0x3B);
    private static final Color SVG_TEAL_STROKE = new Color(0x0F, 0x76, 0x6E);
    private static volatile boolean dark = false;
    private static final List<Consumer<Boolean>> LISTENERS = new CopyOnWriteArrayList<>();

    private ThemeManager() {
    }

    public static boolean isDark() {
        return dark;
    }

    public static void addThemeListener(Consumer<Boolean> listener) {
        if (listener != null) {
            LISTENERS.add(listener);
        }
    }

    public static void removeThemeListener(Consumer<Boolean> listener) {
        LISTENERS.remove(listener);
    }

    public static void setupInitialTheme(boolean startDark) {
        dark = startDark;
        if (dark) {
            FlatDarkLaf.setup();
        } else {
            FlatLightLaf.setup();
        }
        applyUiDefaults();
    }

    public static void toggleTheme() {
        setDark(!dark);
    }

    public static void setDark(boolean targetDark) {
        if (dark == targetDark) {
            return;
        }
        dark = targetDark;
        FlatAnimatedLafChange.showSnapshot();
        if (dark) {
            FlatDarkLaf.setup();
        } else {
            FlatLightLaf.setup();
        }
        applyUiDefaults();
        FlatLaf.updateUI();
        for (Consumer<Boolean> listener : LISTENERS) {
            try {
                listener.accept(dark);
            } catch (Exception ignored) {
            }
        }
        FlatAnimatedLafChange.hideSnapshotWithAnimation();
    }

    public static void applyUiDefaults() {
        UIManager.put("Component.arc", 10);
        UIManager.put("Button.arc", 10);
        UIManager.put("TextComponent.arc", 10);
        UIManager.put("ProgressBar.arc", 999);
        UIManager.put("Component.focusWidth", 1);
        UIManager.put("Component.innerFocusWidth", 0);
        UIManager.put("Component.focusColor", accent());

        UIManager.put("ScrollBar.width", 10);
        UIManager.put("ScrollBar.thumbArc", 999);
        UIManager.put("ScrollBar.thumbInsets", new Insets(2, 2, 2, 2));
        UIManager.put("ScrollBar.showButtons", false);

        UIManager.put("Table.rowHeight", 38);
        UIManager.put("Table.showHorizontalLines", true);
        UIManager.put("Table.showVerticalLines", false);
        UIManager.put("Table.cellMargins", new Insets(4, 10, 4, 10));
        UIManager.put("Table.intercellSpacing", new Dimension(0, 1));
        UIManager.put("TableHeader.height", 34);
        UIManager.put("TableHeader.separatorColor", borderSubtle());
        UIManager.put("TableHeader.bottomSeparatorColor", borderSubtle());
        UIManager.put("SplitPane.dividerSize", 6);
        UIManager.put("SplitPane.oneTouchButtonSize", 0);

        UIManager.put("Panel.background", bgCanvas());
        UIManager.put("Table.background", bgSurface());
        UIManager.put("Table.gridColor", borderSubtle());
        UIManager.put("Table.selectionBackground", dark ? new Color(0x13, 0x4E, 0x4A) : new Color(0xCC, 0xFB, 0xF1));
        UIManager.put("Table.selectionForeground", textPrimary());
        UIManager.put("TitlePane.background", bgSidebar());
        UIManager.put("TitlePane.foreground", textPrimary());
        UIManager.put("TitlePane.unifiedBackground", true);
    }

    // ---- Surface & Typography Tokens ----
    public static Color bgCanvas()       { return dark ? new Color(0x0B, 0x0F, 0x19) : new Color(0xF8, 0xFA, 0xFC); }
    public static Color bgSidebar()      { return dark ? new Color(0x0E, 0x14, 0x22) : new Color(0xF1, 0xF5, 0xF9); }
    public static Color bgSurface()      { return dark ? new Color(0x11, 0x18, 0x27) : Color.WHITE; }
    public static Color bgSubtleWell()   { return dark ? new Color(0x0D, 0x13, 0x20) : new Color(0xF8, 0xFA, 0xFC); }
    public static Color bgHover()        { return dark ? new Color(0x1E, 0x29, 0x3B) : new Color(0xE2, 0xE8, 0xF0); }
    public static Color bgTerminal()     { return new Color(0x09, 0x0D, 0x16); }
    public static Color fgTerminal()     { return new Color(0xE2, 0xE8, 0xF0); }
    public static Color borderSubtle()   { return dark ? new Color(0x1F, 0x29, 0x37) : new Color(0xE2, 0xE8, 0xF0); }
    public static Color textPrimary()    { return dark ? new Color(0xF8, 0xFA, 0xFC) : new Color(0x0F, 0x17, 0x2A); }
    public static Color textSecondary()  { return dark ? new Color(0x94, 0xA3, 0xB8) : new Color(0x47, 0x55, 0x69); }
    public static Color accent()         { return dark ? new Color(0x14, 0xB8, 0xA6) : new Color(0x0F, 0x76, 0x6E); }
    /** Primary filled button fill preserving WCAG AA (5.3:1) contrast against white text & white icons in both themes. */
    public static Color accentButtonBg() { return new Color(0x0F, 0x76, 0x6E); }
    public static Color accentSoftBg()   { return dark ? new Color(0x0F, 0x76, 0x6E, 60) : new Color(0xCC, 0xFB, 0xF1); }

    // ---- Semantic Status Tokens ----
    public static Color passBg()  { return dark ? new Color(0x06, 0x4E, 0x3B) : new Color(0xDC, 0xFC, 0xE7); }
    public static Color passFg()  { return dark ? new Color(0x34, 0xD3, 0x99) : new Color(0x15, 0x80, 0x3D); }
    public static Color warnBg()  { return dark ? new Color(0x45, 0x1A, 0x03) : new Color(0xFE, 0xF3, 0xC7); }
    public static Color warnFg()  { return dark ? new Color(0xFB, 0xBF, 0x24) : new Color(0xB4, 0x53, 0x09); }
    public static Color failBg()  { return dark ? new Color(0x45, 0x0A, 0x0A) : new Color(0xFE, 0xE2, 0xE2); }
    public static Color failFg()  { return dark ? new Color(0xF8, 0x71, 0x71) : new Color(0xB9, 0x1C, 0x1C); }
    public static Color errorBg() { return dark ? new Color(0x1E, 0x29, 0x3B) : new Color(0xE2, 0xE8, 0xF0); }
    public static Color errorFg() { return dark ? new Color(0xCB, 0xD5, 0xE1) : new Color(0x33, 0x41, 0x55); }

    public static Color statusBg(CheckResult r) {
        return switch (r) {
            case CheckResult.Success _        -> passBg();
            case CheckResult.Warning _        -> warnBg();
            case CheckResult.Failure _        -> failBg();
            case CheckResult.ExecutionError _ -> errorBg();
        };
    }

    public static Color statusFg(CheckResult r) {
        return switch (r) {
            case CheckResult.Success _        -> passFg();
            case CheckResult.Warning _        -> warnFg();
            case CheckResult.Failure _        -> failFg();
            case CheckResult.ExecutionError _ -> errorFg();
        };
    }

    public static Color riskAccent(RiskLevel risk) {
        return switch (risk) {
            case EXCELLENT -> dark ? new Color(0x10, 0xB9, 0x81) : new Color(0x05, 0x96, 0x69);
            case MODERATE  -> dark ? new Color(0xF5, 0x9E, 0x0B) : new Color(0xD9, 0x77, 0x06);
            case HIGH_RISK -> dark ? new Color(0xF9, 0x73, 0x16) : new Color(0xEA, 0x58, 0x0C);
            case CRITICAL  -> dark ? new Color(0xEF, 0x44, 0x44) : new Color(0xDC, 0x26, 0x26);
        };
    }

    public static Font uiFont(float size, int style) {
        Font base = UIManager.getFont("Label.font");
        return (base != null ? base : new Font(Font.SANS_SERIF, Font.PLAIN, 13)).deriveFont(style, size);
    }

    public static Font monoFont(float size) {
        return new Font(Font.MONOSPACED, Font.PLAIN, Math.round(size));
    }

    public static Icon adaptiveIcon(String resourcePath, int width, int height) {
        try {
            FlatSVGIcon icon = new FlatSVGIcon(resourcePath, width, height);
            icon.setColorFilter(new FlatSVGIcon.ColorFilter(c -> SVG_DARK_STROKE.equals(c) ? textSecondary() : c));
            return icon;
        } catch (Exception e) {
            return null;
        }
    }

    /**
     * Navigation rail SVG icon whose stroke tracks the host button's foreground color
     * (accent teal when active, secondary slate when inactive) across Light and Dark themes.
     */
    public static Icon navIcon(String resourcePath, int width, int height) {
        try {
            FlatSVGIcon icon = new FlatSVGIcon(resourcePath, width, height);
            icon.setColorFilter(new FlatSVGIcon.ColorFilter((comp, c) -> {
                if (SVG_DARK_STROKE.equals(c) || SVG_TEAL_STROKE.equals(c)) {
                    return (comp != null && comp.getForeground() != null) ? comp.getForeground() : textSecondary();
                }
                return c;
            }));
            return icon;
        } catch (Exception e) {
            return null;
        }
    }

    public static Icon rawIcon(String resourcePath, int width, int height) {
        try {
            return new FlatSVGIcon(resourcePath, width, height);
        } catch (Exception e) {
            return null;
        }
    }
}
