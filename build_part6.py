part6 = """
// ── Additional SVG: crosswind component calculator ───────────────
DIAGRAMS.crosswindCalc = `<svg viewBox="0 0 380 280" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:380px;font-family:Space Mono,monospace">
  <defs>
    <radialGradient id="cxbg" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#EFF6FF"/>
      <stop offset="100%" stop-color="#DBEAFE"/>
    </radialGradient>
  </defs>
  <!-- Background -->
  <rect width="380" height="280" fill="#F8FAFF" rx="12"/>
  <!-- Title -->
  <text x="190" y="22" text-anchor="middle" fill="#0C1B33" font-size="13" font-weight="bold" font-family="Nunito,sans-serif">Crosswind Component Calculator</text>
  <!-- Wind rose circle -->
  <circle cx="130" cy="150" r="95" fill="url(#cxbg)" stroke="#93C5FD" stroke-width="1.5"/>
  <!-- Angle arcs (10-deg intervals) -->
  <circle cx="130" cy="150" r="76" fill="none" stroke="#BFDBFE" stroke-width="0.75" stroke-dasharray="4 4"/>
  <circle cx="130" cy="150" r="57" fill="none" stroke="#BFDBFE" stroke-width="0.75" stroke-dasharray="4 4"/>
  <circle cx="130" cy="150" r="38" fill="none" stroke="#BFDBFE" stroke-width="0.75" stroke-dasharray="4 4"/>
  <!-- Runway centerline (vertical) -->
  <line x1="130" y1="55" x2="130" y2="245" stroke="#1D4ED8" stroke-width="2.5" stroke-dasharray="8 4"/>
  <!-- 0 deg label -->
  <text x="130" y="48" text-anchor="middle" fill="#1D4ED8" font-size="10">0°</text>
  <!-- Angle lines at 10,20,30,45,60 deg from runway -->
  <!-- 10 deg -->
  <line x1="130" y1="150" x2="113" y2="57" stroke="#CBD5E1" stroke-width="1"/>
  <text x="106" y="54" text-anchor="middle" fill="#94A3B8" font-size="9">10°</text>
  <!-- 20 deg -->
  <line x1="130" y1="150" x2="97" y2="61" stroke="#CBD5E1" stroke-width="1"/>
  <text x="88" y="58" text-anchor="middle" fill="#94A3B8" font-size="9">20°</text>
  <!-- 30 deg -->
  <line x1="130" y1="150" x2="82" y2="68" stroke="#CBD5E1" stroke-width="1"/>
  <text x="71" y="65" text-anchor="middle" fill="#94A3B8" font-size="9">30°</text>
  <!-- 45 deg -->
  <line x1="130" y1="150" x2="63" y2="83" stroke="#F59E0B" stroke-width="1.5"/>
  <text x="52" y="80" text-anchor="middle" fill="#B45309" font-size="9">45°</text>
  <!-- 60 deg -->
  <line x1="130" y1="150" x2="53" y2="105" stroke="#EF4444" stroke-width="1.5"/>
  <text x="40" y="102" text-anchor="middle" fill="#991B1B" font-size="9">60°</text>
  <!-- Wind vector example (30 deg, 15 kts) -->
  <line x1="130" y1="150" x2="82" y2="68" stroke="#EA580C" stroke-width="2.5" marker-end="url(#arrowCX)"/>
  <defs>
    <marker id="arrowCX" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
      <polygon points="0 0, 7 3.5, 0 7" fill="#EA580C"/>
    </marker>
  </defs>
  <!-- Component projections -->
  <!-- Headwind component (vertical projection) -->
  <line x1="82" y1="68" x2="82" y2="150" stroke="#10B981" stroke-width="1.5" stroke-dasharray="5 3"/>
  <!-- Crosswind component (horizontal projection) -->
  <line x1="82" y1="150" x2="130" y2="150" stroke="#F43F5E" stroke-width="1.5" stroke-dasharray="5 3"/>
  <!-- Labels -->
  <text x="61" y="112" fill="#10B981" font-size="10" font-weight="bold">Head</text>
  <text x="61" y="122" fill="#10B981" font-size="10" font-weight="bold">wind</text>
  <text x="100" y="163" fill="#F43F5E" font-size="10" font-weight="bold">Crosswind</text>
  <!-- Right panel: formula -->
  <rect x="245" y="40" width="120" height="200" fill="white" rx="12" stroke="#E2E8F0" stroke-width="1.5"/>
  <text x="305" y="62" text-anchor="middle" fill="#0C1B33" font-size="11" font-weight="bold" font-family="Nunito,sans-serif">Formulas</text>
  <text x="255" y="82" fill="#64748B" font-size="9">Wind: 15 kts @ 30°</text>
  <line x1="252" y1="88" x2="358" y2="88" stroke="#E2E8F0" stroke-width="1"/>
  <text x="255" y="104" fill="#334155" font-size="9">Crosswind =</text>
  <text x="255" y="116" fill="#F43F5E" font-size="10" font-weight="bold">W × sin(angle)</text>
  <text x="255" y="130" fill="#64748B" font-size="9">15 × sin(30°)</text>
  <text x="255" y="142" fill="#0C1B33" font-size="10" font-weight="bold">= 7.5 kts</text>
  <line x1="252" y1="150" x2="358" y2="150" stroke="#E2E8F0" stroke-width="1"/>
  <text x="255" y="166" fill="#334155" font-size="9">Headwind =</text>
  <text x="255" y="178" fill="#10B981" font-size="10" font-weight="bold">W × cos(angle)</text>
  <text x="255" y="192" fill="#64748B" font-size="9">15 × cos(30°)</text>
  <text x="255" y="204" fill="#0C1B33" font-size="10" font-weight="bold">= 13.0 kts</text>
  <line x1="252" y1="212" x2="358" y2="212" stroke="#E2E8F0" stroke-width="1"/>
  <text x="305" y="228" text-anchor="middle" fill="#B45309" font-size="9" font-weight="bold">PA-28-140 limit:</text>
  <text x="305" y="240" text-anchor="middle" fill="#DC2626" font-size="11" font-weight="bold">17 kts demo</text>
</svg>`;

// ── Ch 9: Approaches and Landings ──────────────────────────────
const m_ch9 = {
  id:'ch9', act:1, title:'Approaches & Landings',
  subtitle:'Normal, crosswind, short-field, soft-field, and go-arounds',
  icon:'🛬', color:'#7C3AED', bgColor:'#EDE9FE',
  prerequisites:['ch8'], xpReward:180, estimatedMin:50,
  faaRef:'FAA-H-8083-3C Ch 9',
  sections:[
    {
      id:'ch9s1', title:'Normal Approach & Landing',
      content:`<div class="lesson-content">
<p>The normal approach and landing establishes the baseline technique from which all variations derive. Consistent execution requires precise energy management — controlling both airspeed and glidepath simultaneously.</p>
<h3>Approach Speeds (PA-28-140)</h3>
<p>Always verify current values in your specific aircraft's POH. These are typical values:</p>
<ul>
  <li><strong>Vso (stall speed, full flaps):</strong> ~49 KIAS</li>
  <li><strong>Normal approach speed:</strong> 1.3 × Vso ≈ <span class="data-tag">70–75 KIAS</span></li>
  <li><strong>Over-the-fence / short final:</strong> ~70 KIAS with flaps</li>
  <li><strong>Threshold crossing:</strong> 65–70 KIAS</li>
</ul>
<div class="callout">📊 <strong>The 1.3 × Vso rule:</strong> Approach at 1.3 times stall speed in landing configuration provides adequate margin for gusts, shear, and pilot technique. At 70 KIAS you have 21 knots above stall — but 10 knots of unexpected shear cuts that margin nearly in half.</div>
<h3>Flap Usage</h3>
<p>Full flaps (40° on PA-28-140) reduce stall speed and steepen the approach angle — helpful for clearing obstacles and landing in shorter distances. First notch (10°) primarily adds drag. Second notch (25°) adds significant lift and drag. Full (40°) maximizes both.</p>
<p>Once below the maximum flap extension speed (Vfe), lower flaps in stages. PA-28-140 Vfe is typically <span class="data-tag">103 KIAS</span> for partial and <span class="data-tag">103 KIAS</span> for full — verify in your POH.</p>
<h3>The Flare and Touchdown</h3>
<p>The flare is a gradual pitch-up from approach attitude to landing attitude, initiated approximately 10–20 ft above the runway. Its purpose:</p>
<ul>
  <li>Reduce descent rate to near zero</li>
  <li>Bleed off excess airspeed</li>
  <li>Establish landing attitude (nose slightly high)</li>
</ul>
<p>The PA-28-140 is a low-wing tricycle gear aircraft. Touchdown should be on the main gear first (slightly nose-high attitude), then nose gear settles. Avoid: (1) flaring too high — ballooning, then dropping in hard; (2) not flaring enough — flat touchdown with excess sink rate.</p>
<div class="fact-box"><span style="font-size:24px">🛬</span><div><strong>After touchdown:</strong> Hold back pressure to keep weight off nose gear during rollout, especially on rough surfaces. Apply brakes smoothly and progressively. Avoid riding brakes — they overheat quickly.</div></div>
<h3>Go-Around Decision</h3>
<p>Execute a go-around whenever the approach is not stabilized by 500 ft AGL, when a hazard appears on the runway, or when you are uncertain about the outcome. Apply full power immediately, establish Vx or Vy pitch attitude, retract flaps in stages (check POH for sequence — some aircraft lose altitude if flaps retracted all at once from full), then climb out.</p>
<div class="warn-callout">⚡ <strong>Go-around with full flaps (40°):</strong> On PA-28-140, retract to 25° first, accelerate, then to 10°, then retract fully after a positive climb is established and clear of obstacles. Full retraction at low airspeed and altitude can cause significant sink.</div>
</div>`
    },
    {
      id:'ch9s2', title:'Crosswind Approach & Landing',
      content:`<div class="lesson-content">
<p>Crosswind landings are the single most common source of runway excursion accidents. Proper technique — consistently executed — is a foundational skill required for the Private Pilot ACS.</p>
<h3>Crosswind Component Calculation</h3>
<p>The crosswind component (XWC) is the wind perpendicular to the runway:</p>
<p style="text-align:center;font-family:'Space Mono',monospace;font-size:15px;padding:8px;background:#F1F5F9;border-radius:8px">XWC = Wind Speed × sin(angle between wind and runway)</p>
<div class="diagram-container">
  <div class="diagram-header">📐 Crosswind Component Calculator</div>
  <div style="padding:16px">${DIAGRAMS.crosswindCalc}</div>
</div>
<p><strong>Example:</strong> Wind reported 080° at 15 knots, landing Runway 05 (050°). Angle = 080 − 050 = 30°. XWC = 15 × sin(30°) = 15 × 0.5 = <strong>7.5 knots</strong>.</p>
<p>PA-28-140 demonstrated crosswind component: <span class="data-tag">17 knots</span> (check your specific POH). This is demonstrated, not limiting — but it's the aircraft's verified capability.</p>
<h3>Crab Method</h3>
<p>Establish a crab angle (nose pointed into wind) on final to track straight. Just before touchdown, apply rudder to align with runway and simultaneously lower the upwind wing slightly. This is the preferred method for most aircraft because it maintains coordinated flight throughout the approach.</p>
<h3>Wing-Low (Slip) Method</h3>
<p>Lower the upwind wing using aileron to establish a slip. The upwind main gear touches first. Apply sufficient upwind aileron to prevent drift. Hold rudder to maintain runway alignment throughout — this creates a forward slip with the fuselage aligned with the runway. Some pilots maintain this from the beginning of final; others use crab and transition to wing-low on short final.</p>
<h3>Touchdown</h3>
<p>The upwind main gear should touch first, followed immediately by the downwind main gear, then the nose gear. Avoid letting the aircraft settle with drift (side load on gear). Continue applying upwind aileron throughout rollout — as airspeed decreases, aileron effectiveness decreases but you need more to counteract the wind's tendency to lift the upwind wing.</p>
<div class="danger-callout">⚠️ <strong>After touchdown in crosswind:</strong> Continue full upwind aileron — the wind can flip a light aircraft if aileron is released. Many runway excursion accidents happen 3–5 seconds after touchdown when the pilot relaxes control inputs.</div>
</div>`
    },
    {
      id:'ch9s3', title:'Short-Field Approach & Landing',
      content:`<div class="lesson-content">
<p>Short-field technique maximizes landing performance to land in the shortest possible distance. It is required for the Private Pilot ACS and essential for operations into smaller grass strips and mountain airports.</p>
<h3>Obstacle Clearance vs. Landing Roll</h3>
<p>Two distinct components: (1) clearing the obstacle (50-foot obstacle is the FAA standard) and (2) stopping after touchdown. PA-28-140 performance numbers are in your POH — always calculate for your actual weight, density altitude, and surface condition.</p>
<h3>Approach Speed</h3>
<p>Use the POH-specified short-field approach speed — this is typically <span class="data-tag">Vso × 1.3</span> or a lower speed designated in the POH for short-field operations. For PA-28-140: approximately <span class="data-tag">63–65 KIAS</span> over the threshold (verify POH).</p>
<p>Key point: a lower approach speed reduces float and landing roll, but a lower speed also reduces your stall margin and your ability to recover from shear or gusts.</p>
<h3>Technique</h3>
<ul>
  <li>Full flaps (40°)</li>
  <li>Steeper-than-normal approach angle — target obstacle clearance precisely</li>
  <li>Maintain POH approach speed — stable, not rushing</li>
  <li>Aim point: runway threshold (not normal 1,000-ft markers)</li>
  <li>Firm touchdown — don't float; a prolonged flare costs distance</li>
  <li>Apply maximum braking immediately after touchdown (firm back pressure on yoke first)</li>
</ul>
<div class="fact-box"><span style="font-size:24px">📏</span><div><strong>Factors that increase landing distance:</strong> Higher weight (+4% per 100 lb), higher density altitude, wet/soft surface (+15–30%), downhill slope, tailwind (+10% per 2 knots), excess approach speed (an extra 5 knots adds ~25% to landing roll), floating flare.</div></div>
<h3>ACS Standard</h3>
<p>Private Pilot ACS: Touch down within <strong>200 feet beyond</strong> the specified point and within the first third of the runway. No ballooning or bouncing that requires excessive correction. Maintain ±5 knots of target speed on final.</p>
</div>`
    },
    {
      id:'ch9s4', title:'Soft-Field Approach & Landing',
      content:`<div class="lesson-content">
<p>Soft-field technique is used on grass, gravel, mud, snow, or any surface where the main wheels could dig in and cause the aircraft to nose over. The goal is to transfer weight to the wings as long as possible during the landing roll.</p>
<h3>Why Different Technique?</h3>
<p>On a paved runway, all three gear touch, you brake, and stop. On soft ground, the main gear can decelerate suddenly if they sink — momentum carries the rest of the aircraft forward, rotating it over the nose gear. This is a classic accident scenario on wet grass strips.</p>
<h3>Approach</h3>
<p>Normal approach with full flaps. Normal approach speed — do not use lower speeds than normal. A high sink rate on soft surface touchdown is worse than a normal touchdown with some float.</p>
<h3>Touchdown Technique</h3>
<ul>
  <li>Touch down at the lowest possible airspeed in a nose-high attitude</li>
  <li>As main gear touch, immediately apply back pressure — hold the nose gear off the ground</li>
  <li>Add a small amount of power to help keep the nose up and maintain momentum</li>
  <li>As the aircraft decelerates, let the nose gear settle gently — do not let it drop</li>
  <li>Once stopped, avoid braking on soft surfaces — nose-over risk if front wheel digs in</li>
</ul>
<div class="callout">💡 <strong>Key mental image:</strong> On soft-field landing, you're trying to "fly" the nose gear onto the surface rather than let it drop. You want weight on the main gear through the entire rollout, transferred to the nose gear last.</div>
<h3>Rolling on Soft Surface</h3>
<p>Keep the aircraft moving — don't come to a complete stop on soft ground unless necessary (you may not be able to get moving again). Taxi on firm portions of the surface where possible. If the surface is very soft, full back pressure and some power during taxi prevents nose-overs.</p>
<h3>ACS Standard</h3>
<p>Private Pilot ACS: Touch down in the first third of the runway, in a nose-high attitude, at or below the main gear stall speed. Nose gear should not touch before adequate deceleration has occurred. No bouncing or ballooning.</p>
</div>`
    },
    {
      id:'ch9s5', title:'Bounced Landings, Ballooning & Go-Arounds',
      content:`<div class="lesson-content">
<p>Every pilot bounces a landing eventually. What matters is the recognition and correct recovery — not the bounce itself. The wrong response to a bad landing causes more accidents than the original mistake.</p>
<h3>Ballooning</h3>
<p>Ballooning occurs when the flare is too aggressive — nose pitches up sharply, aircraft climbs above the runway instead of settling. Causes:</p>
<ul>
  <li>Excessive back pressure rate during flare</li>
  <li>Unexpected updraft or gust on short final</li>
  <li>Approaching too fast, then flaring normally</li>
</ul>
<p><strong>Recovery:</strong></p>
<ul>
  <li><strong>Small balloon (1–3 ft):</strong> Hold attitude, let aircraft settle, continue landing</li>
  <li><strong>Moderate balloon (4–10 ft):</strong> Add power, fly off and go around — do NOT push the nose down from a ballooned attitude with excess height</li>
  <li><strong>Large balloon (&gt;10 ft):</strong> Go around immediately — full power, pitch for Vx/Vy, normal go-around procedure</li>
</ul>
<div class="danger-callout">⚠️ <strong>The wrong response to ballooning:</strong> Pushing the nose down from a high balloon with residual flare momentum can cause the nose gear to strike first — structural damage, possible nose-over. When in doubt, GO AROUND.</div>
<h3>Bounced Landing</h3>
<p>A bounce occurs when the aircraft touches down with too much sink rate — it springs back into the air due to gear compression rebound. Three factors determine what happens next:</p>
<ol>
  <li><strong>Altitude of bounce:</strong> How high did it go?</li>
  <li><strong>Airspeed:</strong> Is there enough to fly safely?</li>
  <li><strong>Landing or remaining runway:</strong> Is there enough to land again?</li>
</ol>
<p><strong>Recovery for small bounce (1–2 ft, adequate airspeed):</strong> Hold landing attitude, let aircraft settle, continue. Don't add back pressure — you're already in landing attitude.</p>
<p><strong>Recovery for moderate/large bounce:</strong> Go around. Apply full power, establish climb attitude. <strong>Do NOT attempt to force the aircraft onto the runway with nose-down input</strong> — the next bounce will be worse.</p>
<h3>The Go-Around Procedure</h3>
<ol>
  <li><strong>Power:</strong> Full throttle immediately — announce "Going around"</li>
  <li><strong>Attitude:</strong> Pitch for Vx (obstacle) or Vy (clear) climb attitude</li>
  <li><strong>Flaps:</strong> Retract to first notch; confirm positive climb before further retraction</li>
  <li><strong>Trim:</strong> Retrim for climb</li>
  <li><strong>Navigate:</strong> Fly runway heading, then crosswind turn, rejoin pattern</li>
</ol>
<div class="fact-box"><span style="font-size:24px">🔄</span><div><strong>Go-arounds are a sign of good judgment, not failure.</strong> Every professional pilot executes go-arounds routinely. A student who executes a go-around from an unstabilized approach has demonstrated exactly the risk management the ACS is evaluating.</div></div>
<h3>Porpoising</h3>
<p>Porpoising is a series of increasingly severe bounces caused by the pilot trying to force the aircraft onto the runway on each rebound. It typically ends with structural damage or a runway departure. <strong>The only correct response to porpoising is an immediate go-around.</strong></p>
</div>`
    }
  ],
  quiz:[
    {id:'ch9q1', question:'The normal approach speed for the PA-28-140 is derived from:',
     options:['Vne × 0.5','1.3 × Vso (stall speed in landing configuration)','Vx + 10 knots','The cruise speed minus 30 knots'],
     correct:1, explanation:'Normal approach speed is 1.3 times the stall speed in landing configuration (Vso). For the PA-28-140 with Vso around 49 KIAS, this gives approximately 65–70 KIAS.'},
    {id:'ch9q2', question:'The primary purpose of the landing flare is to:',
     options:['Increase airspeed before touchdown','Reduce descent rate and establish landing attitude','Clear obstacles at the runway threshold','Maximize crosswind correction'],
     correct:1, explanation:'The flare reduces the descent rate to near zero and establishes the nose-slightly-high landing attitude for main gear touchdown. It also bleeds off excess airspeed.'},
    {id:'ch9q3', question:'Wind is reported 090° at 18 knots. You are landing Runway 06 (060°). The crosswind component is approximately:',
     options:['9 knots','12 knots','15 knots','18 knots'],
     correct:0, explanation:'Angle between wind (090°) and runway (060°) = 30°. Crosswind = 18 × sin(30°) = 18 × 0.5 = 9 knots.'},
    {id:'ch9q4', question:'In the crab method for crosswind landing, the crab angle is removed by:',
     options:['Applying back pressure just before touchdown','Applying rudder to align with runway just before touchdown, with simultaneous upwind aileron','Reducing power on short final','Increasing approach speed by 5 knots'],
     correct:1, explanation:'In the crab method, you maintain the crab (nose into wind) until just before touchdown, then apply rudder to align the fuselage with the runway while simultaneously lowering the upwind wing.'},
    {id:'ch9q5', question:'After a crosswind touchdown, aileron input should be:',
     options:['Neutralized to prevent damage to the control surfaces','Maintained and increased (upwind aileron) throughout the rollout','Reversed to bank into the wind after touchdown','Reduced gradually as the aircraft slows'],
     correct:1, explanation:'Full upwind aileron must be maintained and increased throughout the rollout. As airspeed decreases, aileron effectiveness decreases but wind can still lift the upwind wing. Many excursions happen when pilots relax control inputs after touchdown.'},
    {id:'ch9q6', question:'Short-field approach speed compared to normal approach speed is:',
     options:['Higher, to carry more energy over the obstacle','The same, as approach speed is always 1.3 Vso','Lower — minimum safe speed to reduce float and landing roll','Variable based only on obstacle height'],
     correct:2, explanation:'Short-field technique uses a lower approach speed (per POH, often 1.3 Vso or a specified lower figure) to minimize float and landing roll. The trade-off is reduced stall margin.'},
    {id:'ch9q7', question:'The Private Pilot ACS standard for a short-field landing requires touchdown:',
     options:['At or before the runway threshold','Within 200 feet beyond the specified point','Within 500 feet of the runway end','Before the halfway point of the runway'],
     correct:1, explanation:'ACS standard for short-field landing: touch down within 200 feet beyond the specified point (often the threshold), in the first third of the runway, with ±5 knots of target speed.'},
    {id:'ch9q8', question:'The primary goal of soft-field landing technique is to:',
     options:['Land at the highest possible speed','Transfer weight to the wings as long as possible during rollout, keeping the nose gear up','Stop as quickly as possible using maximum braking','Avoid using flaps to maintain lift'],
     correct:1, explanation:'On soft surfaces, the main gear can dig in and cause a nose-over. Keeping back pressure and weight on the main gear (wings supporting the load) prevents this. Let the nose gear settle gently last.'},
    {id:'ch9q9', question:'A small amount of power may be used during a soft-field landing rollout to:',
     options:['Increase speed for the next takeoff','Increase stopping distance to avoid over-run','Help maintain momentum and keep the nose gear off the ground longer','Test the carburetor heat before shutdown'],
     correct:2, explanation:'A touch of power during soft-field rollout helps maintain momentum (preventing the aircraft from sinking into soft ground) and keeps the propeller blast over the tail, helping hold the nose up.'},
    {id:'ch9q10', question:'You balloon to about 8 feet during the flare. The correct action is:',
     options:['Push the nose down to get back to runway level quickly','Apply partial power, fly off the balloon, and execute a go-around','Hold the flare attitude and let the aircraft settle from 8 feet','Increase flap setting to increase descent rate'],
     correct:1, explanation:'A moderate balloon (4–10 ft) is best handled by adding power and flying the aircraft off the balloon into a go-around. Pushing the nose down from height can cause the nose gear to strike first, risking structural damage.'},
    {id:'ch9q11', question:'Porpoising during landing (series of increasingly severe bounces) should be corrected by:',
     options:['Adding back pressure on each bounce to flatten the landing','Adding power on each bounce to cushion the impact','Immediate go-around — full power, climb attitude','Applying brakes to stop the oscillation'],
     correct:2, explanation:'Porpoising is a progressive situation that typically worsens with each attempt to force the aircraft onto the runway. The only correct response is an immediate go-around before the situation becomes unrecoverable.'},
    {id:'ch9q12', question:'During go-around with full flaps (40°) on the PA-28-140, the first step after applying full power is to:',
     options:['Retract all flaps immediately','Retract flaps to 25°, confirm positive climb, then continue retracting in stages','Retract gear before flaps','Retrim for cruise before retracting flaps'],
     correct:1, explanation:'On PA-28-140, retracting full flaps to full-up all at once at low speed can cause significant sink. Retract to 25° first, establish positive climb, then retract to 10°, then fully retract after clearing obstacles.'},
    {id:'ch9q13', question:'Which factor has the MOST significant effect on increasing landing roll distance?',
     options:['Landing 5 knots fast','A 2-knot tailwind','A wet (slippery) runway','Landing at higher density altitude'],
     correct:0, explanation:'Excess approach speed has a squared effect on kinetic energy — landing 5 knots fast adds approximately 15–25% to landing roll. The chart: every 5-knot excess roughly adds 10–15% or more to stopping distance. All others listed are significant but landing fast is often the #1 contributor.'},
    {id:'ch9q14', question:'A stabilized approach requires which of the following by 500 ft AGL?',
     options:['Correct airspeed only','Correct airspeed, on glidepath, on centerline, correct configuration, normal descent rate — all criteria','Glidepath and configuration, not necessarily speed','Airspeed and configuration but glidepath is managed through the flare'],
     correct:1, explanation:'All stabilized approach criteria must be met by 500 ft AGL (VFR): airspeed within ±5 knots, on glidepath, on centerline, correct configuration, descent rate below 1,000 fpm. Missing ANY criterion should trigger a go-around.'},
    {id:'ch9q15', question:'The demonstrated crosswind component for the PA-28-140 is approximately:',
     options:['10 knots','12 knots','17 knots','25 knots'],
     correct:2, explanation:'The PA-28-140 demonstrated crosswind component is typically 17 knots (verify in your specific POH). This is the manufacturer-demonstrated value, not a hard limit, but represents the validated capability of the aircraft.'},
    {id:'ch9q16', question:'What is the primary cause of runway excursion accidents in crosswind landings?',
     options:['Excessive approach speed','Loss of directional control during the landing rollout','Landing too far down the runway','Going around too late'],
     correct:1, explanation:'Most crosswind-related runway excursions occur during the rollout when pilots relax control inputs or fail to maintain sufficient upwind aileron and rudder as the aircraft decelerates and control effectiveness decreases.'},
    {id:'ch9q17', question:'Compared to a paved runway, landing on a short grass strip primarily requires you to:',
     options:['Increase approach speed by 10 knots','Use a lower approach speed only','Add planning for soft-field technique plus longer ground roll due to surface friction','Plan for a shorter ground roll due to grass deceleration'],
     correct:2, explanation:'Grass strips require soft-field technique (protect nose gear from nose-over) AND factoring in that soft/rough surface friction can INCREASE ground roll and bog the aircraft if it slows too much. Short + soft = combined challenge.'},
    {id:'ch9q18', question:'A headwind of 15 knots compared to a calm day will:',
     options:['Increase approach airspeed required','Reduce approach airspeed needed but ground speed on final is also lower','Reduce ground speed on final but approach airspeed (IAS) remains the same','Have no effect on the landing'],
     correct:2, explanation:'Airspeed (IAS) requirements stay the same — you still fly 1.3 Vso. But groundspeed on final is much lower with a headwind, so the visual picture differs. Headwind reduces landing distance significantly.'},
    {id:'ch9q19', question:'You are on short final and the runway has an aircraft still on it. You should:',
     options:['Land on the parallel taxiway','Slow to minimum airspeed and wait','Execute an immediate go-around','Land past the obstacle and use hard braking'],
     correct:2, explanation:'Any obstruction on the runway is an immediate go-around condition. Do not attempt to land past or around it. Apply full power, climb out, and reenter the pattern after the runway is clear.'},
    {id:'ch9q20', question:'During a crosswind landing, the UPWIND main gear should touch first because:',
     options:['It protects the nose gear from side loads','It plants the upwind gear to prevent drift and side-load on the gear structure','It reduces the required braking distance','It creates better visibility of the runway edge'],
     correct:1, explanation:'Touching the upwind gear first means the aircraft is in a slight bank into the wind. When the gear touches, it prevents any remaining drift before the downwind gear and nose gear follow. This minimizes side loads on the landing gear structure.'},
    {id:'ch9q21', question:'After landing on a very soft field (mud), you should:',
     options:['Stop immediately and set the parking brake','Keep moving — coming to a complete stop may make it impossible to get moving again','Apply full brakes to stop quickly before sinking','Reduce power to idle immediately after touchdown'],
     correct:1, explanation:'On soft surfaces, keep moving. A stopped aircraft can sink into mud or soft ground, making it very difficult or impossible to taxi out without risk of nose-over or getting stuck.'},
    {id:'ch9q22', question:'The "float" in landing refers to:',
     options:['The aircraft drifting left or right due to crosswind','The aircraft remaining airborne above the runway after the flare, using up runway','A technique for landing on water','The bounce after main gear touchdown'],
     correct:1, explanation:'Float is the distance/time the aircraft remains airborne above the runway in the flare as it bleeds off excess airspeed. Excess approach speed dramatically increases float, eating up available runway.'},
    {id:'ch9q23', question:'Which statement about go-arounds is correct?',
     options:['They should only be executed if the runway is obstructed','They represent a failure of the approach and should be minimized','They are routine and demonstrate good risk management; execute whenever approach is unstabilized','They require ATC clearance at all airports'],
     correct:2, explanation:'Go-arounds are a normal, expected, professional procedure. They should be executed freely when any approach criterion is not met, when runway is not clear, or when you have any doubt. ACS evaluators reward appropriate go-around decisions.'},
    {id:'ch9q24', question:'A tailwind landing (landing with the wind behind you) affects landing performance by:',
     options:['Reducing approach airspeed required','Increasing groundspeed at touchdown and substantially increasing landing roll','Having no effect if airspeed is maintained correctly','Reducing float during the flare'],
     correct:1, explanation:'A tailwind increases groundspeed at touchdown even while IAS is correct. Landing distance increases approximately 10% per 2 knots of tailwind. A 10-knot tailwind can double ground roll distance.'},
    {id:'ch9q25', question:'You are on base leg when you realize you are too high to make the runway with full flaps. You should:',
     options:['Extend the base leg and add more flaps','Perform a forward slip to increase descent rate while maintaining approach speed','Push the nose down steeply to lose altitude','Plan to land long and use extra braking'],
     correct:1, explanation:'A forward slip dramatically increases descent rate without increasing airspeed — it\'s the correct tool when high on base or final with obstacles or insufficient remaining runway. Pushing the nose down would build excess airspeed. Landing long risks overrun.'}
  ]
};
MODULES.push(m_ch9);
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'a', encoding='utf-8') as f:
    f.write(part6)
print(f"Part 6 written: {len(part6)} chars")
