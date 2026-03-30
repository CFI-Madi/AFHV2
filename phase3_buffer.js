// ============================================================
// PHASE 3 BUFFER — Charlotte Flight Academy
// Chapters 13-17: Transition Training
// ============================================================

// ── SVG DIAGRAMS ────────────────────────────────────────────

DIAGRAMS.criticalEngine = `<svg viewBox="0 0 400 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif">
  <!-- Background -->
  <rect width="400" height="320" fill="#F8FAFC"/>
  <!-- Title -->
  <text x="200" y="20" text-anchor="middle" font-size="13" font-weight="bold" fill="#1E293B">Twin-Engine Asymmetric Thrust Factors</text>

  <!-- Fuselage (top-down view) -->
  <ellipse cx="200" cy="160" rx="18" ry="70" fill="#3B82F6" stroke="#1D4ED8" stroke-width="2"/>
  <!-- Wings -->
  <rect x="60" y="148" width="280" height="24" rx="6" fill="#93C5FD" stroke="#3B82F6" stroke-width="1.5"/>
  <!-- Tail horizontal stabilizer -->
  <rect x="140" y="215" width="120" height="14" rx="4" fill="#93C5FD" stroke="#3B82F6" stroke-width="1.5"/>
  <!-- Nose -->
  <ellipse cx="200" cy="100" rx="10" ry="14" fill="#2563EB"/>

  <!-- Left engine (critical) -->
  <rect x="88" y="143" width="36" height="34" rx="5" fill="#EF4444" stroke="#B91C1C" stroke-width="2"/>
  <text x="106" y="155" text-anchor="middle" font-size="9" fill="white" font-weight="bold">L ENG</text>
  <text x="106" y="168" text-anchor="middle" font-size="8" fill="white">CRITICAL</text>

  <!-- Right engine -->
  <rect x="276" y="143" width="36" height="34" rx="5" fill="#64748B" stroke="#334155" stroke-width="2"/>
  <text x="294" y="155" text-anchor="middle" font-size="9" fill="white" font-weight="bold">R ENG</text>
  <text x="294" y="168" text-anchor="middle" font-size="8" fill="white">normal</text>

  <!-- P-factor arrow: right engine descending blade more thrust (right side) -->
  <defs>
    <marker id="arrowR" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L0,6 L8,3 z" fill="#DC2626"/>
    </marker>
    <marker id="arrowB" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L0,6 L8,3 z" fill="#7C3AED"/>
    </marker>
    <marker id="arrowG" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L0,6 L8,3 z" fill="#DC2626"/>
    </marker>
  </defs>

  <!-- P-factor annotation -->
  <line x1="312" y1="143" x2="340" y2="100" stroke="#DC2626" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrowR)"/>
  <text x="343" y="97" font-size="9" fill="#DC2626" font-weight="bold">P-Factor</text>
  <text x="343" y="108" font-size="8" fill="#DC2626">Descending blade</text>
  <text x="343" y="118" font-size="8" fill="#DC2626">more thrust →</text>

  <!-- Torque arrow (left side, counterclockwise roll) -->
  <path d="M 72 155 A 18 18 0 0 0 72 185" stroke="#DC2626" stroke-width="2" fill="none" stroke-dasharray="4,3"/>
  <line x1="72" y1="185" x2="60" y2="180" stroke="#DC2626" stroke-width="2" marker-end="url(#arrowG)"/>
  <text x="8" y="155" font-size="9" fill="#DC2626" font-weight="bold">Torque</text>
  <text x="8" y="165" font-size="8" fill="#DC2626">CCW roll</text>
  <text x="8" y="175" font-size="8" fill="#DC2626">tendency</text>

  <!-- Spiraling slipstream annotation -->
  <path d="M 200 90 Q 170 70 155 50" stroke="#7C3AED" stroke-width="1.5" fill="none" stroke-dasharray="4,3" marker-end="url(#arrowB)"/>
  <text x="50" y="45" font-size="9" fill="#7C3AED" font-weight="bold">Spiraling</text>
  <text x="50" y="55" font-size="8" fill="#7C3AED">Slipstream</text>
  <text x="50" y="65" font-size="8" fill="#7C3AED">strikes V-stab</text>

  <!-- Accelerated slipstream (left engine over left wing) -->
  <line x1="106" y1="143" x2="130" y2="110" stroke="#DC2626" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrowG)"/>
  <text x="25" y="250" font-size="9" fill="#DC2626" font-weight="bold">Accel. Slipstream</text>
  <text x="25" y="261" font-size="8" fill="#DC2626">L-eng arc over L-wing</text>
  <text x="25" y="272" font-size="8" fill="#DC2626">= more lift on left</text>

  <!-- Direction of flight arrow -->
  <line x1="200" y1="78" x2="200" y2="55" stroke="#1D4ED8" stroke-width="2" marker-end="url(#arrowB)"/>
  <text x="210" y="65" font-size="9" fill="#1D4ED8">Fwd</text>

  <!-- Critical engine label box -->
  <rect x="60" y="288" width="280" height="24" rx="6" fill="#FEF2F2" stroke="#EF4444" stroke-width="1.5"/>
  <text x="200" y="304" text-anchor="middle" font-size="11" fill="#DC2626" font-weight="bold">Critical Engine = LEFT — its failure causes maximum yaw</text>
</svg>`;

DIAGRAMS.tailwheelCG = `<svg viewBox="0 0 400 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif">
  <rect width="400" height="280" fill="#F8FAFC"/>
  <text x="200" y="20" text-anchor="middle" font-size="13" font-weight="bold" fill="#1E293B">CG Position: Tricycle vs Tailwheel</text>

  <!-- ── TRICYCLE (left side) ── -->
  <text x="100" y="42" text-anchor="middle" font-size="11" fill="#1D4ED8" font-weight="bold">TRICYCLE</text>

  <!-- Fuselage side view left -->
  <ellipse cx="100" cy="110" rx="55" ry="22" fill="#BFDBFE" stroke="#3B82F6" stroke-width="2"/>
  <!-- Nose -->
  <ellipse cx="148" cy="110" rx="12" ry="10" fill="#93C5FD"/>
  <!-- Tail fin -->
  <polygon points="45,100 45,88 58,88 58,100" fill="#3B82F6"/>

  <!-- Ground line left -->
  <line x1="20" y1="148" x2="190" y2="148" stroke="#64748B" stroke-width="2"/>

  <!-- Nose gear (left, front) -->
  <line x1="142" y1="132" x2="142" y2="148" stroke="#475569" stroke-width="3"/>
  <circle cx="142" cy="150" r="5" fill="#475569"/>

  <!-- Main gear (left) -->
  <line x1="90" y1="130" x2="90" y2="148" stroke="#475569" stroke-width="3"/>
  <circle cx="90" cy="150" r="5" fill="#475569"/>

  <!-- CG arrow (tricycle — ahead of main gear, near nose) -->
  <line x1="120" y1="90" x2="120" y2="108" stroke="#16A34A" stroke-width="2.5" marker-end="url(#cgArrow)"/>
  <text x="120" y="84" text-anchor="middle" font-size="9" fill="#16A34A" font-weight="bold">CG</text>

  <defs>
    <marker id="cgArrow" markerWidth="8" markerHeight="8" refX="4" refY="6" orient="auto">
      <path d="M0,0 L4,8 L8,0 z" fill="#16A34A"/>
    </marker>
    <marker id="redArr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L0,6 L8,3 z" fill="#DC2626"/>
    </marker>
    <marker id="redArrL" markerWidth="8" markerHeight="8" refX="2" refY="3" orient="auto">
      <path d="M8,0 L8,6 L0,3 z" fill="#DC2626"/>
    </marker>
  </defs>

  <!-- Stable label -->
  <rect x="30" y="158" width="140" height="18" rx="4" fill="#DCFCE7" stroke="#16A34A" stroke-width="1"/>
  <text x="100" y="171" text-anchor="middle" font-size="9" fill="#15803D" font-weight="bold">CG ahead of main gear = stable</text>

  <!-- ── TAILWHEEL (right side) ── -->
  <text x="300" y="42" text-anchor="middle" font-size="11" fill="#DC2626" font-weight="bold">TAILWHEEL</text>

  <!-- Fuselage side view right (nose up slightly) -->
  <ellipse cx="300" cy="108" rx="55" ry="21" fill="#FECACA" stroke="#EF4444" stroke-width="2" transform="rotate(-5,300,108)"/>
  <!-- Nose -->
  <ellipse cx="350" cy="100" rx="11" ry="9" fill="#FCA5A5" transform="rotate(-5,350,100)"/>
  <!-- Tail fin -->
  <polygon points="248,115 248,100 260,102 260,115" fill="#EF4444"/>

  <!-- Ground line right -->
  <line x1="210" y1="148" x2="390" y2="148" stroke="#64748B" stroke-width="2"/>

  <!-- Tail wheel -->
  <line x1="252" y1="128" x2="252" y2="148" stroke="#475569" stroke-width="3"/>
  <circle cx="252" cy="150" r="5" fill="#475569"/>

  <!-- Main gear right -->
  <line x1="316" y1="126" x2="316" y2="148" stroke="#475569" stroke-width="3"/>
  <circle cx="316" cy="150" r="5" fill="#475569"/>

  <!-- CG arrow (tailwheel — behind main gear, near tail) -->
  <line x1="282" y1="88" x2="282" y2="106" stroke="#DC2626" stroke-width="2.5" marker-end="url(#cgArrow2)"/>
  <text x="282" y="82" text-anchor="middle" font-size="9" fill="#DC2626" font-weight="bold">CG</text>

  <defs>
    <marker id="cgArrow2" markerWidth="8" markerHeight="8" refX="4" refY="6" orient="auto">
      <path d="M0,0 L4,8 L8,0 z" fill="#DC2626"/>
    </marker>
  </defs>

  <!-- Divergence arrows on ground -->
  <line x1="316" y1="148" x2="290" y2="165" stroke="#DC2626" stroke-width="1.5" marker-end="url(#redArr)" stroke-dasharray="4,3"/>
  <line x1="316" y1="148" x2="342" y2="165" stroke="#DC2626" stroke-width="1.5" marker-end="url(#redArr)" stroke-dasharray="4,3"/>
  <text x="316" y="175" text-anchor="middle" font-size="9" fill="#DC2626">divergence tendency</text>

  <!-- Unstable label -->
  <rect x="220" y="158" width="160" height="18" rx="4" fill="#FEF2F2" stroke="#EF4444" stroke-width="1"/>
  <text x="300" y="171" text-anchor="middle" font-size="9" fill="#DC2626" font-weight="bold">CG behind main gear = unstable</text>

  <!-- Groundloop Risk label -->
  <rect x="230" y="200" width="140" height="22" rx="6" fill="#DC2626"/>
  <text x="300" y="215" text-anchor="middle" font-size="10" fill="white" font-weight="bold">⚠ Groundloop Risk</text>

  <!-- Explanation footer -->
  <text x="200" y="252" text-anchor="middle" font-size="9" fill="#475569">Tailwheel: overturning moment amplifies any yaw deviation on rollout</text>
  <text x="200" y="265" text-anchor="middle" font-size="9" fill="#475569">Tricycle: restoring moment returns aircraft to straight roll</text>
</svg>`;

DIAGRAMS.turbopropControls = `<svg viewBox="0 0 400 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif">
  <rect width="400" height="300" fill="#1E293B" rx="10"/>
  <text x="200" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#F8FAFC">Turboprop Three-Lever Cockpit</text>

  <!-- Console background -->
  <rect x="30" y="35" width="340" height="200" rx="8" fill="#0F172A" stroke="#334155" stroke-width="2"/>

  <!-- ── POWER LEVER (left, blue) ── -->
  <!-- Track -->
  <rect x="65" y="50" width="20" height="160" rx="4" fill="#1E3A5F" stroke="#3B82F6" stroke-width="1.5"/>
  <!-- Beta range shading -->
  <rect x="65" y="170" width="20" height="30" rx="0" fill="#7C3AED" opacity="0.5"/>
  <!-- Reverse zone -->
  <rect x="65" y="200" width="20" height="10" rx="0" fill="#EF4444" opacity="0.6"/>
  <!-- Lever handle -->
  <rect x="58" y="80" width="34" height="22" rx="5" fill="#3B82F6" stroke="#93C5FD" stroke-width="2"/>
  <text x="75" y="95" text-anchor="middle" font-size="8" fill="white" font-weight="bold">PWR</text>
  <!-- Labels -->
  <text x="75" y="47" text-anchor="middle" font-size="10" fill="#93C5FD" font-weight="bold">POWER</text>
  <text x="75" y="222" text-anchor="middle" font-size="7" fill="#A78BFA">BETA</text>
  <text x="75" y="242" text-anchor="middle" font-size="7" fill="#FCA5A5">REV</text>
  <!-- Annotation -->
  <line x1="92" y1="91" x2="118" y2="75" stroke="#3B82F6" stroke-width="1" stroke-dasharray="3,2"/>
  <text x="120" y="73" font-size="8" fill="#93C5FD">Conditions power output,</text>
  <text x="120" y="83" font-size="8" fill="#93C5FD">β range in reverse</text>

  <!-- ── PROP LEVER (center, green) ── -->
  <rect x="185" y="50" width="20" height="160" rx="4" fill="#14532D" stroke="#22C55E" stroke-width="1.5"/>
  <!-- Lever handle -->
  <rect x="178" y="100" width="34" height="22" rx="5" fill="#16A34A" stroke="#86EFAC" stroke-width="2"/>
  <text x="195" y="115" text-anchor="middle" font-size="8" fill="white" font-weight="bold">PROP</text>
  <text x="195" y="47" text-anchor="middle" font-size="10" fill="#86EFAC" font-weight="bold">PROP</text>
  <!-- Annotation -->
  <line x1="212" y1="111" x2="238" y2="100" stroke="#22C55E" stroke-width="1" stroke-dasharray="3,2"/>
  <text x="240" y="98" font-size="8" fill="#86EFAC">Sets propeller RPM</text>
  <text x="240" y="108" font-size="8" fill="#86EFAC">(governor target)</text>

  <!-- ── CONDITION LEVER (right, orange) ── -->
  <rect x="305" y="50" width="20" height="160" rx="4" fill="#431407" stroke="#F97316" stroke-width="1.5"/>
  <!-- Detent marks -->
  <line x1="305" y1="130" x2="325" y2="130" stroke="#F97316" stroke-width="1.5"/>
  <line x1="305" y1="160" x2="325" y2="160" stroke="#F97316" stroke-width="1.5"/>
  <line x1="305" y1="200" x2="325" y2="200" stroke="#EF4444" stroke-width="2"/>
  <!-- Lever handle -->
  <rect x="298" y="120" width="34" height="22" rx="5" fill="#EA580C" stroke="#FED7AA" stroke-width="2"/>
  <text x="315" y="135" text-anchor="middle" font-size="8" fill="white" font-weight="bold">COND</text>
  <text x="315" y="47" text-anchor="middle" font-size="10" fill="#FED7AA" font-weight="bold">COND</text>
  <!-- Detent labels -->
  <text x="330" y="133" font-size="7" fill="#FED7AA">HI IDLE</text>
  <text x="330" y="163" font-size="7" fill="#FED7AA">LO IDLE</text>
  <text x="330" y="203" font-size="7" fill="#FCA5A5">CUT OFF</text>
  <!-- Annotation -->
  <line x1="298" y1="131" x2="270" y2="118" stroke="#F97316" stroke-width="1" stroke-dasharray="3,2"/>
  <text x="150" y="270" text-anchor="middle" font-size="8" fill="#FED7AA">Fuel: CUT OFF → LO IDLE → HI IDLE</text>

  <!-- Beta range label box -->
  <rect x="40" y="255" width="150" height="32" rx="5" fill="#4C1D95" opacity="0.8" stroke="#7C3AED" stroke-width="1.5"/>
  <text x="115" y="269" text-anchor="middle" font-size="9" fill="#DDD6FE" font-weight="bold">BETA RANGE</text>
  <text x="115" y="281" text-anchor="middle" font-size="8" fill="#C4B5FD">(ground operations only)</text>

  <!-- Reverse label box -->
  <rect x="200" y="255" width="150" height="32" rx="5" fill="#7F1D1D" opacity="0.8" stroke="#EF4444" stroke-width="1.5"/>
  <text x="275" y="269" text-anchor="middle" font-size="9" fill="#FECACA" font-weight="bold">REVERSE THRUST</text>
  <text x="275" y="281" text-anchor="middle" font-size="8" fill="#FCA5A5">beyond beta on ground</text>
</svg>`;

