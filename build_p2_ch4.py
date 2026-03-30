ch4 = r"""
// ── Phase 2 SVG: Energy State Diagram (PA-28-140) ────────────────
DIAGRAMS.energyState = `<svg viewBox="0 0 380 300" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:380px;font-family:Space Mono,monospace">
  <rect width="380" height="300" fill="#F8FAFF" rx="12"/>
  <text x="190" y="20" text-anchor="middle" fill="#0C1B33" font-size="12" font-weight="bold" font-family="Nunito,sans-serif">PA-28-140 Energy / Speed Envelope</text>
  <!-- Axes -->
  <line x1="50" y1="260" x2="360" y2="260" stroke="#CBD5E1" stroke-width="1.5"/>
  <line x1="50" y1="30" x2="50" y2="260" stroke="#CBD5E1" stroke-width="1.5"/>
  <!-- X-axis labels -->
  <text x="190" y="280" text-anchor="middle" fill="#64748B" font-size="10">Airspeed (KIAS)</text>
  <text x="15" y="150" text-anchor="middle" fill="#64748B" font-size="10" transform="rotate(-90,15,150)">Power Req.</text>
  <!-- Speed zones (colored bands) -->
  <!-- Stall zone: 0-49 kts -->
  <rect x="50" y="30" width="49" height="230" fill="#FEE2E2" opacity="0.7"/>
  <text x="74" y="150" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="bold" transform="rotate(-90,74,150)">STALL</text>
  <!-- Slow flight / back side: 49-73 kts -->
  <rect x="99" y="30" width="80" height="230" fill="#FEF3C7" opacity="0.7"/>
  <text x="139" y="150" text-anchor="middle" fill="#92400E" font-size="9" font-weight="bold" transform="rotate(-90,139,150)">SLOW FLIGHT</text>
  <!-- Normal ops: 73-127 kts -->
  <rect x="179" y="30" width="106" height="230" fill="#DCFCE7" opacity="0.7"/>
  <text x="232" y="150" text-anchor="middle" fill="#166534" font-size="9" font-weight="bold" transform="rotate(-90,232,150)">NORMAL OPS</text>
  <!-- Caution range: 127-154 kts -->
  <rect x="285" y="30" width="40" height="230" fill="#FEF3C7" opacity="0.7"/>
  <!-- Never exceed: 154+ -->
  <rect x="325" y="30" width="35" height="230" fill="#FEE2E2" opacity="0.7"/>
  <text x="342" y="150" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="bold" transform="rotate(-90,342,150)">Vne</text>
  <!-- Power required curve (U-shaped) -->
  <path d="M 99,240 C 120,180 150,100 179,80 C 210,65 240,65 285,80 C 305,90 320,110 325,135" stroke="#1D4ED8" stroke-width="2.5" fill="none"/>
  <!-- Key speed vertical lines -->
  <!-- Vso = 49 -->
  <line x1="99" y1="35" x2="99" y2="260" stroke="#DC2626" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="99" y="28" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="bold">Vso</text>
  <text x="99" y="273" text-anchor="middle" fill="#DC2626" font-size="9">49</text>
  <!-- Vx = 64 -->
  <line x1="148" y1="35" x2="148" y2="260" stroke="#F59E0B" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="148" y="28" text-anchor="middle" fill="#B45309" font-size="9" font-weight="bold">Vx</text>
  <text x="148" y="273" text-anchor="middle" fill="#B45309" font-size="9">64</text>
  <!-- Vy = 73 -->
  <line x1="179" y1="35" x2="179" y2="260" stroke="#16A34A" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="179" y="28" text-anchor="middle" fill="#16A34A" font-size="9" font-weight="bold">Vy</text>
  <text x="179" y="273" text-anchor="middle" fill="#16A34A" font-size="9">73</text>
  <!-- Va = 118 -->
  <line x1="249" y1="35" x2="249" y2="260" stroke="#7C3AED" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="249" y="28" text-anchor="middle" fill="#7C3AED" font-size="9" font-weight="bold">Va</text>
  <text x="249" y="273" text-anchor="middle" fill="#7C3AED" font-size="9">118</text>
  <!-- Vno = 127 -->
  <line x1="285" y1="35" x2="285" y2="260" stroke="#EA580C" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="285" y="28" text-anchor="middle" fill="#EA580C" font-size="9" font-weight="bold">Vno</text>
  <text x="285" y="273" text-anchor="middle" fill="#EA580C" font-size="9">127</text>
  <!-- Vne = 154 -->
  <line x1="325" y1="35" x2="325" y2="260" stroke="#DC2626" stroke-width="2"/>
  <text x="325" y="28" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="bold">Vne</text>
  <text x="325" y="273" text-anchor="middle" fill="#DC2626" font-size="9">154</text>
  <!-- Best glide / min power label -->
  <circle cx="200" cy="70" r="5" fill="#1D4ED8"/>
  <text x="205" y="62" fill="#1D4ED8" font-size="9">Min power ≈ best glide</text>
  <!-- Legend -->
  <rect x="55" y="35" width="10" height="10" fill="#1D4ED8"/>
  <text x="70" y="44" fill="#334155" font-size="9">Power required curve</text>
</svg>`;

// ── Ch 4: Energy Management ───────────────────────────────────────
const m_ch4 = {
  id:'ch4', act:1, title:'Energy Management',
  subtitle:'Mastering altitude, airspeed, and the power curve',
  icon:'\u26a1', color:'#EA580C', bgColor:'#FFF7ED',
  prerequisites:['ch3'], xpReward:130, estimatedMin:35,
  faaRef:'FAA-H-8083-3C Ch 4',
  sections:[
    {
      id:'ch4s1', title:'The Power Curve — Understanding Energy States',
      content:`<div class="lesson-content">
<p>Energy management is the heart of precision flying. Every maneuver — from takeoff to touchdown — is an exercise in controlling the aircraft's total energy: the sum of its kinetic energy (airspeed) and potential energy (altitude).</p>
<h3>Total Energy Concept</h3>
<p>An aircraft has two forms of energy at any given moment:</p>
<ul>
  <li><strong>Kinetic energy:</strong> From airspeed — proportional to the square of velocity. At 140 KIAS you have four times the kinetic energy of 70 KIAS.</li>
  <li><strong>Potential energy:</strong> From altitude — each foot of altitude represents energy that can be converted to airspeed.</li>
</ul>
<p>Energy can be exchanged between these forms. Pushing the nose down converts potential to kinetic (altitude to airspeed). Pulling up converts kinetic to potential. This exchange is the basis of energy management.</p>
<h3>The PA-28-140 Speed Envelope</h3>
<div class="diagram-container">
  <div class="diagram-header">&#9889; Energy State / Speed Envelope</div>
  <div style="padding:16px">${DIAGRAMS.energyState}</div>
</div>
<p>Key airspeeds and their energy significance:</p>
<ul>
  <li><span class="data-tag">Vso 49 KIAS</span> — Stall in landing config. Below this, lift collapses — the aircraft cannot sustain flight.</li>
  <li><span class="data-tag">Vx 64 KIAS</span> — Best angle of climb. Maximum altitude gain per unit of horizontal distance. Used to clear obstacles.</li>
  <li><span class="data-tag">Vy 73 KIAS</span> — Best rate of climb. Maximum altitude gain per unit of time. Used for en-route climb. Also approximately best glide speed.</li>
  <li><span class="data-tag">Va 118 KIAS</span> — Maneuvering speed. Full control deflections are safe below this speed (aircraft stalls before structural damage occurs).</li>
  <li><span class="data-tag">Vno 127 KIAS</span> — Max structural cruising. Green arc top. Above this, turbulence can cause structural damage.</li>
  <li><span class="data-tag">Vne 154 KIAS</span> — Never exceed speed. Exceeding Vne risks flutter or structural failure. Red line.</li>
</ul>
<h3>The Power Curve</h3>
<p>The power required curve is U-shaped. The bottom of the curve (minimum power required) occurs at approximately best-glide airspeed. Left of the bottom is the "back side of the power curve" — slow flight. Right of the bottom is normal cruise operations.</p>
<div class="callout">&#128161; <strong>On the back side of the power curve:</strong> Power must be increased to maintain altitude as speed decreases. This is counterintuitive — at low speeds, slowing down requires MORE power, not less. Students who don't understand this often stall while trying to arrest a sink rate at low airspeed.</div>
</div>`
    },
    {
      id:'ch4s2', title:'Slow Flight — Back Side of the Power Curve',
      content:`<div class="lesson-content">
<p>Slow flight training develops the pilot's feel for the aircraft at the margins of the flight envelope. It is performed at approach-to-landing airspeeds to develop the muscle memory and sensory recognition that makes landings consistent.</p>
<h3>What is Slow Flight?</h3>
<p>For ACS purposes, slow flight means flight at the minimum controllable airspeed (MCA) — the speed at which any further reduction would result in stall or control buffet. The ACS defines this as flight at the first indication of a stall (buffet, horn, or decay).</p>
<div class="callout">&#128214; <strong>ACS standard for slow flight:</strong> Maintain ±10 knots of target airspeed, ±100 ft altitude, ±10° heading (wings level), and ±5° bank (turning). Divided attention is essential — you must scan for traffic while feeling the aircraft.</div>
<h3>Entry Technique</h3>
<ol>
  <li>Clearing turns — 90° left and right to check for traffic. Slow flight is performed below 1,500 ft AGL in training areas — look carefully.</li>
  <li>Reduce power to approximately 1,500 RPM on PA-28-140</li>
  <li>As speed decreases, raise nose to maintain altitude</li>
  <li>Add flaps in stages as airspeed permits (below Vfe = 103 KIAS)</li>
  <li>When target airspeed is reached, adjust power to maintain altitude — this usually requires more power than cruise</li>
</ol>
<h3>Flying in Slow Flight</h3>
<p>At minimum controllable airspeed:</p>
<ul>
  <li>Controls are mushy — aileron and elevator require larger inputs for the same effect</li>
  <li>The stall warning horn may be intermittently sounding — this is acceptable and expected</li>
  <li>Turns require added power to maintain altitude (the bank increases lift requirements)</li>
  <li>Any power reduction will result in a descent — there is no energy reserve</li>
</ul>
<div class="danger-callout">&#9888;&#65039; <strong>The hazard in slow flight:</strong> Cross-controlled rudder inputs in slow flight dramatically increase stall risk. All control inputs must be coordinated. This is the same condition that kills pilots on base-to-final turns.</div>
<h3>Recovery from Slow Flight</h3>
<p>Recovery is straightforward: apply full power, establish climb attitude, retract flaps in stages (check for positive climb before each retraction step). Do not allow altitude loss to exceed 100 ft during recovery.</p>
<h3>Stall Recognition</h3>
<p>The stall sequence in a PA-28-140:</p>
<ol>
  <li>Stall warning horn sounds at approximately 5–10 knots above stall</li>
  <li>Buffet may be felt through the airframe as airflow separates</li>
  <li>At the stall, nose pitches down (Piper Cherokees are generally docile stallers)</li>
  <li>Recovery: relax back pressure, add power, re-establish climb</li>
</ol>
<p>Power-off stalls simulate approach conditions. Power-on stalls simulate departure. Both are required for the Private Pilot ACS.</p>
</div>`
    },
    {
      id:'ch4s3', title:'Energy Management in the Pattern and Approach',
      content:`<div class="lesson-content">
<p>Every landing is an energy management problem. Too much energy (high and fast) leads to long landings, overruns, and bouncing. Too little energy (low and slow) leads to hard landings, short-field undershoot, and — at the worst moment — stall. The goal is arriving at the runway threshold with exactly the right energy state.</p>
<h3>Energy Analysis of the Traffic Pattern</h3>
<p>Trace energy states around a typical KJQF pattern (1,000 ft AGL, PA-28-140):</p>
<ul>
  <li><strong>Upwind climb:</strong> High potential energy input (climbing). Airspeed = Vy (73 KIAS). Building altitude bank.</li>
  <li><strong>Downwind at pattern altitude:</strong> Stable energy. Begin removing energy: reduce power, add first flap notch, establish gentle descent.</li>
  <li><strong>Key position (abeam numbers):</strong> Active energy extraction begins. Power 1,500–1,700 RPM, full flaps progressive, 300–400 fpm descent.</li>
  <li><strong>Base leg:</strong> Energy continues to decrease. Airspeed should be settling toward 75–80 KIAS. Altitude decreasing at a controlled rate.</li>
  <li><strong>Final approach:</strong> Stable energy state. 70–75 KIAS, 300 fpm descent, 3° glidepath. Adjust power to maintain glidepath, pitch to maintain airspeed.</li>
  <li><strong>Flare:</strong> Deliberate energy bleed — power to idle (or near idle), pitch increases, airspeed bleeds to Vso + a few knots, sink rate approaches zero.</li>
  <li><strong>Touchdown:</strong> Near-zero energy state. Main gear contact, nose gear settles, braking begins.</li>
</ul>
<h3>Energy Problems and Their Symptoms</h3>
<div class="fact-box"><span style="font-size:24px">&#9889;</span><div>
<p><strong>Too much energy (high and fast):</strong> Nose attitude high, airspeed high, descending too slowly or not at all. Symptoms: floating in flare, long landing, runway overrun. Solution: earlier power reduction, steeper approach, go around if needed.</p>
<p><strong>Too little energy (low and slow):</strong> Glidepath below desired, airspeed deteriorating, high sink rate developing. Symptoms: approaching short, high sink rate in flare. Solution: add power NOW — do not pitch up without adding power (this is how stalls happen on final).</p>
</div></div>
<h3>The Critical Rule: Airspeed with Pitch, Glidepath with Power</h3>
<p>On a stabilized approach:</p>
<ul>
  <li><strong>Pitch controls airspeed.</strong> If too fast → slightly higher pitch. If too slow → slightly lower pitch.</li>
  <li><strong>Power controls glidepath (altitude).</strong> If above glidepath → reduce power. If below glidepath → add power.</li>
</ul>
<p>This is the opposite of what feels natural to many students. The intuition is "I'm low, I'll pull up" — but pulling up without adding power sacrifices airspeed and invites a stall. The correct response to being low on final is to add power.</p>
<div class="danger-callout">&#9888;&#65039; <strong>The deadly combination:</strong> Low energy + high AoA (pulled back on the controls) = stall on final. If the aircraft is below glidepath and slow, power must come first. Pitch up without power at low altitude is a fatal mistake.</div>
<h3>Go-Around as Energy Restoration</h3>
<p>A go-around is essentially an energy restoration maneuver. Full power injects a large energy input; the pitch attitude is adjusted to convert that energy into altitude at the appropriate rate (Vx to clear obstacles, Vy for open departure). The flap retraction schedule returns the aircraft to a more aerodynamically efficient (lower drag) configuration to facilitate energy recovery.</p>
</div>`
    }
  ],
  quiz:[
    {id:'ch4q1', question:'The "back side of the power curve" refers to flight at:',
     options:['Cruise speed above Vno','Speeds below minimum power required (best glide speed) where more power is needed as speed decreases','Speeds above Va where structural limits apply','Any speed with flaps extended'],
     correct:1, explanation:'On the back side of the power curve, the power required to maintain altitude increases as airspeed decreases. This is counterintuitive — slowing down requires MORE power. Slow flight and approach-to-stall conditions are in this regime.'},
    {id:'ch4q2', question:'During approach, you notice you are below the desired glidepath. The correct initial action is:',
     options:['Raise the nose to increase climb angle','Add power while maintaining approach attitude','Reduce flap setting to improve glide','Lower the nose to increase airspeed'],
     correct:1, explanation:'Power controls glidepath on a stabilized approach. Adding power while maintaining pitch attitude will restore the glidepath. Raising the nose without adding power sacrifices airspeed and risks a stall — especially dangerous at low altitude.'},
    {id:'ch4q3', question:'On a stabilized final approach, which control primarily regulates airspeed?',
     options:['Throttle (power setting)','Rudder','Pitch (elevator)','Flap setting'],
     correct:2, explanation:'On a stabilized approach: pitch (elevator) controls airspeed; power (throttle) controls glidepath. This is counterintuitive to many students but is fundamental to consistent landings.'},
    {id:'ch4q4', question:'Vy on the PA-28-140 (approximately 73 KIAS) gives the:',
     options:['Best angle of climb — maximum altitude per horizontal distance','Best rate of climb — maximum altitude per unit of time','Maneuvering speed — safe for full control inputs','Maximum structural cruising speed'],
     correct:1, explanation:'Vy is best rate of climb — maximum altitude gain per unit of time. It is used for general en-route climbs. Vx (64 KIAS) is best angle of climb — maximum altitude per horizontal distance, used to clear obstacles.'},
    {id:'ch4q5', question:'An aircraft\'s total energy in flight consists of:',
     options:['Fuel state and gross weight','Kinetic energy (airspeed) and potential energy (altitude)','Thrust and drag balance','Engine power output only'],
     correct:1, explanation:'Total energy = kinetic energy (proportional to airspeed squared) + potential energy (proportional to altitude). Energy can be exchanged between these forms — trading altitude for airspeed and vice versa.'},
    {id:'ch4q6', question:'The stall warning horn on the PA-28-140 sounds at approximately:',
     options:['Exactly at the stall speed','5 mph above stall speed only','5–10 knots above stall speed — a warning, not the stall itself','When airspeed drops below 70 KIAS'],
     correct:2, explanation:'The stall warning device (horn or light) is required to provide warning at least 5 knots before the actual stall. It is a warning system, not a stall indicator — the actual stall follows if the condition is not corrected.'},
    {id:'ch4q7', question:'During slow flight, control effectiveness compared to cruise flight is:',
     options:['The same, since control deflection angles are unchanged','Enhanced — lower speed means less turbulence affecting control','Reduced — aerodynamic forces on control surfaces are lower, requiring larger inputs','Only the rudder is affected; aileron and elevator remain normal'],
     correct:2, explanation:'Control effectiveness is proportional to dynamic pressure (airspeed squared). At slow flight speeds, all controls are less effective and require larger deflections to achieve the same effect.'},
    {id:'ch4q8', question:'Va (maneuvering speed, 118 KIAS for PA-28-140) means that below this speed:',
     options:['Autopilot must be disengaged','Full control deflections are safe because the aircraft will stall before structural damage occurs','The aircraft cannot be turned more than 30° bank','Only partial flap extension is permitted'],
     correct:1, explanation:'Below Va, the aircraft will stall before structural limits are exceeded by full control inputs. Above Va, structural loads from abrupt full deflections can exceed design limits. Va decreases with weight — always check POH for actual weight.'},
    {id:'ch4q9', question:'You are on final at 500 ft AGL, slow, and below glidepath. The aircraft is in a high sink rate. You should:',
     options:['Pull back on the yoke to arrest the sink rate','Reduce power to minimize landing roll','Add full power immediately and maintain pitch attitude to restore glidepath','Extend flaps to full to increase lift'],
     correct:2, explanation:'Low, slow, high sink rate on final is a potentially fatal energy state. The ONLY correct response is to add power immediately. Pulling back without power increases AoA toward stall. This is a textbook go-around scenario.'},
    {id:'ch4q10', question:'Vno (127 KIAS on the PA-28-140) is significant because:',
     options:['It is the never-exceed speed','It is the top of the normal operating range — above this in turbulence, structural damage can occur','It is the best rate of climb speed','It is the maximum speed with flaps extended'],
     correct:1, explanation:'Vno is the maximum structural cruising speed (green arc top). Operations above Vno are limited to smooth air conditions. In turbulence above Vno, gust loads can exceed structural limits.'},
    {id:'ch4q11', question:'The flare during landing is primarily an energy management maneuver that:',
     options:['Increases airspeed for a smooth touchdown','Bleeds off excess airspeed and reduces sink rate to near zero for touchdown','Increases altitude for a softer landing','Allows the pilot to assess runway condition before touchdown'],
     correct:1, explanation:'The flare converts the last of the approach airspeed energy into a reduced sink rate. Power to idle removes the energy input; pitch-up attitude extracts remaining kinetic energy as lift until the aircraft settles onto the runway.'},
    {id:'ch4q12', question:'Power-on stalls simulate which flight condition?',
     options:['Landing flare at high approach speed','Steep descending turns','Departure climb — high pitch attitude at low airspeed shortly after takeoff','Cruise flight stall from turbulence'],
     correct:2, explanation:'Power-on stalls simulate the stall that can occur on initial departure climb — high power, high pitch attitude, low airspeed. They are often cross-controlled if the pilot does not apply right rudder to counteract P-factor, creating spin entry risk.'},
    {id:'ch4q13', question:'During a go-around, the correct energy restoration sequence is:',
     options:['Flaps first, then power, then pitch for Vy','Power full, establish pitch attitude for Vx/Vy, retract flaps in stages — never all at once at low speed','Power full, full flap retraction, then climb attitude','Reduce power briefly to allow acceleration before climbing'],
     correct:1, explanation:'Go-around sequence: full power first, then pitch for Vx (obstacle) or Vy (clear departure), then retract flaps in stages (25° first if from full flaps). Full flap retraction at low speed and altitude can cause a significant sink.'},
    {id:'ch4q14', question:'An aircraft that is "floating" during the landing flare is experiencing:',
     options:['Too little kinetic energy — approaching the stall','Excess kinetic energy that must be bled off before touchdown — the aircraft is too fast or the flare was initiated too high','A normal part of all landings in a headwind','A mechanical issue with the flaps'],
     correct:1, explanation:'Float is excess energy — the aircraft arrived at the flare point with too much airspeed and/or too high. The aircraft continues flying above the runway as it bleeds off surplus energy. Excessive float eats up runway.'},
    {id:'ch4q15', question:'The clearing turn procedure before beginning stall practice is performed to:',
     options:['Check magneto operation before reducing power','Verify the local altimeter setting','Visually clear the area for traffic — stall practice involves altitude loss and reduced aircraft performance','Warm up the oil before throttle reduction'],
     correct:2, explanation:'Before any maneuver that involves altitude loss, reduced airspeed, or uncommanded flight path changes (stalls, slow flight, steep turns), clearing turns must be made to visually check the surrounding area for traffic and obstacles.'}
  ]
};
MODULES.push(m_ch4);
"""

with open('C:/claude code/Airplane Flying Handbook/phase2_buffer.js', 'a', encoding='utf-8') as f:
    f.write(ch4)
print(f"Ch4 written: {len(ch4)} chars")
