part2 = """
const RANKS=[
  {id:'student',title:'Student Pilot',minXP:0,maxXP:300,emoji:'\U0001f393',color:'#94A3B8',bg:'#F1F5F9'},
  {id:'solo',title:'Solo Pilot',minXP:300,maxXP:800,emoji:'\u2708\ufe0f',color:'#60A5FA',bg:'#DBEAFE'},
  {id:'private',title:'Private Pilot',minXP:800,maxXP:2000,emoji:'\U0001f6e9\ufe0f',color:'#1D4ED8',bg:'#DBEAFE'},
  {id:'instrument',title:'Instrument Rated',minXP:2000,maxXP:4000,emoji:'\U0001f6a8',color:'#6366F1',bg:'#EEF2FF'},
  {id:'commercial',title:'Commercial Pilot',minXP:4000,maxXP:8000,emoji:'\U0001f31f',color:'#F59E0B',bg:'#FEF3C7'},
  {id:'atp',title:'ATP Captain',minXP:8000,maxXP:99999,emoji:'\U0001f3c6',color:'#10B981',bg:'#D1FAE5'}
];

const ACT_META=[
  {act:1,title:'Act 1 \u2014 Foundations',subtitle:'Ground Ops, Basic Maneuvers, Stall/Upset Prevention',icon:'\U0001f4cb',color:'#1D4ED8',bg:'#DBEAFE',chs:'Chs. 2, 3, 5'},
  {act:2,title:'Act 2 \u2014 Airport Operations',subtitle:'Takeoffs, Ground Reference, Traffic Patterns',icon:'\U0001f6eb',color:'#16A34A',bg:'#DCFCE7',chs:'Chs. 6, 7, 8'},
  {act:3,title:'Act 3 \u2014 Landings & Emergencies',subtitle:'Approaches, Landings, Emergency Procedures',icon:'\U0001f3af',color:'#DC2626',bg:'#FEF2F2',chs:'Chs. 9, 18'}
];

// ============================================================
// SVG DIAGRAMS
// ============================================================
const DIAGRAMS = {

walkaround: `
<div class="diagram-container">
<div class="diagram-header">\U0001f50d PA-28 Preflight Walkaround \u2014 Inspection Points</div>
<div style="padding:16px;overflow-x:auto">
<svg viewBox="0 0 520 320" width="100%" style="max-width:520px;display:block;margin:0 auto">
  <defs>
    <marker id="arr" markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#1D4ED8"/>
    </marker>
  </defs>
  <!-- Fuselage -->
  <ellipse cx="260" cy="160" rx="140" ry="28" fill="#E2E8F0" stroke="#94A3B8" stroke-width="2"/>
  <!-- Nose -->
  <ellipse cx="120" cy="160" rx="22" ry="20" fill="#CBD5E1" stroke="#94A3B8" stroke-width="2"/>
  <!-- Tail -->
  <polygon points="400,148 430,125 430,195 400,172" fill="#CBD5E1" stroke="#94A3B8" stroke-width="2"/>
  <!-- Left wing -->
  <polygon points="220,152 220,168 130,190 145,175" fill="#BFDBFE" stroke="#3B82F6" stroke-width="2"/>
  <!-- Right wing -->
  <polygon points="220,152 220,168 310,175 295,155" fill="#BFDBFE" stroke="#3B82F6" stroke-width="2"/>
  <!-- Horizontal stab -->
  <polygon points="400,156 400,164 440,170 440,150" fill="#BFDBFE" stroke="#3B82F6" stroke-width="2"/>
  <!-- Vertical stab -->
  <polygon points="400,148 400,160 420,128" fill="#CBD5E1" stroke="#94A3B8" stroke-width="2"/>
  <!-- Wheels -->
  <circle cx="185" cy="188" r="8" fill="#475569" stroke="#0C1B33" stroke-width="1.5"/>
  <circle cx="335" cy="180" r="8" fill="#475569" stroke="#0C1B33" stroke-width="1.5"/>
  <circle cx="130" cy="173" r="5" fill="#475569" stroke="#0C1B33" stroke-width="1"/>

  <!-- Callout dots -->
  <circle cx="120" cy="148" r="9" fill="#1D4ED8"/><text x="120" y="153" text-anchor="middle" fill="white" font-size="11" font-family="Nunito" font-weight="800">1</text>
  <circle cx="155" cy="130" r="9" fill="#1D4ED8"/><text x="155" y="135" text-anchor="middle" fill="white" font-size="11" font-family="Nunito" font-weight="800">2</text>
  <circle cx="155" cy="197" r="9" fill="#1D4ED8"/><text x="155" y="202" text-anchor="middle" fill="white" font-size="11" font-family="Nunito" font-weight="800">3</text>
  <circle cx="220" cy="130" r="9" fill="#16A34A"/><text x="220" y="135" text-anchor="middle" fill="white" font-size="11" font-family="Nunito" font-weight="800">4</text>
  <circle cx="185" cy="200" r="9" fill="#16A34A"/><text x="185" y="205" text-anchor="middle" fill="white" font-size="11" font-family="Nunito" font-weight="800">5</text>
  <circle cx="260" cy="140" r="9" fill="#F59E0B"/><text x="260" y="145" text-anchor="middle" fill="white" font-size="11" font-family="Nunito" font-weight="800">6</text>
  <circle cx="295" cy="130" r="9" fill="#16A34A"/><text x="295" y="135" text-anchor="middle" fill="white" font-size="11" font-family="Nunito" font-weight="800">7</text>
  <circle cx="335" cy="168" r="9" fill="#16A34A"/><text x="335" y="173" text-anchor="middle" fill="white" font-size="11" font-family="Nunito" font-weight="800">8</text>
  <circle cx="400" cy="138" r="9" fill="#DC2626"/><text x="400" y="143" text-anchor="middle" fill="white" font-size="11" font-family="Nunito" font-weight="800">9</text>
  <circle cx="440" cy="160" r="9" fill="#DC2626"/><text x="440" y="165" text-anchor="middle" fill="white" font-size="11" font-family="Nunito" font-weight="800">10</text>

  <!-- Legend -->
  <rect x="10" y="220" width="500" height="90" rx="10" fill="#F8FAFF" stroke="#E2E8F0" stroke-width="1"/>
  <text x="20" y="238" font-family="Nunito" font-size="11" font-weight="800" fill="#0C1B33">INSPECTION POINTS</text>
  <text x="20" y="254" font-family="DM Sans" font-size="10" fill="#334155">1 Propeller, spinner, air filter, oil level</text>
  <text x="20" y="267" font-family="DM Sans" font-size="10" fill="#334155">2 Left fuel tank: quantity, color, cap secure</text>
  <text x="20" y="280" font-family="DM Sans" font-size="10" fill="#334155">3 Left main gear, tire pressure, brake lines</text>
  <text x="20" y="293" font-family="DM Sans" font-size="10" fill="#334155">4 Left wingtip, nav light, stall warning vane</text>
  <text x="270" y="254" font-family="DM Sans" font-size="10" fill="#334155">5 Fuel sump drains (left wing)</text>
  <text x="270" y="267" font-family="DM Sans" font-size="10" fill="#334155">6 Static ports, fuselage condition</text>
  <text x="270" y="280" font-family="DM Sans" font-size="10" fill="#334155">7 Right fuel tank, wingtip, nav light</text>
  <text x="270" y="293" font-family="DM Sans" font-size="10" fill="#334155">8 Right main gear, fuel sump (right)</text>
  <text x="10" y="306" font-family="DM Sans" font-size="10" fill="#334155">9 Vertical/horizontal stabilizers, control surfaces, hinges</text>
  <text x="270" y="306" font-family="DM Sans" font-size="10" fill="#334155">10 Elevator, rudder travel, tie-down points</text>
</svg>
</div>
</div>`,

threeAxes: `
<div class="diagram-container">
<div class="diagram-header">\U0001f4d0 Three Axes of Flight \u2014 Pitch, Roll & Yaw</div>
<div style="padding:16px;overflow-x:auto">
<svg viewBox="0 0 500 280" width="100%" style="max-width:500px;display:block;margin:0 auto">
  <!-- Fuselage side view schematic -->
  <ellipse cx="250" cy="140" rx="120" ry="22" fill="#E2E8F0" stroke="#94A3B8" stroke-width="2"/>
  <ellipse cx="135" cy="140" rx="18" ry="16" fill="#CBD5E1" stroke="#94A3B8" stroke-width="1.5"/>
  <polygon points="370,130 395,112 395,168 370,150" fill="#CBD5E1" stroke="#94A3B8" stroke-width="1.5"/>
  <!-- Wings top view hint -->
  <line x1="250" y1="122" x2="160" y2="148" stroke="#3B82F6" stroke-width="3" stroke-linecap="round"/>
  <line x1="250" y1="122" x2="340" y2="148" stroke="#3B82F6" stroke-width="3" stroke-linecap="round"/>

  <!-- LATERAL axis (pitch) - through wingtips left/right -->
  <line x1="60" y1="140" x2="440" y2="140" stroke="#1D4ED8" stroke-width="2.5" stroke-dasharray="8,4"/>
  <polygon points="440,135 455,140 440,145" fill="#1D4ED8"/>
  <polygon points="60,135 45,140 60,145" fill="#1D4ED8"/>
  <rect x="455" y="126" width="42" height="16" rx="4" fill="#1D4ED8"/>
  <text x="476" y="138" text-anchor="middle" fill="white" font-family="Nunito" font-size="11" font-weight="800">PITCH</text>
  <text x="476" y="152" text-anchor="middle" fill="#1D4ED8" font-family="DM Sans" font-size="9">Lateral axis</text>

  <!-- LONGITUDINAL axis (roll) - nose to tail top/bottom -->
  <line x1="250" y1="40" x2="250" y2="240" stroke="#16A34A" stroke-width="2.5" stroke-dasharray="8,4"/>
  <polygon points="245,40 250,25 255,40" fill="#16A34A"/>
  <polygon points="245,240 250,255 255,240" fill="#16A34A"/>
  <rect x="218" y="6" width="64" height="16" rx="4" fill="#16A34A"/>
  <text x="250" y="18" text-anchor="middle" fill="white" font-family="Nunito" font-size="11" font-weight="800">ROLL</text>
  <text x="250" y="267" text-anchor="middle" fill="#16A34A" font-family="DM Sans" font-size="9">Longitudinal axis</text>

  <!-- VERTICAL axis (yaw) - shown as circle/arc since it's perpendicular -->
  <ellipse cx="250" cy="140" rx="55" ry="55" fill="none" stroke="#DC2626" stroke-width="2" stroke-dasharray="8,4"/>
  <polygon points="287,95 295,85 298,98" fill="#DC2626"/>
  <rect x="195" y="76" width="40" height="16" rx="4" fill="#DC2626"/>
  <text x="215" y="88" text-anchor="middle" fill="white" font-family="Nunito" font-size="11" font-weight="800">YAW</text>
  <text x="215" y="100" text-anchor="middle" fill="#DC2626" font-family="DM Sans" font-size="9">Vertical axis</text>

  <!-- CG dot -->
  <circle cx="250" cy="140" r="6" fill="#F59E0B" stroke="#0C1B33" stroke-width="2"/>
  <text x="258" y="130" font-family="DM Sans" font-size="10" fill="#F59E0B" font-weight="700">CG</text>

  <!-- Legend box -->
  <rect x="10" y="245" width="480" height="30" rx="8" fill="#F1F5F9" stroke="#E2E8F0"/>
  <circle cx="28" cy="260" r="5" fill="#1D4ED8"/>
  <text x="38" y="264" font-family="DM Sans" font-size="11" fill="#334155">Pitch \u2014 elevator</text>
  <circle cx="148" cy="260" r="5" fill="#16A34A"/>
  <text x="158" y="264" font-family="DM Sans" font-size="11" fill="#334155">Roll \u2014 ailerons</text>
  <circle cx="260" cy="260" r="5" fill="#DC2626"/>
  <text x="270" y="264" font-family="DM Sans" font-size="11" fill="#334155">Yaw \u2014 rudder</text>
  <circle cx="368" cy="260" r="5" fill="#F59E0B"/>
  <text x="378" y="264" font-family="DM Sans" font-size="11" fill="#334155">All axes cross at CG</text>
</svg>
</div>
</div>`,

aoaCurve: `
<div class="diagram-container">
<div class="diagram-header">\U0001f4c8 Angle of Attack vs. Lift \u2014 The Stall Curve</div>
<div style="padding:16px;overflow-x:auto">
<svg viewBox="0 0 480 280" width="100%" style="max-width:480px;display:block;margin:0 auto">
  <defs>
    <marker id="arrowB" markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#475569"/>
    </marker>
  </defs>
  <!-- Axes -->
  <line x1="60" y1="220" x2="420" y2="220" stroke="#475569" stroke-width="2" marker-end="url(#arrowB)"/>
  <line x1="60" y1="220" x2="60" y2="30" stroke="#475569" stroke-width="2" marker-end="url(#arrowB)"/>
  <text x="440" y="225" font-family="DM Sans" font-size="12" fill="#475569">AoA</text>
  <text x="10" y="35" font-family="DM Sans" font-size="12" fill="#475569">Lift (CL)</text>

  <!-- Gridlines -->
  <line x1="60" y1="160" x2="415" y2="160" stroke="#E2E8F0" stroke-width="1"/>
  <line x1="60" y1="100" x2="415" y2="100" stroke="#E2E8F0" stroke-width="1"/>
  <line x1="180" y1="30" x2="180" y2="220" stroke="#E2E8F0" stroke-width="1"/>
  <line x1="300" y1="30" x2="300" y2="220" stroke="#E2E8F0" stroke-width="1"/>

  <!-- Lift curve: rises linearly then sharp drop at ~15 deg -->
  <path d="M 80,210 C 120,195 160,165 200,135 C 240,105 260,72 290,58 C 310,50 315,48 320,46 C 325,44 330,45 336,52 C 345,65 360,110 380,160 C 390,185 400,205 410,215" fill="none" stroke="#1D4ED8" stroke-width="3"/>

  <!-- Clmax marker -->
  <circle cx="320" cy="46" r="7" fill="#F59E0B" stroke="white" stroke-width="2"/>
  <line x1="320" y1="46" x2="320" y2="220" stroke="#F59E0B" stroke-width="1.5" stroke-dasharray="5,4"/>
  <rect x="298" y="220" width="48" height="16" rx="4" fill="#F59E0B"/>
  <text x="322" y="232" text-anchor="middle" fill="white" font-family="Nunito" font-size="11" font-weight="800">~15\u00b0</text>
  <text x="322" y="246" text-anchor="middle" fill="#F59E0B" font-family="DM Sans" font-size="9" font-weight="700">CRITICAL AoA</text>

  <!-- Clmax label -->
  <line x1="320" y1="46" x2="350" y2="32" stroke="#F59E0B" stroke-width="1.5"/>
  <text x="352" y="30" font-family="Nunito" font-size="12" font-weight="800" fill="#F59E0B">CL max</text>

  <!-- Stall region shade -->
  <rect x="320" y="44" width="90" height="176" rx="4" fill="#FEF2F2" opacity="0.6"/>
  <text x="365" y="130" text-anchor="middle" font-family="Nunito" font-size="13" font-weight="800" fill="#DC2626">STALL</text>
  <text x="365" y="145" text-anchor="middle" font-family="DM Sans" font-size="10" fill="#DC2626">Region</text>

  <!-- Normal cruise region shade -->
  <rect x="62" y="44" width="130" height="176" rx="4" fill="#DBEAFE" opacity="0.4"/>
  <text x="127" y="170" text-anchor="middle" font-family="Nunito" font-size="11" font-weight="700" fill="#1D4ED8">Normal</text>
  <text x="127" y="183" text-anchor="middle" font-family="DM Sans" font-size="10" fill="#1D4ED8">cruise range</text>

  <!-- Axis labels -->
  <text x="60" y="235" font-family="DM Sans" font-size="10" fill="#94A3B8">0\u00b0</text>
  <text x="175" y="235" font-family="DM Sans" font-size="10" fill="#94A3B8">5\u00b0</text>
  <text x="295" y="235" font-family="DM Sans" font-size="10" fill="#94A3B8">10\u00b0</text>

  <!-- Key point annotation: typical cruise AoA -->
  <circle cx="200" cy="134" r="5" fill="#16A34A"/>
  <text x="210" y="125" font-family="DM Sans" font-size="10" fill="#16A34A" font-weight="700">Typical cruise \u2248 4\u00b0</text>

  <!-- Legend -->
  <rect x="60" y="252" width="360" height="22" rx="6" fill="#F1F5F9" stroke="#E2E8F0"/>
  <text x="240" y="267" text-anchor="middle" font-family="DM Sans" font-size="10" fill="#334155">Stall always occurs at critical AoA \u2014 independent of airspeed, attitude, or configuration</text>
</svg>
</div>
</div>`,

trafficPattern: `
<div class="diagram-container">
<div class="diagram-header">\U0001f6eb Standard Left-Hand Traffic Pattern</div>
<div style="padding:16px;overflow-x:auto">
<svg viewBox="0 0 500 340" width="100%" style="max-width:500px;display:block;margin:0 auto">
  <!-- Runway -->
  <rect x="185" y="60" width="48" height="180" rx="4" fill="#374151" stroke="#6B7280" stroke-width="1.5"/>
  <line x1="209" y1="65" x2="209" y2="235" stroke="white" stroke-width="1.5" stroke-dasharray="12,8"/>
  <!-- Threshold markings -->
  <line x1="187" y1="70" x2="231" y2="70" stroke="white" stroke-width="3"/>
  <line x1="187" y1="230" x2="231" y2="230" stroke="white" stroke-width="3"/>
  <text x="209" y="255" text-anchor="middle" font-family="Space Mono" font-size="10" fill="#374151" font-weight="700">RWY</text>

  <!-- Wind arrow (from west) -->
  <line x1="30" y1="148" x2="90" y2="148" stroke="#1D4ED8" stroke-width="2.5" marker-end="url(#arrowB)"/>
  <text x="28" y="140" font-family="Nunito" font-size="10" font-weight="800" fill="#1D4ED8">WIND</text>

  <!-- Downwind leg (left side, parallel to runway going north) -->
  <line x1="100" y1="240" x2="100" y2="60" stroke="#16A34A" stroke-width="2.5"/>
  <polygon points="95,65 100,50 105,65" fill="#16A34A"/>
  <text x="52" y="155" font-family="Nunito" font-size="11" font-weight="800" fill="#16A34A">DOWNWIND</text>
  <text x="62" y="167" font-family="DM Sans" font-size="9" fill="#16A34A">1,000 ft AGL</text>

  <!-- Crosswind leg (top, from runway to downwind) -->
  <line x1="209" y1="50" x2="100" y2="50" stroke="#F59E0B" stroke-width="2.5"/>
  <polygon points="105,45 90,50 105,55" fill="#F59E0B"/>
  <text x="145" y="42" font-family="Nunito" font-size="10" font-weight="800" fill="#F59E0B">CROSSWIND</text>

  <!-- Base leg (bottom, from downwind to final) -->
  <line x1="100" y1="250" x2="185" y2="250" stroke="#7C3AED" stroke-width="2.5"/>
  <polygon points="180,245 195,250 180,255" fill="#7C3AED"/>
  <text x="110" y="267" font-family="Nunito" font-size="10" font-weight="800" fill="#7C3AED">BASE</text>

  <!-- Final approach -->
  <line x1="209" y1="250" x2="209" y2="310" stroke="#DC2626" stroke-width="2.5"/>
  <polygon points="204,305 209,320 214,305" fill="#DC2626"/>
  <text x="220" y="290" font-family="Nunito" font-size="11" font-weight="800" fill="#DC2626">FINAL</text>

  <!-- Upwind leg -->
  <line x1="209" y1="60" x2="209" y2="10" stroke="#64748B" stroke-width="2.5"/>
  <polygon points="204,12 209,0 214,12" fill="#64748B"/>
  <text x="222" y="35" font-family="Nunito" font-size="10" font-weight="700" fill="#64748B">UPWIND</text>

  <!-- 45 degree entry arrow -->
  <line x1="155" y1="95" x2="103" y2="130" stroke="#0C1B33" stroke-width="2" stroke-dasharray="6,4"/>
  <polygon points="100,128 104,142 112,133" fill="#0C1B33"/>
  <text x="100" y="88" font-family="Nunito" font-size="9" font-weight="800" fill="#0C1B33">45\u00b0 ENTRY</text>
  <text x="100" y="99" font-family="DM Sans" font-size="8" fill="#0C1B33">(recommended)</text>

  <!-- Key position marker (abeam touchdown) -->
  <circle cx="100" cy="190" r="8" fill="#F59E0B" stroke="white" stroke-width="2"/>
  <text x="100" y="194" text-anchor="middle" fill="white" font-family="Nunito" font-size="9" font-weight="900">K</text>
  <text x="48" y="198" font-family="DM Sans" font-size="8" fill="#F59E0B" font-weight="700">Key position:</text>
  <text x="48" y="208" font-family="DM Sans" font-size="8" fill="#F59E0B">reduce power,</text>
  <text x="48" y="218" font-family="DM Sans" font-size="8" fill="#F59E0B">begin checklist</text>

  <!-- Radio call bullets -->
  <circle cx="100" cy="60" r="5" fill="#1D4ED8"/>
  <text x="108" y="63" font-family="DM Sans" font-size="8" fill="#334155">Crosswind call</text>
  <circle cx="100" cy="80" r="5" fill="#1D4ED8"/>
  <text x="108" y="83" font-family="DM Sans" font-size="8" fill="#334155">Entering downwind</text>
  <circle cx="100" cy="250" r="5" fill="#7C3AED"/>
  <text x="108" y="253" font-family="DM Sans" font-size="8" fill="#334155">Turning base</text>
  <circle cx="185" cy="250" r="5" fill="#DC2626"/>
  <text x="160" y="243" font-family="DM Sans" font-size="8" fill="#334155">Final call</text>
</svg>
</div>
</div>`,

rectangularCourse: `
<div class="diagram-container">
<div class="diagram-header">\U0001f4cf Rectangular Course \u2014 Bank Angle Variation with Wind</div>
<div style="padding:16px;overflow-x:auto">
<svg viewBox="0 0 460 300" width="100%" style="max-width:460px;display:block;margin:0 auto">
  <!-- Field outline (reference rectangle) -->
  <rect x="140" y="70" width="180" height="140" rx="4" fill="#DCFCE7" stroke="#16A34A" stroke-width="2" stroke-dasharray="8,4"/>
  <text x="230" y="144" text-anchor="middle" font-family="DM Sans" font-size="11" fill="#16A34A" font-weight="700">FIELD</text>
  <text x="230" y="157" text-anchor="middle" font-family="DM Sans" font-size="10" fill="#16A34A">(reference)</text>

  <!-- Wind arrow from north (top) -->
  <line x1="230" y1="18" x2="230" y2="55" stroke="#1D4ED8" stroke-width="2.5" marker-end="url(#arrowB)"/>
  <text x="240" y="32" font-family="Nunito" font-size="10" font-weight="800" fill="#1D4ED8">WIND</text>

  <!-- Aircraft path rectangle (offset outward from field) -->
  <!-- North leg (downwind - fast) -->
  <line x1="100" y1="40" x2="320" y2="40" stroke="#DC2626" stroke-width="2.5"/>
  <polygon points="315,35 330,40 315,45" fill="#DC2626"/>
  <text x="230" y="32" text-anchor="middle" font-family="Nunito" font-size="9" font-weight="800" fill="#DC2626">DOWNWIND (fast) \u2014 steep bank on corners</text>

  <!-- East leg -->
  <line x1="360" y1="40" x2="360" y2="260" stroke="#F59E0B" stroke-width="2.5"/>
  <polygon points="355,255 360,270 365,255" fill="#F59E0B"/>

  <!-- South leg (upwind - slow) -->
  <line x1="360" y1="280" x2="100" y2="280" stroke="#16A34A" stroke-width="2.5"/>
  <polygon points="105,275 90,280 105,285" fill="#16A34A"/>
  <text x="230" y="296" text-anchor="middle" font-family="Nunito" font-size="9" font-weight="800" fill="#16A34A">UPWIND (slow) \u2014 shallow bank on corners</text>

  <!-- West leg -->
  <line x1="60" y1="280" x2="60" y2="40" stroke="#F59E0B" stroke-width="2.5"/>
  <polygon points="55,45 60,30 65,45" fill="#F59E0B"/>

  <!-- Bank angle annotations at corners -->
  <!-- NE corner (downwind->crosswind, steep) -->
  <path d="M 330,55 Q 370,40 360,80" fill="none" stroke="#DC2626" stroke-width="2"/>
  <text x="375" y="68" font-family="Nunito" font-size="9" font-weight="800" fill="#DC2626">STEEP</text>
  <text x="375" y="79" font-family="DM Sans" font-size="8" fill="#DC2626">~30-35\u00b0</text>

  <!-- SW corner (crosswind->upwind, shallow) -->
  <path d="M 60,260 Q 60,295 100,280" fill="none" stroke="#16A34A" stroke-width="2"/>
  <text x="10" y="290" font-family="Nunito" font-size="9" font-weight="800" fill="#16A34A">SHALLOW</text>
  <text x="10" y="300" font-family="DM Sans" font-size="8" fill="#16A34A">~15-20\u00b0</text>

  <!-- Constant distance annotation -->
  <line x1="140" y1="70" x2="100" y2="70" stroke="#94A3B8" stroke-width="1" stroke-dasharray="3,3"/>
  <text x="68" y="73" font-family="DM Sans" font-size="9" fill="#94A3B8">~1/4 mi</text>
  <text x="68" y="83" font-family="DM Sans" font-size="9" fill="#94A3B8">constant</text>
</svg>
</div>
</div>`,

shortFieldProfile: `
<div class="diagram-container">
<div class="diagram-header">\U0001f4cf Short-Field Takeoff Profile \u2014 Vx vs Vy</div>
<div style="padding:16px;overflow-x:auto">
<svg viewBox="0 0 480 240" width="100%" style="max-width:480px;display:block;margin:0 auto">
  <!-- Ground -->
  <line x1="30" y1="200" x2="460" y2="200" stroke="#374151" stroke-width="3"/>
  <rect x="30" y="200" width="430" height="20" fill="#D1FAE5" opacity="0.5"/>

  <!-- Runway markers -->
  <rect x="40" y="185" width="60" height="15" rx="2" fill="#374151"/>
  <text x="70" y="197" text-anchor="middle" font-family="Space Mono" font-size="9" fill="white">RUNUP</text>

  <!-- Obstacle at end of runway -->
  <rect x="220" y="140" width="12" height="60" fill="#6B7280"/>
  <polygon points="214,140 226,140 220,128" fill="#6B7280"/>
  <text x="234" y="145" font-family="DM Sans" font-size="9" fill="#6B7280">50 ft</text>
  <text x="234" y="155" font-family="DM Sans" font-size="9" fill="#6B7280">obstacle</text>

  <!-- Normal takeoff path -->
  <path d="M 100,200 Q 140,185 180,160 Q 220,135 280,90 Q 340,50 400,30" fill="none" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="6,4"/>
  <text x="320" y="50" font-family="DM Sans" font-size="9" fill="#94A3B8">Normal profile (Vy)</text>

  <!-- Short-field path: steep angle to obstacle, then Vy after -->
  <path d="M 100,200 C 130,192 155,185 175,178 L 222,138" fill="none" stroke="#DC2626" stroke-width="2.5"/>
  <path d="M 222,138 C 250,100 310,65 380,38" fill="none" stroke="#1D4ED8" stroke-width="2.5"/>

  <!-- Vx label section -->
  <line x1="160" y1="175" x2="200" y2="120" stroke="#DC2626" stroke-width="1" stroke-dasharray="3,3"/>
  <rect x="60" y="155" width="80" height="28" rx="6" fill="#DC2626"/>
  <text x="100" y="167" text-anchor="middle" font-family="Nunito" font-size="10" font-weight="800" fill="white">Vx \u2014 Best Angle</text>
  <text x="100" y="179" text-anchor="middle" font-family="DM Sans" font-size="8" fill="white">steeper, slower climb</text>

  <!-- Vy label section -->
  <rect x="290" y="70" width="90" height="28" rx="6" fill="#1D4ED8"/>
  <text x="335" y="82" text-anchor="middle" font-family="Nunito" font-size="10" font-weight="800" fill="white">Vy \u2014 Best Rate</text>
  <text x="335" y="94" text-anchor="middle" font-family="DM Sans" font-size="8" fill="white">after obstacle cleared</text>

  <!-- Transition arrow -->
  <circle cx="222" cy="138" r="7" fill="#F59E0B" stroke="white" stroke-width="2"/>
  <text x="232" y="133" font-family="Nunito" font-size="9" font-weight="800" fill="#F59E0B">Accelerate to Vy</text>
  <text x="232" y="143" font-family="DM Sans" font-size="8" fill="#F59E0B">after clearing obstacle</text>

  <!-- Full power annotation -->
  <text x="50" y="218" font-family="Nunito" font-size="10" font-weight="800" fill="#16A34A">FULL POWER before brake release</text>

  <!-- Distance markers -->
  <line x1="100" y1="205" x2="222" y2="205" stroke="#64748B" stroke-width="1"/>
  <text x="161" y="218" text-anchor="middle" font-family="DM Sans" font-size="9" fill="#64748B">Ground roll (shortened)</text>
</svg>
</div>
</div>`,

};

"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'a', encoding='utf-8') as f:
    f.write(part2)
print(f"Part 2 written: {len(part2)} chars")
