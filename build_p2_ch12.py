ch12 = r"""
// ── Phase 2 SVG: VMC / Engine-Out Diagram ────────────────────────
DIAGRAMS.vmcDiagram = `<svg viewBox="0 0 380 280" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:380px;font-family:Nunito,sans-serif">
  <rect width="380" height="280" fill="#F8FAFF" rx="12"/>
  <text x="190" y="20" text-anchor="middle" fill="#0C1B33" font-size="13" font-weight="bold">Multiengine: Critical Speeds &amp; Engine-Out Forces</text>
  <!-- Aircraft top-down view -->
  <!-- Fuselage -->
  <ellipse cx="190" cy="140" rx="18" ry="70" fill="#334155" stroke="#0C1B33" stroke-width="1.5"/>
  <!-- Wings -->
  <rect x="60" y="125" width="260" height="22" rx="8" fill="#475569" stroke="#0C1B33" stroke-width="1.5"/>
  <!-- Left engine (failed) -->
  <rect x="88" y="110" width="32" height="14" rx="4" fill="#DC2626" stroke="#991B1B" stroke-width="1.5"/>
  <text x="104" y="121" text-anchor="middle" fill="white" font-size="8" font-weight="bold">FAIL</text>
  <!-- Right engine (operating) -->
  <rect x="260" y="110" width="32" height="14" rx="4" fill="#16A34A" stroke="#14532D" stroke-width="1.5"/>
  <text x="276" y="121" text-anchor="middle" fill="white" font-size="8" font-weight="bold">OK</text>
  <!-- Yawing moment arrow (toward failed engine) -->
  <path d="M 190,140 Q 155,110 130,130" fill="none" stroke="#DC2626" stroke-width="3" marker-end="url(#arrowRed)"/>
  <defs>
    <marker id="arrowRed" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
      <polygon points="0 0, 7 3.5, 0 7" fill="#DC2626"/>
    </marker>
    <marker id="arrowGrn" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
      <polygon points="0 0, 7 3.5, 0 7" fill="#16A34A"/>
    </marker>
  </defs>
  <text x="120" y="105" fill="#DC2626" font-size="10" font-weight="bold">Yaw toward</text>
  <text x="120" y="116" fill="#DC2626" font-size="10" font-weight="bold">dead engine</text>
  <!-- Rudder force arrow (right rudder to correct) -->
  <path d="M 190,195 Q 220,220 230,200" fill="none" stroke="#16A34A" stroke-width="2.5" marker-end="url(#arrowGrn)"/>
  <text x="232" y="215" fill="#16A34A" font-size="10" font-weight="bold">Right rudder</text>
  <text x="232" y="226" fill="#16A34A" font-size="10">required</text>
  <!-- Speed scale on right -->
  <rect x="315" y="30" width="55" height="230" fill="white" rx="8" stroke="#E2E8F0" stroke-width="1.5"/>
  <text x="342" y="48" text-anchor="middle" fill="#0C1B33" font-size="9" font-weight="bold">Speeds</text>
  <!-- Vmc line -->
  <line x1="315" y1="100" x2="370" y2="100" stroke="#DC2626" stroke-width="2.5"/>
  <text x="342" y="95" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="bold">Vmc</text>
  <text x="342" y="112" text-anchor="middle" fill="#DC2626" font-size="8">~80 KIAS</text>
  <!-- Vyse line -->
  <line x1="315" y1="150" x2="370" y2="150" stroke="#60A5FA" stroke-width="2" stroke-dasharray="5 3"/>
  <text x="342" y="145" text-anchor="middle" fill="#1D4ED8" font-size="9" font-weight="bold">Vyse</text>
  <text x="342" y="162" text-anchor="middle" fill="#1D4ED8" font-size="8">Blue line</text>
  <!-- Danger zone below Vmc -->
  <rect x="315" y="195" width="55" height="60" rx="4" fill="#FEE2E2" opacity="0.8"/>
  <text x="342" y="215" text-anchor="middle" fill="#DC2626" font-size="8" font-weight="bold">BELOW</text>
  <text x="342" y="226" text-anchor="middle" fill="#DC2626" font-size="8" font-weight="bold">Vmc</text>
  <text x="342" y="237" text-anchor="middle" fill="#991B1B" font-size="8">Loss of</text>
  <text x="342" y="247" text-anchor="middle" fill="#991B1B" font-size="8">control</text>
  <!-- Bank toward good engine label -->
  <text x="60" y="200" fill="#7C3AED" font-size="9" font-weight="bold">5° bank into</text>
  <text x="60" y="212" fill="#7C3AED" font-size="9">good engine</text>
  <text x="60" y="224" fill="#7C3AED" font-size="9">reduces Vmc</text>
</svg>`;

// ── Ch 12: Transition to Multiengine (abbreviated) ────────────────
const m_ch12 = {
  id:'ch12', act:3, title:'Transition to Multiengine',
  subtitle:'VMC, engine-out procedures, and MEI endorsement — Transition tier',
  icon:'\U0001f6eb', color:'#7C3AED', bgColor:'#F5F3FF',
  prerequisites:['ch11'], xpReward:120, estimatedMin:30,
  faaRef:'FAA-H-8083-3C Ch 12',
  sections:[
    {
      id:'ch12s1', title:'Multiengine Aerodynamics — VMC and Engine Failure',
      content:`<div class="lesson-content">
<div class="warn-callout">\u26a1 <strong>Transition tier:</strong> This chapter provides an abbreviated introduction to multiengine operations. Full multiengine training and an MEI-endorsed logbook are required before acting as PIC of a multiengine aircraft.</div>
<p>The multiengine aircraft introduces the most complex emergency in light aviation: engine failure in a twin. Unlike a single-engine failure (where you simply select a landing area), a twin with one engine out can continue flight — but only if flown precisely within its aerodynamic limits.</p>
<h3>VMC — Minimum Control Speed</h3>
<p><strong>Vmc</strong> (marked with a red radial on the airspeed indicator) is the minimum airspeed at which directional control can be maintained with one engine inoperative at full power on the operating engine, using no more than 5° bank and maximum rudder deflection.</p>
<div class="diagram-container">
  <div class="diagram-header">\u26a0\ufe0f Multiengine: Engine-Out Forces and Critical Speeds</div>
  <div style="padding:16px">${DIAGRAMS.vmcDiagram}</div>
</div>
<p>When one engine fails at full power, the asymmetric thrust creates a powerful yawing moment toward the dead engine. The rudder must counteract this. At speeds below Vmc, the rudder cannot generate enough force — directional control is lost and an uncontrolled yaw/roll occurs, typically into the dead engine.</p>
<div class="danger-callout">&#9888;&#65039; <strong>Vmc is not fixed:</strong> Vmc increases with increasing altitude (denser air = more engine thrust = more yaw moment) and decreases with weight (less thrust differential relative to inertia). The published Vmc is determined at the most unfavorable conditions. In practice, fly well above Vmc after an engine failure.</div>
<h3>The Critical Engine</h3>
<p>On a counterclockwise-rotation (standard US) twin, the <strong>left engine is critical</strong> — its failure is most adverse to control. This is because of P-factor (the descending blade of the left propeller is on the right side, further from the aircraft centerline) and several other factors (torque, slipstream, precession). Failure of the left engine creates a larger yawing moment than failure of the right engine.</p>
<h3>Vyse — Best Single-Engine Rate of Climb</h3>
<p><strong>Vyse</strong> is the speed for best rate of climb with one engine inoperative. It is marked with a blue radial line on the airspeed indicator (hence: "blue line"). Below Vyse with one engine out, the aircraft may be unable to climb or maintain altitude. The blue line is your target airspeed after any engine failure in a twin.</p>
<h3>Engine Failure Immediate Action — "Dead Foot, Dead Engine"</h3>
<ol>
  <li>Maintain directional control (rudder pressure toward the operating engine)</li>
  <li>Identify the failed engine: "Dead foot, dead engine" — whichever rudder you are pushing is the operating engine side; the opposite is the failed engine</li>
  <li>Verify: throttle on suspected dead engine — no power increase confirms it</li>
  <li>Feather the propeller on the dead engine (stops windmilling drag)</li>
  <li>Accelerate to or maintain Vyse</li>
  <li>Bank 5° toward the operating engine (reduces Vmc and improves control)</li>
</ol>
</div>`
    },
    {
      id:'ch12s2', title:'Engine-Out Procedures and Multiengine Training',
      content:`<div class="lesson-content">
<p>Multiengine training is focused almost entirely on engine-out recognition, control, and decision making. The FAA practical test for a multiengine rating is substantially about demonstrating these skills safely and precisely.</p>
<h3>Feathering the Propeller</h3>
<p>A windmilling propeller (failed engine, propeller still spinning) creates significant drag — sometimes more drag than a stopped propeller. Feathering rotates the propeller blades to a very high pitch angle (blade edge into the wind), stopping rotation and dramatically reducing drag.</p>
<p>Most multiengine aircraft have feathering propellers. The sequence: identify dead engine → verify → feather prop → boost pump on good engine → mixtures rich → identify and secure the dead engine (fuel off, magnetos off, etc.).</p>
<div class="warn-callout">&#9889; <strong>The "Identify, Verify, Feather" sequence prevents feathering the WRONG engine</strong> — which would leave the aircraft with zero thrust and be unrecoverable at low altitude. Always identify by foot pressure, verify by throttle test, then feather.</div>
<h3>Accelerate-Stop vs. Accelerate-Go Decision</h3>
<p>An engine failure during the takeoff roll or initial climb forces a critical decision based on <strong>decision speed (V1)</strong> — a concept from transport category operations applied informally to light twins:</p>
<ul>
  <li><strong>Before rotation / low altitude:</strong> In many light twins, single-engine climb performance is marginal or negative at gross weight, high density altitude, or with gear down. Aborting and landing straight ahead may be the only safe option.</li>
  <li><strong>After rotation, above Vmc:</strong> If the aircraft can climb (positive single-engine climb gradient), continue the departure while configuring for single-engine flight.</li>
</ul>
<p>Many light twin accidents involve pilots attempting to continue a climb after engine failure when the aircraft cannot maintain altitude — resulting in continued flight into terrain. <strong>"Twins don't always double your safety margin — sometimes they halve your decision time."</strong></p>
<h3>Zero-Thrust Approach and Landing</h3>
<p>For training purposes, engine failures are simulated by reducing one engine to zero thrust (rather than actually shutting it down and feathering). Single-engine approaches and landings are practiced at altitude, then in the pattern with the instructor ready to intervene.</p>
<h3>Multiengine Rating and MEI Requirements</h3>
<p>To act as PIC of a multiengine aircraft, a private or commercial pilot must:</p>
<ul>
  <li>Hold at least a Private Pilot Certificate</li>
  <li>Receive ground and flight training from an authorized instructor in a multiengine aircraft</li>
  <li>Pass a practical test (checkride) with an FAA examiner or DPE in a multiengine aircraft</li>
  <li>No minimum hour requirement beyond the certificate held — but typically 10–15 hours of multiengine flight instruction is needed</li>
</ul>
<div class="callout">&#128161; <strong>Path from PA-28-140:</strong> After PPL on the Cherokee, common progression is: complex endorsement (Piper Arrow) → commercial rating → instrument rating → multiengine rating. Alternatively, add multiengine early to broaden employment options. Each step builds on the previous aerodynamic fundamentals.</div>
<h3>The Multiengine Mindset</h3>
<p>The defining lesson of multiengine training is this: <strong>a twin does not give you twice the safety — it gives you twice the complexity.</strong> An engine failure in a twin at low altitude, low speed, or high density altitude can be more demanding than a single-engine forced landing. The twin's advantage is at altitude, where single-engine performance allows the pilot time and options. At low altitude on takeoff, the single-engine aircraft may have the safer outcome (land straight ahead) versus the twin (lose control below Vmc).</p>
</div>`
    }
  ],
  quiz:[
    {id:'ch12q1', question:'Vmc in a multiengine aircraft is marked on the airspeed indicator as:',
     options:['A blue radial line','A red radial line at the minimum control speed','A white arc showing the flap operating range','A yellow arc showing the caution range'],
     correct:1, explanation:'Vmc is marked with a red radial line on the airspeed indicator. It represents the minimum airspeed at which directional control can be maintained with the critical engine failed at full power. Operating below Vmc with an engine out results in loss of control.'},
    {id:'ch12q2', question:'"Dead foot, dead engine" means:',
     options:['The failed engine is the one with the foot brakes applied','The foot applying rudder pressure is on the side of the OPERATING engine — the opposite (dead) foot is on the failed engine side','Both feet off the rudder pedals indicates engine failure','The autopilot has disengaged due to engine failure'],
     correct:1, explanation:'When an engine fails, the pilot must apply rudder to counteract the yaw — that rudder pressure goes toward the operating engine. So whichever foot is pushing = operating engine side. The foot with no pressure = the failed engine side. This identifies the dead engine.'},
    {id:'ch12q3', question:'Vyse (blue line) is the speed for:',
     options:['Maximum range with one engine inoperative','Best single-engine rate of climb — target airspeed after an engine failure in a twin','Best angle of climb with both engines operating','Minimum safe approach speed in a twin'],
     correct:1, explanation:'Vyse is the best single-engine rate of climb speed, marked with a blue radial on the airspeed indicator. After an engine failure in a twin, Vyse is the target airspeed — it provides the best chance of climbing or minimizing altitude loss.'},
    {id:'ch12q4', question:'On a standard US twin with counterclockwise-rotating propellers, the critical (most adverse failure) engine is:',
     options:['The right engine','The left engine','Whichever engine is heavier','The engine furthest from the tail'],
     correct:1, explanation:'The left engine is critical on a conventional US twin. P-factor places the left prop\'s thrust vector further right (outboard) of the aircraft centerline, creating a larger yawing moment when it fails. Loss of the left engine produces more yaw than loss of the right.'},
    {id:'ch12q5', question:'Feathering a propeller after engine failure:',
     options:['Increases RPM to maintain airflow over the wing','Rotates blade to high pitch, stopping rotation and eliminating windmill drag','Locks the propeller in the current pitch position','Disconnects the propeller from the engine'],
     correct:1, explanation:'Feathering rotates the propeller blades to approximately 90° pitch (edge into the wind), stopping rotation. A windmilling propeller creates significant drag; feathering eliminates this drag, substantially improving single-engine performance.'},
    {id:'ch12q6', question:'The sequence "Identify, Verify, Feather" for engine failure is critical because:',
     options:['ATC requires this sequence for IFR operations','Identifying and verifying before feathering prevents feathering the wrong (operating) engine — which would leave the aircraft with zero thrust','FAR Part 91 requires this checklist sequence','The feathering mechanism only works after the throttle is reduced'],
     correct:1, explanation:'Feathering the wrong engine leaves you with zero thrust and typically no recovery option at low altitude. Identifying by foot pressure and verifying by throttle check before feathering ensures you shut down the correct engine.'},
    {id:'ch12q7', question:'An engine failure on initial climb in a light twin at gross weight and high density altitude may result in:',
     options:['Normal single-engine climb performance — twins are designed for this','Marginal or negative single-engine climb performance — landing straight ahead may be safer than attempting to continue','Immediate loss of control at any airspeed','An autopilot-managed recovery sequence'],
     correct:1, explanation:'Many light twins have marginal single-engine climb performance at gross weight and high density altitude. At low altitude with gear down, attempting to climb on one engine may be impossible. The straight-ahead forced landing option must be in the pilot\'s decision making at all times during departure.'},
    {id:'ch12q8', question:'When an engine fails on takeoff in a light twin before reaching Vmc, the correct response is:',
     options:['Immediately feather the failed engine and continue climb','Accelerate to Vyse and then feather','Abort the takeoff — below Vmc there is insufficient rudder authority to maintain control with full power on the operating engine','Apply full left rudder and bank opposite'],
     correct:2, explanation:'Below Vmc, there is not enough rudder authority to counter the asymmetric thrust. Continuing with full power on one engine below Vmc will result in loss of directional control. If below Vmc on the roll, reduce both throttles and abort.'},
    {id:'ch12q9', question:'To add a multiengine class rating to an existing private pilot certificate, you must:',
     options:['Complete 25 hours of multiengine flight time','Pass a knowledge test only — no practical test required for adding a class rating','Receive ground and flight training and pass a practical test (checkride) in a multiengine aircraft','Hold a commercial certificate first'],
     correct:2, explanation:'Adding a multiengine class rating requires ground training, flight training in a multiengine aircraft, and a practical test. No specific minimum hour requirement exists beyond the base certificate, but typically 10–15 hours are needed to reach practical test standards.'},
    {id:'ch12q10', question:'The key advantage of a twin-engine aircraft over a single at HIGH altitude (cruise) compared to low altitude (takeoff) is:',
     options:['Twins are always safer in all phases of flight','At altitude, single-engine performance allows time and options; at low altitude, a failed-engine twin may actually be harder to handle than a single-engine forced landing','Twins have better fuel economy at all altitudes','Twins require less maintenance than singles'],
     correct:1, explanation:'The twin\'s safety advantage is altitude-dependent. At cruise altitude with an engine failure, Vyse performance provides time and options. At low altitude (takeoff/initial climb), single-engine performance may be marginal or negative, and loss of control below Vmc is possible — making the outcome potentially worse than a single\'s straight-ahead forced landing.'}
  ]
};
MODULES.push(m_ch12);
"""

with open('C:/claude code/Airplane Flying Handbook/phase2_buffer.js', 'a', encoding='utf-8') as f:
    f.write(ch12)
print(f"Ch12 written: {len(ch12)} chars")