DIAGRAMS.coffinCorner = `<svg viewBox="0 0 400 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif">
  <rect width="400" height="300" fill="#F0F9FF"/>
  <text x="200" y="20" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">Coffin Corner — High-Altitude Buffet Boundaries</text>

  <!-- Axes -->
  <!-- Y axis -->
  <line x1="60" y1="240" x2="60" y2="30" stroke="#475569" stroke-width="2"/>
  <!-- X axis -->
  <line x1="60" y1="240" x2="370" y2="240" stroke="#475569" stroke-width="2"/>
  <!-- Axis labels -->
  <text x="35" y="140" text-anchor="middle" font-size="10" fill="#475569" transform="rotate(-90,35,140)">Altitude (FL)</text>
  <text x="215" y="260" text-anchor="middle" font-size="10" fill="#475569">Airspeed (KIAS / Mach)</text>

  <!-- Y axis ticks -->
  <text x="55" y="235" text-anchor="end" font-size="8" fill="#64748B">FL250</text>
  <text x="55" y="185" text-anchor="end" font-size="8" fill="#64748B">FL300</text>
  <text x="55" y="135" text-anchor="end" font-size="8" fill="#64748B">FL350</text>
  <text x="55" y="85" text-anchor="end" font-size="8" fill="#64748B">FL400</text>
  <text x="55" y="40" text-anchor="end" font-size="8" fill="#64748B">FL450</text>
  <line x1="60" y1="230" x2="55" y2="230" stroke="#94A3B8" stroke-width="1"/>
  <line x1="60" y1="180" x2="55" y2="180" stroke="#94A3B8" stroke-width="1"/>
  <line x1="60" y1="130" x2="55" y2="130" stroke="#94A3B8" stroke-width="1"/>
  <line x1="60" y1="80" x2="55" y2="80" stroke="#94A3B8" stroke-width="1"/>
  <line x1="60" y1="35" x2="55" y2="35" stroke="#94A3B8" stroke-width="1"/>

  <!-- Safe envelope (green shaded) — polygon between the two curves -->
  <polygon points="100,230 160,230 200,200 230,165 250,120 260,70 248,60 232,100 210,140 180,175 140,205 100,220"
           fill="#22C55E" opacity="0.25"/>

  <!-- Low-speed buffet (stall) curve — ascending from lower left to upper right -->
  <path d="M 100 230 C 130 220, 155 200, 185 175 S 230 130, 260 70"
        stroke="#EF4444" stroke-width="2.5" fill="none" stroke-dasharray="6,3"/>
  <text x="90" y="228" font-size="9" fill="#DC2626" font-weight="bold">Too slow</text>
  <text x="90" y="238" font-size="8" fill="#DC2626">→ stall</text>

  <!-- Mach buffet (Mmo) curve — descending from upper left to lower right -->
  <path d="M 260 70 C 275 85, 295 120, 320 165 S 350 210, 360 230"
        stroke="#7C3AED" stroke-width="2.5" fill="none" stroke-dasharray="6,3"/>
  <text x="340" y="220" font-size="9" fill="#7C3AED" font-weight="bold">Too fast</text>
  <text x="335" y="230" font-size="8" fill="#7C3AED">→ Mach buffet</text>

  <!-- Coffin corner red shaded zone near convergence -->
  <ellipse cx="252" cy="72" rx="30" ry="20" fill="#EF4444" opacity="0.35"/>
  <text x="252" y="55" text-anchor="middle" font-size="9" fill="#DC2626" font-weight="bold">COFFIN</text>
  <text x="252" y="65" text-anchor="middle" font-size="9" fill="#DC2626" font-weight="bold">CORNER</text>

  <!-- Curve labels -->
  <text x="168" y="162" font-size="9" fill="#15803D" font-weight="bold">Safe</text>
  <text x="163" y="172" font-size="9" fill="#15803D" font-weight="bold">Envelope</text>

  <text x="110" y="185" font-size="9" fill="#DC2626">Low-Speed</text>
  <text x="110" y="195" font-size="9" fill="#DC2626">Buffet (stall)</text>

  <text x="290" y="140" font-size="9" fill="#7C3AED">Mach Buffet</text>
  <text x="295" y="150" font-size="9" fill="#7C3AED">(Mmo)</text>

  <!-- Note at bottom -->
  <text x="200" y="278" text-anchor="middle" font-size="9" fill="#475569">Both margins vanish above ~FL400 in smaller jets — margins of only a few knots</text>
</svg>`;

DIAGRAMS.lsaEnvelope = `<svg viewBox="0 0 420 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif">
  <rect width="420" height="300" fill="#F8FAFC"/>
  <text x="210" y="22" text-anchor="middle" font-size="13" font-weight="bold" fill="#1E293B">LSA Category vs Standard GA</text>

  <!-- ── LSA Box (left) ── -->
  <rect x="15" y="35" width="185" height="220" rx="10" fill="#DCFCE7" stroke="#16A34A" stroke-width="2"/>
  <rect x="15" y="35" width="185" height="30" rx="10" fill="#16A34A"/>
  <text x="107" y="55" text-anchor="middle" font-size="13" font-weight="bold" fill="white">LSA</text>
  <!-- LSA specs -->
  <text x="30" y="85" font-size="10" fill="#14532D" font-weight="bold">Max Takeoff Weight:</text>
  <text x="30" y="98" font-size="11" fill="#15803D" font-weight="bold">  1,320 lb</text>
  <text x="30" y="115" font-size="10" fill="#14532D" font-weight="bold">Max Speed (Vh):</text>
  <text x="30" y="128" font-size="11" fill="#15803D" font-weight="bold">  120 KIAS</text>
  <text x="30" y="145" font-size="10" fill="#14532D" font-weight="bold">Max Stall (Vso):</text>
  <text x="30" y="158" font-size="11" fill="#15803D" font-weight="bold">  45 KIAS</text>
  <text x="30" y="175" font-size="10" fill="#14532D" font-weight="bold">Max Seats: 2</text>
  <text x="30" y="192" font-size="10" fill="#14532D">Fixed gear / fixed-pitch prop</text>
  <text x="30" y="207" font-size="10" fill="#14532D">Single engine only</text>
  <text x="30" y="222" font-size="10" fill="#14532D">Day VFR (unless equipped)</text>
  <text x="30" y="237" font-size="10" fill="#14532D">Sport Pilot cert. OK</text>
  <!-- LSA badge -->
  <rect x="110" y="246" width="80" height="18" rx="5" fill="#16A34A"/>
  <text x="150" y="258" text-anchor="middle" font-size="9" fill="white" font-weight="bold">SPORT PILOT OK</text>

  <!-- ── Standard GA Box (right) ── -->
  <rect x="215" y="35" width="190" height="220" rx="10" fill="#DBEAFE" stroke="#2563EB" stroke-width="2"/>
  <rect x="215" y="35" width="190" height="30" rx="10" fill="#2563EB"/>
  <text x="310" y="55" text-anchor="middle" font-size="13" font-weight="bold" fill="white">Standard GA</text>
  <!-- GA specs (PA-28-140 example) -->
  <text x="228" y="75" font-size="10" fill="#1E3A5F" font-weight="bold">Example: PA-28-140</text>
  <text x="228" y="92" font-size="10" fill="#1D4ED8" font-weight="bold">MTOW:</text>
  <text x="228" y="105" font-size="11" fill="#1E40AF" font-weight="bold">  2,150 lb</text>
  <text x="228" y="122" font-size="10" fill="#1D4ED8" font-weight="bold">Cruise (~75% pwr):</text>
  <text x="228" y="135" font-size="11" fill="#1E40AF" font-weight="bold">  ~112 KIAS</text>
  <text x="228" y="152" font-size="10" fill="#1D4ED8" font-weight="bold">Vso:</text>
  <text x="228" y="165" font-size="11" fill="#1E40AF" font-weight="bold">  44 KIAS</text>
  <text x="228" y="182" font-size="10" fill="#1D4ED8">Seats: 4</text>
  <text x="228" y="197" font-size="10" fill="#1D4ED8">Retractable or fixed gear</text>
  <text x="228" y="212" font-size="10" fill="#1D4ED8">IFR capable (if equipped)</text>
  <text x="228" y="227" font-size="10" fill="#1D4ED8">Private Pilot cert. required</text>
  <!-- GA badge -->
  <rect x="260" y="246" width="100" height="18" rx="5" fill="#2563EB"/>
  <text x="310" y="258" text-anchor="middle" font-size="9" fill="white" font-weight="bold">PRIVATE PILOT REQ.</text>

  <!-- Footer comparison -->
  <text x="210" y="284" text-anchor="middle" font-size="9" fill="#64748B">LSA rules: 14 CFR Part 103 / ASTM standards — simpler certification path</text>
</svg>`;

// ── MODULES ──────────────────────────────────────────────────

const m_ch13 = {
  id:`ch13`, act:3, title:`Chapter 13: Transition to Multiengine Airplanes`,
  subtitle:`Twin-Engine Operations and Asymmetric Thrust`,
  icon:`✈️`, color:`#7C3AED`, bgColor:`#EDE9FE`,
  prerequisites:[], xpReward:100, estimatedMin:35,
  faaRef:`FAA-H-8083-3C Ch 13`,
  svgKey:`criticalEngine`,
  sections:[
    {
      title:`Asymmetric Thrust and Engine-Out Aerodynamics`,
      content:`<h3>Why One Engine Matters More Than the Other</h3>
<p>In a twin-engine aircraft, losing one engine is survivable — if you know the aerodynamics. Four interacting forces all work in the same direction when the left engine fails, making it the <strong>critical engine</strong> on most US-manufactured twins.</p>

<h4>1. P-Factor (Asymmetric Disk Loading)</h4>
<p>At high angles of attack, the descending propeller blade produces more thrust than the ascending blade. On a conventional (clockwise-rotating) propeller, the descending blade is on the right side of the propeller arc. This shifts the thrust vector to the right of the propeller centerline — farther from the aircraft centerline on the right engine, creating a longer yaw moment arm. When the left (critical) engine fails, only the right engine's rightward thrust vector remains, producing maximum left-to-right yaw.</p>

<h4>2. Torque</h4>
<p>Newton's third law: the propeller rotating clockwise (as viewed from the cockpit) pushes the airframe counterclockwise. With both engines running, torque cancels. With one engine out, the remaining engine's torque roll tendency must be managed with aileron input.</p>

<h4>3. Spiraling Slipstream</h4>
<p>The rotating propeller blast spirals aft and strikes the left side of the vertical stabilizer. This yaws the nose left. With the left engine running, this effect helps slightly. When the left engine fails and only the right engine's slipstream remains, the slipstream forces and asymmetric thrust compound each other.</p>

<h4>4. Accelerated Slipstream</h4>
<p>The propeller arc accelerates airflow over the inboard wing section. The left engine's prop arc passes over the left wing, generating extra lift on the left side. When the left engine fails, this lift disappears from the left wing while the right engine continues to create extra lift on the right — producing a rolling moment that adds to the yaw problem.</p>

<h4>VMC — Minimum Control Speed (Air)</h4>
<p><strong>VMC (Vmca)</strong> is the minimum airspeed at which directional control can be maintained with the critical engine inoperative at full power, using no more than 5° of bank toward the operating engine, and rudder deflection not exceeding full rudder. It is marked with a red radial line on the airspeed indicator.</p>
<p>VMC is established by the manufacturer under specific conditions. In actual flight, VMC <em>increases</em> when:</p>
<ul>
  <li><strong>Bank toward dead engine:</strong> Increases VMC (rudder alone must provide all control — never bank into dead engine)</li>
  <li><strong>High altitude:</strong> Thinner air reduces rudder effectiveness, raising VMC at altitude even though indicated airspeed for aerodynamic stall decreases</li>
  <li><strong>Aft CG:</strong> Shorter moment arm to rudder increases VMC</li>
  <li><strong>High weight:</strong> Slightly increases VMC due to inertia effects</li>
  <li><strong>Propeller windmilling (not feathered):</strong> Dramatically increases drag on the dead engine side; feathering reduces VMC significantly</li>
</ul>

<h4>Key Multiengine Airspeeds</h4>
<ul>
  <li><strong>Vmca (VMC):</strong> Red radial — minimum control speed, critical engine out. Never fly below this with one engine failed at full power.</li>
  <li><strong>Vsse:</strong> Safe single-engine speed — minimum speed to intentionally fail an engine in training. Provides margin above VMC and stall.</li>
  <li><strong>Vyse (Blue Line):</strong> Best rate of climb on one engine. Marked with a blue radial on the ASI. The target speed after engine failure in a climb. This is the most important OEI airspeed to know.</li>
</ul>`
    },
    {
      title:`Multiengine Operations and Procedures`,
      content:`<h3>Engine Failure Recognition and Response</h3>
<p>Immediate, disciplined response to engine failure is the difference between a manageable emergency and a fatal accident. The memory aid: <strong>Identify — Verify — Feather</strong>.</p>

<h4>Identify the Failed Engine</h4>
<p>"Dead foot, dead engine" — the foot with reduced rudder pressure indicates the side of the failed engine. Yaw occurs toward the failed (zero-thrust) side. Cross-check with engine instruments: MP/torque, RPM, fuel flow.</p>

<h4>Verify Before Feathering</h4>
<p>Never feather a good engine. Confirm the failed engine by <em>slowly</em> reducing the throttle on the suspected engine. If performance does not worsen, it was already failed. If performance drops, you identified the wrong engine — advance that throttle immediately.</p>

<h4>Feather the Propeller</h4>
<p>Feathering aligns propeller blades parallel to airflow, eliminating propeller drag — the single biggest performance gain on OEI flight. A windmilling prop produces enormous drag. On most light twins, feathering recovers 50–150 fpm of climb rate.</p>

<h4>Accelerate-Stop vs Accelerate-Go Decision</h4>
<p>During takeoff, the pilot must decide before reaching V1 (decision speed) whether to stop or continue. Key considerations:</p>
<ul>
  <li><strong>Accelerate-stop distance:</strong> Total distance to accelerate to engine failure, recognize, and stop. Compare to runway remaining.</li>
  <li><strong>Accelerate-go distance:</strong> Distance to continue the takeoff, clear a 50-ft obstacle on one engine. Most light twins cannot climb OEI at max weight, high altitude, or high temperature — check POH performance tables.</li>
  <li><strong>Density altitude is critical:</strong> Many light twins have a single-engine climb rate of ZERO at gross weight and high DA. Know your numbers before every departure.</li>
</ul>

<h4>OEI Climb Performance Degradation</h4>
<p>Losing one of two engines does not halve performance — it degrades it by <strong>up to 80%</strong>. Reasons:</p>
<ul>
  <li>Half the thrust is gone</li>
  <li>The operating engine must be at full power, creating asymmetric yaw requiring rudder — which creates induced drag</li>
  <li>The aircraft must be banked 3–5° toward the operating engine, creating more drag</li>
  <li>The dead engine prop (if not feathered) adds enormous drag</li>
</ul>
<p>The net result is roughly 80% loss of climb performance in many light twins. Some cannot climb at all OEI at gross weight and high DA.</p>

<h4>Single-Engine Service Ceiling</h4>
<p>The altitude at which the OEI climb rate reaches 50 fpm. Often surprisingly low — some light twins have single-engine service ceilings below 5,000 ft MSL. Always check the POH and know terrain along your route.</p>

<h4>The "Impossible Turn" Analogy</h4>
<p>Just as returning to the runway after engine failure on initial climb in a single is often fatal (insufficient altitude for the turn), attempting a return in a twin at low altitude with one engine out is equally dangerous. Maintain control, climb to a safe altitude, then execute the checklist and emergency landing decision.</p>

<h4>Go-Around with One Engine</h4>
<p>One of the most demanding OEI maneuvers. The combination of low airspeed, full flaps, gear down, and maximum power on one engine creates extreme asymmetric thrust. Procedure: add power smoothly (not abruptly), maintain Vyse, retract flaps incrementally, raise gear, then complete the engine-out checklist. Attempting a go-around from a low, slow final OEI at low altitude may not be survivable.</p>

<h4>Checklist Discipline</h4>
<p>Engine-out procedures must be memorized for the immediate actions (identify, verify, feather, secure), then the checklist confirmed. Rushing to the checklist before stabilizing the aircraft is a common fatal error. Fly the aircraft first; accomplish checklists second.</p>`
    }
  ],
  quiz:[
    {
      q:`What is VMC (Vmca) in a multiengine airplane?`,
      opts:[
        `The stall speed with flaps extended`,
        `The minimum airspeed at which directional control can be maintained with the critical engine inoperative at full power`,
        `The best rate of climb speed on one engine`,
        `The maximum demonstrated crosswind component`
      ],
      ans:1,
      exp:`VMC (Vmca) is the minimum airspeed for directional control with the critical engine out at full power, using up to full rudder and no more than 5° of bank toward the operating engine.`
    },
    {
      q:`Which engine is the critical engine on most US-manufactured twins and why?`,
      opts:[
        `The right engine, because it has a longer moment arm to the rudder`,
        `The left engine, because its failure — combined with P-factor, torque, spiraling slipstream, and accelerated slipstream — produces maximum uncontrollable yaw`,
        `The left engine, simply because the pilot sits on the left`,
        `There is no critical engine — both engines are equally critical`
      ],
      ans:1,
      exp:`The left engine is critical. All four asymmetric thrust factors (P-factor, torque, spiraling slipstream, accelerated slipstream) combine so that left-engine failure creates the greatest yawing moment, requiring the most rudder and occurring closest to VMC.`
    },
    {
      q:`What is the "blue line" airspeed on a multiengine aircraft?`,
      opts:[
        `VMC — minimum control speed`,
        `Vsse — safe single-engine speed`,
        `Vyse — best rate of climb on one engine`,
        `Vxse — best angle of climb on one engine`
      ],
      ans:2,
      exp:`Vyse is marked with a blue radial on the ASI. It is the best rate of climb speed with one engine inoperative — the target speed after engine failure in a climb.`
    },
    {
      q:`What is the primary purpose of feathering a propeller after engine failure?`,
      opts:[
        `To restart the engine more easily`,
        `To eliminate propeller drag, which dramatically improves OEI performance`,
        `To reduce fuel consumption in the failed engine`,
        `To prevent the prop from spinning too fast`
      ],
      ans:1,
      exp:`Feathering aligns blade edges parallel to airflow, eliminating the enormous drag of a windmilling propeller. This can recover 50–150 fpm of climb rate in light twins.`
    },
    {
      q:`During the accelerate-stop decision on takeoff, what is the critical factor for a light twin at high density altitude?`,
      opts:[
        `Whether the autopilot is engaged`,
        `Whether the aircraft can actually climb on one engine at that density altitude and weight`,
        `The headwind component`,
        `Whether the fuel tanks are full`
      ],
      ans:1,
      exp:`Many light twins cannot climb OEI at gross weight and high density altitude. The accelerate-go option may not exist. Always check POH single-engine climb performance before departure.`
    },
    {
      q:`How much climb performance degradation typically occurs when one engine fails in a light twin?`,
      opts:[
        `50% — exactly half the thrust is gone`,
        `25% — the remaining engine compensates well`,
        `Up to 80% — due to asymmetric drag, required rudder/bank, and possible prop drag`,
        `10% — modern twins are highly efficient OEI`
      ],
      ans:2,
      exp:`Performance degrades by up to 80% OEI due to: 50% thrust loss, plus drag from asymmetric yaw requiring rudder, bank toward operating engine, and potentially windmilling prop drag.`
    },
    {
      q:`During a VMC demonstration, what action is required if the aircraft yaws uncontrollably or stalls?`,
      opts:[
        `Apply full power on both engines and pull back`,
        `Reduce power on the operating engine and lower the nose to recover`,
        `Feather the operative engine prop`,
        `Bank 30° away from the operating engine`
      ],
      ans:1,
      exp:`VMC recovery requires reducing power on the operating engine (eliminating asymmetric thrust) and lowering the nose to maintain/restore airspeed. Attempting to hold altitude with rudder while at VMC risks a snap-roll departure.`
    },
    {
      q:`Why is a go-around with one engine inoperative especially dangerous at low altitude?`,
      opts:[
        `Because reversing propeller pitch takes too long`,
        `Because the combination of low airspeed, flaps, gear, and maximum asymmetric thrust may exceed the aircraft's climb capability before obstacle clearance`,
        `Because ATC always denies go-around requests from twins`,
        `Because the autopilot disconnects during go-around`
      ],
      ans:1,
      exp:`A low, slow OEI go-around demands simultaneous management of asymmetric thrust, gear/flap retraction, and maintaining Vyse — at minimum altitude. This is one of the most demanding and potentially unrecoverable OEI scenarios.`
    }
  ]
};
MODULES.push(m_ch13);

