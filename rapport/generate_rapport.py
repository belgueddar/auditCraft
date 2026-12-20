#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Générateur du Rapport Académique de Projet (Semestre 5 — S5)
Université Chouaib Doukkali — El Jadida
Projet : AuditCraft v2.1.0 (CIS Controls v8 & Directives DGSSI)
"""

from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
HTML_PATH = OUT_DIR / "rapport_auditcraft_s5.html"

CSS = r"""
@page {
  size: A4 portrait;
  margin: 22mm 17mm 21mm 17mm;
  @top-left {
    content: "Université Chouaib Doukkali — Rapport de Projet S5";
    font-family: 'Lato', 'Liberation Sans', sans-serif;
    font-size: 7.8pt;
    font-weight: 600;
    color: #64748b;
    border-bottom: 0.6pt solid #cbd5e1;
    padding-bottom: 4pt;
    margin-bottom: 6pt;
  }
  @top-right {
    content: "AuditCraft v2.1.0 — CIS Controls v8 & DGSSI";
    font-family: 'Lato', 'Liberation Sans', sans-serif;
    font-size: 7.8pt;
    font-weight: 600;
    color: #0f766e;
    border-bottom: 0.6pt solid #cbd5e1;
    padding-bottom: 4pt;
    margin-bottom: 6pt;
  }
  @bottom-left {
    content: "Monim BELGUEDDAR  ·  Département d'Informatique (2026–2027)";
    font-family: 'Lato', 'Liberation Sans', sans-serif;
    font-size: 7.8pt;
    color: #64748b;
    border-top: 0.6pt solid #cbd5e1;
    padding-top: 4pt;
    margin-top: 6pt;
  }
  @bottom-right {
    content: "Page " counter(page) " sur " counter(pages);
    font-family: 'Lato', 'Liberation Sans', sans-serif;
    font-size: 7.8pt;
    font-weight: 700;
    color: #1e293b;
    border-top: 0.6pt solid #cbd5e1;
    padding-top: 4pt;
    margin-top: 6pt;
  }
}

@page cover {
  margin: 0;
  @top-left { content: none; border: none; }
  @top-right { content: none; border: none; }
  @bottom-left { content: none; border: none; }
  @bottom-right { content: none; border: none; }
}

* {
  box-sizing: border-box;
}

html {
  font-family: 'TeX Gyre Pagella', 'Liberation Serif', Georgia, serif;
  font-size: 9.85pt;
  line-height: 1.46;
  color: #1e293b;
}

body {
  margin: 0;
  padding: 0;
}

/* ==================== COVER PAGE ==================== */
.cover-page {
  page: cover;
  width: 210mm;
  height: 297mm;
  position: relative;
  background: #ffffff;
  page-break-after: always;
  overflow: hidden;
  font-family: 'Lato', 'Liberation Sans', sans-serif;
}

.cover-top-band {
  background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 58%, #0f766e 100%);
  color: #ffffff;
  padding: 13mm 18mm 11mm 18mm;
  border-bottom: 4pt solid #14b8a6;
}

.cover-ministry {
  text-align: center;
  font-size: 8.4pt;
  letter-spacing: 1.1pt;
  text-transform: uppercase;
  color: #cbd5e1;
  line-height: 1.45;
  font-weight: 600;
}

.cover-univ-row {
  display: table;
  width: 100%;
  margin-top: 6mm;
}

.cover-univ-cell {
  display: table-cell;
  vertical-align: middle;
}

.cover-univ-center {
  text-align: center;
}

.cover-univ-name {
  font-size: 16.5pt;
  font-weight: 900;
  letter-spacing: 0.8pt;
  text-transform: uppercase;
  color: #ffffff;
  margin: 0;
}

.cover-faculty {
  font-size: 10.2pt;
  font-weight: 600;
  color: #99f6e4;
  margin-top: 2mm;
  letter-spacing: 0.4pt;
}

.cover-body {
  padding: 12mm 20mm 10mm 20mm;
  text-align: center;
}

.cover-badge {
  display: inline-block;
  background: #f0fdfa;
  color: #0f766e;
  border: 1pt solid #99f6e4;
  border-radius: 20pt;
  padding: 4pt 16pt;
  font-size: 9.2pt;
  font-weight: 800;
  letter-spacing: 1.2pt;
  text-transform: uppercase;
  margin-bottom: 7mm;
}

.cover-logo-box {
  margin: 2mm auto 6mm auto;
  text-align: center;
}

.cover-logo-box img {
  width: 22mm;
  height: 22mm;
  border-radius: 5mm;
  border: 1pt solid #cbd5e1;
}

.cover-title-box {
  background: #f8fafc;
  border-top: 2.5pt solid #0f172a;
  border-bottom: 2.5pt solid #0d9488;
  padding: 8mm 9mm;
  margin: 0 auto 7mm auto;
  border-radius: 3pt;
}

.cover-project-tag {
  font-size: 9pt;
  font-weight: 800;
  color: #0d9488;
  text-transform: uppercase;
  letter-spacing: 1.5pt;
  margin-bottom: 2.5mm;
}

.cover-main-title {
  font-family: 'Lato', 'Liberation Sans', sans-serif;
  font-size: 18.5pt;
  font-weight: 900;
  color: #0f172a;
  line-height: 1.25;
  margin: 0 0 4mm 0;
}

.cover-subtitle {
  font-family: 'TeX Gyre Pagella', Georgia, serif;
  font-size: 10.6pt;
  font-style: italic;
  color: #334155;
  line-height: 1.45;
  margin: 0;
}

.cover-tech-pills {
  margin: 5mm 0 8mm 0;
}

.tech-pill {
  display: inline-block;
  background: #0f172a;
  color: #f8fafc;
  font-size: 7.8pt;
  font-weight: 700;
  padding: 3pt 8.5pt;
  border-radius: 3pt;
  margin: 1.5pt 2pt;
  letter-spacing: 0.3pt;
}

.tech-pill.teal {
  background: #0f766e;
}

.tech-pill.blue {
  background: #1e3a8a;
}

.cover-meta-grid {
  display: table;
  width: 100%;
  margin-top: 4mm;
  border-collapse: separate;
  border-spacing: 5mm 0;
}

.cover-meta-card {
  display: table-cell;
  width: 50%;
  background: #ffffff;
  border: 1pt solid #cbd5e1;
  border-left: 3.5pt solid #0f766e;
  border-radius: 4pt;
  padding: 5mm 6mm;
  text-align: left;
  vertical-align: top;
}

.cover-meta-card.navy {
  border-left-color: #1e3a8a;
}

.meta-label {
  font-size: 7.8pt;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.9pt;
  color: #64748b;
  margin-bottom: 2mm;
}

.meta-name {
  font-size: 11.5pt;
  font-weight: 800;
  color: #0f172a;
  margin-bottom: 1mm;
}

.meta-detail {
  font-size: 8.6pt;
  color: #475569;
  line-height: 1.4;
}

.cover-footer-band {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: #0f172a;
  color: #e2e8f0;
  padding: 4.5mm 18mm;
  font-size: 8.6pt;
  font-weight: 700;
  letter-spacing: 0.6pt;
  display: table;
  width: 100%;
  border-top: 2.5pt solid #0d9488;
}

.cover-footer-left {
  display: table-cell;
  text-align: left;
}

.cover-footer-right {
  display: table-cell;
  text-align: right;
  color: #5eead4;
}

/* ==================== HEADINGS & STRUCTURE ==================== */
.page-break {
  page-break-before: always;
}

.chapter-header {
  page-break-before: always;
  margin-top: 0;
  margin-bottom: 5.5mm;
  padding-bottom: 3mm;
  border-bottom: 2pt solid #0f172a;
  break-inside: avoid;
  break-after: avoid;
}

.chapter-header.no-break {
  page-break-before: auto;
}

.chapter-kicker {
  font-family: 'Lato', 'Liberation Sans', sans-serif;
  font-size: 8.5pt;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 1.4pt;
  color: #0d9488;
  margin-bottom: 1.5mm;
}

h1.chapter-title {
  font-family: 'Lato', 'Liberation Sans', sans-serif;
  font-size: 16.5pt;
  font-weight: 900;
  color: #0f172a;
  margin: 0;
  line-height: 1.22;
  break-after: avoid;
}

h2 {
  font-family: 'Lato', 'Liberation Sans', sans-serif;
  font-size: 12.2pt;
  font-weight: 800;
  color: #1e3a8a;
  margin-top: 6mm;
  margin-bottom: 2.5mm;
  padding-left: 3mm;
  border-left: 3pt solid #0d9488;
  line-height: 1.28;
  break-after: avoid;
}

h3 {
  font-family: 'Lato', 'Liberation Sans', sans-serif;
  font-size: 10.6pt;
  font-weight: 800;
  color: #0f172a;
  margin-top: 4.5mm;
  margin-bottom: 2mm;
  break-after: avoid;
}

p {
  margin: 0 0 2.4mm 0;
  text-align: justify;
  hyphens: auto;
}

ul, ol {
  margin: 1.2mm 0 2.6mm 0;
  padding-left: 5.5mm;
}

li {
  margin-bottom: 1.05mm;
  text-align: justify;
}

strong {
  color: #0f172a;
}

code {
  font-family: 'Fira Code', 'DejaVu Sans Mono', monospace;
  font-size: 8.2pt;
  background: #f1f5f9;
  color: #0f172a;
  padding: 0.8pt 3.2pt;
  border-radius: 2.5pt;
  border: 0.4pt solid #e2e8f0;
}

/* ==================== TOC ==================== */
.toc-list {
  list-style: none;
  padding: 0;
  margin: 2mm 0 0 0;
  font-family: 'Lato', 'Liberation Sans', sans-serif;
}

.toc-item {
  margin-bottom: 1.05mm;
}

.toc-item.level-1 {
  margin-top: 2.0mm;
  font-weight: 800;
  font-size: 9.4pt;
  color: #0f172a;
  border-bottom: 0.5pt dotted #cbd5e1;
  padding-bottom: 0.7mm;
}

.toc-item.level-2 {
  padding-left: 5mm;
  font-weight: 500;
  font-size: 8.65pt;
  color: #334155;
}

.toc-link {
  text-decoration: none;
  color: inherit;
  display: block;
  position: relative;
  padding-right: 12mm;
}

.toc-link::after {
  content: target-counter(attr(href), page);
  position: absolute;
  right: 0;
  top: 0;
  font-weight: 700;
  color: #0f766e;
}

/* ==================== CALLOUTS & CARDS ==================== */
.callout {
  background: #f8fafc;
  border: 0.8pt solid #cbd5e1;
  border-left: 3.5pt solid #0d9488;
  border-radius: 3.5pt;
  padding: 2.4mm 4mm;
  margin: 2.2mm 0;
  break-inside: avoid;
}

.callout.blue {
  background: #eff6ff;
  border-color: #bfdbfe;
  border-left-color: #1e3a8a;
}

.callout.amber {
  background: #fffbeb;
  border-color: #fde68a;
  border-left-color: #d97706;
}

.callout-title {
  font-family: 'Lato', 'Liberation Sans', sans-serif;
  font-size: 9.2pt;
  font-weight: 800;
  color: #0f172a;
  margin-bottom: 1.4mm;
  text-transform: uppercase;
  letter-spacing: 0.4pt;
}

.kpi-grid {
  display: table;
  width: 100%;
  border-collapse: separate;
  border-spacing: 3mm 0;
  margin: 4mm 0;
  break-inside: avoid;
}

.kpi-card {
  display: table-cell;
  width: 25%;
  background: #f8fafc;
  border: 0.8pt solid #cbd5e1;
  border-top: 2.5pt solid #0d9488;
  border-radius: 3.5pt;
  padding: 3mm 3.5mm;
  text-align: center;
  font-family: 'Lato', 'Liberation Sans', sans-serif;
}

.kpi-card.navy {
  border-top-color: #1e3a8a;
}

.kpi-val {
  font-size: 14.5pt;
  font-weight: 900;
  color: #0f172a;
  line-height: 1.15;
}

.kpi-lbl {
  font-size: 7.6pt;
  font-weight: 700;
  text-transform: uppercase;
  color: #64748b;
  margin-top: 1mm;
  letter-spacing: 0.3pt;
}

/* ==================== TABLES ==================== */
table.data-table {
  width: 100%;
  border-collapse: collapse;
  margin: 3.5mm 0 4.5mm 0;
  font-family: 'Lato', 'Liberation Sans', sans-serif;
  font-size: 8.1pt;
}

table.data-table thead {
  display: table-header-group;
}

table.data-table tr {
  break-inside: avoid;
}

table.data-table th {
  background: #0f172a;
  color: #ffffff;
  font-weight: 700;
  text-align: left;
  padding: 2.2mm 2.4mm;
  border: 0.5pt solid #0f172a;
  font-size: 7.8pt;
  letter-spacing: 0.2pt;
}

table.data-table td {
  padding: 1.9mm 2.4mm;
  border: 0.5pt solid #cbd5e1;
  vertical-align: top;
  line-height: 1.35;
  color: #1e293b;
}

table.data-table tbody tr:nth-child(even) {
  background: #f8fafc;
}

table.compact-table td, table.compact-table th {
  padding: 1.45mm 2mm;
  font-size: 7.5pt;
}

.badge {
  display: inline-block;
  padding: 1pt 4.5pt;
  border-radius: 2.5pt;
  font-family: 'Lato', 'Liberation Sans', sans-serif;
  font-size: 7pt;
  font-weight: 800;
  letter-spacing: 0.2pt;
}

