part5 = """
// ── Ch 8: Airport Traffic Patterns ──────────────────────────────
const m_ch8 = {
  id:'ch8', act:1, title:'Airport Traffic Patterns',
  subtitle:'Entry, legs, and flow at non-towered airports',
  icon:'🏁', color:'#16A34A', bgColor:'#DCFCE7',
  prerequisites:['ch3'], xpReward:120, estimatedMin:30,
  faaRef:'FAA-H-8083-3C Ch 8',
  sections:[
    {
      id:'ch8s1', title:'Traffic Pattern Structure',
      content:`<div class="lesson-content">
<p>The standard traffic pattern is a rectangular course flown around a runway. It provides organized flow, predictable spacing, and a stable platform for the approach and landing sequence.</p>
<div class="callout">📐 <strong>Standard pattern altitude:</strong> 1,000 ft AGL for propeller-driven aircraft. Some airports use 800 ft or 1,500 ft — always check the Chart Supplement (formerly A/FD).</div>
<h3>The Six Legs</h3>
<p><strong>1. Upwind</strong> — After takeoff, fly runway heading. Climb to pattern altitude (or at least 400 ft AGL before any turn). At KJQF the upwind leg takes you northeast on Runway 23 departure.</p>
<p><strong>2. Crosswind</strong> — 90° turn at or near pattern altitude. Fly perpendicular to the runway, typically 1/4 to 1/2 mile out. Watch for departing aircraft.</p>
<p><strong>3. Downwind</strong> — Parallel to the runway, opposite direction. Fly abeam the runway at pattern altitude. Typically 1/2 mile to 1 mile from the runway centerline. Power reduction and pre-landing checklist happen here.</p>
<p><strong>4. Base</strong> — 90° turn, perpendicular to runway. Begin descent. The base-to-final turn is the most accident-prone position — high LOC risk from low, slow, distracted turning flight.</p>
<p><strong>5. Final</strong> — Aligned with runway centerline. Stabilize approach (speed, configuration, glidepath). Go-around decision point.</p>
<p><strong>6. Upwind (Go-around)</strong> — If a go-around is executed from final, rejoin the pattern on the upwind leg.</p>
<div class="diagram-container">
  <div class="diagram-header">🏁 Standard Left-Hand Traffic Pattern</div>
  <div style="padding:16px">${DIAGRAMS.trafficPattern}</div>
</div>
<h3>Left vs. Right Patterns</h3>
<p>Left-hand traffic is standard in the US. Right-hand traffic is published in the Chart Supplement when terrain, obstacles, noise-sensitive areas, or adjacent airports require it. At non-towered airports, the traffic pattern direction is established by markings (segmented circle), the Chart Supplement, and CTAF communications.</p>
<div class="fact-box"><span style="font-size:24px">🔄</span><div><strong>Segmented circle:</strong> The L-shaped traffic pattern indicators around the segmented circle show the direction of turns for each runway. The base of the "L" is parallel to the runway in use, and the top points in the direction of the turn.</div></div>
<h3>Key Position Abeam the Numbers</h3>
<p>On downwind, when you are directly abeam (beside) the runway touchdown zone numbers, that is the "key position." At this point:</p>
<ul>
  <li>Reduce power (PA-28-140: 1,500–1,700 RPM)</li>
  <li>Lower first notch of flaps if appropriate</li>
  <li>Establish descent</li>
  <li>Begin timing for base leg turn (typically 30 seconds to 1 minute depending on wind)</li>
</ul>
</div>`
    },
    {
      id:'ch8s2', title:'Non-Towered Airport Operations',
      content:`<div class="lesson-content">
<p>At non-towered airports like KJQF, pilots self-announce and self-sequence. There is no ATC to provide separation — every pilot is responsible for see-and-avoid and proper communication.</p>
<h3>CTAF Communications</h3>
<p>The Common Traffic Advisory Frequency (CTAF) is used for all traffic advisories. At airports with an FSS, UNICOM, or MULTICOM, the CTAF varies — check the sectional or Chart Supplement. KJQF CTAF is <span class="data-tag">122.8 MHz</span>.</p>
<div class="callout">📻 <strong>Standard calls at non-towered airport:</strong><br>
• 10 miles out: "KJQF traffic, Piper Cherokee, 10 miles [direction], inbound landing runway XX, KJQF"<br>
• Entering downwind: "KJQF traffic, Cherokee [N-number], entering left downwind runway XX, KJQF"<br>
• Turning base: "KJQF traffic, Cherokee [N-number], left base runway XX, KJQF"<br>
• Turning final: "KJQF traffic, Cherokee [N-number], final runway XX, KJQF"<br>
• Clear of runway: "KJQF traffic, Cherokee [N-number], clear runway XX, KJQF"</div>
<h3>Pattern Entry</h3>
<p>FAA recommends entering the pattern at a 45° angle to the midpoint of the downwind leg, on the downwind side. This gives you the best view of the pattern and the most time to spot other traffic.</p>
<p>Direct straight-in approaches are permitted but must be announced, and pattern traffic has the right of way. Never assume the pattern is clear just because you hear no radio calls — radios fail, and some pilots are silent.</p>
<h3>Runway Selection at Non-Towered</h3>
<p>Use the most nearly aligned runway with the wind. Monitor ASOS/AWOS for current winds. The wind indicator (tetrahedron or windsock) at the airport shows current wind direction — land/depart into the wind whenever practical.</p>
<div class="danger-callout">⚠️ <strong>Conflict with opposite-direction traffic:</strong> If you hear or see another aircraft planning to use the opposite runway, do NOT assume you have priority. Announce your intentions clearly, evaluate the conflict early, and if necessary break off and re-sequence. A head-on collision on final is an ATC non-event (there is none) and has killed pilots.</div>
<h3>Noise-Sensitive Areas</h3>
<p>Many airports (including KJQF) have noise abatement procedures. Fly published headings and altitudes when specified. Pattern altitude and climb gradients may differ from standard to avoid residential areas.</p>
</div>`
    },
    {
      id:'ch8s3', title:'Wake Turbulence & Spacing',
      content:`<div class="lesson-content">
<p>Wake turbulence is generated by any aircraft producing lift. The wingtip vortices — rotating columns of air — trail behind and below the generating aircraft. They are invisible, move with the wind, and sink at roughly 300–500 fpm.</p>
<h3>Hazard to Small Aircraft</h3>
<p>A PA-28-140 encountering the wake of a heavy jet can experience roll moments exceeding full aileron authority. At low altitude (pattern, approach), an uncontrolled roll can be fatal before recovery is possible.</p>
<div class="danger-callout">⚠️ <strong>PA-28-140 at joint-use airports:</strong> If you operate out of airports with scheduled jet service (e.g., Charlotte Douglas), maintain ATC-issued spacing minimums and add visual buffer. Land beyond the jet's touchdown point (upwind vortices drift toward the threshold).</div>
<h3>Vortex Behavior</h3>
<ul>
  <li><strong>In calm wind:</strong> Vortices settle and drift outward from the runway centerline — avoid area below/behind a heavy</li>
  <li><strong>In crosswind:</strong> Upwind vortex may drift back over the runway — land past the generating aircraft's touchdown point</li>
  <li><strong>In headwind:</strong> Vortices remain near the touchdown zone longer</li>
  <li><strong>They sink:</strong> When following a heavy on approach, fly slightly above its glidepath</li>
</ul>
<h3>Spacing Rules at Non-Towered</h3>
<p>Without ATC, you self-separate. General guidance:</p>
<ul>
  <li>3 minutes behind a heavy/large aircraft at the same airport</li>
  <li>Don't extend downwind or S-turn excessively to create spacing — if spacing is inadequate, go around</li>
  <li>At KJQF (general aviation only), wake turbulence from other piston singles is typically minor but can be an issue following larger turboprops</li>
</ul>
<h3>Low-Level Wind Shear</h3>
<p>Wind shear is a change in wind speed and/or direction over a short distance. It can cause sudden airspeed changes on final — a loss of 10 knots on short final at 70 KIAS leaves little margin. Indicators:</p>
<ul>
  <li>PIREP reports of shear</li>
  <li>Rapid change in altimeter or airspeed on approach</li>
  <li>Convective activity near the airport</li>
  <li>Temperature inversions (calm surface wind but strong winds aloft)</li>
</ul>
<div class="callout">💡 <strong>Go-around decision:</strong> If you encounter unexpected wind shear on final and cannot immediately stabilize, go around. A go-around from an unstabilized approach is always the correct decision.</div>
<h3>Stabilized Approach Criteria</h3>
<p>By 500 ft AGL on final, the approach should be stabilized:</p>
<ul>
  <li>On centerline</li>
  <li>On glidepath (3° standard, ~300 fpm descent at 70 KIAS)</li>
  <li>At target approach speed (PA-28-140: 70–75 KIAS normal, 65 KIAS short field)</li>
  <li>Correct configuration (flaps set)</li>
  <li>Descent rate below 1,000 fpm</li>
</ul>
<p>If any criterion is not met by 500 ft AGL (VFR), execute a go-around.</p>
</div>`
    }
  ],
  quiz:[
    {id:'ch8q1', question:'What is the standard traffic pattern altitude for propeller-driven aircraft?',
     options:['500 ft AGL','800 ft AGL','1,000 ft AGL','1,500 ft AGL'],
     correct:2, explanation:'FAA standard traffic pattern altitude for piston aircraft is 1,000 ft AGL unless otherwise established at a specific airport.'},
    {id:'ch8q2', question:'At what point on the downwind leg should you initiate power reduction and begin descent in the PA-28-140?',
     options:['At the beginning of downwind','Halfway through downwind','Abeam the touchdown zone numbers','After turning base'],
     correct:2, explanation:'The "key position" is abeam the touchdown zone numbers on downwind. Here you reduce power, extend flaps as appropriate, and begin descent.'},
    {id:'ch8q3', question:'What is the FAA-recommended method for entering the traffic pattern at a non-towered airport?',
     options:['Straight-in on final','45° entry to the downwind leg midpoint','Overhead break procedure','Join the upwind leg first'],
     correct:1, explanation:'FAA recommends a 45° entry to the midpoint of the downwind leg. This maximizes visibility of the pattern and allows time to spot conflicting traffic.'},
    {id:'ch8q4', question:'Which leg of the traffic pattern has the highest accident rate due to LOC-I?',
     options:['Upwind','Crosswind','Base to final turn','Final approach'],
     correct:2, explanation:'The base-to-final turn is the most accident-prone position. Low altitude, slow speed, distraction, and bank angle overcompensation for wind create ideal stall/spin conditions.'},
    {id:'ch8q5', question:'The CTAF at KJQF is used for:',
     options:['ATC clearances only','Traffic advisories by pilots — self-announce and self-sequence','Weather reports only','Required check-ins to FSS'],
     correct:1, explanation:'CTAF is the Common Traffic Advisory Frequency. At non-towered airports, pilots self-announce their positions and intentions for traffic awareness — there is no ATC separation.'},
    {id:'ch8q6', question:'Wake turbulence vortices from a large aircraft generally:',
     options:['Rise above the aircraft\'s flight path','Remain at the altitude they were generated','Sink and move outward from the flight path','Dissipate within 30 seconds in all conditions'],
     correct:2, explanation:'Wingtip vortices sink at approximately 300–500 fpm and drift outward from the aircraft\'s flight path. They can persist several minutes in calm conditions.'},
    {id:'ch8q7', question:'You are following a large turboprop on final at KJQF. To avoid its wake turbulence, you should:',
     options:['Fly the same glidepath and land at the same point','Fly slightly below the turboprop\'s glidepath','Fly slightly above its glidepath and land beyond its touchdown point','Delay your landing by 10 minutes'],
     correct:2, explanation:'To avoid wake turbulence when following a heavier aircraft, fly slightly above their glidepath (vortices sink) and land beyond their touchdown point.'},
    {id:'ch8q8', question:'Left-hand traffic is standard in the US. Right-hand traffic is required when:',
     options:['There is a control tower','Published in the Chart Supplement due to terrain, obstacles, or noise','The wind is from the right','Visibility is below 3 miles'],
     correct:1, explanation:'Right-hand traffic patterns are established and published in the Chart Supplement for specific runways when terrain, obstacles, noise abatement, or adjacent airport conflicts require it.'},
    {id:'ch8q9', question:'The segmented circle at an airport:',
     options:['Marks the runway hold short lines','Contains traffic pattern indicators showing turn direction for each runway','Indicates the airport boundary','Identifies the fuel pump location'],
     correct:1, explanation:'The segmented circle is a system of visual traffic pattern indicators showing which direction to turn for each runway. The L-shaped extensions indicate the pattern direction.'},
    {id:'ch8q10', question:'A stabilized approach at 500 ft AGL (VFR) requires:',
     options:['Only airspeed to be correct','Only glidepath and centerline alignment','On centerline, on glidepath, correct airspeed, correct configuration, normal descent rate','Any two of the above criteria'],
     correct:2, explanation:'A stabilized approach requires all criteria met: centerline alignment, on glidepath, target airspeed, correct configuration (flaps), and descent rate below 1,000 fpm. If any criterion is not met at 500 ft AGL, go around.'},
    {id:'ch8q11', question:'Wind shear on final approach is most dangerous because:',
     options:['It increases your airspeed beyond limits','A sudden airspeed loss at low altitude leaves little margin for recovery','It always causes turbulence that breaks aircraft','It confuses the altimeter'],
     correct:1, explanation:'A sudden airspeed loss (wind shear) on short final at low altitude reduces lift immediately. At 70 KIAS in a PA-28-140, a 10-knot shear leaves minimal margin above stall speed with little altitude for recovery.'},
    {id:'ch8q12', question:'You enter a non-towered airport pattern and hear no radio calls. You should:',
     options:['Assume the pattern is clear and proceed','Still visually scan for other aircraft — radios can fail or some pilots don\'t communicate','Orbit above the field for 5 minutes','Divert to a towered airport'],
     correct:1, explanation:'Silence on CTAF does NOT mean the pattern is clear. Radios fail, pilots forget to transmit, or use wrong frequencies. Always maintain visual scan for traffic regardless of radio activity.'},
    {id:'ch8q13', question:'What is the recommended minimum spacing behind a heavy jet at the same airport (same runway) for wake turbulence avoidance?',
     options:['1 minute','2 minutes','3 minutes','5 minutes'],
     correct:2, explanation:'FAA recommends at least 3 minutes of spacing when departing or landing behind a heavy aircraft to allow wake turbulence vortices to dissipate or drift clear.'},
    {id:'ch8q14', question:'During the base leg, you realize you are too high and too fast. The correct action is:',
     options:['Steepen bank angle to lose altitude quickly','Slip, add more flaps, or go around — do not stretch the glide or dive','Extend the base leg and reduce power sharply','Maintain speed and accept a long landing'],
     correct:1, explanation:'If high/fast on base, use a forward slip, additional flaps if not at max, or go around. Never attempt a steep dive to lose altitude — it creates excess airspeed. Stretching the glide risks stall.'},
    {id:'ch8q15', question:'At KJQF (non-towered), you are on a straight-in final when a pilot announces they are turning base for the same runway. You should:',
     options:['Continue — you have priority on final','Announce your position and assess — pattern traffic generally has the right of way, so be prepared to go around','Immediately break off and climb out','Request priority from UNICOM'],
     correct:1, explanation:'At non-towered airports there is no ATC priority assignment. Announce your position clearly, assess the situation, and if a conflict cannot be resolved safely, execute a go-around. Pattern traffic (turning base) is in an established flow and may not see you on straight-in.'}
  ]
};
MODULES.push(m_ch8);
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'a', encoding='utf-8') as f:
    f.write(part5)
print(f"Part 5 written: {len(part5)} chars")