const m_ch14 = {
  id:`ch14`, act:3, title:`Chapter 14: Transition to Tailwheel Airplanes`,
  subtitle:`Conventional Gear — Ground Handling and CG Dynamics`,
  icon:`🛬`, color:`#DC2626`, bgColor:`#FEF2F2`,
  prerequisites:[], xpReward:100, estimatedMin:30,
  faaRef:`FAA-H-8083-3C Ch 14`,
  svgKey:`tailwheelCG`,
  sections:[
    {
      title:`The Tailwheel Difference — CG and Directional Stability`,
      content:`<h3>Why Tailwheel Aircraft Handle Differently on the Ground</h3>
<p>The fundamental difference between tricycle and tailwheel gear is the position of the center of gravity (CG) relative to the main gear. This single geometric fact changes everything about ground handling.</p>

<h4>Tricycle Gear — Inherently Stable</h4>
<p>In a tricycle-gear aircraft, the CG is <em>ahead of</em> the main gear. If a yaw deviation begins during rollout, the CG's forward momentum acts like a pendulum weight, creating a <strong>restoring moment</strong> that swings the tail back into alignment. The aircraft naturally wants to track straight.</p>

<h4>Tailwheel Gear — Inherently Unstable</h4>
<p>In a tailwheel aircraft, the CG is <em>behind</em> the main gear. If a yaw deviation begins during rollout, the CG's momentum continues in the original direction of travel while the nose swings. This creates an <strong>overturning (destabilizing) moment</strong> — the deviation amplifies rather than corrects itself. This is the physics of a groundloop.</p>

<h4>The Groundloop</h4>
<p>A groundloop is a rapid, uncontrolled rotation of the aircraft around the main gear during rollout or takeoff roll. Once started, it accelerates: the CG's momentum swings the tail outward, the inside wing drops, the outside wingtip may contact the ground, and the aircraft pivots violently. Causes include:</p>
<ul>
  <li>Insufficient rudder correction for a crosswind</li>
  <li>Relaxing rudder attention after touchdown</li>
  <li>Dropping the tail too early on three-point landings</li>
  <li>Bounced landings and improper recovery</li>
  <li>Crosswind components beyond aircraft capability</li>
</ul>

<h4>Wind Effects on Ground Handling</h4>
<p>A tailwheel aircraft is a weathervane on the ground. A quartering tailwind is especially dangerous: it pushes the tail downwind and the nose upwind, initiating a weathervaning turn. Full into-wind aileron and active rudder are mandatory in crosswind and gusty conditions throughout the entire ground roll.</p>

<h4>Three-Point vs Wheel Landing Philosophy</h4>
<p>Two fundamentally different landing techniques exist for tailwheel aircraft:</p>
<ul>
  <li><strong>Three-point landing:</strong> All three wheels touch simultaneously at the stall — slowest possible touchdown, shortest landing roll, best for calm/light crosswind, soft fields</li>
  <li><strong>Wheel landing:</strong> Main gear touches first at flying speed, tail held up until speed decays enough to lower it. Better control during touchdown due to flying speed, better for gusty/crosswind conditions. Requires precise speed control — too slow causes a balloon, too hard causes bounce</li>
</ul>

<h4>Rudder Proficiency</h4>
<p>Tailwheel flying demands constant, active rudder use throughout every ground operation. Tricycle pilots accustomed to "passive" rudder on rollout must develop new habits. The tailwheel endorsement (required by 14 CFR 61.31) exists precisely because this is a distinct skill requiring training.</p>`
    },
    {
      title:`Takeoffs and Landings in Tailwheel Aircraft`,
      content:`<h3>Takeoff Roll</h3>
<p>During tailwheel takeoff, initial control position is critical. Before adding power:</p>
<ul>
  <li><strong>Stick/yoke full aft:</strong> Holds tail down initially, keeping weight on the tailwheel for directional control</li>
  <li><strong>As speed builds:</strong> Gradually relax back pressure and apply forward pressure to raise the tail to the level attitude — this improves visibility and reduces induced drag</li>
  <li><strong>Active rudder throughout:</strong> Torque, P-factor, and spiraling slipstream all yaw the nose left on takeoff roll — progressive right rudder required</li>
  <li><strong>Do not lift off tail too early:</strong> Raising the tail too quickly at low speed reduces tailwheel steering authority before rudder becomes effective</li>
</ul>

<h4>Crosswind Takeoff</h4>
<p>Apply full aileron into the wind at the start of the roll. As speed builds and aileron authority increases, gradually reduce aileron to prevent the upwind wing from rising. Keep the aircraft on the ground until slightly above normal rotation speed — a firm departure is better than lifting off in a crosswind before adequate rudder authority.</p>

<h4>Three-Point Landing Procedure</h4>
<ol>
  <li>Stabilize approach at appropriate airspeed (typically 1.3 Vso)</li>
  <li>Over the threshold, begin the flare — reduce power to idle</li>
  <li>Hold the aircraft off the runway as speed decays, gradually increasing back pressure</li>
  <li>The aircraft settles onto all three wheels simultaneously near the stall — do not force it on or hold it off too long</li>
  <li>After touchdown: maintain full aft stick, apply brakes as needed, keep wings level with aileron into wind</li>
  <li>Maintain active rudder throughout entire rollout — never relax attention</li>
</ol>

<h4>Wheel Landing Procedure</h4>
<ol>
  <li>Fly a flatter approach at slightly higher speed (5–10 knots above three-point speed)</li>
  <li>At touchdown: establish a level pitch attitude, allow mains to contact the runway firmly</li>
  <li>After mains touch: hold forward stick to keep tail up — this improves directional control at landing speed</li>
  <li>As speed decays to walking pace, gently lower the tail</li>
  <li>Critical: do not hold forward stick too long or push forward aggressively — risk of nose-over</li>
</ol>

<h4>Bounced Landing Recovery</h4>
<p>A bounced landing in a tailwheel aircraft is dangerous. If the bounce is small (less than 1 foot) and speed is adequate: add a small amount of power and execute another flare. If the bounce is larger or speed is uncertain: execute a full go-around immediately. Never attempt to "save" a large bounce by holding back pressure — the aircraft will stall and drop hard.</p>

<h4>Soft-Field Technique</h4>
<p>On soft fields, the three-point attitude minimizes ground roll distance. Keep the tail as low as possible during taxi to prevent nosing over in soft surface. Use careful power management to avoid digging in. During takeoff, lift the aircraft to ground effect as soon as possible and accelerate to climb speed in ground effect before climbing away.</p>

<h4>Common Errors</h4>
<ul>
  <li><strong>Dropping the tail too soon</strong> after three-point touchdown — loss of directional control before speed decays</li>
  <li><strong>Relaxing rudder on rollout</strong> — the most common cause of groundloop</li>
  <li><strong>Not enough right rudder on takeoff</strong> — left-turning tendencies are strong at full power, low speed</li>
  <li><strong>Over-controlling on rollout</strong> — small inputs are sufficient; large rudder corrections can trigger oscillations that lead to groundloop</li>
  <li><strong>Looking too close in front</strong> during landing — look down the runway, not at the nose</li>
</ul>`
    }
  ],
  quiz:[
    {
      q:`Why is a tailwheel aircraft directionally unstable on the ground?`,
      opts:[
        `Because the rudder is smaller than on tricycle aircraft`,
        `Because the CG is located behind the main gear, creating an overturning moment that amplifies any yaw deviation`,
        `Because the engine is mounted at the rear`,
        `Because the tailwheel provides no directional control`
      ],
      ans:1,
      exp:`With CG behind the main gear, any yaw deviation causes the CG's momentum to continue in the original direction while the nose swings — an overturning (self-amplifying) moment. Tricycle gear has CG ahead of main gear, creating a restoring moment instead.`
    },
    {
      q:`What is a groundloop?`,
      opts:[
        `A slow, gentle turn on the runway`,
        `A rapid, uncontrolled rotation around the main gear during ground roll, which accelerates and can cause wingtip or prop strike`,
        `A loop maneuver performed at low altitude`,
        `The circular taxi path used to check the runway surface`
      ],
      ans:1,
      exp:`A groundloop is an uncontrolled rotation around the main gear — once started, the CG's momentum amplifies the yaw, swinging the tail outward with increasing speed. Can result in wingtip or prop contact with the ground.`
    },
    {
      q:`When is a wheel landing preferred over a three-point landing in a tailwheel aircraft?`,
      opts:[
        `On calm days with a headwind`,
        `On soft fields to spread the impact`,
        `In gusty or crosswind conditions, because the aircraft is at flying speed at touchdown providing better directional control`,
        `Always — wheel landings are always safer`
      ],
      ans:2,
      exp:`Wheel landings touch down at flying speed with the tail up, giving the rudder maximum authority during the high-energy portion of the rollout — advantageous in crosswinds and gusty conditions.`
    },
    {
      q:`After a three-point touchdown in a tailwheel aircraft, what should the pilot do with the stick/yoke throughout the rollout?`,
      opts:[
        `Move it forward to lower the nose`,
        `Maintain full aft pressure and actively use rudder throughout the entire rollout`,
        `Release all back pressure to reduce elevator drag`,
        `Push the stick left to maintain wings-level`
      ],
      ans:1,
      exp:`After three-point touchdown, maintain full aft stick to keep weight on the tailwheel, which provides directional control. Active rudder throughout the entire rollout prevents groundloop.`
    },
    {
      q:`What is the correct stick/yoke position at the start of a tailwheel takeoff roll?`,
      opts:[
        `Full forward to raise the tail immediately`,
        `Neutral — no specific position required`,
        `Full aft to hold the tail down and keep weight on the tailwheel for directional control`,
        `Full left or right depending on crosswind`
      ],
      ans:2,
      exp:`Full aft stick at takeoff start holds the tail down and keeps weight on the tailwheel for steering authority. As speed builds, gradually relax back pressure to raise the tail to level attitude for the ground roll.`
    },
    {
      q:`A tailwheel pilot experiences a large bounce during landing. What is the correct action?`,
      opts:[
        `Hold full aft stick and ride it out`,
        `Push forward to pin the mains down`,
        `Execute an immediate go-around — never try to save a large bounce`,
        `Apply brakes immediately`
      ],
      ans:2,
      exp:`A large bounce in a tailwheel aircraft requires an immediate go-around. Attempting to hold back pressure risks a hard stall-and-drop. Attempting to push it on risks a propeller strike. Go-around is always the safe option.`
    },
    {
      q:`On a soft-field takeoff in a tailwheel aircraft, what technique minimizes the risk of nosing over?`,
      opts:[
        `Applying full forward stick immediately`,
        `Keeping the tail as low as possible and lifting to ground effect as soon as possible to minimize ground contact time`,
        `Using maximum braking to control speed`,
        `Performing a wheel takeoff to get the tail up quickly`
      ],
      ans:1,
      exp:`On soft fields, keep the tail low to avoid nosing over in soft surface material. Lift off to ground effect early and accelerate to climb speed while in ground effect, minimizing ground roll distance.`
    },
    {
      q:`Why are crosswinds especially challenging in tailwheel aircraft compared to tricycle gear?`,
      opts:[
        `Tailwheel aircraft have less rudder area`,
        `The CG behind the main gear means any weathervaning tendency amplifies rather than self-corrects, making crosswind groundloop risk much higher`,
        `Tailwheel aircraft have no nose steering`,
        `The tail sits lower, catching more wind`
      ],
      ans:1,
      exp:`The inherent directional instability of tailwheel gear (CG behind main gear) means crosswind weathervaning tends to amplify. Active, anticipatory rudder and into-wind aileron are essential; the aircraft does not self-correct as a tricycle would.`
    }
  ]
};
MODULES.push(m_ch14);