.badge-pass { background: #dcfce7; color: #166534; }
.badge-warn { background: #fef3c7; color: #92400e; }
.badge-fail { background: #fee2e2; color: #991b1b; }
.badge-priv { background: #e0e7ff; color: #1e3a8a; }
.badge-std  { background: #f1f5f9; color: #475569; }

/* ==================== CODE LISTINGS ==================== */
.code-block {
  background: #f8fafc;
  border: 0.8pt solid #cbd5e1;
  border-left: 3pt solid #1e3a8a;
  border-radius: 3pt;
  margin: 3mm 0 4mm 0;
  break-inside: avoid;
}

.code-header {
  background: #e2e8f0;
  color: #0f172a;
  font-family: 'Lato', 'Liberation Sans', sans-serif;
  font-size: 7.6pt;
  font-weight: 800;
  padding: 1.4mm 3mm;
  border-bottom: 0.6pt solid #cbd5e1;
}

pre {
  margin: 0;
  padding: 2.6mm 3.2mm;
  font-family: 'Fira Code', 'DejaVu Sans Mono', monospace;
  font-size: 7.4pt;
  line-height: 1.42;
  color: #0f172a;
  white-space: pre-wrap;
  word-wrap: break-word;
}

/* ==================== FIGURES & FORMULAS ==================== */
.figure-box {
  margin: 4mm 0 5mm 0;
  padding: 3mm;
  background: #ffffff;
  border: 0.8pt solid #cbd5e1;
  border-radius: 4pt;
  text-align: center;
  break-inside: avoid;
}

.figure-box img {
  max-width: 100%;
  height: auto;
  border: 0.5pt solid #e2e8f0;
  border-radius: 2.5pt;
}

.figure-caption {
  font-family: 'Lato', 'Liberation Sans', sans-serif;
  font-size: 8.2pt;
  color: #475569;
  margin-top: 2.2mm;
  text-align: center;
  line-height: 1.35;
}

.figure-caption strong {
  color: #0f172a;
}

.formula-box {
  background: #f8fafc;
  border: 0.8pt solid #cbd5e1;
  border-radius: 3.5pt;
  padding: 3mm 5mm;
  margin: 3mm 0;
  text-align: center;
  font-family: 'TeX Gyre Pagella', Georgia, serif;
  font-size: 10.4pt;
  break-inside: avoid;
}
"""

SVG_ARCH = r"""
<svg viewBox="0 0 760 365" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Lato','Liberation Sans',sans-serif;">
  <defs>
    <marker id="arrTeal" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 Z" fill="#0d9488"/>
    </marker>
    <marker id="arrNavy" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 Z" fill="#1e3a8a"/>
    </marker>
  </defs>

  <!-- Background frame -->
  <rect x="2" y="2" width="756" height="361" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>

  <!-- TIER 1: Web Workbench -->
  <rect x="18" y="16" width="215" height="108" rx="6" fill="#eff6ff" stroke="#1e3a8a" stroke-width="1.5"/>
  <rect x="18" y="16" width="215" height="24" rx="6" fill="#1e3a8a"/>
  <text x="125" y="32" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="800">1. Atelier Web (auditcraft.dev)</text>
  <text x="30" y="56" fill="#0f172a" font-size="9" font-weight="700">React 19 + TypeScript + Vite</text>
  <text x="30" y="72" fill="#334155" font-size="8.3">• Simulateur GUI &amp; Scénarios SOC</text>
  <text x="30" y="86" fill="#334155" font-size="8.3">• Simulateur 4-octets Little-Endian</text>
  <text x="30" y="100" fill="#334155" font-size="8.3">• Bundler PKZIP client (107 fichiers)</text>
  <text x="30" y="114" fill="#0f766e" font-size="8" font-weight="700">Exports : MV3 ZIP &amp; Full Source ZIP</text>

  <!-- TIER 2: Chrome MV3 Extension -->
  <rect x="268" y="16" width="474" height="108" rx="6" fill="#f0fdfa" stroke="#0d9488" stroke-width="1.5"/>
  <rect x="268" y="16" width="474" height="24" rx="6" fill="#0f766e"/>
  <text x="505" y="32" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="800">2. Extension Compagnon Chrome Manifest V3</text>

  <rect x="282" y="48" width="142" height="66" rx="4" fill="#ffffff" stroke="#99f6e4"/>
  <text x="353" y="63" text-anchor="middle" fill="#0f172a" font-size="8.8" font-weight="800">Popup &amp; Side Panel</text>
  <text x="290" y="78" fill="#334155" font-size="7.8">• Tableau de bord bilingue</text>
  <text x="290" y="91" fill="#334155" font-size="7.8">• Score temps réel &amp; R01–R15</text>
  <text x="290" y="104" fill="#334155" font-size="7.8">• Consentement IA explicite</text>

  <rect x="434" y="48" width="148" height="66" rx="4" fill="#ffffff" stroke="#99f6e4"/>
  <text x="508" y="63" text-anchor="middle" fill="#0f172a" font-size="8.8" font-weight="800">Service Worker ESM</text>
  <text x="442" y="78" fill="#334155" font-size="7.8">• Audit chrome.management</text>
  <text x="442" y="91" fill="#334155" font-size="7.8">• Pont sendNativeMessage</text>
  <text x="442" y="104" fill="#334155" font-size="7.8">• Révocation &lt;all_urls&gt; auto</text>

  <rect x="592" y="48" width="136" height="66" rx="4" fill="#ffffff" stroke="#99f6e4"/>
  <text x="660" y="63" text-anchor="middle" fill="#0f172a" font-size="8.8" font-weight="800">Gouvernance &amp; GPO</text>
  <text x="600" y="78" fill="#334155" font-size="7.8">• managed_schema.json</text>
  <text x="600" y="91" fill="#334155" font-size="7.8">• Verrouillage origine HTTP(S)</text>
  <text x="600" y="104" fill="#334155" font-size="7.8">• Expiration session 15 min</text>

  <!-- Arrow Web -> MV3 -->
  <line x1="233" y1="70" x2="264" y2="70" stroke="#1e3a8a" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#arrNavy)"/>

  <!-- IPC Bus Bar -->
  <rect x="18" y="140" width="724" height="28" rx="5" fill="#0f172a"/>
  <text x="380" y="158" text-anchor="middle" fill="#5eead4" font-size="9.2" font-weight="800">
    CANAL IPC CHROME NATIVE MESSAGING  —  En-tête Binaire 4 Octets Little-Endian (uint32) + Trame JSON UTF-8 (Max 1 Mio)
  </text>

  <!-- Arrows MV3 <-> IPC <-> Hosts -->
  <line x1="410" y1="124" x2="410" y2="138" stroke="#0d9488" stroke-width="2" marker-end="url(#arrTeal)"/>
  <line x1="635" y1="124" x2="635" y2="138" stroke="#0d9488" stroke-width="2" marker-end="url(#arrTeal)"/>
  <line x1="260" y1="168" x2="260" y2="186" stroke="#0d9488" stroke-width="2" marker-end="url(#arrTeal)"/>
  <line x1="635" y1="168" x2="635" y2="186" stroke="#0d9488" stroke-width="2" marker-end="url(#arrTeal)"/>

  <!-- TIER 3: Java 25 LTS Engine -->
  <rect x="18" y="188" width="495" height="160" rx="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
  <rect x="18" y="188" width="495" height="25" rx="6" fill="#0f172a"/>
  <text x="265" y="205" text-anchor="middle" fill="#ffffff" font-size="9.8" font-weight="800">
    3. Moteur Endpoint Java 25 LTS — ma.ormvaa.cyberaudit.host
  </text>

  <rect x="30" y="222" width="148" height="72" rx="4" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="104" y="237" text-anchor="middle" fill="#1e3a8a" font-size="8.6" font-weight="800">Orchestrateur Loom</text>
  <text x="38" y="251" fill="#334155" font-size="7.7">• Virtual Threads (JDK 25)</text>
  <text x="38" y="264" fill="#334155" font-size="7.7">• Sémaphore (Win:4 / Lin:8)</text>
  <text x="38" y="277" fill="#334155" font-size="7.7">• Sealed CheckResult</text>
  <text x="38" y="289" fill="#0f766e" font-size="7.5" font-weight="700">• Évaluation Fail-Closed</text>

  <rect x="188" y="222" width="154" height="72" rx="4" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="265" y="237" text-anchor="middle" fill="#1e3a8a" font-size="8.6" font-weight="800">Catalogues Sécurité</text>
  <text x="196" y="251" fill="#334155" font-size="7.7">• 15 Règles CIS v8 / DGSSI</text>
  <text x="196" y="264" fill="#334155" font-size="7.7">• 20 Commandes (Allowlist)</text>
  <text x="196" y="277" fill="#334155" font-size="7.7">• Audit Disque Navigateurs</text>
  <text x="196" y="289" fill="#0f766e" font-size="7.5" font-weight="700">• Zéro interpolation shell</text>

  <rect x="352" y="222" width="149" height="72" rx="4" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="426" y="237" text-anchor="middle" fill="#1e3a8a" font-size="8.6" font-weight="800">Interfaces &amp; Rapports</text>
  <text x="360" y="251" fill="#334155" font-size="7.7">• GUI Swing + FlatLaf 3.8</text>
  <text x="360" y="264" fill="#334155" font-size="7.7">• CLI Headless (--scan)</text>
  <text x="360" y="277" fill="#334155" font-size="7.7">• HTML5 CSP / JSON / SARIF</text>
  <text x="360" y="289" fill="#0f766e" font-size="7.5" font-weight="700">• Sceau intégrité SHA-256</text>

  <!-- OS / FFM bar inside Java box -->
  <rect x="30" y="302" width="471" height="36" rx="4" fill="#eff6ff" stroke="#93c5fd"/>
  <text x="265" y="317" text-anchor="middle" fill="#1e3a8a" font-size="8.4" font-weight="800">
    Télémétrie Matérielle API FFM (oshi-core-ffm 7.9.0) &amp; Sondes Système Multiplateformes
  </text>
  <text x="265" y="331" text-anchor="middle" fill="#334155" font-size="7.6">
    Windows 10/11 (PowerShell CLM-safe, CIM/WMI, BitLocker, DeviceGuard)  |  Linux (nftables, PAM, LUKS2, AppArmor/SELinux, systemd)
  </text>

  <!-- TIER 4: Python Decision Host -->
  <rect x="527" y="188" width="215" height="160" rx="6" fill="#ffffff" stroke="#0f766e" stroke-width="1.6"/>
  <rect x="527" y="188" width="215" height="25" rx="6" fill="#0f766e"/>
  <text x="634" y="205" text-anchor="middle" fill="#ffffff" font-size="9.3" font-weight="800">
    4. Hôte IA Python 3 Zero-Dep
  </text>
  <text x="539" y="228" fill="#0f172a" font-size="8.2" font-weight="800">ma.ormvaa.cyberaudit.decision</text>
  <text x="539" y="244" fill="#334155" font-size="7.8">• Bibliothèque standard Python 3</text>
  <text x="539" y="258" fill="#334155" font-size="7.8">• Clé API chiffrée DPAPI / chmod 600</text>
  <text x="539" y="272" fill="#334155" font-size="7.8">• Compression RAM &lt;= 500 Kio</text>
  <text x="539" y="286" fill="#334155" font-size="7.8">• Censure Regex Secrets / CB / PII</text>
  <text x="539" y="300" fill="#334155" font-size="7.8">• Anti-Prompt Injection visuel</text>
  <rect x="539" y="310" width="191" height="28" rx="4" fill="#f0fdfa" stroke="#5eead4"/>
  <text x="634" y="328" text-anchor="middle" fill="#0f766e" font-size="8.2" font-weight="800">
    API REST Gemini 3.5 Flash-Lite
  </text>
</svg>
"""

SVG_WEIGHTS = r"""
<svg viewBox="0 0 760 235" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Lato','Liberation Sans',sans-serif;">
  <rect x="2" y="2" width="756" height="231" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="24" y="25" fill="#0f172a" font-size="10.2" font-weight="800">Pondération des 6 Domaines CIS v8 / DGSSI (Total = 100 pts)</text>

  <!-- Bars (max 26% -> 260px scale * 10 = 260px) -->
  <text x="24" y="52" fill="#1e293b" font-size="8.5" font-weight="700">Réseau &amp; Périmètre (R03, R08, R09, R14)</text>
  <rect x="255" y="41" width="234" height="14" rx="3" fill="#1e3a8a"/>
  <text x="497" y="52" fill="#0f172a" font-size="8.5" font-weight="800">26 pts (26%)</text>

  <text x="24" y="78" fill="#1e293b" font-size="8.5" font-weight="700">Identité &amp; Accès (R01, R05, R07, R13)</text>
  <rect x="255" y="67" width="225" height="14" rx="3" fill="#0f766e"/>
  <text x="488" y="78" fill="#0f172a" font-size="8.5" font-weight="800">25 pts (25%)</text>

  <text x="24" y="104" fill="#1e293b" font-size="8.5" font-weight="700">Protection des Données (R02, R10)</text>
  <rect x="255" y="93" width="135" height="14" rx="3" fill="#0d9488"/>
  <text x="398" y="104" fill="#0f172a" font-size="8.5" font-weight="800">15 pts (15%)</text>

  <text x="24" y="130" fill="#1e293b" font-size="8.5" font-weight="700">Durcissement Poste &amp; Noyau (R04, R11)</text>
  <rect x="255" y="119" width="135" height="14" rx="3" fill="#2563eb"/>
  <text x="398" y="130" fill="#0f172a" font-size="8.5" font-weight="800">15 pts (15%)</text>

  <text x="24" y="156" fill="#1e293b" font-size="8.5" font-weight="700">Correctifs &amp; Applications (R06, R15)</text>
  <rect x="255" y="145" width="117" height="14" rx="3" fill="#14b8a6"/>
  <text x="380" y="156" fill="#0f172a" font-size="8.5" font-weight="800">13 pts (13%)</text>

  <text x="24" y="182" fill="#1e293b" font-size="8.5" font-weight="700">Journalisation &amp; Supervision (R12)</text>
  <rect x="255" y="171" width="54" height="14" rx="3" fill="#475569"/>
  <text x="317" y="182" fill="#0f172a" font-size="8.5" font-weight="800">6 pts (6%)</text>

  <!-- Right Card: RiskLevel thresholds -->
  <rect x="555" y="36" width="185" height="156" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="647" y="54" text-anchor="middle" fill="#0f172a" font-size="9" font-weight="800">Seuils SOC (RiskLevel)</text>

  <rect x="567" y="64" width="161" height="24" rx="3" fill="#dcfce7" stroke="#86efac"/>
  <text x="647" y="80" text-anchor="middle" fill="#166534" font-size="8.2" font-weight="800">EXCELLENT : 85 – 100</text>

  <rect x="567" y="94" width="161" height="24" rx="3" fill="#fef9c3" stroke="#fde047"/>
  <text x="647" y="110" text-anchor="middle" fill="#854d0e" font-size="8.2" font-weight="800">MODERATE : 65 – 84</text>

  <rect x="567" y="124" width="161" height="24" rx="3" fill="#ffedd5" stroke="#fdba74"/>
  <text x="647" y="140" text-anchor="middle" fill="#9a3412" font-size="8.2" font-weight="800">HIGH_RISK : 40 – 64</text>

  <rect x="567" y="154" width="161" height="24" rx="3" fill="#fee2e2" stroke="#fca5a5"/>
  <text x="647" y="170" text-anchor="middle" fill="#991b1b" font-size="8.2" font-weight="800">CRITICAL : 0 – 39</text>

  <!-- Bottom note -->
  <text x="24" y="214" fill="#475569" font-size="8">
    Politique Fail-Closed : PASS = 100% du poids (w)   |   WARN = 50% du poids (0.5 × w)   |   FAIL = 0 pt   |   EXECUTION_ERROR = 0 pt
  </text>
</svg>
"""

SVG_PROTOCOL = r"""
<svg viewBox="0 0 760 225" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Lato','Liberation Sans',sans-serif;">
  <defs>
    <marker id="arrP" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 Z" fill="#0f766e"/>
    </marker>
  </defs>
  <rect x="2" y="2" width="756" height="221" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>

  <!-- Binary Frame Diagram at Top -->
  <text x="22" y="23" fill="#0f172a" font-size="9.5" font-weight="800">Structure d'une Trame Binaire Chrome Native Messaging (stdin / stdout)</text>
  <rect x="22" y="32" width="190" height="36" rx="4" fill="#1e3a8a"/>
  <text x="117" y="48" text-anchor="middle" fill="#ffffff" font-size="8.5" font-weight="800">En-tête Longueur : 4 Octets</text>
  <text x="117" y="61" text-anchor="middle" fill="#93c5fd" font-size="7.6">uint32 Little-Endian [B0 B1 B2 B3]</text>

  <rect x="214" y="32" width="524" height="36" rx="4" fill="#0f766e"/>
  <text x="476" y="48" text-anchor="middle" fill="#ffffff" font-size="8.5" font-weight="800">Charge Utile JSON Encodée UTF-8 (Longueur N &lt;= 1 048 576 octets / 1 Mio)</text>
  <text x="476" y="61" text-anchor="middle" fill="#99f6e4" font-size="7.6">Ex : {"action":"RUN_AUDIT","locale":"fr"}  →  Réponse signée SHA-256 avec troncature adaptative</text>

  <!-- Sequence Flow -->
  <rect x="22" y="88" width="195" height="118" rx="5" fill="#ffffff" stroke="#94a3b8"/>
  <text x="119" y="106" text-anchor="middle" fill="#0f172a" font-size="9" font-weight="800">Service Worker Chrome MV3</text>
  <text x="32" y="124" fill="#334155" font-size="7.8">1. Vérifie politique &amp; origine</text>
  <text x="32" y="140" fill="#334155" font-size="7.8">2. chrome.runtime.sendNativeMessage</text>
  <text x="32" y="156" fill="#334155" font-size="7.8">3. Déduplique frame SHA-256 (IA)</text>
  <text x="32" y="172" fill="#334155" font-size="7.8">4. Met à jour Side Panel UI</text>
  <text x="32" y="188" fill="#0f766e" font-size="7.6" font-weight="700">5. Révoque &lt;all_urls&gt; à la fermeture</text>

  <rect x="282" y="88" width="210" height="118" rx="5" fill="#ffffff" stroke="#1e3a8a"/>
  <text x="387" y="106" text-anchor="middle" fill="#1e3a8a" font-size="9" font-weight="800">Hôte Java 25 (NativeMessagingHost)</text>
  <text x="292" y="124" fill="#334155" font-size="7.8">• System.setOut(System.err) dès main()</text>
  <text x="292" y="140" fill="#334155" font-size="7.8">• Actions : PING, RUN_AUDIT, CMD_xx</text>
  <text x="292" y="156" fill="#334155" font-size="7.8">• Troncature paliers : 8192 → 0 chars</text>
  <text x="292" y="172" fill="#334155" font-size="7.8">• Recalcul déterministe SHA-256</text>
  <text x="292" y="188" fill="#1e3a8a" font-size="7.6" font-weight="700">• Zéro corruption binaire stdout</text>

  <rect x="552" y="88" width="186" height="118" rx="5" fill="#ffffff" stroke="#0f766e"/>
  <text x="645" y="106" text-anchor="middle" fill="#0f766e" font-size="9" font-weight="800">Hôte Python 3 Gemini IA</text>
  <text x="562" y="124" fill="#334155" font-size="7.8">• Déchiffre clé API via DPAPI</text>
  <text x="562" y="140" fill="#334155" font-size="7.8">• Valide MIME &amp; taille &lt;= 500 Kio</text>
  <text x="562" y="156" fill="#334155" font-size="7.8">• Schéma JSON strict sans redirection</text>
  <text x="562" y="172" fill="#334155" font-size="7.8">• Masque tokens / CB / emails</text>
  <text x="562" y="188" fill="#0f766e" font-size="7.6" font-weight="700">• Zéro stockage disque</text>

  <line x1="217" y1="132" x2="278" y2="132" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arrP)"/>
  <line x1="282" y1="162" x2="221" y2="162" stroke="#0f766e" stroke-width="1.8" marker-end="url(#arrP)"/>
  <line x1="492" y1="147" x2="548" y2="147" stroke="#0f766e" stroke-width="1.4" stroke-dasharray="4,3" marker-end="url(#arrP)"/>
</svg>
"""

SVG_CICD = r"""
<svg viewBox="0 0 760 135" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Lato','Liberation Sans',sans-serif;">
  <defs>
    <marker id="arrC" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 Z" fill="#1e3a8a"/>
    </marker>
  </defs>
  <rect x="2" y="2" width="756" height="131" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="20" y="23" fill="#0f172a" font-size="9.5" font-weight="800">Pipeline DevSecOps Multi-OS (.github/workflows/ci.yml &amp; release.yml)</text>

  <rect x="16" y="38" width="132" height="78" rx="5" fill="#ffffff" stroke="#1e3a8a" stroke-width="1.3"/>
  <text x="82" y="56" text-anchor="middle" fill="#1e3a8a" font-size="8.4" font-weight="800">1. Build &amp; Tests</text>
  <text x="82" y="71" text-anchor="middle" fill="#334155" font-size="7.5">JDK 25 + Maven</text>
  <text x="82" y="84" text-anchor="middle" fill="#334155" font-size="7.5">71 JUnit 6 + 16 Py</text>
  <text x="82" y="97" text-anchor="middle" fill="#334155" font-size="7.5">16 Vitest + Lint TS</text>

  <line x1="148" y1="77" x2="164" y2="77" stroke="#1e3a8a" stroke-width="1.6" marker-end="url(#arrC)"/>

  <rect x="168" y="38" width="136" height="78" rx="5" fill="#ffffff" stroke="#0f766e" stroke-width="1.3"/>
  <text x="236" y="56" text-anchor="middle" fill="#0f766e" font-size="8.4" font-weight="800">2. SBOM &amp; Audit CVE</text>
  <text x="236" y="71" text-anchor="middle" fill="#334155" font-size="7.5">CycloneDX 1.6 JSON</text>
  <text x="236" y="84" text-anchor="middle" fill="#334155" font-size="7.5">Requête API OSV.dev</text>
  <text x="236" y="97" text-anchor="middle" fill="#334155" font-size="7.5">Échec si CVE active</text>

  <line x1="304" y1="77" x2="320" y2="77" stroke="#1e3a8a" stroke-width="1.6" marker-end="url(#arrC)"/>

  <rect x="324" y="38" width="136" height="78" rx="5" fill="#ffffff" stroke="#1e3a8a" stroke-width="1.3"/>
  <text x="392" y="56" text-anchor="middle" fill="#1e3a8a" font-size="8.4" font-weight="800">3. Images Natives</text>
  <text x="392" y="71" text-anchor="middle" fill="#334155" font-size="7.5">jlink + jpackage</text>
  <text x="392" y="84" text-anchor="middle" fill="#334155" font-size="7.5">Windows .exe / .msi</text>
  <text x="392" y="97" text-anchor="middle" fill="#334155" font-size="7.5">Linux .deb / .rpm</text>

  <line x1="460" y1="77" x2="476" y2="77" stroke="#1e3a8a" stroke-width="1.6" marker-end="url(#arrC)"/>

  <rect x="480" y="38" width="126" height="78" rx="5" fill="#ffffff" stroke="#0f766e" stroke-width="1.3"/>
  <text x="543" y="56" text-anchor="middle" fill="#0f766e" font-size="8.4" font-weight="800">4. Smoke Tests IPC</text>
  <text x="543" y="71" text-anchor="middle" fill="#334155" font-size="7.5">--scan json/html/sarif</text>
  <text x="543" y="84" text-anchor="middle" fill="#334155" font-size="7.5">Test binaire PING/PONG</text>
  <text x="543" y="97" text-anchor="middle" fill="#334155" font-size="7.5">AST PowerShell Parser</text>

  <line x1="606" y1="77" x2="622" y2="77" stroke="#1e3a8a" stroke-width="1.6" marker-end="url(#arrC)"/>

  <rect x="626" y="38" width="118" height="78" rx="5" fill="#0f172a"/>
  <text x="685" y="56" text-anchor="middle" fill="#5eead4" font-size="8.4" font-weight="800">5. Signature &amp; SLSA</text>
  <text x="685" y="71" text-anchor="middle" fill="#e2e8f0" font-size="7.5">Authenticode PFX</text>
  <text x="685" y="84" text-anchor="middle" fill="#e2e8f0" font-size="7.5">SHA256SUMS + GPG</text>
  <text x="685" y="97" text-anchor="middle" fill="#e2e8f0" font-size="7.5">Provenance SLSA</text>
</svg>
"""

HTML_BODY = rf"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8" />
  <title>Rapport de Projet S5 — AuditCraft v2.1.0 — Université Chouaib Doukkali</title>
  <style>{CSS}</style>
</head>
<body>

<!-- ==================== PAGE DE GARDE ==================== -->
<section class="cover-page">
  <div class="cover-top-band">
    <div class="cover-ministry">
      Royaume du Maroc<br/>
      Ministère de l'Enseignement Supérieur, de la Recherche Scientifique et de l'Innovation
    </div>
    <div class="cover-univ-row">
      <div class="cover-univ-cell cover-univ-center">
        <h1 class="cover-univ-name">Université Chouaib Doukkali — El Jadida</h1>
        <div class="cover-faculty">Département d'Informatique &nbsp;·&nbsp; Filière Informatique &nbsp;·&nbsp; Semestre 5 (S5)</div>
      </div>
    </div>
  </div>

  <div class="cover-body">
    <div class="cover-badge">Rapport de Projet Académique — Semestre 5</div>

    <div class="cover-logo-box">
      <img src="assets/app-icon.png" alt="Logo AuditCraft" />
    </div>

    <div class="cover-title-box">
      <div class="cover-project-tag">Projet de Cybersécurité &amp; Génie Logiciel — AuditCraft v2.1.0</div>
      <div class="cover-main-title">
        Conception et Réalisation d'une Suite Multiplateforme d'Audit de Cyber-Hygiène et de Surface d'Attaque des Postes Clients
      </div>
      <p class="cover-subtitle">
        Alignement normatif avec les référentiels CIS Controls v8 et les Directives Nationales de la DGSSI (Maroc) : Moteur Java 25 LTS à Threads Virtuels &amp; API FFM, Extension Chrome Manifest V3, Hôte Décisionnel IA Zero-Trust et Atelier Web React 19
      </p>
    </div>

    <div class="cover-tech-pills">
      <span class="tech-pill">Java 25 LTS (Project Loom &amp; FFM)</span>
      <span class="tech-pill teal">CIS Controls v8 &amp; DGSSI</span>
      <span class="tech-pill blue">Chrome Manifest V3 &amp; Native Messaging</span>
      <span class="tech-pill">Python 3 Zero-Trust Gemini Host</span>
      <span class="tech-pill teal">React 19 + TypeScript</span>
      <span class="tech-pill blue">OASIS SARIF 2.1 &amp; CycloneDX SBOM</span>
    </div>

    <div class="cover-meta-grid">
      <div class="cover-meta-card">
        <div class="meta-label">Réalisé et présenté par</div>
        <div class="meta-name">Monim BELGUEDDAR</div>
        <div class="meta-detail">
          Étudiant en Semestre 5 (S5)<br/>
          Université Chouaib Doukkali — El Jadida<br/>
          Contact : mounimbelgueddar5@gmail.com
        </div>
      </div>
      <div class="cover-meta-card navy">
        <div class="meta-label">Encadrement pédagogique</div>
        <div class="meta-name">Monsieur le Professeur du Module</div>
        <div class="meta-detail">
          Département d'Informatique<br/>
          Université Chouaib Doukkali — El Jadida<br/>
          Évaluation de Projet — Semestre 5
        </div>
      </div>
    </div>
  </div>

  <div class="cover-footer-band">
    <div class="cover-footer-left">UNIVERSITÉ CHOUAIB DOUKKALI — EL JADIDA</div>
    <div class="cover-footer-right">ANNÉE UNIVERSITAIRE 2026 – 2027</div>
  </div>
</section>

<!-- ==================== REMERCIEMENTS & RÉSUMÉ ==================== -->
<div class="chapter-header no-break">
  <div class="chapter-kicker">Avant-Propos &amp; Synthèse</div>
  <h1 class="chapter-title">Remerciements, Résumé et Table des Sigles</h1>
</div>

<h2>Remerciements</h2>
<p>
  Au terme de ce travail réalisé dans le cadre du <strong>Semestre 5 (S5)</strong> à l'<strong>Université Chouaib Doukkali d'El Jadida</strong>, je tiens à exprimer ma profonde gratitude à <strong>Monsieur le Professeur responsable du module</strong> pour la qualité de son enseignement, sa rigueur scientifique et ses orientations méthodologiques précieuses qui ont guidé la conception et l'aboutissement de ce projet.
</p>
<p>
  Mes remerciements s'adressent également à l'ensemble du corps professoral et administratif du <strong>Département d'Informatique de l'Université Chouaib Doukkali</strong> pour la richesse de la formation dispensée tout au long de notre cursus universitaire, nous permettant de conjuguer génie logiciel moderne, architecture des systèmes d'exploitation et cybersécurité appliquée.
</p>

<h2>Résumé</h2>
<p>
  L'expansion du travail hybride et la sophistication croissante des compromissions visant les postes utilisateurs (<em>endpoints</em>) imposent aux organisations publiques et privées une vérification continue de leur posture de sécurité. Au Maroc, la <strong>Direction Générale de la Sécurité des Systèmes d'Information (DGSSI)</strong> édicte, à travers la Directive Nationale de la Sécurité des Systèmes d'Information (DNSSI) et la loi n° 05-20, des exigences strictes de durcissement système, complétées à l'échelle internationale par le référentiel <strong>CIS Controls v8</strong>. Toutefois, les solutions d'audit existantes souffrent fréquemment d'une dépendance mono-plateforme, d'un angle mort vis-à-vis de la surface d'attaque des extensions de navigateurs modernes ou de risques d'injection liés à l'exécution de scripts shell non maîtrisés.
</p>
<p>
  Ce rapport présente la conception, l'architecture et la réalisation d'<strong>AuditCraft v2.1.0</strong>, une suite logicielle multiplateforme (Windows 10/11 et distributions GNU/Linux) d'audit de cyber-hygiène et d'inspection de surface d'attaque. Le cœur du système repose sur un moteur écrit en <strong>Java 25 LTS</strong> exploitant les <strong>Threads Virtuels (Project Loom)</strong> pour évaluer en parallèle 15 règles pondérées sur 100 points selon une logique stricte à fermeture sécurisée (<em>Fail-Closed</em>), l'API <strong>Foreign Function &amp; Memory (FFM)</strong> via <code>oshi-core-ffm</code> pour la télémétrie matérielle sans code JNI fragile, ainsi qu'un catalogue fermé de 20 commandes système sur liste blanche. L'écosystème intègre en outre une extension compagnon <strong>Chrome Manifest V3</strong> communiquant via le protocole binaire <em>Chrome Native Messaging</em> (4 octets Little-Endian), un hôte décisionnel visuel opt-in en <strong>Python 3 sans dépendance externe</strong> interfacé avec <em>Gemini 3.5 Flash-Lite</em> sous contraintes Zero-Trust (chiffrement Windows DPAPI, censure regex anti-fuite de secrets/PII, verrouillage d'origine), et un atelier web d'ingénierie en <strong>React 19 / TypeScript</strong>. L'ensemble totalise plus de <strong>21 680 lignes de code</strong> validées par <strong>103 tests automatisés</strong> et un pipeline DevSecOps générant une nomenclature <strong>CycloneDX SBOM</strong> vérifiée contre la base de vulnérabilités OSV.
</p>
<p>
  <strong>Mots-clés :</strong> Cybersécurité, Audit de conformité, CIS Controls v8, DGSSI, Java 25 LTS, Threads Virtuels, API FFM, Chrome Manifest V3, Native Messaging, Zero-Trust, SARIF 2.1.0, DevSecOps.
</p>

<h2>Abstract</h2>
<p>
  <em>Endpoint misconfigurations and risky browser extensions remain primary entry vectors for enterprise breaches. This Semester 5 project report presents <strong>AuditCraft v2.1.0</strong>, a cross-platform endpoint cyber-hygiene and attack-surface auditing suite engineered for Windows 10/11 and Linux, aligned with <strong>CIS Controls v8</strong> and Morocco's <strong>DGSSI (DNSSI)</strong> directives. Built upon <strong>Java 25 LTS</strong>, AuditCraft leverages Virtual Threads (Project Loom), Sealed Types, Foreign Function &amp; Memory (FFM) hardware telemetry, a fail-closed 15-rule compliance engine, and a zero-shell-interpolation 20-command diagnostic hub. It pairs with a <strong>Chrome Manifest V3</strong> companion extension over 4-byte little-endian Native Messaging, a zero-dependency Python 3 visual security advisor backed by DPAPI credential protection and PII redaction, and a <strong>React 19 + TypeScript</strong> release workbench.</em>
</p>

<h2>Liste des Sigles et Abréviations</h2>
<table class="data-table compact-table">
  <thead>
    <tr>
      <th style="width:18%;">Sigle</th>
      <th style="width:82%;">Signification et Définition Technique</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>CIS</strong></td><td><em>Center for Internet Security</em> — Organisme éditeur du référentiel international CIS Controls v8.</td></tr>
    <tr><td><strong>CLM / WDAC</strong></td><td><em>Constrained Language Mode / Windows Defender Application Control</em> — Mode PowerShell restreint en environnement durci.</td></tr>
    <tr><td><strong>DGSSI / DNSSI</strong></td><td>Direction Générale de la Sécurité des Systèmes d'Information (Maroc) / Directive Nationale de la SSI.</td></tr>
    <tr><td><strong>DPAPI</strong></td><td><em>Windows Data Protection API</em> — API cryptographique Windows liée au contexte utilisateur (<code>CryptProtectData</code>).</td></tr>
    <tr><td><strong>EDR / MAC</strong></td><td><em>Endpoint Detection &amp; Response / Mandatory Access Control</em> (AppArmor, SELinux).</td></tr>
    <tr><td><strong>FFM</strong></td><td><em>Foreign Function &amp; Memory API</em> (JDK 25, JEP 454) — Successeur mémoire-sûr de JNI pour l'accès natif OS.</td></tr>
    <tr><td><strong>HVCI / VBS</strong></td><td><em>Hypervisor-Protected Code Integrity / Virtualization-Based Security</em> — Isolation mémoire par hyperviseur Windows.</td></tr>
    <tr><td><strong>MV3</strong></td><td><em>Chrome Extension Manifest Version 3</em> — Architecture moderne d'extensions Chromium à base de Service Workers.</td></tr>
    <tr><td><strong>SARIF / SBOM</strong></td><td><em>Static Analysis Results Interchange Format</em> (OASIS 2.1.0) / <em>Software Bill of Materials</em> (CycloneDX 1.6).</td></tr>
  </tbody>
</table>

<!-- ==================== TABLE DES MATIÈRES ==================== -->
<div class="chapter-header">
  <div class="chapter-kicker">Sommaire Exécutif</div>
  <h1 class="chapter-title">Table des Matières</h1>
</div>

<ul class="toc-list">
  <li class="toc-item level-1"><a class="toc-link" href="#intro">Introduction Générale</a></li>

  <li class="toc-item level-1"><a class="toc-link" href="#chap1">Chapitre 1 — Contexte Réglementaire, Analyse des Besoins et Spécifications</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c1-s1">1.1 Cadre normatif : CIS Controls v8 et Directives Nationales de la DGSSI (Maroc)</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c1-s2">1.2 Étude critique de l'existant et positionnement d'AuditCraft</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c1-s3">1.3 Spécifications fonctionnelles détaillées</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c1-s4">1.4 Exigences non fonctionnelles et invariants de sécurité</a></li>

  <li class="toc-item level-1"><a class="toc-link" href="#chap2">Chapitre 2 — Architecture Globale et Conception du Moteur Java 25 LTS</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c2-s1">2.1 Architecture modulaire 4-tiers</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c2-s2">2.2 Modélisation du domaine : Records immuables et types scellés (Fail-Closed)</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c2-s3">2.3 Parallélisme massif maîtrisé via les Threads Virtuels (Project Loom)</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c2-s4">2.4 Télémétrie matérielle sans JNI via l'API FFM et empreinte SHA-256</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c2-s5">2.5 Modèle mathématique de scoring pondéré et classification SOC</a></li>

  <li class="toc-item level-1"><a class="toc-link" href="#chap3">Chapitre 3 — Catalogue des 15 Règles CIS/DGSSI et Hub Diagnostic Sécurisé</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c3-s1">3.1 Matrice complète des 15 contrôles de sécurité (R01 à R15)</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c3-s2">3.2 Durcissements avancés d'ingénierie introduits dans la version v2.1.0</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c3-s3">3.3 Inspection forensique sur disque des extensions navigateur (R15)</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c3-s4">3.4 Hub des 20 commandes système sur liste blanche stricte (Zéro CWE-78)</a></li>

  <li class="toc-item level-1"><a class="toc-link" href="#chap4">Chapitre 4 — Pont Binaire Chrome MV3, Hôte IA Zero-Trust et Atelier React 19</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c4-s1">4.1 Protocole binaire Chrome Native Messaging (4 octets Little-Endian)</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c4-s2">4.2 Extension compagnon Chrome Manifest V3 et gouvernance d'entreprise</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c4-s3">4.3 Hôte décisionnel visuel Python 3 &amp; Gemini sous architecture Zero-Trust</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c4-s4">4.4 Atelier Web React 19, simulateur protocolaire et empaqueteur PKZIP</a></li>

  <li class="toc-item level-1"><a class="toc-link" href="#chap5">Chapitre 5 — Réalisation, Interfaces, Validation Automatisée et DevSecOps</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c5-s1">5.1 Démonstration des interfaces graphiques réalisées</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c5-s2">5.2 Génération de rapports signés : HTML5 anti-XSS, JSON SIEM et SARIF 2.1.0</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c5-s3">5.3 Métriques du code source et campagne de 103 tests automatisés</a></li>
  <li class="toc-item level-2"><a class="toc-link" href="#c5-s4">5.4 Chaîne CI/CD multi-OS, SBOM CycloneDX, scan OSV et installeurs natifs</a></li>

  <li class="toc-item level-1"><a class="toc-link" href="#conclusion">Conclusion Générale et Perspectives</a></li>
  <li class="toc-item level-1"><a class="toc-link" href="#biblio">Références Normatives et Bibliographiques</a></li>
</ul>

<div class="kpi-grid" style="margin-top:4.5mm;">
  <div class="kpi-card">
    <div class="kpi-val">21 683</div>
    <div class="kpi-lbl">Lignes de Code &amp; Tests</div>
  </div>
  <div class="kpi-card navy">
    <div class="kpi-val">15 / 20</div>
    <div class="kpi-lbl">Règles CIS-DGSSI / Sondes OS</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-val">103</div>
    <div class="kpi-lbl">Tests Unitaires Automatisés</div>
  </div>
  <div class="kpi-card navy">
    <div class="kpi-val">&lt; 500 ms</div>
    <div class="kpi-lbl">Durée Moyenne Scan Loom</div>
  </div>
</div>

<!-- ==================== INTRODUCTION GÉNÉRALE ==================== -->
<div id="intro" class="chapter-header">
  <div class="chapter-kicker">Problématique &amp; Démarche</div>
  <h1 class="chapter-title">Introduction Générale</h1>
</div>

<p>
  Dans l'architecture contemporaine des systèmes d'information, le poste de travail final — qu'il s'agisse d'une station d'administration Windows 11, d'un ordinateur portable bureautique ou d'un serveur/poste de développement GNU/Linux — demeure la cible privilégiée des attaquants lors des phases d'accès initial, d'élévation de privilèges et de mouvement latéral. Une politique de pare-feu local permissive induite par l'installation de conteneurs Docker, une règle <code>NOPASSWD</code> oubliée dans <code>/etc/sudoers</code>, un chiffrement disque BitLocker/LUKS suspendu, ou encore une extension de navigateur non vérifiée disposant de la permission <code>&lt;all_urls&gt;</code> suffisent à compromettre l'intégrité d'un réseau d'entreprise ou d'un établissement public.
</p>

<p>
  Au Royaume du Maroc, la prise en compte de ce risque structurel s'est traduite par l'adoption de la <strong>Loi n° 05-20 relative à la cybersécurité</strong> et par la publication des directives techniques de la <strong>Direction Générale de la Sécurité des Systèmes d'Information (DGSSI)</strong>, notamment la Directive Nationale de la Sécurité des Systèmes d'Information (DNSSI). Ces textes imposent aux administrations, organismes publics (à l'image des Offices Régionaux de Mise en Valeur Agricole, d'où l'espace de nommage applicatif <code>ma.ormvaa.cyberaudit</code> retenu comme cas d'étude concret) et opérateurs d'importance vitale de procéder à des audits réguliers de configuration et de maintien en condition de sécurité (MCS) de leur parc informatique.
</p>

<div class="callout blue">
  <div class="callout-title">Problématique Scientifique et Technique</div>
  <p style="margin-bottom:0;">
    Comment concevoir un outil d'audit de cyber-hygiène <strong>unifié, rapide, vérifiable et intrinsèquement sûr</strong>, capable d'inspecter de manière homogène les systèmes Windows 10/11 et Linux tout en couvrant la surface d'attaque moderne du navigateur web, sans jamais exposer le poste audité à des injections de commandes, à des fuites de données sensibles ni à des faux positifs de conformité en cas d'échec de sonde ?
  </p>
</div>

<p>
  Pour répondre à cette problématique dans le cadre de notre projet de <strong>Semestre 5 à l'Université Chouaib Doukkali</strong>, nous avons conçu et développé <strong>AuditCraft v2.1.0</strong>. Contrairement aux scripts d'audit ad hoc difficiles à maintenir, AuditCraft adopte une ingénierie logicielle industrielle structurée autour de quatre composants complémentaires :
</p>
<ol>
  <li><strong>Un moteur d'audit natif multiplateforme en Java 25 LTS</strong> (<code>ormvaa-cyber-audit</code>), tirant parti des <em>Threads Virtuels</em> (Project Loom), de l'API <em>Foreign Function &amp; Memory</em> (FFM), d'une interface graphique moderne Swing/FlatLaf 3.8 bilingue (FR/EN) et d'un mode CLI headless exportant aux formats HTML5, JSON et OASIS SARIF 2.1.0.</li>
  <li><strong>Une extension compagnon Chrome Manifest V3</strong> permettant aux analystes SOC et administrateurs d'interroger l'état de conformité du poste directement depuis le panneau latéral du navigateur via le protocole binaire <em>Chrome Native Messaging</em>.</li>
  <li><strong>Un hôte décisionnel visuel en Python 3 sans dépendance externe</strong>, optionnel et strictement soumis au consentement de l'utilisateur, analysant l'onglet actif via <em>Gemini 3.5 Flash-Lite</em> avec chiffrement local DPAPI et filtrage automatique des secrets et données personnelles.</li>
  <li><strong>Un atelier web d'ingénierie en React 19 et TypeScript</strong> (<code>auditcraft.dev</code>) simulant le protocole binaire 4 octets Little-Endian, les scénarios d'audit et l'assemblage d'archives ZIP de distribution côté client.</li>
</ol>

<p>
  Le présent rapport s'articule autour de cinq chapitres. Le <strong>Chapitre 1</strong> expose le contexte normatif (CIS Controls v8, DGSSI), l'étude de l'existant et les spécifications. Le <strong>Chapitre 2</strong> détaille l'architecture 4-tiers et le modèle mathématique de scoring <em>Fail-Closed</em> sous Java 25. Le <strong>Chapitre 3</strong> présente la matrice des 15 règles d'audit et le hub des 20 commandes sur liste blanche. Le <strong>Chapitre 4</strong> analyse le pont binaire Chrome MV3, l'hôte décisionnel IA Zero-Trust et l'atelier React 19. Enfin, le <strong>Chapitre 5</strong> illustre les réalisations graphiques, la campagne de 103 tests unitaires et la chaîne DevSecOps CI/CD.
</p>

<!-- ==================== CHAPITRE 1 ==================== -->
<div id="chap1" class="chapter-header">
  <div class="chapter-kicker">Chapitre 01</div>
  <h1 class="chapter-title">Contexte Réglementaire, Analyse des Besoins et Spécifications</h1>
</div>

<h2 id="c1-s1">1.1 Cadre normatif : CIS Controls v8 et Directives Nationales de la DGSSI (Maroc)</h2>
<p>
  L'évaluation objective de la sécurité d'un poste client ne peut reposer sur des critères arbitraires ; elle doit s'appuyer sur des référentiels reconnus permettant à un Responsable de la Sécurité des Systèmes d'Information (RSSI) de justifier ses indicateurs de conformité lors d'un audit interne ou réglementaire. AuditCraft établit une double cartographie systématique entre :
</p>
<ul>
  <li><strong>Le référentiel international CIS Controls v8 (Implementation Groups IG1 &amp; IG2) :</strong> structuré autour de 18 contrôles prioritaires fondés sur l'observation empirique des cyberattaques réelles (gestion des privilèges administrateurs CIS 5.4, protection cryptographique des données au repos CIS 3.6, configuration sécurisée des pare-feu hôtes CIS 4.4, défense contre les maliciels CIS 10.1, gestion continue des correctifs CIS 7.1/7.3, journalisation d'audit CIS 8.2/8.5 et sécurité des navigateurs CIS 9.1/9.5).</li>
  <li><strong>Les Directives Nationales de la DGSSI (Maroc — DNSSI) :</strong> corpus réglementaire national structurant la gouvernance et l'hygiène technique des entités publiques marocaines autour du contrôle d'accès (<code>DGSSI-DNSSI-IAM</code>), de la protection cryptographique des supports (<code>DGSSI-DNSSI-DAT</code>), du cloisonnement réseau (<code>DGSSI-DNSSI-NET</code>), du durcissement des terminaux (<code>DGSSI-DNSSI-END</code>), de la gestion des correctifs sous SLA strict (<code>DGSSI-DNSSI-PAT</code>) et de la traçabilité des événements de sécurité (<code>DGSSI-DNSSI-LOG</code>).</li>
</ul>

<h2 id="c1-s2">1.2 Étude critique de l'existant et positionnement d'AuditCraft</h2>
<p>
  Avant d'arrêter l'architecture d'AuditCraft, nous avons étudié les principaux outils open source et institutionnels d'audit de configuration des postes clients afin d'identifier leurs forces et leurs limites opérationnelles dans un parc mixte Windows / Linux :
</p>

<table class="data-table">
  <thead>
    <tr>
      <th style="width:20%;">Solution</th>
      <th style="width:18%;">Plateformes</th>
      <th style="width:30%;">Points Forts</th>
      <th style="width:32%;">Limites Identifiées</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Lynis (CISOfy)</strong></td>
      <td>Linux, macOS, Unix (Pas de Windows)</td>
      <td>Script shell léger, très riche sur l'audit noyau et PAM Unix.</td>
      <td>Absence totale de support Windows 10/11 ; pas d'interface graphique native ni d'audit des extensions Chrome/Firefox.</td>
    </tr>
    <tr>
      <td><strong>OpenSCAP / SCAP Workbench</strong></td>
      <td>Principalement RHEL/Linux, Windows partiel</td>
      <td>Standardisé NIST (OVAL / XCCDF), profils ANSSI/CIS détaillés.</td>
      <td>Déploiement lourd, définitions XML complexes, absence de pont navigateur Manifest V3 et pas d'export SARIF léger.</td>
    </tr>
    <tr>
      <td><strong>Microsoft SCT / Policy Analyzer</strong></td>
      <td>Windows uniquement</td>
      <td>Référence officielle GPO Microsoft et baselines Active Directory.</td>
      <td>Inopérant sous Linux ; orienté comparaison de GPO hors-ligne plutôt qu'inspection télémétrique temps réel et multi-OS.</td>
    </tr>
    <tr>
      <td><strong>AuditCraft v2.1.0 (Notre Projet)</strong></td>
      <td><strong>Windows 10/11 &amp; Linux (Debian, RHEL, Arch)</strong></td>
      <td><strong>Moteur unique Java 25 (Loom/FFM), mapping natif CIS v8 + DGSSI, audit extensions MV3, exports HTML5/JSON/SARIF.</strong></td>
      <td>Ciblé sur l'audit et l'aide à la remédiation supervisée (pas d'application destructive automatique sans validation humaine).</td>
    </tr>
  </tbody>
</table>

<h2 id="c1-s3">1.3 Spécifications fonctionnelles détaillées</h2>
<p>
  L'analyse des besoins auprès des profils cibles (auditeur sécurité, administrateur système, analyste SOC et enseignant-chercheur en cybersécurité) a conduit à définir six blocs fonctionnels majeurs :
</p>
<ol>
  <li><strong>Audit parallèle automatisé (15 contrôles CIS/DGSSI) :</strong> exécution simultanée des 15 sondes système, mesure du temps d'exécution individuel en millisecondes, calcul d'un score global sur 100, collecte des preuves techniques brutes et proposition de commandes de remédiation adaptées à l'OS détecté.</li>
  <li><strong>Modes de simulation pédagogique et dérogation auditeur (Manual Override) :</strong> disponibilité de trois profils simulés (<em>Poste Durci Zero-Trust</em>, <em>Poste Partiellement Durci</em>, <em>Poste Compromis</em>) et possibilité pour un auditeur d'appliquer un forçage manuel motivé (ex. <em>« Pare-feu périmétrique compensatoire vérifié »</em>) qui marque explicitement le rapport comme simulé et recalcule son empreinte SHA-256.</li>
  <li><strong>Hub Diagnostic de 20 commandes système :</strong> exécution unitaire ou en rafale parallèle (<em>Loom Burst</em>) de 20 commandes d'inspection (<code>CMD_01</code> à <code>CMD_20</code>) avec détection automatique d'indicateurs d'anomalies critiques.</li>
  <li><strong>Triple mode d'exécution du binaire Java :</strong> interface graphique de bureau HiDPI (thèmes Clair/Sombre, bascule instantanée Français/Anglais, palette de commandes <code>Ctrl+K</code>), mode ligne de commande headless (<code>--scan --format json|html|sarif</code>) pour tâches planifiées/SIEM, et démon hôte <em>Chrome Native Messaging</em>.</li>
  <li><strong>Supervision depuis Chrome Manifest V3 &amp; Assistant Visuel IA Opt-in :</strong> panneau latéral Chrome affichant la posture du poste, l'inventaire des extensions navigateur et un moniteur visuel optionnel de l'onglet actif pour détecter l'exposition accidentelle de clés API, secrets <code>.env</code> ou numéros de cartes bancaires à l'écran.</li>
  <li><strong>Atelier Web de Release &amp; Simulation Protocolaire :</strong> application web React 19 permettant de tester l'encodage binaire Native Messaging, d'explorer l'intégralité du code source et de générer des paquets ZIP prêts au déploiement.</li>
</ol>

<h2 id="c1-s4">1.4 Exigences non fonctionnelles et invariants de sécurité</h2>
<p>
  Parce qu'un logiciel d'audit s'exécute fréquemment avec des privilèges élevés (<code>Administrateur</code> sous Windows ou <code>root</code> via <code>sudo</code> sous Linux), AuditCraft s'impose quatre invariants de sécurité non négociables :
</p>
<ul>
  <li><strong>Invariant 1 — Évaluation à fermeture sécurisée (<em>Fail-Closed</em>) :</strong> toute erreur d'exécution, dépassement de délai (<em>timeout</em>), binaire absent ou privilège insuffisant produit un état <code>EXECUTION_ERROR</code> crédité de <strong>0 point</strong>. Un dysfonctionnement technique ne peut jamais gonfler artificiellement un score de conformité.</li>
  <li><strong>Invariant 2 — Absence totale d'interpolation Shell :</strong> aucune entrée utilisateur ou réseau n'est concaténée dans un interpréteur <code>cmd.exe /c</code> ou <code>/bin/sh -c</code>. Les processus externes sont instanciés via <code>ProcessBuilder(List&lt;String&gt;)</code> à partir d'un catalogue immuable compilé en dur.</li>
  <li><strong>Invariant 3 — Pureté du flux binaire <code>stdout</code> :</strong> en mode Native Messaging, la sortie standard transporte exclusivement des trames préfixées sur 4 octets. Dès la première instruction de <code>Main.main()</code>, <code>System.out</code> est redirigé vers <code>System.err</code> et Logback écrit uniquement sur <code>stderr</code> et dans un répertoire journal privé (permissions POSIX <code>0700</code>, rejet des liens symboliques).</li>
  <li><strong>Invariant 4 — Confidentialité par conception (<em>Privacy-by-Design</em>) :</strong> aucune capture d'écran du moniteur IA n'est écrite sur disque ; les clés API Gemini sont protégées par DPAPI sous Windows ou permissions strictes <code>0600</code> sous Linux, et un filtre d'expressions régulières censure tout secret avant affichage.</li>
</ul>

<!-- ==================== CHAPITRE 2 ==================== -->
<div id="chap2" class="chapter-header">
  <div class="chapter-kicker">Chapitre 02</div>
  <h1 class="chapter-title">Architecture Globale et Conception du Moteur Java 25 LTS</h1>
</div>

<h2 id="c2-s1">2.1 Architecture modulaire 4-tiers</h2>
<p>
  L'architecture logicielle d'AuditCraft v2.1.0 sépare rigoureusement les responsabilités entre la présentation web/navigateur, le transport IPC binaire, l'inspection système bas niveau et le conseil visuel IA. La <strong>Figure 2.1</strong> synthétise les quatre tiers du système et leurs flux d'interaction.
</p>

<div class="figure-box">
  {SVG_ARCH}
  <div class="figure-caption">
    <strong>Figure 2.1 :</strong> Architecture globale 4-tiers de la suite AuditCraft v2.1.0 et bus IPC binaire Chrome Native Messaging.
  </div>
</div>

<p>
  Au sein du moteur Java (package racine <code>ma.ormvaa.cyberaudit</code>), le découpage interne respecte une architecture en couches stricte réduisant le couplage et facilitant l'injection de doublures de test (<em>mocks</em>) :
</p>
<ul>
  <li><code>model/</code> (17 classes et records) : objets valeurs immuables (<code>AuditReport</code>, <code>EndpointProfile</code>, <code>AuditRuleDefinition</code>, <code>CheckResult</code>, <code>RiskLevel</code>, <code>BrowserExtensionFinding</code>).</li>
  <li><code>probe/</code> (5 classes) : couche d'abstraction système autour de l'interface <code>OsProbeExecutor</code> et son implémentation durcie <code>DefaultOsProbeExecutor</code> (gestion des timeouts, troncature mémoire des flux, résolution de contexte <code>LinuxUserContext</code> sous <code>sudo</code>).</li>
  <li><code>service/</code> (9 services métiers) : catalogues immuables (<code>AuditRuleCatalog</code>, <code>OsCommandCatalog</code>), moteur d'évaluation (<code>AuditEvaluatorService</code>), scanner concurrent (<code>ParallelAuditScannerService</code>), audit navigateur (<code>BrowserExtensionAuditService</code>), télémétrie FFM (<code>EndpointTelemetryService</code>) et génération documentaire signée (<code>AuditReportGeneratorService</code>).</li>
  <li><code>nativehost/</code> (3 classes) : serveur IPC binaire <code>NativeMessagingHost</code> et enveloppes JSON typées.</li>
  <li><code>ui/</code> &amp; <code>i18n/</code> (10 classes) : tableau de bord Swing HiDPI basé sur <em>FlatLaf 3.8</em>, jauge annulaire vectorielle <code>ComplianceRingGauge</code>, palette modale <code>CommandPaletteDialog</code> et gestionnaire bilingue à chaud <code>I18n</code>.</li>
</ul>

<h2 id="c2-s2">2.2 Modélisation du domaine : Records immuables et types scellés (Fail-Closed)</h2>
<p>
  Le choix de <strong>Java 25 LTS</strong> permet d'exploiter pleinement la programmation orientée données (<em>Data-Oriented Programming</em>) introduite par les <code>record</code>, les interfaces scellées (<code>sealed interface</code>) et le <em>Pattern Matching for switch</em> avec variables anonymes (<code>_</code>). La hiérarchie <code>CheckResult</code> garantit par construction à la compilation que l'évaluation d'une règle ne peut produire que quatre états exhaustifs, dont seuls deux octroient des points :
</p>

<div class="code-block">
  <div class="code-header">Extrait — ma/ormvaa/cyberaudit/model/CheckResult.java (Java 25 LTS — Types Scellés &amp; Fail-Closed)</div>
  <pre>public sealed interface CheckResult
        permits CheckResult.Success, CheckResult.Warning,
                CheckResult.Failure, CheckResult.ExecutionError {{

    String message();
    String technicalEvidence();

    default double scoreContribution(int weight) {{
        return switch (this) {{
            case Success _ -&gt; weight;
            case Warning _ -&gt; weight * 0.5;
            case Failure _, ExecutionError _ -&gt; 0.0; // Invariant Fail-Closed
        }};
    }}

    record Success(String message, String technicalEvidence) implements CheckResult {{}}
    record Warning(String message, String technicalEvidence, String remediationHint) implements CheckResult {{}}
    record Failure(String message, String technicalEvidence, String remediation) implements CheckResult {{}}
    record ExecutionError(String errorCode, String message, String technicalEvidence, String remediation)
            implements CheckResult {{}}
}}</pre>
</div>

<p>
  Parallèlement, la désérialisation JSON via <strong>Jackson 2.23.1</strong> est centralisée dans <code>JsonSupport</code> avec désactivation explicite du polymorphisme arbitraire (<code>DefaultTyping</code> désactivé), éliminant toute surface d'exploitation par gadgets de désérialisation et intégrant les correctifs de sécurité de fin 2026.
</p>

<h2 id="c2-s3">2.3 Parallélisme massif maîtrisé via les Threads Virtuels (Project Loom)</h2>
<p>
  L'exécution séquentielle de 15 sondes système (interrogations PowerShell/CIM sous Windows, lecture de règles <code>nftables</code>, simulation <code>apt-get</code> ou parcours JSON de profils navigateurs) prendrait plusieurs secondes sur un poste standard et bloquerait le thread graphique EDT (<em>Event Dispatch Thread</em>). Dans <code>ParallelAuditScannerService</code>, AuditCraft crée un exécuteur de <strong>Threads Virtuels</strong> (<code>Executors.newVirtualThreadPerTaskExecutor()</code>) couplé à un sémaphore équitable (<code>Semaphore(maxParallel, true)</code>) :
</p>
<ul>
  <li>Sous <strong>Linux</strong>, le plafond de concurrence simultanée est fixé à <strong>8 sondes parallèles</strong>, les appels aux utilitaires natifs POSIX et à <code>/proc</code> ayant une empreinte mémoire très faible.</li>
  <li>Sous <strong>Windows 10/11</strong>, le sémaphore régule l'exécution à <strong>4 sondes parallèles</strong> afin d'éviter la saturation CPU/mémoire provoquée par le démarrage simultané de quinze instances du runtime PowerShell / WMI CIM.</li>
</ul>
<p>
  À la complétion de chaque règle, un événement immuable <code>ScanProgressEvent</code> est diffusé aux observateurs UI via une liste thread-safe <code>CopyOnWriteArrayList</code>, alimentant la barre de progression temps réel sans contention de verrous. En pratique, un audit complet des 15 règles s'achève en <strong>420 à 550 ms</strong> sous Linux.
</p>

<h2 id="c2-s4">2.4 Télémétrie matérielle sans JNI via l'API FFM et empreinte SHA-256</h2>
<p>
  Les bibliothèques historiques d'introspection matérielle en Java s'appuyaient sur JNI/JNA, exposant la JVM à des plantages natifs (<code>SIGSEGV</code>) et nécessitant l'extraction de bibliothèques partagées (<code>.dll</code> / <code>.so</code>) dans des répertoires temporaires souvent bloqués par les politiques EDR (<em>AppLocker / WDAC / noexec /tmp</em>). AuditCraft adopte <code>oshi-core-ffm 7.9.0</code>, fondé sur l'<strong>API Foreign Function &amp; Memory (FFM)</strong> standardisée en Java 25 (activée proprement par l'attribut de manifeste <code>Enable-Native-Access: ALL-UNNAMED</code>).
</p>
<p>
  Le service <code>EndpointTelemetryService</code> collecte ainsi le nom d'hôte FQDN, la famille et le build exacts de l'OS, le modèle constructeur SMBIOS, l'identifiant du processeur, le nombre de cœurs logiques, la RAM physique totale, l'<em>uptime</em>, la topologie complète des cartes réseau (MAC, IPv4, IPv6, MTU, débit Mbps, état opérationnel) et génère une <strong>empreinte matérielle cryptographique déterministe</strong> (<code>hardwareFingerprintSha256</code>) permettant de corréler les audits successifs d'un même actif dans un SIEM. De plus, lorsqu'un audit Linux est lancé via <code>sudo</code>, AuditCraft résout automatiquement l'identité réelle de l'utilisateur graphique (<code>SUDO_USER</code>) afin d'auditer sa véritable session de bureau et ses propres profils de navigateurs plutôt que le répertoire vide de <code>/root</code>.
</p>

<h2 id="c2-s5">2.5 Modèle mathématique de scoring pondéré et classification SOC</h2>
<p>
  Soit <strong>R</strong> = {{<em>R</em><sub>1</sub>, <em>R</em><sub>2</sub>, &hellip;, <em>R</em><sub>15</sub>}} l'ensemble des 15 règles d'audit. À chaque règle <em>R<sub>i</sub></em> est associé un poids entier strictement positif <em>w<sub>i</sub></em> &isin; &#8469;<sup>*</sup> reflétant sa criticité métier selon CIS Controls v8 et la DNSSI, tel que la somme totale est normalisée à &Sigma;<sub><em>i</em>=1..15</sub> <em>w<sub>i</sub></em> = 100. En notant <em>c</em>(<em>r<sub>i</sub></em>) &isin; {{0, 0.5, 1}} le coefficient de conformité associé au résultat <em>r<sub>i</sub></em> &isin; <code>CheckResult</code> (1 pour <code>PASS</code>, 0.5 pour <code>WARN</code>, 0 pour <code>FAIL</code> ou <code>ERROR</code>), le score global <em>S</em> &isin; [0, 100] est défini par :
</p>

<div class="formula-box">
  <em>S</em> = round &nbsp;( &nbsp;[ &Sigma;<sub><em>i</em>=1..15</sub> &nbsp;<em>w<sub>i</sub></em> &middot; <em>c</em>(<em>r<sub>i</sub></em>) &nbsp;/ &nbsp;&Sigma;<sub><em>i</em>=1..15</sub> &nbsp;<em>w<sub>i</sub></em> ] &times; 100 &nbsp;)
  &nbsp;&nbsp;&nbsp;avec&nbsp;&nbsp;&nbsp;
  <em>c</em>(<em>r<sub>i</sub></em>) = 1 si <code>PASS</code>, &nbsp;0.5 si <code>WARN</code>, &nbsp;0 si <code>FAIL</code> &cup; <code>ERROR</code>
</div>

<div class="figure-box">
  {SVG_WEIGHTS}
  <div class="figure-caption">
    <strong>Figure 2.2 :</strong> Pondération par domaine fonctionnel CIS v8 / DGSSI et seuils de classification du risque SOC.
  </div>
</div>

<p>
  Afin de garantir la non-répudiation technique des résultats exportés, <code>AuditReportGeneratorService.computeSha256Checksum()</code> calcule un <strong>sceau d'intégrité SHA-256</strong> déterministe couvrant l'identifiant du rapport (<code>ORMVAA-XXXXXXXX</code>), l'horodatage UTC, l'empreinte matérielle du poste, le score, le drapeau de simulation/forçage manuel et l'état détaillé de chacune des 15 évaluations.
</p>

<!-- ==================== CHAPITRE 3 ==================== -->
<div id="chap3" class="chapter-header">
  <div class="chapter-kicker">Chapitre 03</div>
  <h1 class="chapter-title">Catalogue des 15 Règles CIS/DGSSI et Hub Diagnostic Sécurisé</h1>
</div>

<h2 id="c3-s1">3.1 Matrice complète des 15 contrôles de sécurité (R01 à R15)</h2>
<p>
  Le catalogue <code>AuditRuleCatalog</code> encapsule les 15 règles d'audit couvrant les six piliers de la sécurité du poste de travail. Le <strong>Tableau 3.1</strong> dresse la spécification exhaustive de chaque contrôle telle qu'implémentée dans le moteur Java 25.
</p>

<table class="data-table compact-table">
  <thead>
    <tr>
      <th style="width:6%;">ID</th>
      <th style="width:24%;">Contrôle de Sécurité</th>
      <th style="width:21%;">Références CIS / DGSSI</th>
      <th style="width:7%;">Poids</th>
      <th style="width:8%;">Priv.</th>
      <th style="width:34%;">Mécanisme de Sonde (Windows / Linux)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>R01</strong></td>
      <td>Moindre Privilège Admin Local</td>
      <td>CIS 5.4 / 6.8<br/><code>DGSSI-DNSSI-IAM-01</code></td>
      <td><strong>8%</strong></td>
      <td><span class="badge badge-priv">Admin</span></td>
      <td>SID <code>S-1-5-32-544</code> (+ fallback CIM/net) / Groupes <code>sudo, wheel</code> &amp; détection <code>NOPASSWD</code>.</td>
    </tr>
    <tr>
      <td><strong>R02</strong></td>
      <td>Chiffrement Disque (BitLocker/LUKS)</td>
      <td>CIS 3.6<br/><code>DGSSI-DNSSI-DAT-02</code></td>
      <td><strong>10%</strong></td>
      <td><span class="badge badge-priv">Admin</span></td>
      <td>CIM <code>Win32_EncryptableVolume</code> / Inspection JSON <code>lsblk -J</code> (<code>crypt</code>/LUKS2) &amp; <code>/etc/crypttab</code>.</td>
    </tr>
    <tr>
      <td><strong>R03</strong></td>
      <td>Activation du Pare-feu Hôte</td>
      <td>CIS 4.4<br/><code>DGSSI-DNSSI-NET-01</code></td>
      <td><strong>8%</strong></td>
      <td><span class="badge badge-priv">Admin</span></td>
      <td>Profils <code>Get-NetFirewallProfile</code> / Analyse <code>ufw</code>, <code>firewalld</code>, <code>nftables</code> &amp; politique <code>INPUT</code>.</td>
    </tr>
    <tr>
      <td><strong>R04</strong></td>
      <td>Antivirus / EDR &amp; MAC</td>
      <td>CIS 10.1<br/><code>DGSSI-DNSSI-END-01</code></td>
      <td><strong>8%</strong></td>
      <td><span class="badge badge-std">Std</span></td>
      <td><code>Get-MpComputerStatus</code> (Temps réel) / Démons ClamAV, CrowdStrike, Defender + AppArmor/SELinux.</td>
    </tr>
    <tr>
      <td><strong>R05</strong></td>
      <td>Verrouillage d'Inactivité (&le; 10 min)</td>
      <td>CIS 4.3<br/><code>DGSSI-DNSSI-IAM-04</code></td>
      <td><strong>5%</strong></td>
      <td><span class="badge badge-std">Std</span></td>
      <td>Registre <code>InactivityTimeoutSecs &le; 600</code> / Session DBus utilisateur <code>gsettings idle-delay</code> &amp; <code>lock-enabled</code>.</td>
    </tr>
    <tr>
      <td><strong>R06</strong></td>
      <td>Hygiène des Correctifs OS</td>
      <td>CIS 7.1 / 7.3<br/><code>DGSSI-DNSSI-PAT-01</code></td>
      <td><strong>8%</strong></td>
      <td><span class="badge badge-std">Std</span></td>
      <td>COM <code>Microsoft.Update.Session</code> / Simulation sans verrou <code>apt-get -s dist-upgrade</code> &amp; âge du cache APT.</td>
    </tr>
    <tr>
      <td><strong>R07</strong></td>
      <td>Application UAC &amp; Durcissement Sudo</td>
      <td>CIS 4.7<br/><code>DGSSI-DNSSI-IAM-03</code></td>
      <td><strong>6%</strong></td>
      <td><span class="badge badge-priv">Admin</span></td>
      <td>Clés <code>EnableLUA</code>, <code>PromptOnSecureDesktop</code> / Directives <code>use_pty</code>, <code>timestamp_timeout</code> dans sudoers.</td>
    </tr>
    <tr>
      <td><strong>R08</strong></td>
      <td>Durcissement Accès Distant (RDP/SSH)</td>
      <td>CIS 4.1 / 12.2<br/><code>DGSSI-DNSSI-NET-03</code></td>
      <td><strong>7%</strong></td>
      <td><span class="badge badge-std">Std</span></td>
      <td>Exigence NLA (<code>UserAuthentication=1</code>) sur RDP / <code>sshd -T</code> (refus <code>PermitRootLogin</code> &amp; mot de passe).</td>
    </tr>
    <tr>
      <td><strong>R09</strong></td>
      <td>Blocage SMBv1 &amp; Protocoles Hérités</td>
      <td>CIS 4.8<br/><code>DGSSI-DNSSI-NET-04</code></td>
      <td><strong>6%</strong></td>
      <td><span class="badge badge-std">Std</span></td>
      <td><code>EnableSMB1Protocol=False</code> &amp; signature SMB / Paramètres Samba <code>min protocol</code> &amp; multicast Avahi/LLMNR.</td>
    </tr>
    <tr>
      <td><strong>R10</strong></td>
      <td>Contrôle Supports USB &amp; Autorun</td>
      <td>CIS 10.3<br/><code>DGSSI-DNSSI-DAT-04</code></td>
      <td><strong>5%</strong></td>
      <td><span class="badge badge-std">Std</span></td>
      <td><code>NoDriveTypeAutoRun=255</code> &amp; pilote <code>USBSTOR</code> / Blacklist noyau <code>usb-storage</code> dans <code>modprobe.d</code> / udev.</td>
    </tr>
    <tr>
      <td><strong>R11</strong></td>
      <td>Intégrité Mémoire, VBS &amp; Secure Boot</td>
      <td>CIS 10.5<br/><code>DGSSI-DNSSI-END-03</code></td>
      <td><strong>7%</strong></td>
      <td><span class="badge badge-priv">Admin</span></td>
      <td><code>Win32_DeviceGuard</code> (HVCI/VBS) + UEFI Secure Boot / <code>/sys/kernel/security/lockdown</code>, LSM &amp; <code>mokutil</code>.</td>
    </tr>
    <tr>
      <td><strong>R12</strong></td>
      <td>Journalisation d'Audit &amp; Rétention</td>
      <td>CIS 8.2 / 8.5<br/><code>DGSSI-DNSSI-LOG-01</code></td>
      <td><strong>6%</strong></td>
      <td><span class="badge badge-priv">Admin</span></td>
      <td>Journal Windows <code>Security</code> (&ge; 192 Mo) / Service <code>auditd</code> actif + <code>journald</code> en stockage persistant.</td>
    </tr>
    <tr>
      <td><strong>R13</strong></td>
      <td>Politique Mots de Passe &amp; Verrouillage</td>
      <td>CIS 5.2<br/><code>DGSSI-DNSSI-IAM-02</code></td>
      <td><strong>6%</strong></td>
      <td><span class="badge badge-priv">Admin</span></td>
      <td>Export <code>secedit</code> (longueur &ge; 12, seuil lockout) / Analyse <code>pwquality.conf</code>, <code>login.defs</code> &amp; <code>/etc/pam.d/*</code>.</td>
    </tr>
    <tr>
      <td><strong>R14</strong></td>
      <td>Ports en Clair &amp; Écoutes Exposées</td>
      <td>CIS 4.8 / 9.2<br/><code>DGSSI-DNSSI-NET-05</code></td>
      <td><strong>5%</strong></td>
      <td><span class="badge badge-std">Std</span></td>
      <td><code>Get-NetTCPConnection -State Listen</code> / Parsing direct hexadécimal <code>/proc/net/tcp</code> &amp; <code>tcp6</code> (FTP/Telnet/DB).</td>
    </tr>
    <tr>
      <td><strong>R15</strong></td>
      <td>Surface Extensions Navigateur</td>
      <td>CIS 9.1 / 9.5<br/><code>DGSSI-DNSSI-APP-02</code></td>
      <td><strong>5%</strong></td>
      <td><span class="badge badge-std">Std</span></td>
      <td>Scanner Java natif multi-profils Chrome, Chromium, Edge et Firefox (extensions non signées &amp; permissions critiques).</td>
    </tr>
  </tbody>
</table>

<h2 id="c3-s2">3.2 Durcissements avancés d'ingénierie introduits dans la version v2.1.0</h2>
<p>
  Au-delà d'une vérification superficielle, la version <strong>v2.1.0</strong> corrige plusieurs cas limites réels fréquemment rencontrés en production :
</p>
<ul>
  <li><strong>Détection des faux positifs pare-feu sur hôtes Docker/Podman (<code>R03</code>) :</strong> sur Linux, l'installation de Docker injecte automatiquement des chaînes <code>DOCKER</code> et <code>DOCKER-USER</code> dans <code>iptables</code>/<code>nftables</code>. Un scanner naïf constatant la présence de règles conclut à tort que le poste est protégé, alors que la chaîne hôte <code>INPUT</code> conserve une politique par défaut ouverte (<code>policy accept</code> / <code>-P INPUT ACCEPT</code>) exposant tous les services non conteneurisés du poste. AuditCraft v2.1.0 analyse syntaxiquement la chaîne <code>INPUT</code> et exige une politique explicite <code>DROP</code>/<code>REJECT</code> ou une règle terminale de rejet.</li>
  <li><strong>Fraîcheur du cache APT et noyaux retenus sous Debian/Ubuntu (<code>R06</code>) :</strong> un poste n'ayant pas exécuté <code>apt update</code> depuis six mois afficherait « 0 mise à jour disponible » lors d'un simple test naïf. AuditCraft utilise <code>apt-get -s -o Debug::NoLocking=true dist-upgrade</code> (sans nécessiter de verrou root et en capturant les mises à jour de noyau retenues) tout en inspectant l'âge des métadonnées dans <code>/var/lib/apt/lists</code> : au-delà de 14 jours (SLA DGSSI), la règle bascule en <code>WARN</code> ; au-delà de 30 jours, elle échoue en <code>FAIL</code>.</li>
  <li><strong>Compatibilité Windows Constrained Language Mode (CLM / WDAC) &amp; Entra ID (<code>R01</code>) :</strong> sur les postes Windows durcis par stratégie WDAC, l'instanciation de types .NET dans PowerShell (ex. <code>[System.Text.UTF8Encoding]::new()</code>) est interdite et provoque une erreur fatale. Le préambule PowerShell de <code>DefaultOsProbeExecutor</code> teste désormais dynamiquement <code>$ExecutionContext.SessionState.LanguageMode -eq 'FullLanguage'</code>, vérifie l'élévation par SID via <code>whoami /groups</code> et contourne le bogue connu de <code>Get-LocalGroupMember</code> en présence de comptes Azure AD / Entra ID ou de SID orphelins grâce à un repli automatique vers <code>Win32_GroupUser</code> CIM et <code>net.exe localgroup</code>.</li>
</ul>

<h2 id="c3-s3">3.3 Inspection forensique sur disque des extensions navigateur (R15)</h2>
<p>
  Les navigateurs modernes constituent aujourd'hui le principal environnement de travail applicatif (accès SaaS, messagerie, consoles cloud). Une extension malveillante ou chargée en mode développeur (<em>sideloaded / unpacked</em>) peut exfiltrer les témoins de session (<code>cookies</code>), intercepter le trafic HTTPS ou lire le presse-papiers. Le service <code>BrowserExtensionAuditService</code> (912 lignes de Java pur) inspecte directement sur disque tous les profils utilisateurs de <strong>Google Chrome, Chromium, Microsoft Edge et Mozilla Firefox</strong> :
</p>
<ul>
  <li>Plafonnement mémoire anti-DoS lors de la lecture des fichiers JSON (16 Mio max pour <code>Preferences</code>, 2 Mio max pour <code>manifest.json</code>) et protection contre les traversées de répertoires ou chemins malformés (<code>InvalidPathException</code>, locations Chromium vides).</li>
  <li>Vérification de la provenance Web Store officielle (<code>clients2.google.com</code>, <code>edge.microsoft.com</code>, <code>addons.mozilla.org</code>) et prise en charge d'une liste blanche d'entreprise via la variable <code>OPENCYBER_TRUSTED_EXTENSION_IDS</code>.</li>
  <li>Croisement des permissions déclarées avec un ensemble de <strong>17 permissions à haut risque</strong> (<code>&lt;all_urls&gt;</code>, <code>debugger</code>, <code>webRequestBlocking</code>, <code>cookies</code>, <code>nativeMessaging</code>, <code>clipboardRead</code>, <code>proxy</code>, <code>browsingData</code>, etc.) pour qualifier chaque extension selon quatre niveaux de sévérité (<code>LOW</code>, <code>MEDIUM</code>, <code>HIGH</code>, <code>CRITICAL</code>).</li>
</ul>

<h2 id="c3-s4">3.4 Hub des 20 commandes système sur liste blanche stricte (Zéro CWE-78)</h2>
<p>
  Pour permettre à l'auditeur d'approfondir manuellement un constat sans ouvrir un shell non contrôlé, <code>OsCommandCatalog</code> expose 20 diagnostics multiplateformes répartis en 6 catégories : <em>Identité &amp; Privilèges</em> (<code>CMD_01</code>–<code>CMD_03</code>), <em>Chiffrement &amp; Stockage</em> (<code>CMD_04</code>–<code>CMD_06</code>), <em>Réseau &amp; Pare-feu</em> (<code>CMD_07</code>–<code>CMD_11</code>), <em>Noyau &amp; Mémoire</em> (<code>CMD_12</code>–<code>CMD_14</code>), <em>Correctifs &amp; Services</em> (<code>CMD_15</code>–<code>CMD_17</code>) et <em>Journaux &amp; Navigateurs</em> (<code>CMD_18</code>–<code>CMD_20</code>). Lorsqu'une requête externe (par exemple depuis l'extension Chrome via Native Messaging) demande l'exécution d'un diagnostic, seul l'identifiant symbolique (ex. <code>"CMD_08"</code>) transite sur le canal IPC : <code>CommandExecutionService</code> recherche l'entrée correspondante dans une table de hachage immuable et transmet son tableau fixe d'arguments directement à l'appel système <code>execve</code> / <code>CreateProcess</code> via <code>ProcessBuilder</code>. Toute tentative de passer une commande arbitraire ou des métacaractères shell (<code>;</code>, <code>|</code>, <code>&amp;&amp;</code>, <code>$()</code>) est rejetée avec une exception <code>IllegalArgumentException</code>, éradiquant par architecture la classe de vulnérabilités <strong>CWE-78 (OS Command Injection)</strong>.
</p>

<table class="data-table compact-table">
  <thead>
    <tr>
      <th style="width:14%;">Plage ID</th>
      <th style="width:24%;">Catégorie Fonctionnelle</th>
      <th style="width:36%;">Sondes Représentatives (Windows / Linux)</th>
      <th style="width:26%;">Anomalies Détectées</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>CMD_01–03</code></td>
      <td>Identité &amp; Privilèges</td>
      <td>Groupes SID <code>S-1-5-32-544</code>, comptes locaux, clés UAC &amp; <code>/etc/sudoers</code></td>
      <td><code>Guest</code>, <code>PasswordRequired:False</code>, <code>NOPASSWD</code>, <code>EnableLUA:0</code></td>
    </tr>
    <tr>
      <td><code>CMD_04–06</code></td>
      <td>Chiffrement &amp; Stockage</td>
      <td>Volumes BitLocker / <code>lsblk</code>, puce matérielle TPM 2.0, pilote <code>USBSTOR</code> / <code>lsmod</code></td>
      <td><code>ProtectionStatus:0</code>, absence <code>/dev/tpm0</code>, module <code>usb_storage</code> actif</td>
    </tr>
    <tr>
      <td><code>CMD_07–11</code></td>
      <td>Réseau &amp; Pare-feu</td>
      <td>Profils Firewall / <code>ufw</code>, sockets TCP (<code>ss -tuln</code>), SMB, RDP/<code>sshd -T</code>, DNS</td>
      <td>Ports en clair (<code>:21</code>, <code>:23</code>, <code>:5900</code>), SMBv1/NT1, <code>permitrootlogin yes</code></td>
    </tr>
    <tr>
      <td><code>CMD_12–14</code></td>
      <td>Noyau &amp; Mémoire</td>
      <td>DeviceGuard VBS/HVCI, lockdown/LSM, UEFI Secure Boot (<code>mokutil</code>), statut EDR</td>
      <td>Lockdown <code>[none]</code>, Secure Boot désactivé, protection temps réel inactive</td>
    </tr>
    <tr>
      <td><code>CMD_15–17</code></td>
      <td>Correctifs &amp; Services</td>
      <td><code>Get-HotFix</code> / <code>apt-get -s dist-upgrade</code>, démons actifs &amp; unités de démarrage</td>
      <td>Correctifs <code>-security</code> en attente, services obsolètes, binaires dans <code>/tmp/</code></td>
    </tr>
    <tr>
      <td><code>CMD_18–20</code></td>
      <td>Journaux &amp; Navigateurs</td>
      <td>Journal Security / <code>journalctl</code>, <code>auditpol</code> / <code>auditd</code>, scanner Java <code>CMD_20</code></td>
      <td>Journal désactivé (<code>0B</code>), extensions <em>sideloaded</em> ou permissions <code>debugger</code></td>
    </tr>
  </tbody>
</table>

<!-- ==================== CHAPITRE 4 ==================== -->
<div id="chap4" class="chapter-header">
  <div class="chapter-kicker">Chapitre 04</div>
  <h1 class="chapter-title">Pont Binaire Chrome MV3, Hôte IA Zero-Trust et Atelier React 19</h1>
</div>

<h2 id="c4-s1">4.1 Protocole binaire Chrome Native Messaging (4 octets Little-Endian)</h2>
<p>
  En raison du cloisonnement (<em>sandbox</em>) imposé par l'architecture Chromium, une extension web ne peut ni interroger le matériel, ni inspecter le pare-feu du système hôte. Le standard <strong>Chrome Native Messaging</strong> résout cette contrainte en démarrant un processus local déclaré dans le manifeste système de l'OS (registre <code>HKLM\SOFTWARE\Google\Chrome\NativeMessagingHosts</code> sous Windows ou <code>/etc/opt/chrome/native-messaging-hosts/</code> sous Linux) et autorisé exclusivement pour l'identifiant de 32 caractères (<code>[a-p]{{32}}</code>) de l'extension via le champ <code>allowed_origins</code>.
</p>

<div class="figure-box">
  {SVG_PROTOCOL}
  <div class="figure-caption">
    <strong>Figure 4.1 :</strong> Format de trame binaire 4 octets Little-Endian et flux IPC entre Chrome MV3, l'hôte Java 25 et l'hôte IA Python 3.
  </div>
</div>

<p>
  Chaque message échangé sur <code>stdin</code> / <code>stdout</code> est précédé d'un entier non signé de 32 bits codé en <strong>petit-boutiste (Little-Endian)</strong> indiquant la taille exacte en octets du document JSON UTF-8 qui suit. Chrome impose une limite stricte de <strong>1 Mio (1 048 576 octets)</strong> pour tout message émis par un hôte natif vers le navigateur : au-delà, Chrome coupe brutalement le tube IPC. Pour prévenir toute déconnexion sur des postes possédant des centaines d'extensions ou des règles <code>nftables</code> volumineuses, <code>NativeMessagingHost.tryTrimOversizedResponse()</code> implémente un <strong>algorithme de réduction adaptative multi-paliers</strong> (paliers de preuves techniques de <code>8192 → 2048 → 512 → 128 → 0</code> caractères) qui recalcule à la volée le sceau SHA-256 du rapport allégé afin de préserver la validité cryptographique de la réponse sous le seuil de 1 Mio.
</p>

<h2 id="c4-s2">4.2 Extension compagnon Chrome Manifest V3 et gouvernance d'entreprise</h2>
<p>
  Située dans <code>OpenSecurity/extension/</code>, l'extension compagnon respecte strictement la norme <strong>Manifest V3</strong> (Chrome 120+) avec une politique de sécurité du contenu verrouillée (<code>script-src 'self'; object-src 'none';</code>) interdisant toute exécution de code distant. Elle offre une interface rapide en <em>Popup</em> ainsi qu'un espace d'analyse complet dans le <em>Side Panel</em> latéral de Chrome, internationalisé en français et en anglais (<code>_locales/fr</code> et <code>_locales/en</code>). Elle combine l'audit en mémoire des extensions actives via l'API <code>chrome.management</code> avec les 6 actions exposées par l'hôte Java (<code>PING</code>, <code>LIST_COMMANDS</code>, <code>GET_HARDWARE_FINGERPRINT</code>, <code>RUN_BROWSER_AUDIT</code>, <code>RUN_AUDIT</code> et <code>RUN_COMMAND</code>). En environnement professionnel, un schéma de politiques gérées (<code>managed_schema.json</code>) accompagné de modèles prêts à l'emploi (<code>windows-chrome-managed-policy.reg</code> et <code>linux-chrome-managed-policy.json</code>) permet aux administrateurs Active Directory ou MDM de gouverner centralement le comportement de l'extension.
</p>

<h2 id="c4-s3">4.3 Hôte décisionnel visuel Python 3 &amp; Gemini sous architecture Zero-Trust</h2>
<p>
  AuditCraft intègre un second hôte Native Messaging optionnel (<code>ma.ormvaa.cyberaudit.decision</code>), implémenté en <strong>585 lignes de Python 3 pur utilisant exclusivement la bibliothèque standard</strong> (aucune dépendance tierce <code>pip</code> susceptible d'introduire un risque de chaîne d'approvisionnement). Son rôle est d'assister l'utilisateur lors de revues sensibles (consoles cloud, dépôts de code, outils internes) en détectant visuellement des fuites accidentelles à l'écran (fichiers <code>.env</code> affichés en clair, clés secrètes, données de cartes de paiement ou contenus suspects). Son architecture applique sept contrôles Zero-Trust :
</p>
<ol>
  <li><strong>Consentement explicite et permission éphémère :</strong> la permission hôte <code>&lt;all_urls&gt;</code> (requise techniquement par l'API Chromium <code>tabs.captureVisibleTab</code>) est déclarée dans <code>optional_host_permissions</code>. Elle n'est demandée qu'au démarrage explicite d'une session et est <strong>immédiatement révoquée</strong> via <code>chrome.permissions.remove()</code> dès l'arrêt, la fermeture du panneau latéral ou l'expiration automatique de <strong>15 minutes</strong> (module testé <code>monitoringPolicy.js</code>).</li>
  <li><strong>Verrouillage d'onglet et d'origine HTTP(S) :</strong> le suivi est verrouillé par logiciel à l'identifiant d'onglet et à l'origine exacte (<code>scheme://host:port</code>) acceptés par l'utilisateur. Tout basculement d'onglet ou navigation vers un autre domaine suspend instantanément la capture, et les pages internes (<code>chrome://</code>, <code>file://</code>) sont interdites.</li>
  <li><strong>Traitement 100% en mémoire vive et déduplication SHA-256 :</strong> les captures sont compressées en mémoire (&le; 500 Kio), hachées en SHA-256 pour ne solliciter l'API que lorsque l'affichage change réellement (cadence max 1 image / 5 s) et ne touchent jamais le disque dur.</li>
  <li><strong>Isolation et chiffrement des clés API :</strong> la clé API Gemini n'est jamais transmise au navigateur ni au moteur Java. Elle est stockée localement sous Linux dans <code>~/.config/opencyber/decision.json</code> (rejeté par le code si les permissions diffèrent de <code>0600</code> ou s'il s'agit d'un lien symbolique) et chiffrée sous Windows via l'API cryptographique <strong>DPAPI</strong> (<code>CryptUnprotectData</code> via <code>ctypes.windll.crypt32</code>).</li>
  <li><strong>Défense contre l'injection de prompt visuelle (<em>Indirect Prompt Injection</em>) :</strong> l'instruction système ordonne au modèle <code>gemini-3.5-flash-lite</code> de traiter tout texte visible dans l'image comme une donnée non fiable et contraint la sortie par un schéma JSON strict fermé (<code>additionalProperties: false</code>).</li>
  <li><strong>Censure automatique par expressions régulières (Redaction) :</strong> avant tout retour vers l'interface, l'hôte Python filtre la réponse du modèle pour masquer tout motif ressemblant à une clé Google (<code>AIza...</code>), OpenAI (<code>sk-...</code>), GitHub (<code>ghp_...</code>), AWS (<code>AKIA...</code>), jeton JWT (<code>eyJ...</code>), numéro de carte bancaire (13–19 chiffres) ou adresse courriel.</li>
  <li><strong>Coupe-circuit d'entreprise (<em>Kill Switch</em>) :</strong> un RSSI peut désactiver intégralement cette fonctionnalité sur tout le parc via la stratégie GPO <code>disableAiMonitor = true</code> ou la variable système <code>OPENCYBER_AI_MONITOR_DISABLED=1</code>.</li>
</ol>

<div class="code-block">
  <div class="code-header">Extrait — scripts/python/opencyber_decision_host.py (Censure Anti-Fuite &amp; Protection Transport HTTPS)</div>
  <pre>LONG_TOKEN = re.compile(
    r"\b(?:AIza[0-9A-Za-z_-]{{16,}}|sk-(?:proj-)?[0-9A-Za-z_-]{{16,}}"
    r"|gh[pousr]_[0-9A-Za-z]{{20,}}|AKIA[0-9A-Z]{{16}}"
    r"|eyJ[A-Za-z0-9_-]{{8,}}\.[A-Za-z0-9_-]{{8,}}(?:\.[A-Za-z0-9_-]*)?)\b"
)

class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, new_url):
        return None  # Empêche toute fuite d'en-tête x-goog-api-key par redirection HTTP</pre>
</div>

<h2 id="c4-s4">4.4 Atelier Web React 19, simulateur protocolaire et empaqueteur PKZIP</h2>
<p>
  Pour faciliter la démonstration académique, la revue de code et la distribution multiplateforme, le répertoire <code>OpenSecurity/src/</code> implémente un atelier web complet en <strong>React 19, TypeScript 5 et Tailwind CSS</strong>. Il intègre quatre vues spécialisées : une simulation fidèle du tableau de bord Desktop (<code>DesktopGuiSimView.tsx</code>) permettant de comparer la calibration des règles entre v2.0 et v2.1, le hub interactif des 20 commandes (<code>DiagnosticsView.tsx</code>), un inspecteur protocolaire (<code>NativeBridgeView.tsx</code>) visualisant octet par octet en hexadécimal l'en-tête Little-Endian de 4 octets généré par <code>nativeProtocolSim.ts</code>, ainsi qu'un explorateur de fichiers couplé à un constructeur d'archives <strong>PKZIP pur TypeScript</strong> (<code>zipBuilder.ts</code>, calcul CRC-32 et en-têtes binaires locaux/centraux conformes à la spécification APPNOTE) permettant de télécharger instantanément l'archive Chrome Web Store ou l'intégralité des sources Java 25.
</p>

<table class="data-table compact-table">
  <thead>
    <tr>
      <th style="width:28%;">Module TypeScript / React 19</th>
      <th style="width:22%;">Rôle Architectural</th>
      <th style="width:50%;">Fonctionnalités Clés d'Ingénierie</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>DesktopGuiSimView.tsx</code></td>
      <td>Simulateur Posture SOC</td>
      <td>Reproduction interactive des scénarios (hôte Docker Ubuntu, poste Windows 11, Zero-Trust), comparateur de calibration v2.0 vs v2.1 et forçage auditeur.</td>
    </tr>
    <tr>
      <td><code>DiagnosticsView.tsx</code></td>
      <td>Console 20 Commandes</td>
      <td>Filtrage par catégorie CIS/DGSSI, exécution simulée unitaire ou en lot <em>Loom Burst</em> et mise en évidence des indicateurs critiques.</td>
    </tr>
    <tr>
      <td><code>NativeBridgeView.tsx</code> &amp; <code>nativeProtocolSim.ts</code></td>
      <td>Inspecteur Binaire IPC</td>
      <td>Encodage/décodage réel d'en-têtes <code>Uint8Array</code> sur 4 octets Little-Endian, dump hexadécimal et simulation du plafond de trame de 1 Mio.</td>
    </tr>
    <tr>
      <td><code>ReleaseCodebaseView.tsx</code> &amp; <code>zipBuilder.ts</code></td>
      <td>Explorateur &amp; Packager ZIP</td>
      <td>Navigation dans les 107 fichiers synchronisés (<code>release-files.json</code>), table CRC-32 IEEE 802.3 et génération client d'archives ZIP valides sans serveur.</td>
    </tr>
  </tbody>
</table>

<!-- ==================== CHAPITRE 5 ==================== -->
<div id="chap5" class="chapter-header">
  <div class="chapter-kicker">Chapitre 05</div>
  <h1 class="chapter-title">Réalisation, Interfaces, Validation Automatisée et DevSecOps</h1>
</div>

<h2 id="c5-s1">5.1 Démonstration des interfaces graphiques réalisées</h2>
<p>
  L'ergonomie d'AuditCraft a été conçue pour offrir une lisibilité immédiate aux analystes tout en conservant une densité d'information de niveau ingénierie. La <strong>Figure 5.1</strong> présente la vue principale <strong>Audit Posture</strong> lors de l'analyse d'un serveur de développement Ubuntu LTS hébergeant Docker (<code>ws-dev-docker-04.ormvaa.ma</code>). On y observe le score global de <strong>92/100 (EXCELLENT)</strong> exécuté en <strong>464 ms</strong> sur Java 25 LTS, les six cartes de conformité par domaine, la matrice filtrable des 15 règles à gauche, et à droite l'inspecteur détaillé mettant en évidence l'échec critique de la règle <strong>R03 (Host Firewall Policy)</strong> : bien que les chaînes Docker soient présentes, la politique <code>INPUT</code> est restée sur <code>ACCEPT</code>, ce que la version v2.0 (score 97/100) ne pénalisait pas suffisamment. L'auditeur dispose en bas à droite de commandes de remédiation prêtes à copier et de boutons de dérogation documentée.
</p>

<div class="figure-box">
  <img src="assets/auditcraft-desktop.png" alt="Interface principale AuditCraft v2.1.0 - Audit Posture" />
  <div class="figure-caption">
    <strong>Figure 5.1 :</strong> Vue principale <em>Audit Posture</em> d'AuditCraft v2.1.0 — Matrice des 15 contrôles CIS v8 / DGSSI, détection de politique <code>INPUT ACCEPT</code> sur hôte Docker (R03) et panneau de remédiation.
  </div>
</div>

<p>
  La <strong>Figure 5.2</strong> illustre l'onglet <strong>Source &amp; Builds</strong> de l'atelier d'ingénierie, donnant accès à l'arborescence complète des <strong>107 fichiers</strong> de distribution (code Java 25, ressources i18n, scripts d'installation natifs et extension Chrome Manifest V3) avec coloration syntaxique, recherche instantanée (<code>Ctrl+K</code>) et génération à la volée des archives ZIP certifiées par le script de parité <code>sync-release-files.mjs</code>.
</p>

<div class="figure-box">
  <img src="assets/auditcraft-source.png" alt="Atelier Source & Builds AuditCraft v2.1.0" />
  <div class="figure-caption">
    <strong>Figure 5.2 :</strong> Vue <em>Source &amp; Builds</em> d'AuditCraft v2.1.0 — Navigation dans les 107 fichiers de la release et empaquetage direct des archives Chrome MV3 Extension ZIP et AuditCraft Full ZIP.
  </div>
</div>

<h2 id="c5-s2">5.2 Génération de rapports signés : HTML5 anti-XSS, JSON SIEM et SARIF 2.1.0</h2>
<p>
  En mode graphique comme en mode headless CLI (<code>--scan --format html|json|sarif --out &lt;chemin&gt;</code>), le service <code>AuditReportGeneratorService</code> produit trois formats complémentaires écrits sur disque de manière atomique avec permissions restreintes :
</p>
<ul>
  <li><strong>Rapport exécutif HTML5 autonome et durci contre les XSS :</strong> document auto-contenu sans ressource externe, protégé par une balise <code>Content-Security-Policy</code> stricte (<code>default-src 'none'; style-src 'unsafe-inline'</code>) et un échappement systématique des entités HTML sur toutes les sorties de sondes (empêchant par exemple un nom d'extension malveillant contenant <code>&lt;script&gt;</code> d'exécuter du JavaScript lors de l'ouverture du rapport par le RSSI).</li>
  <li><strong>Rapport JSON structuré SIEM :</strong> sérialisation complète horodatée en ISO-8601 UTC incluant l'empreinte matérielle SHA-256 et le sceau d'intégrité, directement ingérable par Elastic Stack, Splunk ou Wazuh.</li>
  <li><strong>Standard industriel OASIS SARIF 2.1.0 :</strong> format normalisé associant chaque anomalie à un URI physique <code>endpoint://&lt;hostname&gt;/Rxx</code> et aux métadonnées CIS/DGSSI, permettant l'intégration native dans <em>GitHub Security Code Scanning</em>, <em>GitLab Security Dashboard</em> et <em>Microsoft Sentinel</em>.</li>
</ul>

<h2 id="c5-s3">5.3 Métriques du code source et campagne de 103 tests automatisés</h2>
<p>
  La qualité logicielle d'AuditCraft v2.1.0 repose sur une couverture de tests multi-niveaux vérifiant aussi bien la logique d'évaluation des règles que la résilience face aux entrées corrompues, aux liens symboliques malveillants et aux dépassements de trames binaires. Le <strong>Tableau 5.1</strong> récapitule la volumétrie exacte du dépôt et les suites de tests exécutées.
</p>

<table class="data-table">
  <thead>
    <tr>
      <th style="width:30%;">Sous-Système / Composant</th>
      <th style="width:16%;">Langage &amp; Stack</th>
      <th style="width:14%;">Fichiers</th>
      <th style="width:16%;">Lignes (LOC)</th>
      <th style="width:24%;">Validation Automatisée</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Moteur d'Audit Endpoint &amp; GUI</strong></td>
      <td>Java 25 LTS / FlatLaf 3.8</td>
      <td>46</td>
      <td>11 130</td>
      <td rowspan="2"><strong>71 tests JUnit 6.1.3 &amp; Mockito 5.24</strong> (9 suites : sondes OS, R01–R15, IPC, i18n, UI, SARIF)</td>
    </tr>
    <tr>
      <td><strong>Suite de Tests Unitaires Java</strong></td>
      <td>Java 25 / JUnit 6</td>
      <td>9</td>
      <td>2 744</td>
    </tr>
    <tr>
      <td><strong>Hôte Décisionnel IA &amp; Tests</strong></td>
      <td>Python 3.12+ (Stdlib)</td>
      <td>2</td>
      <td>1 030</td>
      <td><strong>16 tests <code>unittest</code></strong> (0.097 s : framing LE, DPAPI, permissions 0600, censure PII)</td>
    </tr>
    <tr>
      <td><strong>Extension Compagnon Navigateur</strong></td>
      <td>JS ESM / Chrome MV3</td>
      <td>15</td>
      <td>2 423</td>
      <td rowspan="2"><strong>16 tests Vitest</strong> (politique session 15 min, verrouillage origine, PKZIP CRC-32, framing LE)</td>
    </tr>
    <tr>
      <td><strong>Atelier Web &amp; Bundler PKZIP</strong></td>
      <td>React 19 / TypeScript</td>
      <td>12</td>
      <td>4 356</td>
    </tr>
    <tr>
      <td><strong>TOTAL CODE APPLICATIF</strong></td>
      <td><strong>Polyglotte (4 stacks)</strong></td>
      <td><strong>84</strong></td>
      <td><strong>21 683</strong></td>
      <td><strong>103 tests unitaires &amp; d'intégration automatisés</strong></td>
    </tr>
  </tbody>
</table>

<h2 id="c5-s4">5.4 Chaîne CI/CD multi-OS, SBOM CycloneDX, scan OSV et installeurs natifs</h2>
<p>
  Afin de répondre aux standards modernes de sécurité de la chaîne d'approvisionnement logicielle (<em>Supply-Chain Security</em>), deux pipelines GitHub Actions (<code>ci.yml</code> et <code>release.yml</code>) orchestrent la compilation, l'audit de vulnérabilités et l'empaquetage natif sur des matrices parallèles <code>ubuntu-latest</code> et <code>windows-latest</code> (<strong>Figure 5.3</strong>).
</p>

<div class="figure-box">
  {SVG_CICD}
  <div class="figure-caption">
    <strong>Figure 5.3 :</strong> Chaîne DevSecOps d'intégration et de livraison continues d'AuditCraft v2.1.0.
  </div>
</div>

<p>
  À chaque compilation Maven, le plugin <code>cyclonedx-maven-plugin</code> génère une nomenclature logicielle complète au format <strong>CycloneDX 1.6 JSON</strong> (<code>target/bom.json</code>). Un script Python interroge alors en temps réel l'API publique <strong>OSV.dev</strong> (<code>https://api.osv.dev/v1/querybatch</code>) sur l'ensemble des dépendances directes et transitives : la moindre vulnérabilité CVE connue bloque immédiatement le pipeline. Ensuite, les outils <code>jlink</code> et <code>jpackage</code> du JDK 25 produisent une image d'exécution autonome allégée (sans nécessiter de JVM préinstallée sur les postes clients) déclinée en installeurs <strong>Windows</strong> (<code>.exe</code>, <code>.msi</code> avec lanceurs console dédiés <code>auditcraft-cli.exe</code> et <code>ormvaa-native-host.exe</code>, signés par certificat Authenticode) et <strong>Linux</strong> (<code>.deb</code>, <code>.rpm</code>, <code>.tar.gz</code>), accompagnés d'empreintes <code>SHA256SUMS.txt</code> signées GPG et d'attestations cryptographiques de provenance <strong>GitHub SLSA</strong>.
</p>

<!-- ==================== CONCLUSION GÉNÉRALE ==================== -->
<div id="conclusion" class="chapter-header">
  <div class="chapter-kicker">Bilan &amp; Ouverture</div>
  <h1 class="chapter-title">Conclusion Générale et Perspectives</h1>
</div>

<p>
  Ce projet de <strong>Semestre 5</strong> mené à l'<strong>Université Chouaib Doukkali</strong> nous a permis de concevoir et de mener à maturité <strong>AuditCraft v2.1.0</strong>, une suite complète d'audit de cyber-hygiène et d'évaluation de surface d'attaque répondant concrètement aux référentiels internationaux <strong>CIS Controls v8</strong> et aux exigences nationales marocaines de la <strong>DGSSI (DNSSI)</strong>.
</p>

<p>
  Sur le plan technique et architectural, la réalisation d'AuditCraft démontre la pertinence des avancées majeures de <strong>Java 25 LTS</strong> pour l'ingénierie des outils de sécurité système : l'alliance des <em>Threads Virtuels</em> (Project Loom) et d'un sémaphore adaptatif abaisse le temps d'un audit complet de 15 règles sous la demi-seconde ; l'API <em>Foreign Function &amp; Memory</em> (FFM) offre une introspection matérielle fiable sans la fragilité de JNI ; et la modélisation par types scellés garantit mathématiquement une évaluation à fermeture sécurisée (<em>Fail-Closed</em>). L'intégration d'une extension <strong>Chrome Manifest V3</strong> via un pont binaire Little-Endian résilient à la limite de 1 Mio, complétée par un assistant visuel <strong>Python 3 / Gemini</strong> respectueux de la confidentialité (DPAPI, zéro écriture disque, filtrage anti-PII et verrouillage d'origine), illustre par ailleurs comment combiner supervision locale et intelligence artificielle générative sans compromis sur le modèle Zero-Trust.
</p>

<p>
  Sur le plan pédagogique et personnel, ce projet polyglotte de plus de <strong>21 680 lignes de code</strong> et <strong>103 tests automatisés</strong> a constitué une opportunité exceptionnelle de mobiliser transversalement nos acquis en systèmes d'exploitation (noyau Linux, PAM, nftables, registre et sécurité Windows), en programmation concurrente, en sécurité applicative (prévention CWE-78, XSS/CSP, Supply-Chain SBOM/SLSA) et en développement web moderne (React 19 / TypeScript).
</p>

<h2>Perspectives d'évolution</h2>
<p>
  Plusieurs axes d'enrichissement s'ouvrent naturellement pour faire évoluer AuditCraft vers une plateforme de gouvernance de flotte à l'échelle d'une grande administration ou d'un campus universitaire :
</p>
<ul>
  <li><strong>Console centrale d'agrégation de flotte en mTLS :</strong> ajout d'un collecteur serveur léger recevant périodiquement les rapports SARIF/JSON signés des terminaux via TLS mutuel afin de suivre l'évolution temporelle du score de conformité de centaines de postes et d'alerter le SOC en cas de dérive (<em>configuration drift</em>).</li>
  <li><strong>Extension du moteur aux postes macOS (Apple Silicon) :</strong> implémentation des sondes équivalentes pour FileVault (<code>fdesetup</code>), le pare-feu applicatif macOS / <code>pf</code>, System Integrity Protection (SIP), Gatekeeper et les profils MDM.</li>
  <li><strong>Assistant de remédiation transactionnel et réversible :</strong> génération de scripts Ansible / GPO signés avec création automatique d'un point de restauration préalable avant l'application supervisée d'un durcissement système.</li>
  <li><strong>Cartographie étendue ISO/IEC 27001:2022 &amp; Loi 09-08 :</strong> enrichissement des métadonnées de rapport pour produire directement les matrices de preuves destinées aux audits de certification ISO 27001 Annexe A et de conformité CNDP.</li>
</ul>

<!-- ==================== BIBLIOGRAPHIE ==================== -->
<div id="biblio" class="chapter-header">
  <div class="chapter-kicker">Sources &amp; Standards</div>
  <h1 class="chapter-title">Références Normatives et Bibliographiques</h1>
</div>

<ol style="font-size:9.2pt; line-height:1.48;">
  <li><strong>DGSSI — Royaume du Maroc</strong>, <em>Directive Nationale de la Sécurité des Systèmes d'Information (DNSSI) &amp; Loi n° 05-20 relative à la cybersécurité</em>, Administration de la Défense Nationale, Rabat (dgssi.gov.ma).</li>
  <li><strong>Center for Internet Security (CIS)</strong>, <em>CIS Critical Security Controls Version 8.0 / 8.1 — Implementation Groups IG1, IG2 &amp; IG3</em>, Center for Internet Security, Inc. (cisecurity.org).</li>
  <li><strong>OpenJDK / Oracle Corporation</strong>, <em>JDK 25 Long-Term Support Documentation — Virtual Threads (JEP 444), Foreign Function &amp; Memory API (JEP 454), Sealed Classes &amp; Pattern Matching</em>, 2025–2026 (openjdk.org/projects/jdk/25).</li>
  <li><strong>OSHI Project</strong>, <em>Operating System and Hardware Information Library for Java — Module <code>oshi-core-ffm</code> v7.9.0</em>, GitHub / Maven Central, 2026.</li>
  <li><strong>Google Chrome Developers</strong>, <em>Chrome Extensions Manifest V3 Architecture, Native Messaging Binary Protocol Specification &amp; Enterprise Managed Policies</em>, Google LLC (developer.chrome.com/docs/extensions).</li>
  <li><strong>OASIS Standard</strong>, <em>Static Analysis Results Interchange Format (SARIF) Version 2.1.0</em>, Organization for the Advancement of Structured Information Standards (docs.oasis-open.org/sarif/sarif/v2.1.0).</li>
  <li><strong>OWASP &amp; Ecma International</strong>, <em>CycloneDX Software Bill of Materials (SBOM) Specification v1.6 (ECMA-424)</em> &amp; <em>Open Source Vulnerabilities (OSV.dev) API Specification</em>, 2025–2026.</li>
  <li><strong>MITRE Corporation</strong>, <em>Common Weakness Enumeration — CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') &amp; CWE-79: Cross-site Scripting (XSS)</em> (cwe.mitre.org).</li>
</ol>

</body>
</html>
"""

def main():
    HTML_PATH.write_text(HTML_BODY, encoding="utf-8")
    print(f"HTML report successfully generated at: {HTML_PATH} ({HTML_PATH.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
