ch11 = r"""
// ── Phase 2 SVG: Constant-Speed Propeller Diagram ────────────────
DIAGRAMS.cspProp = `<svg viewBox="0 0 380 260" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:380px;font-family:Nunito,sans-serif">
  <rect width="380" height="260" fill="#F8FAFF" rx="12"/>
  <text x="190" y="20" text-anchor="middle" fill="#0C1B33" font-size="13" font-weight="bold">Constant-Speed Propeller Operation</text>
  <!-- Left panel: Low Pitch / High RPM (takeoff) -->
  <rect x="10" y="28" width="170" height="225" rx="10" fill="#DCFCE7" stroke="#16A34A" stroke-width="2"/>
  <text x="95" y="48" text-anchor="middle" fill="#14532D" font-size="12" font-weight="900">LOW Pitch</text>
  <text x="95" y="62" text-anchor="middle" fill="#14532D" font-size="11" font-weight="700">HIGH RPM</text>
  <text x="95" y="75" text-anchor="middle" fill="#16A34A" font-size="10">Takeoff / Climb</text>
  <!-- Propeller blade low pitch (flat) -->
  <g transform="translate(95,145)">
    <!-- Hub -->
    <circle cx="0" cy="0" r="12" fill="#166534" stroke="#14532D" stroke-width="1.5"/>
    <!-- Blade 1 - low angle (nearly flat relative to rotation plane) -->
    <rect x="-6" y="-75" width="12" height="65" rx="4" fill="#4ADE80" stroke="#16A34A" stroke-width="1" transform="rotate(5)"/>
    <!-- Blade 2 - opposite -->
    <rect x="-6" y="10" width="12" height="65" rx="4" fill="#4ADE80" stroke="#16A34A" stroke-width="1" transform="rotate(185)"/>
    <!-- Angle arc -->
    <path d="M 0,-40 A 40,40 0 0,1 5,-38" fill="none" stroke="#166534" stroke-width="2"/>
    <text x="18" y="-32" fill="#14532D" font-size="10" font-weight="bold">~15°</text>
    <text x="18" y="-20" fill="#14532D" font-size="9">blade angle</text>
  </g>
  <!-- Stats -->
  <text x="95" y="210" text-anchor="middle" fill="#14532D" font-size="11" font-weight="bold">2,600+ RPM</text>
  <text x="95" y="224" text-anchor="middle" fill="#166534" font-size="9">Max power output</text>
  <text x="95" y="237" text-anchor="middle" fill="#166534" font-size="9">Most bites of air per rev</text>
  <text x="95" y="249" text-anchor="middle" fill="#166534" font-size="9">Low lever = low pitch</text>
  <!-- Right panel: High Pitch / Low RPM (cruise) -->
  <rect x="200" y="28" width="170" height="225" rx="10" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="2"/>
  <text x="285" y="48" text-anchor="middle" fill="#1E3A5F" font-size="12" font-weight="900">HIGH Pitch</text>
  <text x="285" y="62" text-anchor="middle" fill="#1E3A5F" font-size="11" font-weight="700">LOW RPM</text>
  <text x="285" y="75" text-anchor="middle" fill="#1D4ED8" font-size="10">Cruise / Efficiency</text>
  <!-- Propeller blade high pitch (coarse) -->
  <g transform="translate(285,145)">
    <!-- Hub -->
    <circle cx="0" cy="0" r="12" fill="#1E3A5F" stroke="#1D4ED8" stroke-width="1.5"/>
    <!-- Blade 1 - high angle (turned more relative to rotation plane) -->
    <rect x="-6" y="-75" width="12" height="65" rx="4" fill="#60A5FA" stroke="#1D4ED8" stroke-width="1" transform="rotate(28)"/>
    <!-- Blade 2 - opposite -->
    <rect x="-6" y="10" width="12" height="65" rx="4" fill="#60A5FA" stroke="#1D4ED8" stroke-width="1" transform="rotate(208)"/>
    <!-- Angle arc -->
    <path d="M 0,-40 A 40,40 0 0,1 18,-35" fill="none" stroke="#1D4ED8" stroke-width="2"/>
    <text x="20" y="-32" fill="#1E3A5F" font-size="10" font-weight="bold">~28°</text>
    <text x="20" y="-20" fill="#1E3A5F" font-size="9">blade angle</text>
  </g>
  <!-- Stats -->
  <text x="285" y="210" text-anchor="middle" fill="#1E3A5F" font-size="11" font-weight="bold">2,300 RPM</text>
  <text x="285" y="224" text-anchor="middle" fill="#1D4ED8" font-size="9">Lower fuel burn</text>
  <text x="285" y="237" text-anchor="middle" fill="#1D4ED8" font-size="9">Bigger bites, slower turns</text>
  <text x="285" y="249" text-anchor="middle" fill="#1D4ED8" font-size="9">High lever = high pitch</text>
</svg>`;

// ── Ch 11: Transition to Complex Airplanes ────────────────────────
const m_ch11 = {
  id:'ch11', act:2, title:'Transition to Complex Airplanes',
  subtitle:'Constant-speed props, retractable gear, and high-performance endorsements',
  icon:'\U0001f6e9\ufe0f', color:'#7C3AED', bgColor:'#EDE9FE',
  prerequisites:['ch6'], xpReward:150, estimatedMin:40,
  faaRef:'FAA-H-8083-3C Ch 11',
  sections:[
    {
      id:'ch11s1', title:'Constant-Speed Propellers',
      content:`<div class="lesson-content">
<p>The constant-speed propeller (CSP) is a defining feature of complex aircraft. Unlike the fixed-pitch propeller on the PA-28-140 (where RPM changes with airspeed and throttle), a CSP maintains selected RPM regardless of airspeed by automatically varying blade pitch angle.</p>
<h3>How the Governor Works</h3>
<p>A fly-weight governor in the engine compartment senses RPM and adjusts oil pressure to a pitch-change mechanism in the propeller hub:</p>
<ul>
  <li>If RPM is <strong>too high</strong> (e.g., airspeed increases in descent) → governor increases blade pitch (coarser) → more resistance → RPM returns to set value</li>
  <li>If RPM is <strong>too low</strong> (e.g., throttle advanced during climb) → governor decreases blade pitch (finer) → less resistance → RPM returns to set value</li>
</ul>
<p>The pilot sets RPM with the <strong>blue propeller control lever</strong>. The throttle controls manifold pressure (the power input); the prop lever controls RPM (the power output rate).</p>
<div class="diagram-container">
  <div class="diagram-header">&#9881;&#65039; Constant-Speed Propeller: Low vs High Pitch</div>
  <div style="padding:16px">${DIAGRAMS.cspProp}</div>
</div>
<h3>The Four Control Inputs in a Complex Airplane</h3>
<p>A complex piston aircraft (e.g., Piper Arrow, Cessna 182RG, Beechcraft Bonanza) has three engine controls instead of the PA-28-140's one:</p>
<ul>
  <li><strong>Throttle (black):</strong> Controls manifold pressure (MP) — the air/fuel mixture entering the cylinders. Think of it as the "volume" of the engine.</li>
  <li><strong>Propeller (blue):</strong> Controls RPM by setting the governor's target. Think of it as the "speed" of the engine.</li>
  <li><strong>Mixture (red):</strong> Controls fuel/air ratio. Same function as the PA-28-140 mixture — lean at altitude, rich for takeoff.</li>
</ul>
<h3>Power Setting Sequence — Reciprocal to "GUMPS"</h3>
<p><strong>For power increases (takeoff, go-around):</strong> Prop FIRST (full forward), then throttle. This ensures RPM can increase to handle the added manifold pressure.</p>
<p><strong>For power reductions (descent, approach):</strong> Throttle FIRST (reduce MP), then reduce prop RPM. This prevents overboosting — running high manifold pressure with low RPM loads the engine excessively.</p>
<div class="warn-callout">&#9889; <strong>Overboosting:</strong> Running high manifold pressure (say, 28" Hg) with low RPM (say, 2,000 RPM) can cause internal engine damage. The rule: never have manifold pressure (in inches) numerically exceed RPM (in hundreds) by more than 5. E.g., 2,400 RPM allows up to 29" MP.</div>
<h3>Propeller Efficiency Concepts</h3>
<ul>
  <li><strong>Low pitch (fine):</strong> Small blade angle (~15°). Engine turns fast (high RPM). More propeller turns per minute, smaller "bite" of air per revolution. Best for takeoff and climb where high RPM power is needed.</li>
  <li><strong>High pitch (coarse):</strong> Large blade angle (~28°). Engine turns slower (low RPM). Fewer turns per minute, larger "bite" of air per revolution. Best for cruise where efficiency and low fuel burn matter.</li>
</ul>
</div>`
    },
    {
      id:'ch11s2', title:'Retractable Landing Gear',
      content:`<div class="lesson-content">
<p>Retractable landing gear is the second defining characteristic of complex aircraft. Gear retraction reduces aerodynamic drag significantly (typically 20–30 knot cruise speed increase), but it introduces a new failure mode: forgetting to lower it before landing.</p>
<h3>Why Gear-Up Landings Happen</h3>
<p>Gear-up landings are almost entirely caused by distraction or failure to complete the landing checklist — not by equipment malfunction. Studies show the majority of gear-up accidents involve experienced pilots who were distracted in the pattern by radio calls, traffic, instructor questions, or "just this once" procedural shortcuts.</p>
<div class="danger-callout">&#9888;&#65039; <strong>Gear-up accident reality:</strong> Gear-up landings cause massive damage (prop strike, possible engine replacement, fuselage damage) even when no one is injured. Cost: $30,000–$100,000+. Insurance may not cover "pilot error" gear-up. The checklist is the only reliable prevention.</div>
<h3>Gear Operating Systems</h3>
<p>Most light retractable aircraft use either hydraulic or electric gear systems:</p>
<ul>
  <li><strong>Hydraulic (Piper Arrow, Bonanza):</strong> An engine-driven hydraulic pump powers gear extension/retraction. Loss of hydraulic pressure usually means electric or manual backup extension is available.</li>
  <li><strong>Electric (Cessna 210, some RGs):</strong> An electric motor drives the gear. Battery-powered as backup.</li>
</ul>
<h3>Gear Warning System</h3>
<p>FAR 23.729 requires a gear warning system that activates when throttle is reduced below a set point with gear not down. On most light aircraft, this is a horn that sounds when power is reduced to approximately 12" MP or below with gear retracted.</p>
<p>The gear warning is a backup, not a primary reminder. The GUMPS checklist is the primary procedure.</p>
<h3>The GUMPS Checklist</h3>
<div class="callout">&#9745; <strong>GUMPS — Run on Downwind, Base, and Final:</strong><br>
<strong>G</strong> — Gas (fuel selector on fullest tank or BOTH)<br>
<strong>U</strong> — Undercarriage DOWN (confirmed by three green lights, visual confirmation)<br>
<strong>M</strong> — Mixture RICH (for low-altitude approach)<br>
<strong>P</strong> — Prop FULL FORWARD (ready for go-around power)<br>
<strong>S</strong> — Seatbelts, switches, speed (airspeed below Vle — gear extension speed)</div>
<p>Running GUMPS three times in the pattern (downwind, base, final) creates three opportunities to catch a retracted gear before it becomes a gear-up landing.</p>
<h3>Three Green Lights</h3>
<p>When gear is down and locked, three green indicator lights illuminate — one for each gear (nose, left main, right main). Some aircraft also have red lights for "gear in transit." Verify <strong>three green</strong> before every landing.</p>
<h3>Emergency Gear Extension</h3>
<p>Every complex aircraft has a backup gear extension procedure (POH Section 3). Typically:</p>
<ol>
  <li>Slow to gear extension speed (Vle)</li>
  <li>Use manual lever, hand crank, or CO2 bottle (aircraft-specific)</li>
  <li>Confirm three green lights</li>
  <li>Land as soon as practical</li>
</ol>
<p>Know your aircraft's emergency extension procedure before every flight — not when you need it.</p>
</div>`
    },
    {
      id:'ch11s3', title:'High-Performance & Complex Endorsements',
      content:`<div class="lesson-content">
<p>FAR Part 61 requires specific endorsements before a certificated pilot can act as PIC of certain aircraft categories. Understanding these requirements prevents unauthorized operations and guides your training path.</p>
<h3>The Complex Aircraft Endorsement (FAR 61.31(e))</h3>
<p>A <strong>complex aircraft</strong> is defined as one with all three of:</p>
<ul>
  <li>Retractable landing gear</li>
  <li>Flaps</li>
  <li>Controllable-pitch (constant-speed) propeller</li>
</ul>
<p>Examples: Piper Arrow (PA-28R), Cessna 182RG, Beechcraft Bonanza A36 (if propeller-driven). An endorsement from an authorized instructor must be logged before acting as PIC.</p>
<h3>The High-Performance Endorsement (FAR 61.31(f))</h3>
<p>A <strong>high-performance aircraft</strong> has more than <strong>200 horsepower</strong>. The endorsement requires ground and flight training and a logbook endorsement from an authorized instructor.</p>
<p>Note: A Cessna 182 Skylane is NOT complex (fixed gear) but IS high-performance at 230 HP — it requires the high-performance endorsement but NOT the complex endorsement.</p>
<div class="callout">&#128161; <strong>PA-28-140 context:</strong> The Cherokee 140 is 150 HP with fixed pitch prop and fixed gear — no endorsements required beyond the PPL. Transitioning to a Piper Arrow (180–200 HP, retractable gear, CSP) requires the complex endorsement and training. Moving to a Bonanza adds high-performance if over 200 HP.</div>
<h3>Transition Training Best Practices</h3>
<p>The checklist-intensive culture of complex aircraft training establishes habits that carry over to all flying. Key transition training focuses:</p>
<ul>
  <li><strong>Memory vs. checklist discipline:</strong> In a complex aircraft, the consequences of memory failures are severe (gear-up, engine overboost). Always use the checklist.</li>
  <li><strong>Power management understanding:</strong> MP/RPM/fuel flow interaction needs conceptual understanding, not just procedure memorization</li>
  <li><strong>Systems knowledge:</strong> Know how each system works, how it fails, and the backup procedure</li>
  <li><strong>Speed awareness:</strong> Retractables are faster — speeds come up quicker, decision time is compressed</li>
</ul>
<h3>The Technically Advanced Aircraft (TAA) Endorsement</h3>
<p>A TAA has an electronic primary flight display (PFD), a multi-function display (MFD) with moving map, and a two-axis autopilot. As of 2018, TAA experience is a solo cross-country option for PPL training. While there is no separate TAA endorsement under Part 61, instructors should provide training before solo in a TAA.</p>
<h3>Performance Planning in Complex Aircraft</h3>
<p>Complex and high-performance aircraft require more precise performance planning:</p>
<ul>
  <li>POH performance charts are more detailed and must be consulted — not approximated</li>
  <li>Density altitude effects are more significant at higher power outputs</li>
  <li>Weight and balance calculations are more critical — heavier aircraft reach CG limits faster</li>
  <li>Fuel planning must account for different power settings and their fuel flows</li>
</ul>
</div>`
    }
  ],
  quiz:[
    {id:'ch11q1', question:'A complex aircraft is defined as one with:',
     options:['More than 200 horsepower','Retractable gear, flaps, AND a controllable-pitch (constant-speed) propeller','Turbine power or pressurization','Gross weight over 12,500 lbs'],
     correct:1, explanation:'FAR 61.31(e) defines a complex airplane as one with retractable landing gear, flaps, AND a controllable-pitch propeller. All three features must be present. A Cessna 182 has flaps and a high-power engine but fixed gear — it is NOT complex.'},
    {id:'ch11q2', question:'On a constant-speed propeller, moving the blue prop lever FORWARD does what?',
     options:['Increases manifold pressure','Increases RPM (fine/low pitch) — more RPM for takeoff and climb','Enriches the fuel mixture','Deploys propeller reverse thrust for braking'],
     correct:1, explanation:'Full forward blue prop lever = high RPM setting = fine pitch. This is used for takeoff and climb when maximum power output is needed. The governor maintains the selected RPM by automatically adjusting blade pitch.'},
    {id:'ch11q3', question:'The correct power reduction sequence in a complex aircraft to prevent engine damage is:',
     options:['Prop first (reduce RPM), then throttle (reduce MP)','Mixture first, then throttle, then prop','Throttle first (reduce MP), then reduce prop RPM','All three simultaneously as smoothly as possible'],
     correct:2, explanation:'Always reduce throttle (manifold pressure) first, then reduce prop RPM. Running high MP with low RPM (overboosting) loads the engine mechanically. Reducing MP first ensures the engine is not working hard before RPM is reduced.'},
    {id:'ch11q4', question:'The GUMPS checklist should be run at what points in the pattern?',
     options:['Only on final approach','Before takeoff only','Downwind, base, and final — three times to ensure gear is down and locked','Once, when the gear warning horn sounds'],
     correct:2, explanation:'GUMPS should be run three times: downwind (initial check), base (second check), and final (final confirmation). Three repetitions create three opportunities to catch a gear-up before touchdown. Gear: Gas, Undercarriage, Mixture, Prop, Seatbelts.'},
    {id:'ch11q5', question:'"Three green lights" in a retractable gear aircraft indicates:',
     options:['The aircraft is cleared for landing by ATC','All three landing gear (nose + two mains) are down and locked','The hydraulic system pressure is normal','Only the main gear is down — check nose separately'],
     correct:1, explanation:'Three green indicates all three gear struts (nose, left main, right main) are down AND locked. Confirm three green lights plus any audible confirmation required by POH before every landing.'},
    {id:'ch11q6', question:'A high-performance aircraft endorsement (FAR 61.31(f)) is required for aircraft with:',
     options:['Retractable gear and constant-speed propeller','More than 200 horsepower','Gross weight over 4,000 lbs','Any turboprop aircraft'],
     correct:1, explanation:'FAR 61.31(f) requires a high-performance endorsement for aircraft with more than 200 HP. This is SEPARATE from the complex endorsement. A Cessna 182 (230 HP, fixed gear) requires the high-performance endorsement but not complex.'},
    {id:'ch11q7', question:'The prop governor maintains constant RPM by:',
     options:['Varying fuel flow to the engine','Adjusting blade pitch angle via oil pressure to increase or decrease propeller resistance','Changing ignition timing','Adjusting throttle position automatically'],
     correct:1, explanation:'The governor senses RPM via fly-weights and adjusts oil pressure to the pitch-change mechanism. If RPM goes high, it coarsens pitch (more resistance). If RPM goes low, it fines pitch (less resistance). Result: constant RPM regardless of airspeed.'},
    {id:'ch11q8', question:'The gear warning system (horn) in a retractable gear aircraft is designed to:',
     options:['Alert the pilot when gear extension is complete','Sound anytime the gear is retracted in flight','Activate when power is reduced below a set point with gear still retracted — a backup, not a primary reminder','Alert ATC that gear is extended'],
     correct:2, explanation:'The gear warning horn activates when throttle is reduced below approximately 12" MP (landing approach power) with gear retracted. It is a backup to checklist discipline — NOT a replacement for the GUMPS checklist.'},
    {id:'ch11q9', question:'During takeoff and climb, a constant-speed propeller should be set to:',
     options:['High pitch (low RPM) for maximum efficiency','Low pitch (high RPM) for maximum power output','Any pitch, as the governor maintains constant performance','Medium pitch per the cruise climb chart'],
     correct:1, explanation:'For takeoff and climb, full forward prop (low pitch = high RPM) maximizes power output. The engine develops its rated horsepower at rated RPM — you want maximum RPM during the high-power-demand phases.'},
    {id:'ch11q10', question:'Overboosting a piston engine means:',
     options:['Running the engine above redline RPM for extended periods','Running high manifold pressure (MP) with relatively low RPM — the engine is trying to do high work at low speed, causing potential damage','Exceeding Vne in a high-performance descent','Running too rich a mixture at altitude'],
     correct:1, explanation:'Overboosting occurs when MP (in. Hg) significantly exceeds RPM (in hundreds) — e.g., 28" MP at 2,000 RPM. The engine is working hard (high load) but turning slowly, causing excessive mechanical stress. The rule: reduce MP before reducing RPM.'},
    {id:'ch11q11', question:'A Piper Arrow (PA-28R-201) differs from a PA-28-140 primarily in that it has:',
     options:['A turbine engine','Retractable landing gear, a constant-speed propeller, and more horsepower — requiring the complex endorsement','Pressurized cabin','Float capability for water operations'],
     correct:1, explanation:'The Piper Arrow has all three complex characteristics: retractable gear, CSP, and flaps. With 200 HP, it is at the boundary of the high-performance endorsement requirement. A PA-28-140 PPL pilot must receive the complex endorsement before flying PIC in the Arrow.'},
    {id:'ch11q12', question:'Emergency gear extension procedures must be known:',
     options:['Only by commercial pilots operating the aircraft','Only when ATC requests gear status','Before every flight in the aircraft — not when you need it in an emergency','Only if the hydraulic system shows a fault indication'],
     correct:2, explanation:'Emergency procedures must be reviewed and understood before every flight, not when an emergency occurs. In an actual emergency, there is no time to read the POH. Know your aircraft\'s emergency gear extension procedure for every flight.'},
    {id:'ch11q13', question:'For power INCREASES in a complex aircraft (e.g., go-around), the correct sequence is:',
     options:['Throttle first, then increase prop RPM','Prop forward FIRST (high RPM), then advance throttle','Mixture first, then prop, then throttle','Throttle and prop simultaneously for smooth power increase'],
     correct:1, explanation:'For power increases: Prop FIRST (ensure high RPM), then advance throttle. This prevents advancing MP on an engine set to low RPM, which would cause overboosting. For power reductions: throttle FIRST (reduce MP), then reduce prop RPM.'},
    {id:'ch11q14', question:'A Cessna 182 Skylane (230 HP, fixed gear, fixed pitch) requires:',
     options:['Both complex and high-performance endorsements','Complex endorsement only','High-performance endorsement only (over 200 HP, no complex features)','No endorsements beyond the PPL'],
     correct:2, explanation:'The C-182 is NOT complex (no retractable gear, no CSP) but IS high-performance (230 HP > 200 HP threshold). Only the high-performance endorsement is required.'},
    {id:'ch11q15', question:'In a retractable gear aircraft on approach, hearing the gear warning horn means:',
     options:['The gear is down and locked','You are below glide slope','The gear is retracted while power is below the warning threshold — immediate response required','The nose gear has not fully extended'],
     correct:2, explanation:'The gear warning horn means: gear is retracted and power is below the warning threshold. Immediate action: verify gear status and extend if not already doing so. This is an urgent warning — DO NOT silence the horn and continue the approach without lowering the gear.'}
  ]
};
MODULES.push(m_ch11);
"""

with open('C:/claude code/Airplane Flying Handbook/phase2_buffer.js', 'a', encoding='utf-8') as f:
    f.write(ch11)
print(f"Ch11 written: {len(ch11)} chars")