const m_ch15 = {
  id:`ch15`, act:3, title:`Chapter 15: Transition to Turbopropeller-Powered Airplanes`,
  subtitle:`Three-Lever Cockpit, ITT, and Beta Range Operations`,
  icon:`⚙️`, color:`#EA580C`, bgColor:`#FFF7ED`,
  prerequisites:[], xpReward:100, estimatedMin:35,
  faaRef:`FAA-H-8083-3C Ch 15`,
  svgKey:`turbopropControls`,
  sections:[
    {
      title:`Turboprop Systems and the Three-Lever Cockpit`,
      content:`<h3>Turboprop vs Piston: Key Differences</h3>
<p>A turboprop engine uses a gas turbine to drive a propeller through a reduction gearbox. Unlike piston engines, turboprops produce shaft horsepower from a continuous combustion process. The fundamental differences affecting pilots:</p>
<ul>
  <li><strong>Power response:</strong> Turboprops respond more quickly than pistons but require monitoring of multiple temperature and speed limits during power changes</li>
  <li><strong>No mixture control:</strong> Fuel-air ratio is managed automatically by the fuel control unit</li>
  <li><strong>Three levers instead of two:</strong> Power lever, propeller (RPM) lever, and condition lever replace the throttle, prop, and mixture of a piston twin</li>
  <li><strong>ITT as the limiting factor:</strong> Interstage turbine temperature (ITT) is the primary engine limit — exceeding it causes expensive turbine blade damage</li>
  <li><strong>Torque as the power indicator:</strong> In turboprops, torque (ft-lb or %) is the primary indicator of power being produced, not manifold pressure</li>
</ul>

<h4>The Three Levers</h4>
<p><strong>Power Lever (equivalent to throttle):</strong></p>
<ul>
  <li>Forward of flight idle: controls fuel flow and power output from idle to maximum</li>
  <li>Aft of flight idle: enters the beta range (ground operations)</li>
  <li>Further aft: reverse thrust range</li>
</ul>

<p><strong>Propeller (RPM) Lever:</strong></p>
<ul>
  <li>Controls the propeller governor target RPM (NP — propeller speed)</li>
  <li>Forward = higher RPM; aft = lower RPM (feather on some aircraft)</li>
  <li>The governor automatically adjusts blade pitch to maintain the set RPM</li>
</ul>

<p><strong>Condition Lever (equivalent to mixture):</strong></p>
<ul>
  <li>Controls the high-pressure fuel shutoff valve</li>
  <li>Detent positions: CUT OFF (fuel shutoff), LO IDLE, HI IDLE</li>
  <li>Used for starting, shutdown, and setting ground idle vs. flight idle fuel flow</li>
</ul>

<h4>Engine Speed Parameters</h4>
<ul>
  <li><strong>NG (N1 — Gas Generator Speed):</strong> The speed of the compressor/turbine section, expressed as % of max RPM. Primary indicator of engine operation. Used during start to monitor for hot/hung starts.</li>
  <li><strong>NP (N2 — Propeller Speed):</strong> The propeller RPM, controlled by the prop lever governor. Displayed in RPM or %.</li>
  <li><strong>ITT (Interstage Turbine Temperature):</strong> Temperature between turbine stages. The <em>most critical limit</em> — exceeding ITT limits causes turbine blade damage or failure. Monitor during start, takeoff, and high-power settings.</li>
  <li><strong>Torque:</strong> Measured in ft-lb or % — the actual work output. Used to set power settings like manifold pressure in a piston.</li>
</ul>

<h4>Abnormal Starts</h4>
<ul>
  <li><strong>Hot Start:</strong> ITT exceeds limits during start. Causes: insufficient starter motor time before fuel introduction, contamination, fuel pooling in the engine. Action: abort start immediately — move condition lever to CUT OFF, keep starter turning to motor out fuel/heat.</li>
  <li><strong>Hung Start:</strong> NG accelerates to light-off but then fails to continue accelerating to idle speed. Engine is running but not developing enough turbine energy to self-sustain. Action: abort start — move condition lever to CUT OFF.</li>
  <li><strong>Wet Start (No Start):</strong> Fuel flows but no ignition occurs. Unburned fuel pools in the engine. Highly hazardous — if ignition then occurs, catastrophic hot start or fire can result. Motor the engine to purge fuel before reattempting.</li>
</ul>

<h4>Proper Start Sequence</h4>
<ol>
  <li>Battery ON, fuel ON, ignition ON</li>
  <li>Engage starter — monitor NG rising</li>
  <li>At manufacturer-specified NG% (typically 12–20%), advance condition lever to LO IDLE</li>
  <li>Monitor ITT — must not exceed start limit (typically 800–1000°C depending on engine)</li>
  <li>NG continues to accelerate to ground idle</li>
  <li>Starter disengages automatically or manually at specified NG%</li>
  <li>Check oil pressure, ITT stabilized, NP at ground idle</li>
</ol>`
    },
    {
      title:`Beta Range and Special Operations`,
      content:`<h3>Beta Range — The Turboprop Advantage</h3>
<p>Beta range is the range of propeller blade pitch positions below flat pitch (below the normal flight pitch range). It is a feature unique to turboprops and some turboprops, unavailable on piston aircraft. The power lever controls blade pitch directly in the beta range, bypassing the normal governor control.</p>

<h4>What Beta Range Does</h4>
<ul>
  <li><strong>Flat pitch (beta = 0):</strong> Propeller produces no net thrust — drag on landing roll without needing brakes</li>
  <li><strong>Negative pitch (reverse):</strong> Propeller thrust reverses direction — effective aerodynamic braking, particularly useful on short or contaminated runways</li>
  <li><strong>Ground maneuvering:</strong> By varying power in beta range, the pilot can taxi slowly, stop without brakes, and maneuver precisely</li>
</ul>

<h4>Critical Beta Range Rules</h4>
<ul>
  <li><strong>Ground only:</strong> Beta range must only be used on the ground. In flight, selecting beta range creates a massive pitch change and propeller overspeed — catastrophic in flight.</li>
  <li><strong>Turbine temperature:</strong> Aggressive power additions in beta range can spike ITT — monitor carefully</li>
  <li><strong>Minimum speed for reverse:</strong> Most POHs specify a minimum ground speed before selecting reverse to prevent propeller ground strike from pitch change</li>
</ul>

<h4>Reverse Thrust</h4>
<p>Moving the power lever beyond beta into the reverse zone creates propeller thrust directed forward (toward the nose) — effectively aerodynamic braking. Very effective for short-field operations. After landing: smoothly move power lever aft through beta and into reverse; at taxi speed, return to beta (flight idle equivalent); clear reverse before turning off the runway to prevent asymmetric thrust issues.</p>

<h4>High-Altitude Cruise Operations</h4>
<p>Turboprops are optimized for mid-altitude cruise (typically FL200–FL280). At cruise altitude:</p>
<ul>
  <li>Set power via torque — not manifold pressure</li>
  <li>ITT will be near (but not at) the flat-rated limit</li>
  <li>Prop RPM may be reduced for fuel efficiency and noise</li>
  <li>Fuel flow is dramatically lower per horsepower than at sea level — turboprops become more efficient with altitude</li>
</ul>

<h4>Propeller Autofeather</h4>
<p>Most turboprops are equipped with propeller autofeather systems. If torque drops below a threshold (indicating engine failure), the autofeather system automatically drives the propeller to the feathered position without pilot action. This reduces drag dramatically and buys time. Pilots must know how to arm/disarm the autofeather system and confirm operation after engine failure.</p>

<h4>Single-Engine Operations</h4>
<p>Turboprop OEI performance is generally better than piston twins due to:</p>
<ul>
  <li>Higher power-to-weight ratio</li>
  <li>Autofeather eliminating windmill drag rapidly</li>
  <li>Better engineered OEI climb charts</li>
</ul>
<p>However, the same disciplines apply: identify, verify, feather, secure, follow checklist. ITT management on the operating engine is critical — maximum continuous power for extended periods may approach temperature limits.</p>

<h4>Transition Training Requirements</h4>
<p>A type rating or manufacturer training course is typically required for turboprop aircraft above 12,500 lb. For smaller turboprops (e.g., Piper Meridian, TBM series), a complex/high-performance endorsement plus thorough ground and flight training from a qualified instructor is required. The FAA strongly recommends formal factory or simulator training due to unique systems (beta range, ITT management, autofeather).`
    }
  ],
  quiz:[
    {
      q:`What is a hot start in a turboprop engine?`,
      opts:[
        `A start performed in hot weather (above 90°F)`,
        `When ITT exceeds limits during the start sequence, risking turbine blade damage`,
        `When the engine starts on the first attempt`,
        `When NG exceeds 100% during start`
      ],
      ans:1,
      exp:`A hot start occurs when ITT exceeds the specified limit during the start sequence. It is caused by insufficient starter time before fuel introduction, fuel pooling, or contamination. Abort immediately: condition lever to CUT OFF, continue motoring to purge heat.`
    },
    {
      q:`What is the purpose of the beta range in a turboprop?`,
      opts:[
        `To allow operation at high altitude above FL350`,
        `To provide flat or negative propeller pitch for ground maneuvering and aerodynamic braking — ground operations only`,
        `To provide maximum thrust for takeoff`,
        `To manually control the fuel-air mixture`
      ],
      ans:1,
      exp:`Beta range allows flat pitch (zero thrust, drag effect) and negative pitch (reverse thrust) for ground maneuvering, short-field braking, and taxi speed control. It must never be used in flight — catastrophic results would follow.`
    },
    {
      q:`What are the three positions of the condition lever?`,
      opts:[
        `IDLE, CRUISE, MAX`,
        `LOW, MED, HIGH`,
        `CUT OFF, LO IDLE, HI IDLE`,
        `STOP, RUN, FEATHER`
      ],
      ans:2,
      exp:`The condition lever has three positions: CUT OFF (fuel shutoff/shutdown), LO IDLE (ground idle — low fuel flow), and HI IDLE (flight idle — higher fuel flow for flight operations). It controls the high-pressure fuel shutoff valve.`
    },
    {
      q:`What is ITT, and why is it the most critical limit in a turboprop?`,
      opts:[
        `Initial Takeoff Temperature — the outside air temp at takeoff`,
        `Interstage Turbine Temperature — the temperature between turbine stages; exceeding it causes turbine blade damage or failure`,
        `Internal Thrust Torque — the torque produced by the engine`,
        `Idle Throttle Temperature — the temp at ground idle`
      ],
      ans:1,
      exp:`ITT (Interstage Turbine Temperature) is the temperature between turbine stages. It is the primary engine limit because turbine blades operate at temperatures near their material limits — even brief exceedances cause expensive metallurgical damage or blade failure.`
    },
    {
      q:`What is the primary power indicator in a turboprop (equivalent to manifold pressure in a piston)?`,
      opts:[
        `ITT`,
        `NG percentage`,
        `Torque (ft-lb or %)`,
        `NP (propeller RPM)`
      ],
      ans:2,
      exp:`Torque (measured in ft-lb or as a percentage) is the primary power indicator in a turboprop, equivalent to manifold pressure in a piston engine. The pilot sets cruise and takeoff power by reference to the torque gauge.`
    },
    {
      q:`When should reverse thrust be used in a turboprop?`,
      opts:[
        `In flight to slow down during descent`,
        `Only on the ground after landing, to provide aerodynamic braking — return to beta before turning off the runway`,
        `At any time when speed reduction is needed`,
        `Only in an emergency`
      ],
      ans:1,
      exp:`Reverse thrust (negative blade pitch beyond beta) is for ground use only after landing. It provides powerful aerodynamic braking. Return to beta/flight idle before turning off the runway to prevent asymmetric thrust during the turn.`
    },
    {
      q:`What is propeller autofeather, and when does it activate?`,
      opts:[
        `A system that automatically adjusts prop RPM for best efficiency at all altitudes`,
        `A system that automatically feathers the propeller when torque drops below a threshold, indicating engine failure`,
        `A system that manually feathers the prop when the pilot selects it`,
        `A system that activates during descent to reduce noise`
      ],
      ans:1,
      exp:`Propeller autofeather automatically drives the propeller to the feathered position when torque drops below a set threshold — indicating engine failure. This eliminates windmilling drag rapidly without requiring pilot action, significantly improving OEI performance.`
    },
    {
      q:`During a turboprop start, at what point is the condition lever advanced to introduce fuel?`,
      opts:[
        `Before engaging the starter`,
        `Immediately when the starter is engaged`,
        `After NG reaches the manufacturer-specified percentage (typically 12–20%), to ensure sufficient airflow for combustion`,
        `After NP (propeller) reaches ground idle`
      ],
      ans:2,
      exp:`Fuel must not be introduced until NG reaches the manufacturer-specified minimum (typically 12–20%). Below this, airflow is insufficient to support combustion properly — introducing fuel too early causes a hot start or wet start due to incomplete combustion and fuel pooling.`
    }
  ]
};
MODULES.push(m_ch15);

