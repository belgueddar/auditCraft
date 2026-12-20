#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Générateur du Poster Académique Grand Format ISO A2 (420 mm × 594 mm)
Université Chouaib Doukkali — El Jadida — Semestre 5 (S5)
Soutenance / Présentation : 25 Décembre 2026
Projet : AuditCraft v2.1.0 (CIS Controls v8 & Directives DGSSI)
"""

from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
HTML_PATH = OUT_DIR / "poster_a2_auditcraft_s5.html"

CSS = r"""
@page {
  size: 420mm 594mm;
  margin: 0;
}

* {
  box-sizing: border-box;
}

html, body {
  margin: 0;
  padding: 0;
  width: 420mm;
  height: 594mm;
  font-family: 'Lato', 'Liberation Sans', sans-serif;
  color: #0f172a;
  background: #f1f5f9;
  overflow: hidden;
}

.poster {
  width: 420mm;
  height: 594mm;
  position: relative;
  background: #f1f5f9;
  overflow: hidden;
}

/* ==================== HEADER HERO ==================== */
.header {
  background: linear-gradient(135deg, #0b1120 0%, #1e3a8a 56%, #0f766e 100%);
  color: #ffffff;
  padding: 7.5mm 12mm 8mm 12mm;
  border-bottom: 2.2mm solid #14b8a6;
}

.inst-bar {
  display: table;
  width: 100%;
  border-bottom: 0.4mm solid rgba(255, 255, 255, 0.22);
  padding-bottom: 2.5mm;
  margin-bottom: 4.5mm;
  font-size: 10.5pt;
  font-weight: 700;
  letter-spacing: 0.9pt;
  text-transform: uppercase;
  color: #cbd5e1;
}

.inst-left {
  display: table-cell;
  text-align: left;
}

.inst-right {
  display: table-cell;
  text-align: right;
  color: #5eead4;
  font-weight: 800;
}

.hero-grid {
  display: table;
  width: 100%;
}

.hero-logo-cell {
  display: table-cell;
  width: 34mm;
  vertical-align: middle;
}

.hero-logo-wrap {
  width: 29mm;
  height: 29mm;
  background: rgba(255, 255, 255, 0.1);
  border: 0.6mm solid rgba(94, 234, 212, 0.6);
  border-radius: 6mm;
  padding: 2mm;
  text-align: center;
}

.hero-logo-wrap img {
  width: 100%;
  height: 100%;
  border-radius: 4.5mm;
}

.hero-title-cell {
  display: table-cell;
  vertical-align: middle;
  padding: 0 7mm 0 2mm;
}

.date-pill {
  display: inline-block;
  background: #14b8a6;
  color: #042f2e;
  font-size: 10.5pt;
  font-weight: 900;
  text-transform: uppercase;
  letter-spacing: 1.1pt;
  padding: 1.4mm 4.5mm;
  border-radius: 20mm;
  margin-bottom: 2.5mm;
}

.poster-title {
  font-size: 26.5pt;
  font-weight: 900;
  line-height: 1.14;
  margin: 0 0 2.2mm 0;
  color: #ffffff;
  letter-spacing: -0.2pt;
}

.poster-subtitle {
  font-size: 12.8pt;
  font-weight: 500;
  line-height: 1.35;
  color: #e2e8f0;
  margin: 0;
}

.hero-meta-cell {
  display: table-cell;
  width: 92mm;
  vertical-align: middle;
}

.author-box {
  background: rgba(15, 23, 42, 0.72);
  border: 0.5mm solid rgba(148, 163, 184, 0.45);
  border-left: 1.8mm solid #2dd4bf;
  border-radius: 3.5mm;
  padding: 3.5mm 4.5mm;
  font-size: 10.8pt;
  line-height: 1.45;
}

.author-univ {
  font-size: 11.5pt;
  font-weight: 900;
  color: #5eead4;
  text-transform: uppercase;
  letter-spacing: 0.5pt;
  margin-bottom: 1.5mm;
}

.author-line {
  color: #f8fafc;
  margin-bottom: 0.8mm;
}

.author-line span {
  color: #94a3b8;
  font-weight: 700;
}

/* ==================== KPI STRIP ==================== */
.kpi-strip {
  padding: 4.5mm 10mm 1.5mm 10mm;
}

.kpi-table {
  display: table;
  width: 100%;
  border-collapse: separate;
  border-spacing: 3.5mm 0;
}

.kpi-item {
  display: table-cell;
  width: 20%;
  background: #ffffff;
  border: 0.45mm solid #cbd5e1;
  border-top: 1.6mm solid #0d9488;
  border-radius: 3mm;
  padding: 2.8mm 3mm;
  text-align: center;
}

.kpi-item.navy {
  border-top-color: #1e3a8a;
}

.kpi-num {
  font-size: 21pt;
  font-weight: 900;
  color: #0f172a;
  line-height: 1.08;
}

.kpi-num span {
  color: #0f766e;
}

.kpi-item.navy .kpi-num span {
  color: #1e3a8a;
}

.kpi-cap {
  font-size: 9.4pt;
  font-weight: 800;
  text-transform: uppercase;
  color: #475569;
  margin-top: 1mm;
  letter-spacing: 0.3pt;
}

/* ==================== MAIN 2-COLUMN GRID ==================== */
.main-columns {
  display: table;
  width: 100%;
  padding: 2mm 8.5mm 0 8.5mm;
  border-collapse: separate;
  border-spacing: 5mm 0;
}

.col {
  display: table-cell;
  width: 50%;
  vertical-align: top;
}

/* ==================== SECTION CARDS ==================== */
.card {
  background: #ffffff;
  border: 0.45mm solid #cbd5e1;
  border-radius: 3.5mm;
  margin-bottom: 4.5mm;
  overflow: hidden;
}

.card-hdr {
  background: #0f172a;
  color: #ffffff;
  padding: 2.5mm 4.5mm;
  display: table;
  width: 100%;
}

.card-hdr.teal {
  background: linear-gradient(90deg, #0f766e 0%, #115e59 100%);
}

.card-hdr.blue {
  background: linear-gradient(90deg, #1e3a8a 0%, #1e293b 100%);
}

.sec-num {
  display: table-cell;
  width: 10mm;
  font-size: 12pt;
  font-weight: 900;
  color: #5eead4;
  vertical-align: middle;
}

.sec-title {
  display: table-cell;
  font-size: 13.5pt;
  font-weight: 900;
  letter-spacing: 0.3pt;
  text-transform: uppercase;
  vertical-align: middle;
}

.card-body {
  padding: 3.8mm 4.5mm;
  font-size: 10.6pt;
  line-height: 1.38;
  color: #1e293b;
}

.card-body p {
  margin: 0 0 2.4mm 0;
  text-align: justify;
}

.card-body ul {
  margin: 1.2mm 0 1.5mm 0;
  padding-left: 5mm;
}

.card-body li {
  margin-bottom: 1.5mm;
  text-align: justify;
}

code {
  font-family: 'Fira Code', 'DejaVu Sans Mono', monospace;
  font-size: 9.2pt;
  background: #f1f5f9;
  color: #0f172a;
  padding: 0.3mm 1.3mm;
  border-radius: 1mm;
  border: 0.25mm solid #cbd5e1;
}

/* ==================== 2x2 INVARIANT MINI-GRID ==================== */
.inv-grid {
  display: table;
  width: 100%;
  border-collapse: separate;
  border-spacing: 2.2mm;
  margin-top: 1.5mm;
}

.inv-row {
  display: table-row;
}

.inv-cell {
  display: table-cell;
  width: 50%;
  background: #f8fafc;
  border: 0.35mm solid #cbd5e1;
  border-left: 1.3mm solid #0d9488;
  border-radius: 2mm;
  padding: 2.2mm 2.8mm;
  vertical-align: top;
}

.inv-cell.blue {
  border-left-color: #1e3a8a;
}

.inv-title {
  font-size: 10.2pt;
  font-weight: 900;
  color: #0f172a;
  margin-bottom: 0.6mm;
}

.inv-desc {
  font-size: 9.4pt;
  line-height: 1.3;
  color: #475569;
}

/* ==================== FORMULA BAR ==================== */
.formula-strip {
  background: #eff6ff;
  border: 0.4mm solid #93c5fd;
  border-left: 1.4mm solid #1e3a8a;
  border-radius: 2mm;
  padding: 2mm 2.5mm;
  margin-bottom: 2.6mm;
  text-align: center;
  font-size: 9.6pt;
  font-weight: 700;
  color: #0f172a;
  white-space: nowrap;
}

/* ==================== POSTER TABLES ==================== */
table.p-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 8.8pt;
  margin-top: 1.5mm;
}

table.p-table th {
  background: #0f172a;
  color: #ffffff;
  padding: 1.5mm 2mm;
  text-align: left;
  font-weight: 800;
  font-size: 8.5pt;
  border: 0.25mm solid #0f172a;
}

table.p-table td {
  padding: 1.25mm 2mm;
  border: 0.25mm solid #cbd5e1;
  line-height: 1.24;
  vertical-align: middle;
}

table.p-table tr:nth-child(even) {
  background: #f8fafc;
}

.pill-w {
  display: inline-block;
  background: #e0f2fe;
  color: #0369a1;
  font-weight: 900;
  padding: 0.2mm 1.5mm;
  border-radius: 1mm;
  font-size: 8.2pt;
}

.pill-cat {
  display: inline-block;
  background: #f0fdfa;
  color: #0f766e;
  font-weight: 800;
  padding: 0.2mm 1.4mm;
  border-radius: 1mm;
  font-size: 8pt;
}

/* ==================== SCREENSHOTS SHOWCASE ==================== */
.screens-grid {
  display: table;
  width: 100%;
  border-collapse: separate;
  border-spacing: 3mm 0;
  margin-top: 1mm;
}

.screen-col {
  display: table-cell;
  width: 50%;
  vertical-align: top;
  background: #f8fafc;
  border: 0.35mm solid #cbd5e1;
  border-radius: 2.2mm;
  padding: 2mm;
}

.screen-col img {
  width: 100%;
  height: auto;
  border-radius: 1.4mm;
  border: 0.25mm solid #cbd5e1;
}

.screen-cap {
  font-size: 9pt;
  line-height: 1.28;
  color: #334155;
  margin-top: 1.5mm;
}

.screen-cap strong {
  color: #0f172a;
}

/* ==================== FEATURE PILLS / HIGHLIGHTS ==================== */
.hi-grid {
  display: table;
  width: 100%;
  border-collapse: separate;
  border-spacing: 2.2mm;
  margin: 1mm 0;
}

.hi-cell {
  display: table-cell;
  width: 33.33%;
  background: #f0fdfa;
  border: 0.35mm solid #99f6e4;
  border-top: 1.1mm solid #0f766e;
  border-radius: 2mm;
  padding: 2.2mm 2.5mm;
  vertical-align: top;
}

.hi-cell.navy {
  background: #eff6ff;
  border-color: #bfdbfe;
  border-top-color: #1e3a8a;
}

.hi-t {
  font-size: 9.8pt;
  font-weight: 900;
  color: #0f172a;
  margin-bottom: 0.8mm;
}

.hi-d {
  font-size: 8.9pt;
  line-height: 1.28;
  color: #334155;
}

/* ==================== FOOTER ==================== */
.footer {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: #0b1120;
  color: #e2e8f0;
  border-top: 1.6mm solid #14b8a6;
  padding: 3.5mm 12mm;
  display: table;
  width: 100%;
  font-size: 10.2pt;
  font-weight: 700;
  letter-spacing: 0.4pt;
}

.f-left { display: table-cell; text-align: left; }
.f-mid  { display: table-cell; text-align: center; color: #5eead4; font-weight: 900; }
.f-right{ display: table-cell; text-align: right; color: #cbd5e1; }
"""

SVG_POSTER_ARCH = r"""
<svg viewBox="0 0 740 315" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Lato','Liberation Sans',sans-serif;">
  <defs>
    <marker id="paTeal" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 Z" fill="#0d9488"/>
    </marker>
    <marker id="paBlue" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 Z" fill="#1e3a8a"/>
    </marker>
  </defs>
  <rect x="2" y="2" width="736" height="311" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.4"/>

  <!-- Tier 1: React 19 Workbench -->
  <rect x="14" y="14" width="215" height="94" rx="6" fill="#eff6ff" stroke="#1e3a8a" stroke-width="1.6"/>
  <rect x="14" y="14" width="215" height="23" rx="6" fill="#1e3a8a"/>
  <text x="121" y="30" text-anchor="middle" fill="#ffffff" font-size="10.5" font-weight="900">1. Atelier Web React 19</text>
  <text x="24" y="51" fill="#0f172a" font-size="9.2" font-weight="700">TypeScript 5 · auditcraft.dev</text>
  <text x="24" y="66" fill="#334155" font-size="8.6">• Simulateur GUI &amp; Calibration v2.1</text>
  <text x="24" y="80" fill="#334155" font-size="8.6">• Inspecteur Binaire 4-Octets LE</text>
  <text x="24" y="95" fill="#0f766e" font-size="8.5" font-weight="800">• Packager PKZIP CRC-32 (107 fichiers)</text>

  <!-- Tier 2: Chrome MV3 -->
  <rect x="256" y="14" width="470" height="94" rx="6" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.6"/>
  <rect x="256" y="14" width="470" height="23" rx="6" fill="#0f766e"/>
  <text x="491" y="30" text-anchor="middle" fill="#ffffff" font-size="10.5" font-weight="900">2. Extension Compagnon Chrome Manifest V3</text>

  <rect x="268" y="44" width="142" height="56" rx="4" fill="#ffffff" stroke="#99f6e4"/>
  <text x="339" y="58" text-anchor="middle" fill="#0f172a" font-size="9" font-weight="800">Popup &amp; Side Panel</text>
  <text x="275" y="72" fill="#334155" font-size="8.2">• Posture FR/EN temps réel</text>
  <text x="275" y="85" fill="#334155" font-size="8.2">• Opt-in IA par session</text>

  <rect x="420" y="44" width="146" height="56" rx="4" fill="#ffffff" stroke="#99f6e4"/>
  <text x="493" y="58" text-anchor="middle" fill="#0f172a" font-size="9" font-weight="800">Service Worker ESM</text>
  <text x="427" y="72" fill="#334155" font-size="8.2">• API chrome.management</text>
  <text x="427" y="85" fill="#334155" font-size="8.2">• Révocation &lt;all_urls&gt;</text>

  <rect x="576" y="44" width="138" height="56" rx="4" fill="#ffffff" stroke="#99f6e4"/>
  <text x="645" y="58" text-anchor="middle" fill="#0f172a" font-size="9" font-weight="800">Politiques Entreprise</text>
  <text x="583" y="72" fill="#334155" font-size="8.2">• Verrou origine HTTP(S)</text>
  <text x="583" y="85" fill="#334155" font-size="8.2">• Kill-switch GPO / 15 min</text>

  <line x1="229" y1="61" x2="252" y2="61" stroke="#1e3a8a" stroke-width="1.8" stroke-dasharray="4,3" marker-end="url(#paBlue)"/>

  <!-- Binary IPC Bus -->
  <rect x="14" y="122" width="712" height="27" rx="5" fill="#0f172a"/>
  <text x="370" y="139" text-anchor="middle" fill="#5eead4" font-size="9.6" font-weight="900">
    BUS IPC CHROME NATIVE MESSAGING  ·  En-tête uint32 Little-Endian (4 octets) + JSON UTF-8 (&le; 1 Mio) + Recalcul SHA-256
  </text>

  <line x1="390" y1="108" x2="390" y2="120" stroke="#0d9488" stroke-width="2.2" marker-end="url(#paTeal)"/>
  <line x1="620" y1="108" x2="620" y2="120" stroke="#0d9488" stroke-width="2.2" marker-end="url(#paTeal)"/>
  <line x1="250" y1="149" x2="250" y2="164" stroke="#0d9488" stroke-width="2.2" marker-end="url(#paTeal)"/>
  <line x1="620" y1="149" x2="620" y2="164" stroke="#0d9488" stroke-width="2.2" marker-end="url(#paTeal)"/>

  <!-- Tier 3: Java 25 Engine -->
  <rect x="14" y="166" width="482" height="136" rx="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
  <rect x="14" y="166" width="482" height="23" rx="6" fill="#0f172a"/>
  <text x="255" y="182" text-anchor="middle" fill="#ffffff" font-size="10.2" font-weight="900">3. Moteur Endpoint Java 25 LTS (ma.ormvaa.cyberaudit)</text>

  <rect x="24" y="196" width="146" height="62" rx="4" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="97" y="210" text-anchor="middle" fill="#1e3a8a" font-size="9" font-weight="800">Concurrence Loom</text>
  <text x="31" y="224" fill="#334155" font-size="8.1">• Threads Virtuels JDK 25</text>
  <text x="31" y="237" fill="#334155" font-size="8.1">• Sémaphore Win:4 / Lin:8</text>
  <text x="31" y="250" fill="#0f766e" font-size="8.1" font-weight="800">• Sealed Fail-Closed</text>

  <rect x="180" y="196" width="150" height="62" rx="4" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="255" y="210" text-anchor="middle" fill="#1e3a8a" font-size="9" font-weight="800">Sondes &amp; Catalogues</text>
  <text x="187" y="224" fill="#334155" font-size="8.1">• 15 Règles CIS / DGSSI</text>
  <text x="187" y="237" fill="#334155" font-size="8.1">• 20 Commandes Allowlist</text>
  <text x="187" y="250" fill="#0f766e" font-size="8.1" font-weight="800">• Forensique Navigateurs</text>

  <rect x="340" y="196" width="146" height="62" rx="4" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="413" y="210" text-anchor="middle" fill="#1e3a8a" font-size="9" font-weight="800">GUI, CLI &amp; Exports</text>
  <text x="347" y="224" fill="#334155" font-size="8.1">• Swing HiDPI FlatLaf 3.8</text>
  <text x="347" y="237" fill="#334155" font-size="8.1">• HTML5 CSP / JSON SIEM</text>
  <text x="347" y="250" fill="#0f766e" font-size="8.1" font-weight="800">• OASIS SARIF 2.1.0</text>

  <rect x="24" y="264" width="462" height="30" rx="4" fill="#eff6ff" stroke="#93c5fd"/>
  <text x="255" y="283" text-anchor="middle" fill="#1e3a8a" font-size="8.6" font-weight="800">
    API FFM (oshi-core-ffm 7.9.0, Sans JNI) · Windows 10/11 (CIM/BitLocker/VBS) &amp; Linux (nftables/PAM/LUKS2/LSM)
  </text>

  <!-- Tier 4: Python Decision Host -->
  <rect x="510" y="166" width="216" height="136" rx="6" fill="#ffffff" stroke="#0f766e" stroke-width="1.6"/>
  <rect x="510" y="166" width="216" height="23" rx="6" fill="#0f766e"/>
  <text x="618" y="182" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="900">4. Hôte IA Python 3 Zero-Dep</text>
  <text x="520" y="204" fill="#0f172a" font-size="8.6" font-weight="800">ma.ormvaa.cyberaudit.decision</text>
  <text x="520" y="219" fill="#334155" font-size="8.2">• Clé chiffrée DPAPI / chmod 0600</text>
  <text x="520" y="233" fill="#334155" font-size="8.2">• RAM uniquement (&le; 500 Kio)</text>
  <text x="520" y="247" fill="#334155" font-size="8.2">• Censure Regex Clés / CB / Emails</text>
  <text x="520" y="261" fill="#334155" font-size="8.2">• Anti-Prompt Injection visuel</text>
  <rect x="520" y="269" width="196" height="24" rx="4" fill="#f0fdfa" stroke="#5eead4"/>
  <text x="618" y="285" text-anchor="middle" fill="#0f766e" font-size="8.6" font-weight="900">Gemini 3.5 Flash-Lite REST</text>
</svg>
"""

SVG_POSTER_WEIGHTS = r"""
<svg viewBox="0 0 740 128" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Lato','Liberation Sans',sans-serif;">
  <rect x="1" y="1" width="738" height="126" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="16" y="21" fill="#0f172a" font-size="10" font-weight="900">Répartition des 100 Points par Domaine CIS/DGSSI</text>

  <!-- Stacked horizontal bar (total width = 460px) -->
  <rect x="16" y="31" width="119.6" height="26" fill="#1e3a8a"/>
  <text x="75" y="48" text-anchor="middle" fill="#ffffff" font-size="9" font-weight="800">Réseau 26%</text>

  <rect x="135.6" y="31" width="115" height="26" fill="#0f766e"/>
  <text x="193" y="48" text-anchor="middle" fill="#ffffff" font-size="9" font-weight="800">Identité 25%</text>

  <rect x="250.6" y="31" width="69" height="26" fill="#0d9488"/>
  <text x="285" y="48" text-anchor="middle" fill="#ffffff" font-size="8.5" font-weight="800">Data 15%</text>

  <rect x="319.6" y="31" width="69" height="26" fill="#2563eb"/>
  <text x="354" y="48" text-anchor="middle" fill="#ffffff" font-size="8.5" font-weight="800">Noyau 15%</text>

  <rect x="388.6" y="31" width="59.8" height="26" fill="#14b8a6"/>
  <text x="418" y="48" text-anchor="middle" fill="#042f2e" font-size="8.5" font-weight="900">Patch 13%</text>

  <rect x="448.4" y="31" width="27.6" height="26" fill="#475569"/>
  <text x="462" y="48" text-anchor="middle" fill="#ffffff" font-size="8" font-weight="800">6%</text>

  <!-- Legend row under bar -->
  <text x="16" y="76" fill="#334155" font-size="8.6">
    • Réseau &amp; Périmètre (26 pts)  ·  Identité &amp; Accès (25 pts)  ·  Protection Données (15 pts)
  </text>
  <text x="16" y="92" fill="#334155" font-size="8.6">
    • Durcissement Poste (15 pts)  ·  Correctifs &amp; Apps (13 pts)  ·  Journalisation Audit (6 pts)
  </text>
  <text x="16" y="112" fill="#0f766e" font-size="8.8" font-weight="800">
    Sceau Cryptographique : SHA-256 déterministe sur chaque rapport + Empreinte matérielle FFM
  </text>

  <!-- Right side SOC Thresholds -->
  <rect x="494" y="14" width="232" height="100" rx="5" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="610" y="30" text-anchor="middle" fill="#0f172a" font-size="9.5" font-weight="900">Classification SOC (RiskLevel)</text>

  <rect x="504" y="38" width="102" height="31" rx="3" fill="#dcfce7" stroke="#86efac"/>
  <text x="555" y="52" text-anchor="middle" fill="#166534" font-size="8.6" font-weight="900">EXCELLENT</text>
  <text x="555" y="64" text-anchor="middle" fill="#166534" font-size="8.2" font-weight="700">Score 85 – 100</text>

  <rect x="614" y="38" width="102" height="31" rx="3" fill="#fef9c3" stroke="#fde047"/>
  <text x="665" y="52" text-anchor="middle" fill="#854d0e" font-size="8.6" font-weight="900">MODERATE</text>
  <text x="665" y="64" text-anchor="middle" fill="#854d0e" font-size="8.2" font-weight="700">Score 65 – 84</text>

  <rect x="504" y="75" width="102" height="31" rx="3" fill="#ffedd5" stroke="#fdba74"/>
  <text x="555" y="89" text-anchor="middle" fill="#9a3412" font-size="8.6" font-weight="900">HIGH_RISK</text>
  <text x="555" y="101" text-anchor="middle" fill="#9a3412" font-size="8.2" font-weight="700">Score 40 – 64</text>

  <rect x="614" y="75" width="102" height="31" rx="3" fill="#fee2e2" stroke="#fca5a5"/>
  <text x="665" y="89" text-anchor="middle" fill="#991b1b" font-size="8.6" font-weight="900">CRITICAL</text>
  <text x="665" y="101" text-anchor="middle" fill="#991b1b" font-size="8.2" font-weight="700">Score 0 – 39</text>
</svg>
"""

SVG_POSTER_CICD = r"""
<svg viewBox="0 0 740 112" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:'Lato','Liberation Sans',sans-serif;">
  <defs>
    <marker id="pcArr" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
      <path d="M0,0 L7,3.5 L0,7 Z" fill="#0f766e"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="110" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <text x="16" y="20" fill="#0f172a" font-size="9.6" font-weight="900">Chaîne DevSecOps Multi-OS &amp; Sécurité Supply-Chain (GitHub Actions Ubuntu &amp; Windows)</text>

  <rect x="14" y="30" width="130" height="70" rx="5" fill="#ffffff" stroke="#1e3a8a" stroke-width="1.4"/>
  <text x="79" y="47" text-anchor="middle" fill="#1e3a8a" font-size="9" font-weight="900">1. Tests Polyglottes</text>
  <text x="79" y="62" text-anchor="middle" fill="#334155" font-size="8.1">71 JUnit 6 (JDK 25)</text>
  <text x="79" y="75" text-anchor="middle" fill="#334155" font-size="8.1">16 Python unittest</text>
  <text x="79" y="88" text-anchor="middle" fill="#334155" font-size="8.1">16 Vitest + AST PS1</text>

  <line x1="144" y1="65" x2="158" y2="65" stroke="#0f766e" stroke-width="1.8" marker-end="url(#pcArr)"/>

  <rect x="162" y="30" width="132" height="70" rx="5" fill="#ffffff" stroke="#0f766e" stroke-width="1.4"/>
  <text x="228" y="47" text-anchor="middle" fill="#0f766e" font-size="9" font-weight="900">2. SBOM &amp; CVE Gate</text>
  <text x="228" y="62" text-anchor="middle" fill="#334155" font-size="8.1">CycloneDX 1.6 JSON</text>
  <text x="228" y="75" text-anchor="middle" fill="#334155" font-size="8.1">Scan API OSV.dev</text>
  <text x="228" y="88" text-anchor="middle" fill="#0f766e" font-size="8" font-weight="800">0 CVE Tolérée</text>

  <line x1="294" y1="65" x2="308" y2="65" stroke="#0f766e" stroke-width="1.8" marker-end="url(#pcArr)"/>

  <rect x="312" y="30" width="134" height="70" rx="5" fill="#ffffff" stroke="#1e3a8a" stroke-width="1.4"/>
  <text x="379" y="47" text-anchor="middle" fill="#1e3a8a" font-size="9" font-weight="900">3. Images Natives</text>
  <text x="379" y="62" text-anchor="middle" fill="#334155" font-size="8.1">jlink + jpackage</text>
  <text x="379" y="75" text-anchor="middle" fill="#334155" font-size="8.1">Win .exe / .msi</text>
  <text x="379" y="88" text-anchor="middle" fill="#334155" font-size="8.1">Linux .deb / .rpm</text>

  <line x1="446" y1="65" x2="460" y2="65" stroke="#0f766e" stroke-width="1.8" marker-end="url(#pcArr)"/>

  <rect x="464" y="30" width="124" height="70" rx="5" fill="#ffffff" stroke="#0f766e" stroke-width="1.4"/>
  <text x="526" y="47" text-anchor="middle" fill="#0f766e" font-size="9" font-weight="900">4. Smoke Tests IPC</text>
  <text x="526" y="62" text-anchor="middle" fill="#334155" font-size="8.1">CLI html/json/sarif</text>
  <text x="526" y="75" text-anchor="middle" fill="#334155" font-size="8.1">Trame 4B PING/PONG</text>
  <text x="526" y="88" text-anchor="middle" fill="#334155" font-size="8.1">Bundle MV3 ZIP</text>

  <line x1="588" y1="65" x2="602" y2="65" stroke="#0f766e" stroke-width="1.8" marker-end="url(#pcArr)"/>

  <rect x="606" y="30" width="120" height="70" rx="5" fill="#0f172a"/>
  <text x="666" y="47" text-anchor="middle" fill="#5eead4" font-size="9" font-weight="900">5. Signature SLSA</text>
  <text x="666" y="62" text-anchor="middle" fill="#e2e8f0" font-size="8.1">Authenticode PFX</text>
  <text x="666" y="75" text-anchor="middle" fill="#e2e8f0" font-size="8.1">SHA256SUMS + GPG</text>
  <text x="666" y="88" text-anchor="middle" fill="#5eead4" font-size="8" font-weight="800">Attestation SLSA</text>
</svg>
"""

HTML_POSTER = rf"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8" />
  <title>Poster A2 — AuditCraft v2.1.0 — Université Chouaib Doukkali (25 Décembre 2026)</title>
  <style>{CSS}</style>
</head>
<body>
<div class="poster">

  <!-- ==================== HERO HEADER ==================== -->
  <header class="header">
    <div class="inst-bar">
      <div class="inst-left">Royaume du Maroc · Ministère de l'Enseignement Supérieur, de la Recherche Scientifique et de l'Innovation</div>
      <div class="inst-right">Université Chouaib Doukkali — El Jadida · Semestre 5 (S5)</div>
    </div>

    <div class="hero-grid">
      <div class="hero-logo-cell">
        <div class="hero-logo-wrap">
          <img src="assets/app-icon.png" alt="AuditCraft Logo" />
        </div>
      </div>

      <div class="hero-title-cell">
        <div class="date-pill">Soutenance de Projet S5 &nbsp;·&nbsp; 25 Décembre 2026</div>
        <h1 class="poster-title">
          AuditCraft v2.1.0 : Suite Multiplateforme d'Audit de Cyber-Hygiène et de Surface d'Attaque des Postes Clients
        </h1>
        <p class="poster-subtitle">
          Alignement CIS Controls v8 &amp; Directives Nationales DGSSI (Maroc) — Moteur Java 25 LTS (Threads Virtuels &amp; API FFM), Extension Chrome Manifest V3, Hôte IA Zero-Trust &amp; Atelier React 19
        </p>
      </div>

      <div class="hero-meta-cell">
        <div class="author-box">
          <div class="author-univ">Département d'Informatique</div>
          <div class="author-line"><span>Réalisé par :</span> <strong>Monim BELGUEDDAR</strong></div>
          <div class="author-line"><span>Encadrement :</span> <strong>M. le Professeur du Module</strong></div>
          <div class="author-line"><span>Formation :</span> Filière Informatique — S5</div>
          <div class="author-line"><span>Présentation :</span> <strong>25 Décembre 2026</strong></div>
        </div>
      </div>
    </div>
  </header>

  <!-- ==================== KPI STRIP ==================== -->
  <section class="kpi-strip">
    <div class="kpi-table">
      <div class="kpi-item">
        <div class="kpi-num"><span>15</span> Règles</div>
        <div class="kpi-cap">Matrice CIS v8 &amp; DGSSI (100 pts)</div>
      </div>
      <div class="kpi-item navy">
        <div class="kpi-num"><span>20</span> Sondes</div>
        <div class="kpi-cap">Allowlist OS (Zéro CWE-78)</div>
      </div>
      <div class="kpi-item">
        <div class="kpi-num"><span>464</span> ms</div>
        <div class="kpi-cap">Scan Parallèle Project Loom</div>
      </div>
      <div class="kpi-item navy">
        <div class="kpi-num"><span>21 683</span></div>
        <div class="kpi-cap">Lignes de Code &amp; Tests (84 fichiers)</div>
      </div>
      <div class="kpi-item">
        <div class="kpi-num"><span>103</span> Tests</div>
        <div class="kpi-cap">JUnit 6 · Python · Vitest · SBOM</div>
      </div>
    </div>
  </section>

  <!-- ==================== MAIN 2-COLUMN CONTENT ==================== -->
  <main class="main-columns">

    <!-- ==================== LEFT COLUMN ==================== -->
    <div class="col">

      <!-- 01. CONTEXTE & INVARIANTS -->
      <section class="card">
        <div class="card-hdr blue">
          <div class="sec-num">01</div>
          <div class="sec-title">Contexte Réglementaire, Problématique &amp; Invariants</div>
        </div>
        <div class="card-body">
          <p>
            Les postes clients constituent le point d'entrée majeur des intrusions. Au Maroc, la <strong>Loi n° 05-20</strong> et la directive <strong>DNSSI de la DGSSI</strong> imposent un contrôle continu du durcissement système, complété par le standard international <strong>CIS Controls v8</strong>. Or, les outils existants sont souvent mono-OS, aveugles aux extensions de navigateurs modernes ou exposés aux injections shell. <strong>AuditCraft v2.1.0</strong> unifie l'audit Windows 10/11 et Linux autour de <strong>4 invariants de sécurité</strong> :
          </p>
          <div class="inv-grid">
            <div class="inv-row">
              <div class="inv-cell">
                <div class="inv-title">1. Évaluation Fail-Closed</div>
                <div class="inv-desc">Toute sonde en erreur, timeout ou privilège insuffisant vaut <strong>0 pt</strong> (aucun faux positif de conformité).</div>
              </div>
              <div class="inv-cell blue">
                <div class="inv-title">2. Zéro Interpolation Shell</div>
                <div class="inv-desc">Tableaux fixes d'arguments <code>ProcessBuilder</code> sur liste blanche immuable : éradication de <strong>CWE-78</strong>.</div>
              </div>
            </div>
            <div class="inv-row">
              <div class="inv-cell blue">
                <div class="inv-title">3. Isolation Binaire stdout</div>
                <div class="inv-desc">Redirection immédiate <code>System.setOut(System.err)</code> préservant le protocole binaire Chrome 4 octets LE.</div>
              </div>
              <div class="inv-cell">
                <div class="inv-title">4. Privacy-by-Design &amp; DPAPI</div>
                <div class="inv-desc">Clés API chiffrées DPAPI / <code>0600</code>, captures RAM éphémères (&le; 500 Kio) et censure regex anti-secrets/PII.</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- 02. ARCHITECTURE 4-TIERS -->
      <section class="card">
        <div class="card-hdr teal">
          <div class="sec-num">02</div>
          <div class="sec-title">Architecture Modulaire 4-Tiers &amp; Pont Native Messaging</div>
        </div>
        <div class="card-body" style="padding: 3mm 3.5mm;">
          {SVG_POSTER_ARCH}
        </div>
      </section>

      <!-- 03. SCORING & MATRICE DES 15 RÈGLES -->
      <section class="card" style="margin-bottom:0;">
        <div class="card-hdr">
          <div class="sec-num">03</div>
          <div class="sec-title">Modèle Mathématique Fail-Closed &amp; Matrice CIS / DGSSI</div>
        </div>
        <div class="card-body" style="padding: 3.2mm 4mm;">
          <div class="formula-strip">
            Score Global &nbsp;<em>S</em> = round( &Sigma;<sub><em>i</em>=1..15</sub> <em>w<sub>i</sub></em> &middot; <em>c</em>(<em>r<sub>i</sub></em>) ) &isin; [0, 100]
            &nbsp;&nbsp;|&nbsp;&nbsp;
            <code>PASS</code> = 1.0 &times; <em>w<sub>i</sub></em> &nbsp;·&nbsp; <code>WARN</code> = 0.5 &times; <em>w<sub>i</sub></em> &nbsp;·&nbsp; <code>FAIL / ERROR</code> = 0
          </div>

          {SVG_POSTER_WEIGHTS}

          <table class="p-table">
            <thead>
              <tr>
                <th style="width:7%;">ID</th>
                <th style="width:33%;">Contrôle de Sécurité Endpoint</th>
                <th style="width:27%;">Référentiels CIS v8 / DGSSI</th>
                <th style="width:8%;">Poids</th>
                <th style="width:25%;">Cible Technique Windows / Linux</th>
              </tr>
            </thead>
            <tbody>
              <tr><td><strong>R01</strong></td><td>Moindre Privilège Admin Local</td><td>CIS 5.4 · <code>DGSSI-IAM-01</code></td><td><span class="pill-w">8%</span></td><td>SID S-1-5-32-544, sudoers <code>NOPASSWD</code></td></tr>
              <tr><td><strong>R02</strong></td><td>Chiffrement Disque Intégral</td><td>CIS 3.6 · <code>DGSSI-DAT-02</code></td><td><span class="pill-w">10%</span></td><td>BitLocker CIM / LUKS2 &amp; <code>crypttab</code></td></tr>
              <tr><td><strong>R03</strong></td><td>Politique Pare-feu Hôte</td><td>CIS 4.4 · <code>DGSSI-NET-01</code></td><td><span class="pill-w">8%</span></td><td>NetFirewall / ufw, nftables <code>INPUT DROP</code></td></tr>
              <tr><td><strong>R04</strong></td><td>Antivirus / EDR &amp; MAC</td><td>CIS 10.1 · <code>DGSSI-END-01</code></td><td><span class="pill-w">8%</span></td><td>Defender Temps Réel / EDR, AppArmor</td></tr>
              <tr><td><strong>R05</strong></td><td>Verrouillage Session Inactive</td><td>CIS 4.3 · <code>DGSSI-IAM-04</code></td><td><span class="pill-w">5%</span></td><td>GPO &le; 600 s / DBus <code>idle-delay</code></td></tr>
              <tr><td><strong>R06</strong></td><td>Hygiène Correctifs &amp; Cache OS</td><td>CIS 7.3 · <code>DGSSI-PAT-01</code></td><td><span class="pill-w">8%</span></td><td>Windows Update / APT &lt; 14j sans verrou</td></tr>
              <tr><td><strong>R07</strong></td><td>Durcissement UAC &amp; Sudo PTY</td><td>CIS 4.7 · <code>DGSSI-IAM-03</code></td><td><span class="pill-w">6%</span></td><td>SecureDesktop UAC / sudo <code>use_pty</code></td></tr>
              <tr><td><strong>R08</strong></td><td>Accès Distant (RDP NLA / SSH)</td><td>CIS 12.2 · <code>DGSSI-NET-03</code></td><td><span class="pill-w">7%</span></td><td>RDP NLA=1 / <code>sshd -T</code> sans root/passwd</td></tr>
              <tr><td><strong>R09</strong></td><td>Blocage SMBv1 &amp; Multicast</td><td>CIS 4.8 · <code>DGSSI-NET-04</code></td><td><span class="pill-w">6%</span></td><td>SMBv1 off + Signature / Samba &amp; LLMNR</td></tr>
              <tr><td><strong>R10</strong></td><td>Contrôle Supports USB &amp; Autorun</td><td>CIS 10.3 · <code>DGSSI-DAT-04</code></td><td><span class="pill-w">5%</span></td><td>USBSTOR &amp; Autorun / Blacklist <code>usb-storage</code></td></tr>
              <tr><td><strong>R11</strong></td><td>Intégrité Noyau, VBS &amp; SecureBoot</td><td>CIS 10.5 · <code>DGSSI-END-03</code></td><td><span class="pill-w">7%</span></td><td>HVCI DeviceGuard / Lockdown, LSM, EFI</td></tr>
              <tr><td><strong>R12</strong></td><td>Journalisation &amp; Rétention Audit</td><td>CIS 8.2 · <code>DGSSI-LOG-01</code></td><td><span class="pill-w">6%</span></td><td>Security.evtx &ge; 192 Mo / <code>auditd</code> persistant</td></tr>
              <tr><td><strong>R13</strong></td><td>Politique Mots de Passe &amp; PAM</td><td>CIS 5.2 · <code>DGSSI-IAM-02</code></td><td><span class="pill-w">6%</span></td><td><code>secedit</code> (&ge; 12 car.) / <code>pwquality</code> &amp; lockout</td></tr>
              <tr><td><strong>R14</strong></td><td>Ports en Clair &amp; Écoutes Réseau</td><td>CIS 9.2 · <code>DGSSI-NET-05</code></td><td><span class="pill-w">5%</span></td><td>Sockets TCP / <code>/proc/net/tcp</code> (Telnet/FTP/DB)</td></tr>
              <tr><td><strong>R15</strong></td><td>Surface Extensions Navigateur</td><td>CIS 9.5 · <code>DGSSI-APP-02</code></td><td><span class="pill-w">5%</span></td><td>Forensique Chrome, Edge, Chromium, Firefox</td></tr>
            </tbody>
          </table>
        </div>
      </section>

    </div>

    <!-- ==================== RIGHT COLUMN ==================== -->
    <div class="col">

      <!-- 04. INNOVATIONS JAVA 25, DURCISSEMENTS V2.1 & IA ZERO-TRUST -->
      <section class="card">
        <div class="card-hdr teal">
          <div class="sec-num">04</div>
          <div class="sec-title">Ingénierie Java 25 LTS, Durcissements v2.1 &amp; IA Zero-Trust</div>
        </div>
        <div class="card-body">
          <div class="hi-grid">
            <div class="hi-cell navy">
              <div class="hi-t">Java 25 Loom &amp; API FFM</div>
              <div class="hi-d">Exécution parallèle par <strong>Threads Virtuels</strong> régulée par sémaphore (4 sous Windows, 8 sous Linux). Télémétrie matérielle sans JNI via <code>oshi-core-ffm</code> et empreinte <strong>SHA-256</strong>.</div>
            </div>
            <div class="hi-cell">
              <div class="hi-t">Durcissements Réels v2.1.0</div>
              <div class="hi-d">Détection des hôtes <strong>Docker/Podman</strong> laissant <code>INPUT ACCEPT</code> (R03), compatibilité Windows <strong>CLM/WDAC</strong> &amp; Entra ID (R01), et audit sur disque de <strong>17 permissions</strong> navigateur (R15).</div>
            </div>
            <div class="hi-cell navy">
              <div class="hi-t">Troncature IPC &le; 1 Mio</div>
              <div class="hi-d">Réduction multi-paliers automatique (<code>8192 → 0</code> car.) avec <strong>recalcul dynamique du sceau SHA-256</strong> évitant toute coupure du tube binaire Chrome Native Messaging.</div>
            </div>
          </div>

          <p style="margin-top:2.2mm; margin-bottom:1.5mm;">
            <strong>Moniteur Visuel Opt-in Python 3 &amp; Gemini 3.5 Flash-Lite (Zéro Dépendance Externe) :</strong>
          </p>
          <ul>
            <li><strong>Verrouillage strict d'origine &amp; permission éphémère :</strong> la permission <code>&lt;all_urls&gt;</code> n'est activée qu'après consentement explicite, verrouillée à l'onglet et au domaine HTTP(S) courants, plafonnée à <strong>15 minutes</strong> et immédiatement révoquée dès la fermeture du panneau latéral.</li>
            <li><strong>Protection contre l'exfiltration et l'injection de prompt :</strong> déduplication d'images SHA-256 en mémoire vive (aucun fichier disque), blocage des redirections HTTP (<code>NoRedirectHandler</code>), schéma JSON fermé anti-<em>Prompt Injection</em> et masquage regex des jetons (<code>AIza</code>, <code>sk-</code>, <code>ghp_</code>, <code>AKIA</code>, JWT), numéros de cartes bancaires et courriels.</li>
          </ul>
        </div>
      </section>

      <!-- 05. INTERFACES GRAPHIQUES & RÉSULTATS EXPÉRIMENTAUX -->
      <section class="card">
        <div class="card-hdr blue">
          <div class="sec-num">05</div>
          <div class="sec-title">Interfaces Réalisées &amp; Démonstration Expérimentale</div>
        </div>
        <div class="card-body" style="padding: 3.2mm 4mm;">
          <div class="screens-grid">
            <div class="screen-col">
              <img src="assets/auditcraft-desktop.png" alt="AuditCraft Audit Posture UI" />
              <div class="screen-cap">
                <strong>Vue A — Tableau de Bord « Audit Posture » :</strong> Scan parallèle Loom de 15 règles en <strong>464 ms</strong> (Score <strong>92/100 EXCELLENT</strong>). Mise en évidence sur <code>ws-dev-docker-04.ormvaa.ma</code> d'une politique <code>INPUT ACCEPT</code> exposée malgré les chaînes Docker (R03 = FAIL), avec commande de remédiation et dérogation RSSI motivée.
              </div>
            </div>
            <div class="screen-col">
              <img src="assets/auditcraft-source.png" alt="AuditCraft Source & Builds Workbench" />
              <div class="screen-cap">
                <strong>Vue B — Atelier « Source &amp; Builds » (React 19) :</strong> Navigation instantanée (<code>Ctrl+K</code>) à travers les <strong>107 fichiers</strong> certifiés de la release (Java 25, i18n FR/EN, scripts PowerShell/Bash et extension MV3), simulateur protocolaire hexadécimal 4 octets LE et génération client d'archives <strong>PKZIP CRC-32</strong>.
              </div>
            </div>
          </div>

          <table class="p-table" style="margin-top:3mm;">
            <thead>
              <tr>
                <th style="width:32%;">Composant Logiciel</th>
                <th style="width:22%;">Technologie</th>
                <th style="width:16%;">Volumétrie</th>
                <th style="width:30%;">Validation &amp; Livrables</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>Moteur Endpoint &amp; GUI/CLI</strong></td>
                <td>Java 25 LTS · FlatLaf 3.8</td>
                <td><strong>13 874 LOC</strong> (55 fich.)</td>
                <td><strong>71 tests JUnit 6 / Mockito 5</strong> · HTML5, JSON, SARIF</td>
              </tr>
              <tr>
                <td><strong>Hôte Décisionnel Visuel IA</strong></td>
                <td>Python 3.12+ (Stdlib pure)</td>
                <td><strong>1 030 LOC</strong> (2 fich.)</td>
                <td><strong>16 tests unittest</strong> (0.097 s) · DPAPI &amp; Redaction</td>
              </tr>
              <tr>
                <td><strong>Compagnon Navigateur</strong></td>
                <td>Chrome Manifest V3 ESM</td>
                <td><strong>2 423 LOC</strong> (15 fich.)</td>
                <td>Popup, Side Panel FR/EN, <code>managed_schema.json</code></td>
              </tr>
              <tr>
                <td><strong>Atelier Web &amp; Simulateur</strong></td>
                <td>React 19 · TypeScript 5</td>
                <td><strong>4 356 LOC</strong> (12 fich.)</td>
                <td><strong>16 tests Vitest</strong> · Simulateur LE &amp; Bundler ZIP</td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <!-- 06. DEVSECOPS, EXPORTS SOC & CONCLUSION -->
      <section class="card" style="margin-bottom:0;">
        <div class="card-hdr">
          <div class="sec-num">06</div>
          <div class="sec-title">Pipeline DevSecOps, Intégration SIEM/SARIF &amp; Perspectives</div>
        </div>
        <div class="card-body" style="padding: 3.2mm 4mm;">
          {SVG_POSTER_CICD}

          <ul style="margin-top:2.5mm;">
            <li><strong>Rapports multi-formats signés SHA-256 :</strong> export exécutif <strong>HTML5 durci anti-XSS</strong> (CSP stricte <code>default-src 'none'</code>), export <strong>JSON SIEM</strong> (Splunk / Wazuh / Elastic) et standard <strong>OASIS SARIF 2.1.0</strong> intégré à GitHub Code Scanning &amp; Microsoft Sentinel.</li>
            <li><strong>Distribution autonome multi-OS :</strong> images natives <code>jlink + jpackage</code> embarquant un runtime Java 25 minimaliste sans dépendance JVM externe sur les postes audités.</li>
            <li><strong>Perspectives :</strong> collecteur central de flotte en <strong>mTLS</strong> (détection de dérive de conformité), extension des sondes à <strong>macOS Apple Silicon</strong> (FileVault, SIP, pf) et génération automatique des preuves d'audit <strong>ISO/IEC 27001:2022</strong>.</li>
          </ul>

          <div class="inv-grid" style="margin-top:2.2mm;">
            <div class="inv-row">
              <div class="inv-cell blue" style="padding:2mm 2.6mm;">
                <div class="inv-title">Hub Diagnostic 20 Sondes (CMD_01–CMD_20)</div>
                <div class="inv-desc">
                  6 domaines d'inspection rapide en rafale <em>Loom Burst</em> : Identité/Sudo, BitLocker/TPM 2.0, Firewall/Sockets TCP, Noyau VBS/LSM, Patchs/Services et Forensique Navigateurs.
                </div>
              </div>
              <div class="inv-cell" style="padding:2mm 2.6mm;">
                <div class="inv-title">Références Normatives &amp; Standards</div>
                <div class="inv-desc">
                  • DGSSI Maroc — Directive DNSSI &amp; Loi n° 05-20<br/>
                  • CIS Critical Security Controls v8 (IG1 / IG2)<br/>
                  • OpenJDK 25 (JEP 444/454) · OASIS SARIF 2.1 · CycloneDX 1.6
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

    </div>
  </main>

  <!-- ==================== FOOTER ==================== -->
  <footer class="footer">
    <div class="f-left">UNIVERSITÉ CHOUAIB DOUKKALI — EL JADIDA  ·  FILIÈRE INFORMATIQUE (S5)</div>
    <div class="f-mid">AUDITCRAFT v2.1.0  ·  CIS CONTROLS v8 &amp; DGSSI</div>
    <div class="f-right">SOUTENANCE DU 25 DÉCEMBRE 2026  ·  MONIM BELGUEDDAR</div>
  </footer>

</div>
</body>
</html>
"""

def main():
    HTML_PATH.write_text(HTML_POSTER, encoding="utf-8")
    print(f"A2 Poster HTML generated at: {HTML_PATH} ({HTML_PATH.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