const m_ch16 = {
  id:`ch16`, act:3, title:`Chapter 16: Transition to Jet-Powered Airplanes`,
  subtitle:`Energy Management, Coffin Corner, and High-Altitude Operations`,
  icon:`🚀`, color:`#1D4ED8`, bgColor:`#DBEAFE`,
  prerequisites:[], xpReward:100, estimatedMin:40,
  faaRef:`FAA-H-8083-3C Ch 16`,
  svgKey:`coffinCorner`,
  sections:[
    {
      title:`Jet Engine Characteristics and Energy Management`,
      content:`<h3>How Jets Differ From Piston Aircraft</h3>
<p>Transitioning to a jet-powered airplane requires fundamentally changing how pilots think about energy, power response, and the landing phase. Jets are not simply faster propeller airplanes — they behave differently in every phase of flight.</p>

<h4>Turbofan Engine Basics</h4>
<p>A turbofan (most common jet engine type) uses a large fan at the front of the engine to accelerate a large volume of air around the core engine. Bypass ratio describes how much air bypasses the core versus flows through it — modern high-bypass turbofans (ratio 8:1 or higher) are extremely fuel efficient. Key characteristics:</p>
<ul>
  <li><strong>Rated in thrust (lbs), not horsepower:</strong> A jet producing 15,000 lbs of thrust cannot be directly compared to a piston in HP — the power varies with airspeed (thrust x velocity = power)</li>
  <li><strong>Thrust decreases with airspeed:</strong> Unlike a propeller, turbofan thrust decreases slightly as airspeed increases (opposite of propeller efficiency curve)</li>
  <li><strong>Fuel flow decreases dramatically with altitude:</strong> Thin air at altitude reduces fuel consumption while maintaining thrust output — jets become more efficient at altitude</li>
</ul>

<h4>Spool-Up Time — The Critical Hazard</h4>
<p>Jet engines require time to accelerate the turbine and fan from idle to full thrust — typically 6–8 seconds but potentially longer. This has life-or-death implications:</p>
<ul>
  <li><strong>Never idle to full power on short final:</strong> If a go-around is needed from a power-off, slow, low approach, the engine may not respond fast enough to prevent ground contact</li>
  <li><strong>Carry power on approach:</strong> Jet approaches use continuous power management — never go to idle on final. Maintain power on until over the threshold.</li>
  <li><strong>Anticipate power needs:</strong> Initiate power changes early. "Getting behind the power curve" in a jet means being unable to recover altitude before terrain.</li>
</ul>

<h4>High-Speed Flight Controls</h4>
<ul>
  <li><strong>Spoilers:</strong> Panels that extend from the wing upper surface to disrupt lift. Used for roll control (differential spoilers), speed brakes (symmetric deployment), and ground spoilers (full deployment after landing to kill lift and improve braking)</li>
  <li><strong>Ground Spoilers:</strong> Automatically deploy at touchdown to dump lift, placing full aircraft weight on wheels for maximum brake effectiveness</li>
  <li><strong>Thrust Reversers:</strong> Redirect engine exhaust forward to slow the aircraft. Effective between 150 and 80 knots; must be stowed above minimum speed to prevent foreign object ingestion and thrust asymmetry at low speed</li>
</ul>

<h4>Energy Management Philosophy</h4>
<p>The cardinal principle of jet flying: <strong>jets do not slow down quickly</strong>. A jet at cruise speed has enormous kinetic energy. Reducing power at high altitude to descend does not immediately reduce airspeed — the aircraft simply reduces its rate of speed loss. Practical implications:</p>
<ul>
  <li>Begin descents early — plan top-of-descent using the 3:1 rule (3 nautical miles per 1,000 ft of altitude)</li>
  <li>Use speed brakes if behind on descent — do not carry excess speed into the terminal area</li>
  <li>At high altitude, the aircraft is aerodynamically "slippery" — drag reduction at altitude means even small power additions result in rapid acceleration</li>
  <li>On approach, a jet that gets high and fast cannot easily correct — a stabilized approach is mandatory</li>
</ul>

<h4>Landing Technique</h4>
<p>Jet landings differ significantly from piston technique:</p>
<ul>
  <li><strong>Full flaps standard:</strong> Jets use full flap settings for most landings — reduces approach speed and increases drag, improving the stable approach</li>
  <li><strong>No float:</strong> Jets should be landed with a positive rate of descent maintained through touchdown — there is no gentle flare-and-settle as in a piston. A jet that floats down the runway in ground effect cannot be made to land quickly.</li>
  <li><strong>Threshold crossing height:</strong> Typically 50 feet — any higher means excess runway consumed in the flare</li>
  <li><strong>Spoilers and reversers:</strong> Activate spoilers immediately at main gear touchdown; deploy reversers promptly</li>
</ul>

<h4>Compressor Stall</h4>
<p>A compressor stall occurs when airflow through the engine compressor separates, disrupting combustion. Causes include abrupt throttle movements, high angle of attack flight into the compressor, FOD, or damaged compressor blades. Symptoms: loud bang, rumble, EGT spike, possible flames from intake or exhaust. Recovery: reduce throttle, increase airspeed, reduce angle of attack.</p>`
    },
    {
      title:`Coffin Corner and High-Altitude Operations`,
      content:`<h3>Mach Number and High-Speed Aerodynamics</h3>
<p>At high altitude, airspeed must be understood in terms of Mach number — the ratio of aircraft speed to the local speed of sound. The speed of sound decreases with temperature (and thus altitude). At FL350, the speed of sound is approximately 461 knots TAS. If the aircraft flies at 390 knots TAS, Mach 0.85 — 85% of the local speed of sound.</p>

<h4>Critical Mach (Mcrit)</h4>
<p>As airspeed increases, airflow accelerates as it passes over the curved wing surfaces. Local airflow velocity over the wing exceeds the freestream speed. Critical Mach is the aircraft speed at which airflow first reaches Mach 1.0 somewhere on the aircraft (usually the wing upper surface). Above Mcrit, shock waves form on the wing.</p>

<h4>Mmo vs Vmo</h4>
<ul>
  <li><strong>Vmo (Maximum Operating Speed):</strong> A structural limit expressed in knots IAS. Exceeding Vmo risks structural damage. Vmo is constant with altitude at lower altitudes.</li>
  <li><strong>Mmo (Maximum Operating Mach):</strong> A compressibility limit expressed as Mach number. Above Mmo, shock waves cause Mach buffet, control reversal, or loss of control. Mmo typically governs at higher altitudes where the same IAS represents a higher Mach number.</li>
</ul>

<h4>Mach Buffet (High-Speed Buffet)</h4>
<p>Exceeding Mmo causes shock waves to form and migrate aft on the wing. The boundary layer separates behind the shocks, causing turbulent buffet felt throughout the aircraft. Additionally, the shock waves can disturb horizontal stabilizer inflow — causing pitch-up or pitch-down tendencies (Mach tuck). Recovery: reduce power, extend speed brakes if necessary, reduce airspeed below Mmo.</p>

<h4>Low-Speed Buffet (1g Stall Approach)</h4>
<p>At extreme altitude, the air is so thin that very high angles of attack are required just to maintain level flight. As angle of attack increases, the stall warning buffet (pre-stall buffet) begins — the low-speed or 1g stall buffet boundary. Recovery: increase airspeed (lower altitude or add power).</p>

<h4>Coffin Corner</h4>
<p><strong>Coffin corner</strong> is the altitude where the low-speed buffet speed (stall) and the high-speed buffet speed (Mmo) converge to within a few knots of each other. At this altitude:</p>
<ul>
  <li>Flying slower → immediate stall buffet</li>
  <li>Flying faster → immediate Mach buffet</li>
  <li>Any turbulence or bank angle → may exceed either boundary instantly</li>
  <li>Typically occurs above FL400–FL430 for most business jets</li>
</ul>
<p>The term "coffin corner" reflects the fact that any maneuver — a bank, a turn, turbulence, or a power change — can push the aircraft into one of the two buffet zones simultaneously, with no safe airspeed available.</p>

<h4>High-Altitude Upset Recovery</h4>
<p>An upset at high altitude (unusual attitude) is particularly dangerous because of the narrow speed envelope and rapid energy changes. ICAO/FAA recommended recovery:</p>
<ol>
  <li>Recognize and confirm the upset (unusual attitude)</li>
  <li>If nose-high, nose-high recovery: reduce AOA, increase airspeed, apply power as needed</li>
  <li>If nose-low, nose-low recovery: reduce power, use speed brakes, unload (push forward slightly), roll wings level, then gently pull to level flight (avoid high-G recovery at high speed — risk of structural overstress)</li>
  <li>Do not chase the altimeter — manage energy first</li>
</ol>

<h4>T-Tail Stall (Deep Stall)</h4>
<p>Aircraft with T-tail configurations (horizontal stabilizer at the top of the vertical fin — e.g., Learjet 25, DC-9) can enter a deep stall from which recovery may be impossible. At high AOA, the turbulent wake from the stalled wing blankets the horizontal stabilizer, eliminating pitch control authority. The aircraft settles at approximately 60° AOA with no ability to pitch the nose down. Prevention: never allow AOA to reach the deep stall entry condition — stick pusher systems are mandatory on certified T-tail transports.</p>

<h4>Emergency Descent Procedure</h4>
<p>If cabin pressurization is lost at altitude, an emergency descent is required (below 10,000 ft MSL or as specified). Procedure: power to idle, speed brakes extended, descend at Vmo/Mmo, don oxygen masks, declare emergency, inform ATC. The goal is to reach breathable air density as quickly as possible without overstressing the aircraft.</p>

<h4>RVSM Operations</h4>
<p>Reduced Vertical Separation Minimum (RVSM) airspace (FL290–FL410) requires aircraft to maintain altitude within ±200 feet. Requirements: RVSM-certified aircraft (accurate altimeters, autopilot), crew training, ATC coordination. RVSM allows 1,000 ft vertical separation instead of 2,000 ft — doubling airspace capacity at high altitude.`
    }
  ],
  quiz:[
    {
      q:`What is "coffin corner"?`,
      opts:[
        `The inside corner of a sharp turn at low altitude`,
        `The altitude where the high-speed buffet (Mmo) and low-speed buffet (stall) speeds converge to within a few knots, leaving virtually no safe operating airspeed`,
        `The area behind the rudder where turbulent air collects`,
        `The final approach corridor to a runway with obstructions on both sides`
      ],
      ans:1,
      exp:`Coffin corner is the extreme altitude (typically above FL400 in smaller jets) where the Mach buffet boundary and the 1g stall buffet boundary converge to a margin of only a few knots — any turbulence, bank, or speed change can push the aircraft into one of the two hazardous regimes.`
    },
    {
      q:`Why is spool-up time critical during jet approaches?`,
      opts:[
        `Because jet engines take up to 30 minutes to reach full power`,
        `Because the 6–8 second engine response time means a late power addition on a slow, low approach may not provide thrust before ground contact`,
        `Because spool-up damages engine turbine blades`,
        `Because ATC requires advance notice of power changes`
      ],
      ans:1,
      exp:`Jet engines take 6–8+ seconds to spool from idle to full thrust. A power-off, slow-and-low approach that requires a last-second go-around may end in ground contact before thrust develops. Carry continuous power on approach — never idle to full.`
    },
    {
      q:`What is the difference between Vmo and Mmo?`,
      opts:[
        `Vmo is the minimum speed; Mmo is the maximum speed`,
        `Vmo is a structural limit in knots IAS; Mmo is a compressibility limit in Mach number — both are maximum operating limits`,
        `Vmo applies to turboprops; Mmo applies to jets only`,
        `They are the same limit expressed in different units`
      ],
      ans:1,
      exp:`Vmo (knots IAS) is a structural limit. Mmo (Mach number) is a compressibility limit related to shock wave formation. At lower altitudes, Vmo typically governs; at higher altitudes, the same IAS equals a higher Mach number, and Mmo governs first.`
    },
    {
      q:`What is a T-tail deep stall, and why is it dangerous?`,
      opts:[
        `A stall that only occurs in T-tail aircraft when the tail surface stalls`,
        `A stall where the horizontal stabilizer is blanketed by the stalled wing wake at very high AOA, eliminating pitch control — the aircraft may be unrecoverable without a stick pusher`,
        `A stall that causes the aircraft to pitch tail-first into the ground`,
        `A stall limited to aircraft with tail-mounted engines`
      ],
      ans:1,
      exp:`In T-tail aircraft, a deep stall (AOA ~60°) places the stalled wing's turbulent wake directly over the high-mounted horizontal stabilizer, removing elevator effectiveness. The aircraft is locked in the deep stall with no pitch-down ability. Stick pushers are mandatory to prevent entry.`
    },
    {
      q:`Why must jet pilots "carry energy to the runway" and avoid an idle approach?`,
      opts:[
        `Because the ILS requires continuous power for signal tracking`,
        `Because jets are aerodynamically clean and do not slow down quickly — a power-off approach at idle creates a high sink rate with no rapid recovery option given spool-up time`,
        `Because regulations prohibit power-off approaches in jets`,
        `Because idle power causes compressor stall`
      ],
      ans:1,
      exp:`Jets are aerodynamically "slippery" and at idle develop a high sink rate in the clean configuration. Combined with slow spool-up time, a power-off approach leaves no margin for error. Energy management on approach requires maintaining power throughout final.`
    },
    {
      q:`What typically causes a compressor stall?`,
      opts:[
        `Low fuel quantity`,
        `Abrupt throttle movements, high AOA distorting compressor inlet airflow, or FOD — causing compressor blade aerodynamic separation`,
        `Flying below 10,000 feet MSL`,
        `Exceeding maximum cruise speed`
      ],
      ans:1,
      exp:`Compressor stall results from disrupted airflow through the compressor — from abrupt power changes, high AOA ingesting disturbed airflow, foreign object damage (FOD), or damaged compressor blades. The abrupt nature of the stall (bang, EGT spike) can be alarming.`
    },
    {
      q:`When should thrust reversers be stowed (returned to forward) during landing rollout?`,
      opts:[
        `Immediately after touchdown`,
        `Never — keep them deployed until the aircraft stops`,
        `Above a minimum speed specified in the POH/AFM — typically around 60–80 knots — to prevent FOD ingestion and thrust asymmetry issues at low speed`,
        `Only after exiting the runway`
      ],
      ans:2,
      exp:`Thrust reversers must be stowed above the minimum speed specified in the AFM (typically 60–80 knots). Below this speed, the reversed exhaust can ingest from the ground (FOD), and asymmetric reverse can cause directional control problems during the low-speed portion of rollout.`
    },
    {
      q:`During a high-altitude nose-low upset recovery, why must the pilot avoid a high-G pullout?`,
      opts:[
        `Because G-forces cause the autopilot to disconnect`,
        `Because at high speed, a high-G pull-up can exceed structural limits or cause an accelerated stall — the correct technique is to unload, roll wings level, then gently recover`,
        `Because G-forces cause engine flameout`,
        `ATC regulations prohibit maneuvers above 1G above FL250`
      ],
      ans:1,
      exp:`At high airspeed (near Vmo/Mmo), a high-G pullout creates extreme structural loads and can trigger an accelerated (high-speed) stall. The correct technique: reduce power, extend speed brakes, unload the wing (slight forward pressure), roll wings level, then gently recover altitude without exceeding G limits.`
    }
  ]
};
MODULES.push(m_ch16);

const m_ch17 = {
  id:`ch17`, act:3, title:`Chapter 17: Transition to Light Sport Airplanes`,
  subtitle:`LSA Category, Sport Pilot Certificate, and GA Comparison`,
  icon:`🪂`, color:`#16A34A`, bgColor:`#DCFCE7`,
  prerequisites:[], xpReward:100, estimatedMin:30,
  faaRef:`FAA-H-8083-3C Ch 17`,
  svgKey:`lsaEnvelope`,
  sections:[
    {
      title:`LSA Category and the Sport Pilot Certificate`,
      content:`<h3>What is a Light Sport Airplane?</h3>
<p>The Light Sport Aircraft (LSA) category was established by the FAA in 2004 (14 CFR Part 61.31 and Part 91.327) to create a simplified certification path for simple, lightweight recreational aircraft. LSA rules reduce certification cost, maintenance burden, and pilot certification requirements while maintaining a safety framework.</p>

<h4>LSA Category Limits (all must be met simultaneously)</h4>
<ul>
  <li><strong>Maximum Takeoff Weight (MTOW):</strong> 1,320 lb (600 kg) for landplanes; 1,430 lb for seaplanes</li>
  <li><strong>Maximum Speed in Level Flight (Vh):</strong> 120 KIAS</li>
  <li><strong>Maximum Stall Speed (Vso):</strong> 45 KIAS (clean configuration, sea level)</li>
  <li><strong>Maximum Seats:</strong> 2 (pilot + one passenger)</li>
  <li><strong>Powerplant:</strong> Single engine only (reciprocating)</li>
  <li><strong>Landing gear:</strong> Fixed (non-retractable) — except for seaplanes and gliders</li>
  <li><strong>Propeller:</strong> Fixed or ground-adjustable pitch (no constant-speed prop in most LSA)</li>
  <li><strong>Unpressurized cabin</strong></li>
</ul>

<h4>Sport Pilot Certificate</h4>
<p>The Sport Pilot certificate, established simultaneously with the LSA category, allows pilots to fly LSA aircraft with significantly reduced training requirements:</p>
<ul>
  <li><strong>Minimum hours:</strong> 20 flight hours (vs 40 for private pilot)</li>
  <li><strong>Knowledge test:</strong> Required (aeronautical knowledge)</li>
  <li><strong>Practical test:</strong> Required (checkride)</li>
  <li><strong>Medical requirement:</strong> No FAA medical certificate required — a valid US driver's license serves as evidence of medical fitness (if the pilot's most recent FAA medical was not denied or revoked)</li>
</ul>

<h4>Sport Pilot Limitations</h4>
<p>A sport pilot may not:</p>
<ul>
  <li>Fly at night (without additional endorsement and aircraft equipment)</li>
  <li>Fly above 10,000 ft MSL or 2,000 ft AGL (whichever is higher)</li>
  <li>Fly in Class A, B, C, or D airspace without specific endorsements</li>
  <li>Fly when flight visibility is less than 3 miles</li>
  <li>Fly in furtherance of business (pay for flights)</li>
  <li>Carry more than one passenger</li>
</ul>

<h4>Owner-Maintenance Privilege</h4>
<p>One significant advantage of the LSA category: owners may perform preventive maintenance on their own LSA aircraft without an A&P certificate, <em>if they have completed training</em> from an authorized LSA repairman. This includes work such as oil changes, spark plug replacement, and condition inspections — reducing operating costs for sport pilots.</p>

<h4>Eligible LSA Aircraft and Certification</h4>
<p>LSA are certificated under ASTM International consensus standards (not the traditional FAA Type Certificate process). This streamlined process allows manufacturers to certify aircraft more quickly and inexpensively. Common LSA types include the Cessna 162 Skycatcher, Flight Design CTLS, and Van's RV-12.`
    },
    {
      title:`Flying LSA — Differences from Standard GA`,
      content:`<h3>Weight and Inertia Differences</h3>
<p>The most immediately noticeable difference when transitioning from a standard GA aircraft (such as a Cessna 172 or PA-28) to an LSA is the dramatic reduction in weight and inertia. A Cessna 162 weighs 1,320 lb MTOW — roughly 60% less than a 172's 2,550 lb. This changes the aircraft's behavior in fundamental ways:</p>

<h4>Sensitivity to Turbulence</h4>
<p>Lighter aircraft are displaced more by a given gust than heavier aircraft. A 10-knot gust that barely rocks a Cessna 172 may cause significant altitude and bank deviation in an LSA. Pilots transitioning from GA must anticipate more active control inputs in turbulence and avoid flying LSA in conditions beyond the aircraft's demonstrated crosswind component.</p>

<h4>Sensitivity to Control Inputs</h4>
<p>LSA tend to have lighter, more responsive control forces. An aggressive aileron or elevator input that would be appropriate in a heavier GA aircraft may be excessive in an LSA, resulting in overcontrolling. Smooth, small inputs are the hallmark of LSA handling. Some LSA with composite construction have very light control harmony that requires adjustment time for GA pilots.</p>

<h4>Reduced Structural Margins</h4>
<p>LSA are certificated to different structural load factors than standard GA aircraft. Most LSA are certificated to ASTM standards requiring 4g positive / 2g negative load factors (normal category). Standard GA aircraft in normal category are rated to +3.8g / -1.52g. While comparable, LSA may have reduced safety margins in severe turbulence — an additional reason to avoid operation in IMC or severe weather.</p>

<h4>Stall Characteristics</h4>
<p>LSA stall at or below 45 KIAS. The stall characteristics vary considerably among LSA types:</p>
<ul>
  <li><strong>High-wing LSA</strong> (e.g., Cessna 162): Typically benign stalls with clear buffet warning and gentle nose drop</li>
  <li><strong>Low-wing LSA</strong> (e.g., Flight Design CTLS): Stall behavior can be more abrupt, with possible wing drop — requires prompt, coordinated recovery</li>
  <li>Some LSA have limited flap settings for approach — the pilot must manage energy more carefully due to limited configuration drag options</li>
</ul>

<h4>Crosswind Limitations</h4>
<p>Most LSA have demonstrated crosswind components significantly lower than standard GA aircraft. A Cessna 172 demonstrates 15 knots crosswind; many LSA are demonstrated at 12 knots or less. The light weight makes the aircraft more susceptible to crosswind displacement during approach and rollout. GA pilots must adjust their crosswind minimums when flying LSA.</p>

<h4>Fuel Considerations</h4>
<p>Many LSA are approved for Mogas (automotive gasoline) in addition to 100LL avgas. This can significantly reduce fuel costs. However, Mogas availability at airports varies; pilots must verify fuel compatibility with their specific aircraft and engine. Some LSA with Rotax engines specify premium unleaded Mogas and have specific requirements for ethanol content.</p>

<h4>Transitioning from GA to LSA — Common Pitfalls</h4>
<ul>
  <li><strong>Overcontrolling:</strong> GA pilots accustomed to heavier control forces tend to over-input in the light LSA — practice smooth, gentle inputs</li>
  <li><strong>Misjudging approach speed:</strong> At 55–65 knots approach speed, the sight picture is very different from a 172 at 65–75 knots. Practice pattern work before solo flight.</li>
  <li><strong>Turbulence tolerance:</strong> Do not fly an LSA in conditions you would accept in a 172 — the lighter aircraft will be more affected</li>
  <li><strong>Weather limitations:</strong> Sport pilot certificate limits and LSA design limits mean these aircraft are strictly day-VFR machines. Do not continue into deteriorating weather.</li>
</ul>

<h4>Common LSA Types</h4>
<ul>
  <li><strong>Cessna 162 Skycatcher:</strong> High-wing, all-metal, 100 HP Continental O-200, 1,320 lb MTOW, Vso 39 KIAS</li>
  <li><strong>Flight Design CTLS:</strong> Low-wing composite, 100 HP Rotax 912ULS, 1,320 lb MTOW, excellent cross-country capability</li>
  <li><strong>Van's RV-12:</strong> Low-wing aluminum kit-built, 100 HP Rotax 912ULS, popular for owner-builders with excellent performance/economy balance</li>
</ul>`
    }
  ],
  quiz:[
    {
      q:`What is the maximum takeoff weight for a landplane to qualify as a Light Sport Aircraft?`,
      opts:[
        `1,500 lb`,
        `1,200 lb`,
        `1,320 lb`,
        `2,000 lb`
      ],
      ans:2,
      exp:`The LSA MTOW limit for landplanes is 1,320 lb (600 kg). Seaplanes are allowed up to 1,430 lb. Both limits are firm regulatory requirements under 14 CFR Part 1.`
    },
    {
      q:`What is the maximum level-flight speed (Vh) for an aircraft to qualify as an LSA?`,
      opts:[
        `100 KIAS`,
        `120 KIAS`,
        `150 KIAS`,
        `135 KIAS`
      ],
      ans:1,
      exp:`LSA maximum level-flight speed (Vh) is 120 KIAS. This is the speed in level flight at maximum continuous power at sea level — not cruise speed or top speed in a dive.`
    },
    {
      q:`What document serves as the medical certificate for a sport pilot?`,
      opts:[
        `A third-class FAA medical certificate`,
        `A valid US driver's license (if the pilot's most recent FAA medical was not denied or revoked)`,
        `No documentation — no medical of any kind required`,
        `A letter from a personal physician`
      ],
      ans:1,
      exp:`A sport pilot may use a valid US driver's license as evidence of medical fitness, provided the pilot's most recent FAA medical was not denied, revoked, or suspended. If the pilot holds a current medical certificate, that takes precedence.`
    },
    {
      q:`In what airspace is a sport pilot NOT authorized to fly without a specific endorsement?`,
      opts:[
        `Class G airspace`,
        `Class E airspace below 10,000 ft`,
        `Class B, C, and D airspace`,
        `All controlled airspace`
      ],
      ans:2,
      exp:`Sport pilots require specific endorsements and aircraft equipment to operate in Class B, C, and D airspace. They may operate in Class E and G airspace without additional endorsement, subject to the 10,000 ft MSL / 2,000 ft AGL altitude limit.`
    },
    {
      q:`What is the "owner-maintenance privilege" for LSA?`,
      opts:[
        `The owner may perform any maintenance without any training or certification`,
        `After completing training from an authorized LSA repairman, an owner may perform preventive maintenance and condition inspections on their own LSA without an A&P certificate`,
        `Only A&P mechanics may perform LSA maintenance`,
        `Owners may only refuel the aircraft — no maintenance is permitted`
      ],
      ans:1,
      exp:`LSA owners who complete training from an authorized LSA repairman may perform preventive maintenance (oil changes, spark plugs, condition inspections, etc.) on their own aircraft. This reduces operating costs — a major advantage of the LSA category.`
    },
    {
      q:`What is the maximum stall speed (Vso) for an aircraft to qualify as an LSA?`,
      opts:[
        `60 KIAS`,
        `50 KIAS`,
        `45 KIAS`,
        `55 KIAS`
      ],
      ans:2,
      exp:`LSA maximum stall speed (Vso — power off, flaps extended, sea level) is 45 KIAS. This limit ensures low approach and landing speeds, making LSA safer for less-experienced pilots.`
    },
    {
      q:`What is the sport pilot altitude limit?`,
      opts:[
        `5,000 ft MSL`,
        `18,000 ft MSL (Class A begins)`,
        `10,000 ft MSL, or 2,000 ft AGL — whichever is higher`,
        `12,500 ft MSL`
      ],
      ans:2,
      exp:`Sport pilots are limited to 10,000 ft MSL or 2,000 ft AGL (whichever is higher). This keeps operations in lower, denser air where LSA performance and handling are most appropriate.`
    },
    {
      q:`A private pilot transitioning from a Cessna 172 to an LSA should expect which primary handling difference?`,
      opts:[
        `Heavier, more sluggish control forces requiring stronger inputs`,
        `Identical handling — the LSA is just a smaller 172`,
        `Lighter, more responsive controls and greater sensitivity to turbulence and gusts due to the significantly reduced weight and inertia`,
        `The LSA will stall at a higher speed, requiring faster approaches`
      ],
      ans:2,
      exp:`LSA weigh roughly 60% less than a 172. Reduced inertia means turbulence causes more displacement, and lighter controls mean GA-trained pilots tend to overcontrol. Smooth, gentle inputs and awareness of the aircraft's greater turbulence sensitivity are key transition factors.`
    }
  ]
};
MODULES.push(m_ch17);

// ============================================================
// PHASE 3 PART 2 — Knowledge Test Simulator + Maneuver Cards
// ============================================================

// ============================================================
// SECTION 1: Inject new screen divs into the DOM
// ============================================================
['testsim', 'maneuvers'].forEach(function(id) {
  var div = document.createElement('div');
  div.id = 'screen-' + id;
  div.className = 'screen px-4 pt-4';
  div.innerHTML = '<div id="' + id + '-content"></div>';
  document.getElementById('app').appendChild(div);
});

// ============================================================
// SECTION 2: Knowledge Test Simulator
// ============================================================

Screens._testState = {
  mode: null,
  questions: [],
  answers: [],
  current: 0,
  timerSeconds: 9000,
  timerInterval: null,
  started: false,
  submitted: false
};

Screens._buildQuestionPool = function(mode) {
  var pool = [];
  // Weights by module id
  var weights = {
    'ch9': 2,
    'm_ch5': 1.5,
    'm_ch6': 1.5,
    'ch18': 1.5
  };
  var presoloModules = ['m_ch2', 'ch2', 'm_ch3', 'ch3', 'm_ch5', 'ch5', 'm_ch6', 'ch6', 'm_ch8', 'ch8'];

  MODULES.forEach(function(mod) {
    if (!mod.quiz || !mod.quiz.length) return;
    if (mode === 'presolo') {
      var mid = mod.id ? mod.id.toLowerCase() : '';
      var match = presoloModules.some(function(pm) { return mid === pm || mid.indexOf(pm) !== -1 || pm.indexOf(mid) !== -1; });
      // More flexible: include if module id contains ch2,ch3,ch5,ch6,ch8
      var chMatch = ['ch2','ch3','ch5','ch6','ch8'].some(function(ch) { return mid.indexOf(ch) !== -1; });
      if (!chMatch) return;
    }
    var w = weights[mod.id] || 1;
    var shuffled = mod.quiz.slice().sort(function() { return Math.random() - 0.5; });
    shuffled.forEach(function(q) {
      for (var i = 0; i < (w >= 2 ? 2 : w >= 1.5 ? 1.5 : 1); i++) {
        if (i < 1 || (w >= 1.5 && Math.random() < (w - 1))) {
          pool.push({
            q: q.q,
            options: q.options,
            correct: q.correct,
            explanation: q.explanation || '',
            moduleId: mod.id,
            moduleTitle: mod.title || mod.id
          });
        }
      }
    });
  });

  pool.sort(function() { return Math.random() - 0.5; });

  var limit = mode === 'presolo' ? 25 : 60;
  return pool.slice(0, limit);
};

Screens._startTest = function(mode) {
  var st = Screens._testState;
  st.mode = mode;
  st.questions = Screens._buildQuestionPool(mode);
  st.answers = st.questions.map(function() { return -1; });
  st.current = 0;
  st.timerSeconds = 9000;
  st.timerInterval = null;
  st.started = true;
  st.submitted = false;

  if (mode === 'full') {
    if (st.timerInterval) clearInterval(st.timerInterval);
    st.timerInterval = setInterval(function() {
      Screens._testTimer();
    }, 1000);
  }

  Screens._renderTestQuestion();
};

Screens._testTimer = function() {
  var st = Screens._testState;
  if (st.submitted) {
    clearInterval(st.timerInterval);
    return;
  }
  st.timerSeconds--;
  var el = document.getElementById('testsim-timer');
  if (el) {
    var s = st.timerSeconds;
    var hh = Math.floor(s / 3600);
    var mm = Math.floor((s % 3600) / 60);
    var ss = s % 60;
    var txt = (hh > 0 ? String(hh).padStart(2,'0') + ':' : '') + String(mm).padStart(2,'0') + ':' + String(ss).padStart(2,'0');
    el.textContent = txt;
    el.style.color = s < 600 ? '#DC2626' : '#374151';
    el.style.fontWeight = s < 600 ? '900' : '700';
  }
  if (st.timerSeconds <= 0) {
    clearInterval(st.timerInterval);
    Screens._submitTest();
  }
};

Screens._renderTestQuestion = function() {
  var st = Screens._testState;
  var c = document.getElementById('testsim-content');
  if (!c) return;

  var q = st.questions[st.current];
  if (!q) return;

  var timerHtml = '';
  if (st.mode === 'full') {
    var s = st.timerSeconds;
    var hh = Math.floor(s / 3600);
    var mm = Math.floor((s % 3600) / 60);
    var ss = s % 60;
    var timerTxt = (hh > 0 ? String(hh).padStart(2,'0') + ':' : '') + String(mm).padStart(2,'0') + ':' + String(ss).padStart(2,'0');
    timerHtml = `<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px">
      <div style="font-size:13px;color:#6B7280">Question ${st.current + 1} of ${st.questions.length}</div>
      <div id="testsim-timer" style="font-size:15px;font-weight:700;color:#374151;font-family:monospace">${timerTxt}</div>
    </div>`;
  } else {
    timerHtml = `<div style="font-size:13px;color:#6B7280;margin-bottom:16px">Question ${st.current + 1} of ${st.questions.length}</div>`;
  }

  var optHtml = '';
  var letters = ['A', 'B', 'C', 'D'];
  q.options.forEach(function(opt, i) {
    var sel = st.answers[st.current] === i;
    var bg = sel ? '#DBEAFE' : '#F9FAFB';
    var border = sel ? '2px solid #1D4ED8' : '2px solid #E5E7EB';
    var fw = sel ? '700' : '400';
    optHtml += `<div onclick="Screens._testAnswer(${i})" style="cursor:pointer;background:${bg};border:${border};border-radius:10px;padding:14px 16px;margin-bottom:10px;font-family:Nunito,sans-serif;font-size:14px;font-weight:${fw};color:#1F2937;display:flex;align-items:flex-start;gap:12px">
      <span style="font-weight:900;color:#1D4ED8;min-width:20px">${letters[i]}.</span>
      <span>${opt}</span>
    </div>`;
  });

  var feedbackHtml = '';
  if (st.mode === 'presolo' && st.answers[st.current] !== -1) {
    var ans = st.answers[st.current];
    var correct = q.correct;
    if (ans === correct) {
      feedbackHtml = `<div style="background:#D1FAE5;border:2px solid #10B981;border-radius:10px;padding:14px 16px;margin-top:4px;margin-bottom:12px">
        <div style="font-weight:900;color:#065F46;font-family:Nunito,sans-serif;font-size:14px;margin-bottom:4px">✅ Correct!</div>
        <div style="font-size:13px;color:#064E3B">${q.explanation}</div>
      </div>`;
    } else {
      feedbackHtml = `<div style="background:#FEF2F2;border:2px solid #EF4444;border-radius:10px;padding:14px 16px;margin-top:4px;margin-bottom:12px">
        <div style="font-weight:900;color:#991B1B;font-family:Nunito,sans-serif;font-size:14px;margin-bottom:4px">❌ Incorrect — correct answer: ${letters[correct]}</div>
        <div style="font-size:13px;color:#7F1D1D">${q.explanation}</div>
      </div>`;
    }
  }

  var isLast = st.current === st.questions.length - 1;
  var nextDisabled = st.answers[st.current] === -1 ? 'opacity:0.4;pointer-events:none' : '';
  var nextBtn = isLast
    ? `<button onclick="Screens._submitTest()" style="${nextDisabled};background:linear-gradient(135deg,#DC2626,#B91C1C);color:white;border:none;border-radius:10px;padding:14px 28px;font-family:Nunito,sans-serif;font-weight:900;font-size:15px;width:100%;cursor:pointer;margin-top:8px">Submit Test 🏁</button>`
    : `<button onclick="Screens._testNext()" style="${nextDisabled};background:linear-gradient(135deg,#1D4ED8,#1E40AF);color:white;border:none;border-radius:10px;padding:14px 28px;font-family:Nunito,sans-serif;font-weight:900;font-size:15px;width:100%;cursor:pointer;margin-top:8px">Next →</button>`;

  c.innerHTML = `<div style="padding-bottom:100px">
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:20px">
      <button onclick="Screens.testsim()" style="background:#F3F4F6;border:none;border-radius:8px;padding:8px 14px;font-family:Nunito,sans-serif;font-weight:700;font-size:13px;cursor:pointer;color:#374151">← Back</button>
      <h2 style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin:0">${st.mode === 'presolo' ? 'Pre-Solo Quiz' : 'Knowledge Test'}</h2>
    </div>
    ${timerHtml}
    <div style="background:white;border-radius:14px;padding:20px;box-shadow:0 2px 8px rgba(0,0,0,0.08);margin-bottom:16px">
      <div style="font-size:11px;font-weight:700;color:#6B7280;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:10px">${q.moduleTitle}</div>
      <div style="font-size:15px;font-weight:700;color:#0C1B33;font-family:Nunito,sans-serif;line-height:1.5">${q.q}</div>
    </div>
    ${optHtml}
    ${feedbackHtml}
    ${nextBtn}
  </div>`;
};

Screens._testAnswer = function(i) {
  var st = Screens._testState;
  if (st.submitted) return;
  st.answers[st.current] = i;
  Screens._renderTestQuestion();
};

Screens._testNext = function() {
  var st = Screens._testState;
  if (st.current < st.questions.length - 1) {
    st.current++;
    Screens._renderTestQuestion();
  }
};

Screens._submitTest = function() {
  var st = Screens._testState;
  if (st.timerInterval) clearInterval(st.timerInterval);
  st.submitted = true;

  var total = st.questions.length;
  var correct = 0;
  var missed = [];
  var chapterMap = {};

  st.questions.forEach(function(q, idx) {
    var ans = st.answers[idx];
    var isCorrect = ans === q.correct;
    if (isCorrect) correct++;

    var mid = q.moduleId;
    if (!chapterMap[mid]) {
      chapterMap[mid] = { title: q.moduleTitle, total: 0, correct: 0 };
    }
    chapterMap[mid].total++;
    if (isCorrect) chapterMap[mid].correct++;

    if (!isCorrect) {
      missed.push({
        q: q.q,
        yourAnswer: ans === -1 ? 'No answer' : (q.options[ans] || 'Unknown'),
        correctAnswer: q.options[q.correct] || 'Unknown',
        explanation: q.explanation || '',
        moduleTitle: q.moduleTitle
      });
    }
  });

  var pct = Math.round((correct / total) * 100);
  var passed = pct >= 70;
  var xp = passed ? 300 : 100;

  if (typeof State !== 'undefined' && State.addXP) {
    State.addXP(xp);
  } else if (typeof addXP === 'function') {
    addXP(xp);
  }

  Screens._renderTestDebrief({ correct, total, pct, passed, xp, chapterMap, missed, mode: st.mode });
};

Screens._renderTestDebrief = function(r) {
  var c = document.getElementById('testsim-content');
  if (!c) return;

  var bannerBg = r.passed ? 'linear-gradient(135deg,#16A34A,#15803D)' : 'linear-gradient(135deg,#DC2626,#B91C1C)';
  var bannerTxt = r.passed ? `✅ PASS — ${r.pct}%` : `❌ FAIL — ${r.pct}%`;
  var bannerSub = r.passed ? `You scored ${r.correct}/${r.total} — FAA passing threshold met (70%)` : `You scored ${r.correct}/${r.total} — Need 70% to pass. Keep studying!`;

  var chHtml = '<div style="margin-bottom:20px"><div style="font-size:13px;font-weight:900;color:#374151;font-family:Nunito,sans-serif;margin-bottom:10px;text-transform:uppercase;letter-spacing:0.05em">Chapter Breakdown</div>';
  Object.keys(r.chapterMap).forEach(function(mid) {
    var ch = r.chapterMap[mid];
    var chPct = Math.round((ch.correct / ch.total) * 100);
    var icon = chPct >= 70 ? '✓' : '✗';
    var iconColor = chPct >= 70 ? '#16A34A' : '#DC2626';
    chHtml += `<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 14px;background:#F9FAFB;border-radius:8px;margin-bottom:6px;font-family:Nunito,sans-serif;font-size:13px">
      <span style="color:#374151">${ch.title}</span>
      <span style="font-weight:900;color:${iconColor}">${ch.correct}/${ch.total} ${icon}</span>
    </div>`;
  });
  chHtml += '</div>';

  var missedHtml = '';
  if (r.missed.length > 0) {
    missedHtml = `<div style="margin-bottom:20px"><div style="font-size:13px;font-weight:900;color:#374151;font-family:Nunito,sans-serif;margin-bottom:10px;text-transform:uppercase;letter-spacing:0.05em">Missed Questions (${r.missed.length})</div>`;
    r.missed.forEach(function(m, i) {
      missedHtml += `<div style="background:white;border-radius:12px;padding:16px;margin-bottom:12px;box-shadow:0 2px 6px rgba(0,0,0,0.07);border-left:4px solid #EF4444">
        <div style="font-size:11px;font-weight:700;color:#9CA3AF;text-transform:uppercase;margin-bottom:6px">${m.moduleTitle}</div>
        <div style="font-size:14px;font-weight:700;color:#0C1B33;font-family:Nunito,sans-serif;margin-bottom:10px;line-height:1.5">${m.q}</div>
        <div style="font-size:13px;color:#DC2626;margin-bottom:4px">❌ Your answer: ${m.yourAnswer}</div>
        <div style="font-size:13px;color:#16A34A;margin-bottom:8px">✅ Correct: ${m.correctAnswer}</div>
        ${m.explanation ? `<div style="font-size:12px;color:#6B7280;background:#F9FAFB;border-radius:8px;padding:10px;line-height:1.5">${m.explanation}</div>` : ''}
      </div>`;
    });
    missedHtml += '</div>';
  }

  c.innerHTML = `<div style="padding-bottom:100px">
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:20px">
      <button onclick="Router.navigate('dashboard')" style="background:#F3F4F6;border:none;border-radius:8px;padding:8px 14px;font-family:Nunito,sans-serif;font-weight:700;font-size:13px;cursor:pointer;color:#374151">← Dashboard</button>
      <h2 style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin:0">Test Results</h2>
    </div>
    <div style="background:${bannerBg};border-radius:16px;padding:24px;margin-bottom:20px;text-align:center">
      <div style="font-size:28px;font-weight:900;color:white;font-family:Nunito,sans-serif;margin-bottom:6px">${bannerTxt}</div>
      <div style="font-size:13px;color:rgba(255,255,255,0.85)">${bannerSub}</div>
      <div style="margin-top:14px;background:rgba(255,255,255,0.2);border-radius:10px;padding:10px 18px;display:inline-block">
        <div style="font-size:15px;font-weight:900;color:white;font-family:Nunito,sans-serif">+${r.xp} XP ${r.passed ? '🏆' : '📚'}</div>
        <div style="font-size:11px;color:rgba(255,255,255,0.8);margin-top:2px">${r.passed ? 'Pass bonus awarded!' : 'Completion XP awarded'}</div>
      </div>
    </div>
    ${chHtml}
    ${missedHtml}
    <button onclick="Screens._testState.started=false;Screens._testState.submitted=false;Screens._testState.mode=null;Router.navigate('testsim')" style="background:linear-gradient(135deg,#1D4ED8,#1E40AF);color:white;border:none;border-radius:10px;padding:14px 28px;font-family:Nunito,sans-serif;font-weight:900;font-size:15px;width:100%;cursor:pointer;margin-top:8px">Try Again 🔄</button>
  </div>`;
};

Screens.testsim = function() {
  Router._setActive('testsim');
  var st = Screens._testState;

  if (st.started && !st.submitted) {
    Screens._renderTestQuestion();
    return;
  }

  var c = document.getElementById('testsim-content');
  if (!c) return;

  c.innerHTML = `<div style="padding-bottom:100px">
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:20px">
      <button onclick="Router.navigate('dashboard')" style="background:#F3F4F6;border:none;border-radius:8px;padding:8px 14px;font-family:Nunito,sans-serif;font-weight:700;font-size:13px;cursor:pointer;color:#374151">← Back</button>
      <h2 style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin:0">Knowledge Test Simulator</h2>
    </div>

    <div style="background:linear-gradient(135deg,#1E3A5F,#0C1B33);border-radius:16px;padding:24px;margin-bottom:24px;text-align:center">
      <div style="font-size:36px;margin-bottom:10px">📋</div>
      <div style="font-size:18px;font-weight:900;color:white;font-family:Nunito,sans-serif;margin-bottom:6px">FAA Knowledge Test Prep</div>
      <div style="font-size:13px;color:rgba(255,255,255,0.7)">Select a mode to begin your practice session</div>
    </div>

    <div style="margin-bottom:16px">
      <div class="card card-hover" onclick="Screens._startTest('full')" style="padding:22px;margin-bottom:12px;cursor:pointer;border:2px solid #E5E7EB;border-radius:14px">
        <div style="display:flex;align-items:flex-start;gap:16px">
          <div style="font-size:36px;min-width:48px;text-align:center">📝</div>
          <div style="flex:1">
            <div style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin-bottom:4px">Full Written Test</div>
            <div style="font-size:13px;color:#6B7280;margin-bottom:10px">60 questions · 2h 30m timer · Timed exam conditions</div>
            <div style="display:flex;gap:8px;flex-wrap:wrap">
              <span style="background:#DBEAFE;color:#1D4ED8;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">60 Questions</span>
              <span style="background:#FEF3C7;color:#92400E;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">⏱ 2h30m</span>
              <span style="background:#FCE7F3;color:#9D174D;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">70% to Pass</span>
            </div>
          </div>
        </div>
      </div>

      <div class="card card-hover" onclick="Screens._startTest('presolo')" style="padding:22px;cursor:pointer;border:2px solid #E5E7EB;border-radius:14px">
        <div style="display:flex;align-items:flex-start;gap:16px">
          <div style="font-size:36px;min-width:48px;text-align:center">✏️</div>
          <div style="flex:1">
            <div style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin-bottom:4px">Pre-Solo Quiz</div>
            <div style="font-size:13px;color:#6B7280;margin-bottom:10px">25 questions · No timer · Instant feedback on each answer</div>
            <div style="display:flex;gap:8px;flex-wrap:wrap">
              <span style="background:#D1FAE5;color:#065F46;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">25 Questions</span>
              <span style="background:#D1FAE5;color:#065F46;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">No Timer</span>
              <span style="background:#D1FAE5;color:#065F46;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">Chs. 2,3,5,6,8</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div style="background:#F0F9FF;border:1px solid #BAE6FD;border-radius:12px;padding:16px;margin-top:4px">
      <div style="font-size:13px;font-weight:700;color:#0369A1;font-family:Nunito,sans-serif;margin-bottom:6px">ℹ️ About This Simulator</div>
      <div style="font-size:12px;color:#0C4A6E;line-height:1.6">Questions are drawn from all study modules with weighted emphasis on high-frequency FAA exam topics. Ch 9 (Approaches) carries 2× weight; Chs 5, 6, 18 carry 1.5× weight.</div>
    </div>
  </div>`;
};

// ============================================================
// SECTION 3: Maneuver Reference Cards
// ============================================================

Screens.maneuvers = function() {
  Router._setActive('maneuvers');
  var c = document.getElementById('maneuvers-content');
  if (!c) return;

  var maneuvers = [
    {
      name: `Slow Flight`,
      icon: `🐢`,
      setup: `1,500 ft AGL · Carb heat ON · Reduce to Vs+10 (~54 KIAS) · Gear/flaps as assigned`,
      acs: `±10 kt airspeed · ±10° heading · ±100 ft altitude`,
      errors: [
        `Descending during configuration`,
        `Over-banking in turns`,
        `Not adding enough back pressure`
      ],
      tip: `In the PA-28, you need more right rudder than you expect in slow flight — torque effect is strong at high power, low speed.`
    },
    {
      name: `Power-Off Stall`,
      icon: `📉`,
      setup: `1,500 ft AGL · Approach speed · Full flaps · Idle power · Recovery: buffet/break → pitch to horizon → full power → retract flaps incrementally → climb`,
      acs: `Recover within 50 ft of entry altitude · Coordinated flight throughout`,
      errors: [
        `Secondary stall on recovery`,
        `Using ailerons to pick up low wing`,
        `Delaying power application`
      ],
      tip: `The PA-28-140 stall is gentle — it nods forward. Recover immediately, don't wait for a full break.`
    },
    {
      name: `Power-On Stall`,
      icon: `📈`,
      setup: `1,500 ft AGL · Reduce to Vy · Full power at Vr (55 KIAS) · Climb attitude · Recovery: break/buffet → reduce AOA → power as needed → accelerate → climb`,
      acs: `Coordinated · Recover within 50 ft`,
      errors: [
        `Insufficient right rudder at full power (torque/P-factor yaw)`,
        `Using ailerons on wing drop`,
        `Excessive pitch on entry`
      ],
      tip: `KJQF density altitude on a summer afternoon can push your stall speed up 3-4 knots — fly the number.`
    },
    {
      name: `Steep Turns`,
      icon: `🔄`,
      setup: `90–95 KIAS entry · 45° bank · Maintain altitude with back pressure · 360° turn each direction`,
      acs: `±5° bank · ±100 ft altitude · ±10 kt airspeed · Roll out within 10° of entry heading`,
      errors: [
        `Letting nose drop through 45°`,
        `Fixating inside — look outside at horizon`,
        `Not rolling out early enough`
      ],
      tip: `Add just a touch of power at 45° — the PA-28 needs it to hold altitude. Feel the G increase and use it as feedback.`
    },
    {
      name: `Chandelle`,
      icon: `🌀`,
      setup: `90 KIAS entry · 30° bank · Simultaneous pull to max pitch · Hold bank to 90° · Roll wings level while maintaining back pressure until Vs+5`,
      acs: `Constant bank through 90° · Maximum performance pitch · Finish at Vs+5 coordinated`,
      errors: [
        `Rolling too early`,
        `Not sustaining pitch through 180°`,
        `Stalling at completion`
      ],
      tip: `The chandelle is a coordination exercise. If you're using ailerons to correct heading, your feet aren't working.`
    },
    {
      name: `Lazy Eight`,
      icon: `∞`,
      setup: `90 KIAS · Clear area · Point at prominent reference · At 45°: 15° bank climbing · At 90°: 30° bank, nose on horizon, min airspeed · At 135°: 15° bank descending · At 180°: wings level, entry airspeed`,
      acs: `±10 kt entry/exit · ±10° bank at 90° · Coordinated`,
      errors: [
        `Rushing the turn`,
        `Not using outside reference`,
        `Sloppy footwork`
      ],
      tip: `Think of it as two chandelles glued together. It should look like a lazy figure-8 on its side.`
    },
    {
      name: `Rectangular Course`,
      icon: `⬜`,
      setup: `600–1,000 ft AGL · Parallel to road/field · Wind correction applied · Constant bank angle (≤45°) on turns`,
      acs: `±100 ft altitude · Constant radius · Wings level on straight legs`,
      errors: [
        `Bank too shallow downwind, too steep upwind`,
        `Drifting on straight legs`,
        `Improper crab correction`
      ],
      tip: `Pretend the road is a fence you must fly exactly parallel to. Your 'fence distance' never changes.`
    },
    {
      name: `Turns Around a Point`,
      icon: `🎯`,
      setup: `600–1,000 ft AGL · Select prominent reference · Establish wind-corrected entry`,
      acs: `±100 ft altitude · Constant radius · Steepest bank downwind (~45°) · Shallowest bank upwind`,
      errors: [
        `Too close or too far from point`,
        `Constant bank instead of varying`,
        `Fixating on point instead of scanning`
      ],
      tip: `Pick your bank angle going downwind and don't touch it until you need to — the varying radius is the POINT of the maneuver.`
    },
    {
      name: `S-Turns Across a Road`,
      icon: `〜`,
      setup: `600–1,000 ft AGL · Perpendicular crossing of road on downwind entry`,
      acs: `±100 ft altitude · Equal radius each side · Wings level over road`,
      errors: [
        `Unequal radii`,
        `Not rolling out wings-level over road`,
        `Starting with wrong bank direction`
      ],
      tip: `You should cross the road wings-level each time. If you're banked at the road, you started the rollout too late.`
    },
    {
      name: `Emergency Descent`,
      icon: `⬇️`,
      setup: `Throttle idle · Mixture rich · Prop full forward · Flaps per POH · Best glide 73 KIAS (PA-28-140) · Steep slip or flap extension`,
      acs: `Within 500 ft of desired altitude at level-off · Positive recovery`,
      errors: [
        `Forgetting carb heat`,
        `Exceeding Vfe with flaps extended`,
        `Not clearing the engine periodically`
      ],
      tip: `Know the difference between an emergency descent (get down fast) and a forced landing (no power). Different techniques, different urgency.`
    },
    {
      name: `Short-Field Takeoff`,
      icon: `🛫`,
      setup: `Full stop on runway · Hold brakes · Full power · Flaps 25° · Vr at 55 KIAS · Climb Vx 63 KIAS until obstacle clear · Then Vy 79 KIAS`,
      acs: `Rotate within ±5 kt of Vr · Maintain Vx within +10/−5 kt until obstacle`,
      errors: [
        `Rotating too early`,
        `Climbing past Vx angle (nose too high)`,
        `Retracting flaps before obstacle clear`
      ],
      tip: `KJQF has trees off Runway 20. Know the obstacle height (~50 ft) and hold Vx until you're clear. Don't rush the flap retraction.`
    },
    {
      name: `Short-Field Landing`,
      icon: `🛬`,
      setup: `1.3 Vso (~57 KIAS) on final · Full flaps · Precise aiming point · Cross threshold at Vso (44 KIAS) · Firm touchdown · Brakes immediately · Elevator full aft`,
      acs: `Touch down within 200 ft beyond specified point · ±5 kt of target speed`,
      errors: [
        `Too fast over threshold (floating)`,
        `Touching down past the aiming point`,
        `Not applying brakes immediately after touchdown`
      ],
      tip: `Speed control on final is everything. In a PA-28-140 even 5 knots fast adds 200+ feet to your landing roll. Fly the number.`
    }
  ];

  var gridHtml = '';
  maneuvers.forEach(function(m, i) {
    gridHtml += `<div class="card card-hover" onclick="Screens._openManeuverModal(${i})" style="padding:18px;text-align:center;cursor:pointer;border-radius:14px;border:2px solid #E5E7EB">
      <div style="font-size:30px;margin-bottom:8px">${m.icon}</div>
      <div style="font-family:Nunito,sans-serif;font-weight:900;font-size:13px;color:#0C1B33;line-height:1.3">${m.name}</div>
    </div>`;
  });

  c.innerHTML = `<div style="padding-bottom:100px">
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:6px">
      <button onclick="Router.navigate('dashboard')" style="background:#F3F4F6;border:none;border-radius:8px;padding:8px 14px;font-family:Nunito,sans-serif;font-weight:700;font-size:13px;cursor:pointer;color:#374151">← Back</button>
      <div>
        <h2 style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin:0">PA-28-140 Maneuver Cards</h2>
        <div style="font-size:11px;color:#6B7280;margin-top:1px">ACS Standards · KJQF</div>
      </div>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-top:16px;margin-bottom:20px">
      ${gridHtml}
    </div>
    <div id="maneuver-modal" style="display:none;position:fixed;top:0;left:0;right:0;bottom:0;background:rgba(0,0,0,0.6);z-index:9999;overflow-y:auto;padding:20px 0">
      <div id="maneuver-modal-inner" style="background:white;border-radius:20px;max-width:520px;margin:0 auto;padding:24px;position:relative"></div>
    </div>
  </div>`;

  // Store maneuvers data for modal
  window._maneuversData = maneuvers;
};

Screens._openManeuverModal = function(idx) {
  var m = window._maneuversData[idx];
  if (!m) return;
  var modal = document.getElementById('maneuver-modal');
  var inner = document.getElementById('maneuver-modal-inner');
  if (!modal || !inner) return;

  var errHtml = '';
  m.errors.forEach(function(e, i) {
    errHtml += `<div style="display:flex;gap:10px;align-items:flex-start;margin-bottom:8px">
      <span style="background:#FEE2E2;color:#DC2626;border-radius:50%;width:22px;height:22px;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:12px;flex-shrink:0;margin-top:1px">${i+1}</span>
      <span style="font-size:13px;color:#374151;line-height:1.5">${e}</span>
    </div>`;
  });

  inner.innerHTML = `<button onclick="document.getElementById('maneuver-modal').style.display='none'" style="position:absolute;top:16px;right:16px;background:#F3F4F6;border:none;border-radius:50%;width:32px;height:32px;font-size:18px;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#374151">×</button>
    <div style="font-size:36px;text-align:center;margin-bottom:8px">${m.icon}</div>
    <h3 style="font-size:20px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;text-align:center;margin:0 0 20px 0">${m.name}</h3>

    <div style="background:#F0F9FF;border:1px solid #BAE6FD;border-radius:12px;padding:14px 16px;margin-bottom:16px">
      <div style="font-size:11px;font-weight:900;color:#0369A1;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:6px">Entry & Setup</div>
      <div style="font-size:13px;color:#0C4A6E;line-height:1.6">${m.setup}</div>
    </div>

    <div style="background:#FFFBEB;border:2px solid #F59E0B;border-radius:12px;padding:14px 16px;margin-bottom:16px">
      <div style="font-size:11px;font-weight:900;color:#92400E;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:6px">⚖️ ACS Tolerances</div>
      <div style="font-size:13px;color:#78350F;line-height:1.6;font-weight:700">${m.acs}</div>
    </div>

    <div style="margin-bottom:16px">
      <div style="font-size:11px;font-weight:900;color:#374151;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:10px">Common Errors</div>
      ${errHtml}
    </div>

    <div style="background:#EFF6FF;border:1px solid #BFDBFE;border-left:4px solid #1D4ED8;border-radius:12px;padding:14px 16px;margin-bottom:16px">
      <div style="font-size:11px;font-weight:900;color:#1E40AF;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:6px">💬 CFI Tip</div>
      <div style="font-size:13px;color:#1E3A8A;line-height:1.6;font-style:italic">"${m.tip}"</div>
    </div>

    <button onclick="document.getElementById('maneuver-modal').style.display='none'" style="background:linear-gradient(135deg,#1D4ED8,#1E40AF);color:white;border:none;border-radius:10px;padding:12px 24px;font-family:Nunito,sans-serif;font-weight:900;font-size:14px;width:100%;cursor:pointer">Close</button>`;

  modal.style.display = 'block';
};

// ============================================================
// SECTION 4: Patch Screens.dashboard + Router.navigate
// ============================================================

const _p3OrigDash = Screens.dashboard.bind(Screens);
Screens.dashboard = function() {
  _p3OrigDash();
  const content = document.getElementById('dashboard-content');
  if (!content) return;
  const row = document.createElement('div');
  row.innerHTML = `
<h2 style="font-size:16px;font-weight:900;color:#0C1B33;margin-bottom:12px;margin-top:20px;font-family:Nunito,sans-serif">Tools</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:20px">
  <div class="card card-hover" style="padding:18px;text-align:center;background:linear-gradient(135deg,#1D4ED8,#1E40AF)" onclick="Router.navigate('testsim')">
    <div style="font-size:32px;margin-bottom:8px">📝</div>
    <div style="font-family:Nunito,sans-serif;font-weight:900;font-size:14px;color:white">Knowledge Test</div>
    <div style="font-size:11px;color:#BFDBFE;margin-top:4px">60 Q · 2h30m</div>
  </div>
  <div class="card card-hover" style="padding:18px;text-align:center;background:linear-gradient(135deg,#16A34A,#15803D)" onclick="Router.navigate('maneuvers')">
    <div style="font-size:32px;margin-bottom:8px">🛩️</div>
    <div style="font-family:Nunito,sans-serif;font-weight:900;font-size:14px;color:white">Maneuver Cards</div>
    <div style="font-size:11px;color:#BBF7D0;margin-top:4px">PA-28-140 · ACS</div>
  </div>
</div>`;
  content.appendChild(row);
};

const _p3OrigNav = Router.navigate.bind(Router);
Router.navigate = function(screen, params) {
  _p3OrigNav(screen, params);
  if (screen === 'testsim' || screen === 'maneuvers') {
    const nb = document.getElementById('nav-dashboard');
    if (nb) nb.classList.add('active');
  }
};

CASES.push(
  {
    id:'case13',
    chapter:`Ch 4 — Energy Management / Turbulence`,
    title:`Va Exceedance — Structural Failure in Severe Turbulence`,
    type:`Structural Failure`,
    fatal:true,
    year:2021,
    location:`Western North Carolina mountains`,
    weather:`VFR at departure, embedded convective activity en route, severe turbulence PIREP not checked`,
    narrative:`A private pilot departed KAVL (Asheville Regional Airport) on a VFR flight plan heading westbound into the mountainous terrain of western North Carolina. No weather briefing beyond a VFR flight notification was obtained, and no PIREPs were reviewed prior to departure. The pilot held a private certificate with 280 total flight hours.

En route, the aircraft entered an area of embedded convective activity associated with a developing line of afternoon thunderstorms. Witnesses on the ground observed the aircraft in extreme turbulence. Investigators determined the aircraft exceeded its published design maneuvering speed (Va) while subjected to severe vertical gusts. The pilot, likely startled and disoriented by the turbulence, applied near-full aileron deflection simultaneously with the gust loading. The combined aerodynamic forces exceeded the structural limits of the right wing spar.

The right wing failed catastrophically. The aircraft entered an uncontrolled descent and impacted terrain in a heavily wooded area of the Pisgah National Forest. Both occupants — the pilot and one passenger — were fatally injured. Post-accident examination confirmed no pre-existing mechanical defects. The structural failure was consistent with overstress in turbulent air with combined control inputs.`,
    probableCause:`Failure to obtain an adequate preflight weather briefing; continued VFR flight into conditions conducive to severe turbulence; exceedance of the design maneuvering speed resulting in structural failure of the airframe due to combined control inputs during gust loading.`,
    lessons:[
      `Va does NOT mean you can freely make full control deflections in turbulence — it means a single full input on ONE control surface theoretically won't cause structural failure at or below that speed, but combined inputs (aileron + elevator simultaneously) or repeated full inputs can still overstress the airframe`,
      `Checking PIREPs before mountain flying is non-negotiable — mountain wave turbulence and embedded convective activity can be severe even when the departure airport is VFR`,
      `If you encounter severe turbulence, maintain wings level with minimum control input, slow to Va or below, and avoid large or combined control deflections — ride it out rather than fight it`
    ],
    questions:[
      {q:`What does Va (design maneuvering speed) actually protect against?`, o:[`Any combination of full control inputs at that speed or below`,`A single full deflection of ONE control surface at that speed, preventing structural failure from aerodynamic load alone`,`Structural failure in any turbulence encountered at that speed`,`Engine damage from rapid throttle changes in turbulence`], c:1, exp:`Va is defined as the speed below which a single full deflection of one control surface will not cause structural damage — the wing will stall before exceeding structural limits. However, Va does NOT protect against combined control inputs (e.g., full aileron plus full elevator simultaneously) or repeated full inputs, which can accumulate stress and cause structural failure even at or below Va.`},
      {q:`What is the recommended pilot technique when encountering severe turbulence in flight?`, o:[`Apply aggressive control inputs to maintain altitude and heading precisely`,`Increase to maximum cruise speed to fly through it quickly`,`Slow to Va or below, maintain wings level with minimal control inputs, and accept altitude deviations`,`Immediately execute a 180-degree turn using standard rate`], c:2, exp:`In severe turbulence, the correct technique is to slow to maneuvering speed (Va) or below, maintain a wings-level attitude with gentle control inputs, and allow the aircraft to ride through altitude deviations. Attempting to hold altitude precisely with aggressive inputs dramatically increases structural stress. A 180-degree turn in severe turbulence is also risky due to the bank angle required.`},
      {q:`Why are combined control inputs (e.g., full aileron + full elevator) dangerous even when flying at or below Va?`, o:[`They cause the engine to overheat`,`They create combined aerodynamic loads that can exceed structural limits, since Va only accounts for single-surface full deflection`,`They cause the aircraft to enter an accelerated stall at any speed`,`They are only dangerous above Vne, not below Va`], c:1, exp:`Va accounts for the structural load from a SINGLE full control deflection. When a pilot simultaneously applies full deflection on multiple control surfaces — for example, full aileron while also applying full up elevator — the combined aerodynamic forces are additive and can far exceed what the airframe is designed to handle. This is exactly the scenario that led to the structural failure in this accident.`}
    ]
  }
);

CASES.push(
  {
    id:'case14',
    chapter:`Ch 8 — Airport Operations`,
    title:`Runway Incursion — Readback Error, Wrong Runway`,
    type:`Runway Incursion`,
    fatal:false,
    year:2022,
    location:`Charlotte Douglas International (KCLT)`,
    weather:`Clear, VMC, daytime`,
    narrative:`A student pilot on a solo cross-country flight arrived at Charlotte Douglas International Airport (KCLT), one of the busiest airports in the southeastern United States. The student was cleared to "taxi to runway 18C via taxiway Alpha, hold short of runway 18L." The student read back "taxi to runway 18L via Alpha" — omitting the hold-short instruction and reversing the destination and hold-short runways. The ground controller, managing multiple aircraft on a busy frequency, did not catch the incorrect readback.

The student taxied to runway 18L, the airport's primary arrival runway, and crossed the hold-short line onto the active surface. A regional jet on a two-mile final for runway 18L executed a go-around at approximately 200 feet AGL, missing the aircraft on the runway by a wide margin. ATC immediately instructed the student to exit the runway.

Post-incident investigation found the student had minimal exposure to complex multi-runway airport geometry. The airport diagram had not been studied prior to arrival. The tower had two controller positions open, with both controllers managing separate inbound and outbound flows, leaving less oversight for ground traffic. No injuries occurred, but the aircraft was temporarily detained for investigation.`,
    probableCause:`Pilot failure to correctly read back and comply with the ATC taxi clearance, including the hold-short instruction; controller failure to detect and correct the erroneous readback; insufficient student preparation for complex Class B airport operations involving multiple parallel runways.`,
    lessons:[
      `Always read back hold-short instructions verbatim and completely — if you were told to hold short of a runway, that exact runway designation must appear in your readback; if unsure, ask "say again" before moving`,
      `Study the airport diagram before arriving at any unfamiliar towered airport, particularly those with parallel runways — know which taxiways cross active runways before you taxi`,
      `Complex Class B airports with multiple parallel runways require extra planning and briefing for student solo operations; instructors should ensure students have demonstrated readback proficiency before solo cross-countries to high-traffic airports`
    ],
    questions:[
      {q:`When ATC clears you to "taxi to runway 18C via Alpha, hold short of 18L," what is the minimum required readback?`, o:[`"Taxi runway 18C, Alpha"`,`"Hold short 18L, [callsign]"`,`"Taxi to runway 18C via Alpha, hold short of runway 18L, [callsign]" — the complete clearance including the hold-short instruction`,`A readback is not required for taxi clearances, only for takeoff and landing clearances`], c:2, exp:`FAA regulations and ATC phraseology standards require pilots to read back any hold-short instruction in full, including the specific runway designation. Simply acknowledging the routing without repeating the hold-short instruction is inadequate. The controller should also verify the readback — both the pilot AND controller share responsibility for ensuring the clearance is correctly understood.`},
      {q:`What does a hold-short line (two solid lines and two dashed lines) at a runway entrance require a pilot to do?`, o:[`Slow down and look both ways, then proceed if clear`,`Stop and await explicit ATC clearance before crossing onto the runway surface — the aircraft must remain on the non-runway side`,`Stop only if an aircraft is on final approach within one mile`,`Hold short only during IFR conditions or at night`], c:1, exp:`A runway holding position marking (two solid yellow bars on the runway side, two dashed bars on the taxiway side) requires the pilot to STOP and not cross onto the runway surface without explicit ATC clearance. This applies regardless of traffic visibility. Crossing without clearance constitutes a runway incursion, which can result in a collision with landing or departing aircraft.`},
      {q:`Under what conditions may a student pilot fly solo into Class B airspace?`, o:[`Never — student pilots are prohibited from Class B airspace at all times`,`Only with a current instrument rating`,`Only with specific endorsement from a certificated flight instructor authorizing the specific Class B airport`,`Anytime with a solo endorsement, since Class B airspace has no additional student restrictions`], c:2, exp:`14 CFR 61.95 requires that student pilots receive a specific logbook endorsement from a CFI to operate in Class B airspace AND to take off and land at the primary Class B airport. The endorsement must specifically name the airport. A general solo endorsement is not sufficient for Class B operations. This requirement exists because Class B airports involve complex ATC interactions and high traffic density that require additional preparation.`}
    ]
  }
);

CASES.push(
  {
    id:'case15',
    chapter:`Ch 2 — Ground Operations / Preflight`,
    title:`Fuel Exhaustion — Fuel Cap Left Off During Preflight`,
    type:`Fuel Exhaustion`,
    fatal:false,
    year:2023,
    location:`Near Monroe, NC (KEQY)`,
    weather:`Clear, VMC`,
    narrative:`A private pilot had recently refueled a Piper PA-28-140 at Skylark Field Airport (KEQY) near Monroe, North Carolina. During preflight inspection, the pilot visually confirmed fuel level and replaced the left fuel cap. However, the cap was placed on top of the fuel neck but not rotated to the locked position. The cap appeared seated but was not secured.

On the takeoff roll and initial climb, airflow caught the unsecured cap and removed it from the aircraft. Fuel began venting overboard from the open left fuel cap port at a rate consistent with ram-air siphoning — a known phenomenon where airflow over the wing creates suction that actively draws fuel from an uncapped tank. The pilot did not observe the departing cap or notice any cockpit indication of a problem.

Approximately 25 minutes into the flight, the engine began running rough and intermittently, then lost power completely. The pilot identified a suitable field off Highway 74, established best glide speed, and executed a successful forced landing. No injuries resulted, though the aircraft sustained substantial gear and airframe damage on the rough terrain. Investigators confirmed zero fuel remaining in the left tank; the right tank cap was properly secured and the right tank was at its pre-flight level.`,
    probableCause:`Pilot failure to verify fuel cap security during preflight inspection, resulting in fuel loss overboard due to an unsecured cap; subsequent fuel exhaustion caused complete loss of engine power.`,
    lessons:[
      `After adding fuel or replacing a fuel cap, ALWAYS physically push DOWN and rotate the cap to confirm it is mechanically locked — visually checking that the cap is "on" is insufficient; it must be confirmed as latched`,
      `During walkaround, check fuel caps again even if you personally replaced them or watched the fuel attendant close them — caps can vibrate loose or be improperly seated without obvious visual indication`,
      `An unsecured fuel cap combined with airflow can drain a full tank in under 30 minutes due to ram-air siphoning; fuel stains streaking aft from the fuel cap area on the upper wing surface are a critical warning sign that warrants immediate investigation`
    ],
    questions:[
      {q:`What is the correct technique to verify a fuel cap is properly secured after fueling?`, o:[`Visually confirm the cap is sitting in the fuel port opening`,`Push the cap down and rotate it to the locked position, then tug it to confirm it does not lift off`,`Ask the fuel attendant to confirm it is closed`,`Check the fuel quantity gauge in the cockpit — if it reads full, the cap must be on`], c:1, exp:`Visual inspection alone is insufficient — a fuel cap can appear seated without being locked. The correct technique is to push the cap down firmly and rotate it to engage the locking mechanism, then physically tug or pull upward to confirm it will not come off. This tactile confirmation is the only reliable way to verify cap security. Cockpit fuel gauges in light aircraft are notoriously unreliable for precise readings and would not indicate an open cap.`},
      {q:`What is the difference between fuel exhaustion and fuel starvation?`, o:[`They are the same thing — both result in engine failure from lack of fuel`,`Fuel exhaustion means all usable fuel is depleted; fuel starvation means fuel is aboard but not reaching the engine due to incorrect tank selection, blocked lines, or a closed fuel valve`,`Fuel starvation means the fuel pump has failed; fuel exhaustion means the fuel is contaminated`,`Fuel exhaustion applies only to turbine engines; fuel starvation applies only to piston engines`], c:1, exp:`Fuel exhaustion occurs when there is genuinely no more usable fuel remaining in the aircraft — the tanks are empty. Fuel starvation occurs when fuel is present in the tanks but fails to reach the engine, typically because the fuel selector is on an empty tank, a fuel valve is closed, or there is a blockage. The immediate remedies differ: fuel starvation may be corrected by switching tanks or checking the fuel selector, while fuel exhaustion has no in-flight remedy beyond executing a forced landing.`},
      {q:`After a complete loss of engine power in a PA-28-140, what is the first priority action and the correct airspeed to establish?`, o:[`Immediately attempt a restart by enriching the mixture and increasing throttle; airspeed is secondary`,`Declare an emergency on 121.5 MHz before doing anything else`,`Establish best glide speed (73 KIAS for the PA-28-140) immediately to maximize glide distance while troubleshooting`,`Reduce airspeed to Vx to maximize altitude retention`], c:2, exp:`Following an engine failure, the immediate first priority is to establish best glide speed — 73 KIAS for the PA-28-140 — to maximize the glide ratio and available distance to reach a landing area. Altitude and energy management come before radio calls. Once best glide is established and a landing area is identified, the pilot can run through the emergency checklist (fuel selector, mixture, carb heat, ignition) and declare an emergency if altitude permits. Reducing to Vx (best angle of climb speed) in an engine-out scenario would steepen the descent and reduce glide distance.`}
    ]
  }
);

// Phase 3 achievements
ACHIEVEMENTS.push(
  {id:'ch13_complete', title:`Twin Transition`, desc:`Complete Ch 13 Multiengine`, icon:`✈️`, xp:0},
  {id:'ch14_complete', title:`Taildragger Qualified`, desc:`Complete Ch 14 Tailwheel`, icon:`🛬`, xp:0},
  {id:'ch15_complete', title:`Turboprop Rated`, desc:`Complete Ch 15 Turboprop`, icon:`⚙️`, xp:0},
  {id:'ch16_complete', title:`Jet Qualified`, desc:`Complete Ch 16 Jets`, icon:`🚀`, xp:0},
  {id:'ch17_complete', title:`Sport Pilot Ready`, desc:`Complete Ch 17 LSA`, icon:`🌿`, xp:0},
  {id:'all_tier3', title:`Advanced Pilot`, desc:`Complete all 5 Tier 3 chapters`, icon:`🏆`, xp:500},
  {id:'test_pass', title:`Written Test Pass`, desc:`Pass the Knowledge Test Simulator`, icon:`📝`, xp:0},
  {id:'test_ace', title:`Ace the Written`, desc:`Score 90% or higher on Knowledge Test`, icon:`🎯`, xp:0},
  {id:'all_maneuvers_read', title:`Maneuver Master`, desc:`View all 12 maneuver cards`, icon:`🛩️`, xp:100},
  {id:'case15_done', title:`Full Investigation`, desc:`Complete all 15 NTSB case studies`, icon:`📊`, xp:250}
);

const _p3OrigCheckAch = GameEngine.checkAchievements.bind(GameEngine);
GameEngine.checkAchievements = function() {
  _p3OrigCheckAch();
  const s = this.state;
  const earn = (id) => {
    const ach = ACHIEVEMENTS.find(a => a.id === id);
    if (ach && !s.achievements.includes(id)) {
      s.achievements.push(id);
      if (ach.xp > 0) this.addXP(ach.xp, `+${ach.xp} XP — ${ach.title}`);
    }
  };
  const chapDone3 = (ch) => {
    const m = MODULES.find(x => x.id === ch);
    if (!m) return false;
    return m.sections.every(sec => s.sectionsRead.includes(sec.id));
  };
  ['ch13','ch14','ch15','ch16','ch17'].forEach(ch => {
    if (chapDone3(ch)) earn(ch + '_complete');
  });
  if (['ch13','ch14','ch15','ch16','ch17'].every(ch => chapDone3(ch))) earn('all_tier3');
  if (s.casesCompleted && s.casesCompleted.length >= 15) earn('case15_done');
  this.save();
};

// ============================================================
// END PHASE 3
// ============================================================
