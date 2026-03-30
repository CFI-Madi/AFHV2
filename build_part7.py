part7 = """
// ── Additional SVG: EFATO decision flowchart ─────────────────────
DIAGRAMS.efatoFlow = `<svg viewBox="0 0 380 420" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:380px;font-family:Nunito,sans-serif">
  <rect width="380" height="420" fill="#F8FAFF" rx="12"/>
  <text x="190" y="22" text-anchor="middle" fill="#0C1B33" font-size="13" font-weight="bold">Engine Failure After Takeoff — Decision Flow</text>
  <!-- START box -->
  <rect x="120" y="30" width="140" height="36" rx="18" fill="#DC2626" stroke="none"/>
  <text x="190" y="53" text-anchor="middle" fill="white" font-size="12" font-weight="bold">ENGINE FAILURE</text>
  <!-- Arrow down -->
  <line x1="190" y1="66" x2="190" y2="82" stroke="#64748B" stroke-width="1.5" marker-end="url(#arr)"/>
  <!-- Decision 1 -->
  <polygon points="190,82 270,106 190,130 110,106" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>
  <text x="190" y="103" text-anchor="middle" fill="#92400E" font-size="10" font-weight="bold">Altitude available?</text>
  <text x="190" y="117" text-anchor="middle" fill="#92400E" font-size="9">(above 1000 ft AGL?)</text>
  <!-- NO branch left -->
  <line x1="110" y1="106" x2="40" y2="106" stroke="#DC2626" stroke-width="1.5" marker-end="url(#arrR)"/>
  <text x="75" y="100" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="bold">NO</text>
  <!-- NO outcome box -->
  <rect x="8" y="88" width="32" height="36" rx="6" fill="#DC2626"/>
  <text x="24" y="104" text-anchor="middle" fill="white" font-size="8" font-weight="bold">Land</text>
  <text x="24" y="115" text-anchor="middle" fill="white" font-size="8" font-weight="bold">AHEAD</text>
  <!-- YES branch down -->
  <line x1="190" y1="130" x2="190" y2="148" stroke="#10B981" stroke-width="1.5" marker-end="url(#arr)"/>
  <text x="200" y="142" fill="#065F46" font-size="9" font-weight="bold">YES</text>
  <!-- Decision 2 -->
  <polygon points="190,148 270,172 190,196 110,172" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>
  <text x="190" y="169" text-anchor="middle" fill="#92400E" font-size="10" font-weight="bold">Runway reachable?</text>
  <text x="190" y="183" text-anchor="middle" fill="#92400E" font-size="9">(can you make it back?)</text>
  <!-- YES branch right -->
  <line x1="270" y1="172" x2="340" y2="172" stroke="#10B981" stroke-width="1.5" marker-end="url(#arrG)"/>
  <text x="302" y="166" text-anchor="middle" fill="#065F46" font-size="9" font-weight="bold">YES</text>
  <rect x="340" y="155" width="35" height="36" rx="6" fill="#10B981"/>
  <text x="357" y="171" text-anchor="middle" fill="white" font-size="8" font-weight="bold">Return</text>
  <text x="357" y="182" text-anchor="middle" fill="white" font-size="8" font-weight="bold">to RWY</text>
  <!-- NO branch down -->
  <line x1="190" y1="196" x2="190" y2="214" stroke="#DC2626" stroke-width="1.5" marker-end="url(#arr)"/>
  <text x="200" y="208" fill="#DC2626" font-size="9" font-weight="bold">NO</text>
  <!-- Decision 3 -->
  <polygon points="190,214 270,238 190,262 110,238" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>
  <text x="190" y="235" text-anchor="middle" fill="#92400E" font-size="10" font-weight="bold">Best field ahead?</text>
  <text x="190" y="249" text-anchor="middle" fill="#92400E" font-size="9">(open area, field, road?)</text>
  <!-- YES branch down -->
  <line x1="190" y1="262" x2="190" y2="280" stroke="#10B981" stroke-width="1.5" marker-end="url(#arr)"/>
  <text x="200" y="274" fill="#065F46" font-size="9" font-weight="bold">YES</text>
  <!-- Action box -->
  <rect x="100" y="280" width="180" height="50" rx="10" fill="#1D4ED8"/>
  <text x="190" y="299" text-anchor="middle" fill="white" font-size="10" font-weight="bold">Best Glide Speed</text>
  <text x="190" y="312" text-anchor="middle" fill="white" font-size="9">PA-28-140: ~73 KIAS</text>
  <text x="190" y="324" text-anchor="middle" fill="white" font-size="9">Mayday call — squawk 7700</text>
  <!-- Arrow down -->
  <line x1="190" y1="330" x2="190" y2="348" stroke="#64748B" stroke-width="1.5" marker-end="url(#arr)"/>
  <!-- Final action -->
  <rect x="80" y="348" width="220" height="56" rx="10" fill="#0C1B33"/>
  <text x="190" y="367" text-anchor="middle" fill="white" font-size="10" font-weight="bold">Emergency Checklist</text>
  <text x="190" y="381" text-anchor="middle" fill="#93C5FD" font-size="9">Fuel selector BOTH | Mixture RICH</text>
  <text x="190" y="393" text-anchor="middle" fill="#93C5FD" font-size="9">Carb heat ON | Primer IN/LOCKED</text>
  <text x="190" y="405" text-anchor="middle" fill="#FCA5A5" font-size="9">Restart attempt → Forced landing</text>
  <!-- Caution note -->
  <rect x="60" y="130" width="42" height="36" rx="6" fill="#FEF2F2" stroke="#DC2626" stroke-width="1"/>
  <text x="81" y="147" text-anchor="middle" fill="#991B1B" font-size="8">NEVER</text>
  <text x="81" y="158" text-anchor="middle" fill="#991B1B" font-size="8">turn back</text>
  <text x="81" y="169" text-anchor="middle" fill="#991B1B" font-size="8">&lt;500 AGL</text>
  <!-- Defs for arrows -->
  <defs>
    <marker id="arr" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
      <polygon points="0 0, 7 3.5, 0 7" fill="#64748B"/>
    </marker>
    <marker id="arrR" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
      <polygon points="0 0, 7 3.5, 0 7" fill="#DC2626"/>
    </marker>
    <marker id="arrG" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
      <polygon points="0 0, 7 3.5, 0 7" fill="#10B981"/>
    </marker>
  </defs>
</svg>`;

// ── Ch 18: Emergency Procedures ──────────────────────────────────
const m_ch18 = {
  id:'ch18', act:1, title:'Emergency Procedures',
  subtitle:'Engine failures, forced landings, and emergency protocols',
  icon:'\u26a0\ufe0f', color:'#DC2626', bgColor:'#FEF2F2',
  prerequisites:['ch6'], xpReward:200, estimatedMin:45,
  faaRef:'FAA-H-8083-3C Ch 18',
  sections:[
    {
      id:'ch18s1', title:'Engine Failure During Takeoff',
      content:`<div class="lesson-content">
<p>Engine failure after takeoff (EFATO) is the most time-critical emergency in general aviation. Altitude is life — you have seconds to make the decision that determines the outcome.</p>
<h3>The Fundamental Rule</h3>
<div class="danger-callout">⛔ <strong>NEVER attempt to return to the runway (the "impossible turn") if you are below approximately 1,000 ft AGL (some sources say 500 ft AGL minimum).</strong> The accident record is littered with pilots who died attempting to turn back to the runway from 300–500 ft AGL after engine failure on initial climb. The aircraft stalls in the bank at low altitude — no recovery possible.</div>
<p>Below ~1,000 ft AGL: fly straight ahead, or slight turns only to avoid obstacles. Land on whatever is in front of you. A gear-up or wheels-down in a field at 60 knots is survivable. A stall/spin at 400 ft is not.</p>
<h3>The Decision Flow</h3>
<div class="diagram-container">
  <div class="diagram-header">\u26a0\ufe0f EFATO Decision Flowchart</div>
  <div style="padding:16px">${DIAGRAMS.efatoFlow}</div>
</div>
<h3>PA-28-140 Best Glide Speed</h3>
<p>Best glide speed maximizes distance traveled per foot of altitude lost. For the PA-28-140: approximately <span class="data-tag">73 KIAS</span> (verify your specific POH). At best glide, the aircraft reaches the furthest point from a given altitude.</p>
<p>Rule of thumb for PA-28-140: every 1,000 ft AGL buys roughly 1.5–2 nm of glide in calm air. Use this to quickly assess whether a runway or field is reachable.</p>
<h3>Immediate Actions (Memory Items)</h3>
<ol>
  <li><strong>Best glide speed — NOW.</strong> Lower nose to 73 KIAS immediately</li>
  <li><strong>Select landing area</strong> — What's ahead and reachable?</li>
  <li><strong>Emergency checklist</strong> (time permitting): Fuel selector BOTH, Mixture RICH, Carb heat ON, Primer IN and locked, Magnetos check</li>
  <li><strong>Mayday call:</strong> "Mayday Mayday Mayday, [N-number], [location], engine failure, [altitude], [persons on board]"</li>
  <li><strong>Squawk 7700</strong></li>
  <li><strong>Secure aircraft:</strong> Fuel OFF, Mixture IDLE CUTOFF, Mags OFF, Master OFF (when landing assured)</li>
</ol>
<div class="callout">🔑 <strong>Restart attempt:</strong> Yes, attempt a restart — but don't fixate on it. If the engine doesn't restart within a few seconds, return attention to flying the aircraft and selecting a landing area. A successful restart is a bonus; a controlled forced landing is the primary goal.</div>
</div>`
    },
    {
      id:'ch18s2', title:'Forced Landings & Emergency Procedures',
      content:`<div class="lesson-content">
<p>A forced landing is landing outside an airport due to an emergency. The goal: maximum survival probability through good judgment, aircraft control, and aircraft energy management.</p>
<h3>Field Selection</h3>
<p>In order of preference:</p>
<ol>
  <li><strong>Airport</strong> — Always the first choice if reachable</li>
  <li><strong>Grass field / pasture</strong> — Large, clear, into-wind landing</li>
  <li><strong>Plowed field</strong> — Can be rough; risk of nose-over</li>
  <li><strong>Road</strong> — Check for wires, traffic, signs; land into traffic (like landing into wind)</li>
  <li><strong>Water ditching</strong> — Last resort; survive the landing but get out fast</li>
</ol>
<p>Avoid: forests (trees), populated areas, power lines, bodies of water with waves (ditching into swells can be violent).</p>
<h3>Approach for Forced Landing</h3>
<p>Fly the approach like a normal pattern when possible — this gives you best control of energy. Patterns are practiced for a reason: they work in emergencies too.</p>
<ul>
  <li>Enter a high key position over your field at 1,000–2,000 ft AGL</li>
  <li>Fly a high downwind, turn base when you can make the field even with half flaps</li>
  <li>Better to be high — you can always slip or use flaps; you can't add altitude</li>
  <li>Aim for the first third of the selected field</li>
</ul>
<div class="warn-callout">⚡ <strong>Flaps strategy:</strong> Don't commit to full flaps until landing is assured. With partial flaps you can still change fields if your choice doesn't work out. Once full flaps are deployed at low altitude, options narrow significantly.</div>
<h3>Passenger Briefing</h3>
<p>If time allows (and in a dual-occupant aircraft you usually have seconds):</p>
<ul>
  <li>"Brace for landing — hands on knees, head down, feet flat"</li>
  <li>"Unlock and crack the door" (prevents jamming in crash that traps occupants)</li>
  <li>"Do not exit until aircraft stops moving"</li>
</ul>
<h3>Engine Failure in Cruise</h3>
<p>Higher altitude = more options and more time. In cruise flight, you have much more altitude and glide range. The checklist applies: troubleshoot systematically.</p>
<ul>
  <li>Carburetor icing? Apply carb heat — if rough running precedes failure, carb ice is the most common cause</li>
  <li>Fuel? Check selector (BOTH or the fuller tank), check fuel gauges, check boost pump</li>
  <li>Mags? Check on L then R — rough on one mag = fouled plug; no power on one = failed mag</li>
  <li>Mixture? Could be leaned too aggressively at altitude</li>
  <li>Primer? Must be in and locked — loose primer can cause fuel lean-out</li>
</ul>
</div>`
    },
    {
      id:'ch18s3', title:'Other Emergencies & Unusual Situations',
      content:`<div class="lesson-content">
<p>Beyond engine failures, pilots encounter fires, electrical failures, structural problems, and medical emergencies. The common thread: aviate first, then navigate and communicate.</p>
<h3>Engine Fire</h3>
<p><strong>On the ground:</strong> If fire on start, keep cranking (to pull flames into engine) OR mixture IDLE CUTOFF, fuel OFF, evacuate.</p>
<p><strong>In flight:</strong> Mixture IDLE CUTOFF, fuel OFF, heater OFF, establish best glide, land immediately. If fire extinguishes, still land as soon as possible — engine compartment damage may be severe.</p>
<div class="danger-callout">⛔ <strong>Do NOT open cabin heat if you suspect an engine fire.</strong> Heat comes directly from the exhaust manifold — you would pump smoke and CO into the cabin. Use of cabin heat with a cracked or failed exhaust is a leading cause of CO poisoning in general aviation.</div>
<h3>Electrical Fire / Smoke in Cockpit</h3>
<p>Identify source if possible. If electrical: Master OFF, avionics OFF. If fire persists: use extinguisher, ventilate, land immediately. Electrical fires in aircraft can progress rapidly to structural fires.</p>
<h3>Loss of Communications</h3>
<p>At non-towered airports (KJQF): use light gun signals from aircraft (signal light from rotating beacon) or just land normally — the airport doesn't require radio.</p>
<p>At towered airports: squawk 7600 (lost comms). Enter the pattern and watch for light gun signals: steady green = cleared to land; flashing green = return for landing; steady red = STOP; flashing red = airport unsafe; alternating red/green = exercise extreme caution.</p>
<h3>Carbon Monoxide Poisoning</h3>
<p>CO is colorless and odorless. Symptoms: headache, dizziness, nausea, confusion. Causes in aircraft: cracked exhaust, cabin heat use with exhaust leak. Actions: cabin heat OFF, vents open, oxygen if available, land immediately. CO detectors should be installed in every aircraft.</p>
<div class="fact-box"><span style="font-size:24px">\u26a0\ufe0f</span><div><strong>CO is insidious:</strong> It impairs judgment before you realize you're impaired. By the time you feel "tired" or get a headache, your reaction time and decision-making are already degraded. Trust the CO detector, not how you feel.</div></div>
<h3>Spin Recovery — PARE</h3>
<p>If an inadvertent spin occurs (usually from cross-controlled stall at low altitude):</p>
<ol>
  <li><strong>P</strong>ower — Idle</li>
  <li><strong>A</strong>ilerons — Neutral</li>
  <li><strong>R</strong>udder — Full opposite to spin direction (counter the rotation)</li>
  <li><strong>E</strong>levator — Forward to break stall (after rotation stops)</li>
</ol>
<p>Then: smoothly recover from dive, apply power, climb. The PA-28-140 is certified for utility category spins. Normal category operations: spins are prohibited — avoid by preventing the cross-controlled stall that causes them.</p>
<h3>Inadvertent IMC</h3>
<p>VFR pilot encounters IMC (clouds, fog): this is a leading killer of general aviation pilots. Survival rate of VFR-into-IMC accidents is very low.</p>
<p><strong>Immediate actions:</strong></p>
<ol>
  <li>Do NOT continue into IMC</li>
  <li>Standard rate 180° turn using instruments (AI, TC)</li>
  <li>Return to VFR and land</li>
  <li>If already disoriented: trust instruments, not body senses</li>
  <li>Declare emergency, get ATC help</li>
</ol>
</div>`
    }
  ],
  quiz:[
    {id:'ch18q1', question:'The most critical reason NOT to attempt a return to the runway below ~1,000 ft AGL after engine failure on takeoff is:',
     options:['Headwind makes it too far away','The bank required to turn back can cause a low-altitude stall/spin with no recovery altitude','ATC will not clear you back to the runway','The gear cannot handle the abrupt direction change'],
     correct:1, explanation:'The "impossible turn" is fatal because the steep bank required to turn 180° in the pattern stalls the aircraft at low altitude. The stall/spin combination at 300–500 ft AGL is not survivable. Always land straight ahead or with only slight turns.'},
    {id:'ch18q2', question:'Best glide speed for the PA-28-140 (approximate) is:',
     options:['55 KIAS','65 KIAS','73 KIAS','85 KIAS'],
     correct:2, explanation:'Best glide speed for the PA-28-140 is approximately 73 KIAS (verify in your POH). At this speed, the aircraft achieves the best glide ratio — maximum distance per foot of altitude lost.'},
    {id:'ch18q3', question:'After engine failure in cruise, the FIRST action should be:',
     options:['Declare Mayday on 121.5','Establish best glide speed immediately','Turn back toward the departure airport','Attempt a restart by cycling the magnetos'],
     correct:1, explanation:'Fly the aircraft first — establish best glide speed immediately. This maximizes your options. Then work the checklist, then communicate. A distracted pilot chasing a restart while letting the aircraft slow below best glide loses altitude much faster.'},
    {id:'ch18q4', question:'The emergency transponder squawk code for engine failure or general emergency is:',
     options:['7500','7600','7700','1200'],
     correct:2, explanation:'Squawk 7700 declares a general emergency, which includes engine failure. 7500 is hijack, 7600 is lost comms, 1200 is the VFR code.'},
    {id:'ch18q5', question:'When selecting a forced landing field, which surface is LEAST preferred?',
     options:['Grass pasture','Plowed farm field','Dense forest','Dirt road with no wires'],
     correct:2, explanation:'Dense forest is the least preferred because trees shear off wings and decelerate the fuselage violently, creating very high injury probability. A road, field, or even water (calm) is generally better than trees.'},
    {id:'ch18q6', question:'Carburetor icing is most likely to form at what conditions?',
     options:['Cold OAT (below 10°F) and high humidity','Temperatures between 20°F and 70°F (-7°C to 21°C) with visible moisture or high relative humidity','Hot OAT above 90°F with no clouds','At altitudes above 10,000 ft MSL only'],
     correct:1, explanation:'Carb ice forms most readily between 20°F and 70°F OAT with high humidity — conditions common at low altitudes in the southeastern US. The venturi effect in the carburetor creates a temperature drop of 40–70°F, easily causing icing even on days that feel warm.'},
    {id:'ch18q7', question:'During a forced landing approach, you should deploy full flaps:',
     options:['As soon as the engine fails','When established on downwind','Only when the landing in the selected field is assured','On the upwind leg to maximize drag'],
     correct:2, explanation:'Do not commit to full flaps until landing is assured. With partial flaps you retain more options — you can change fields, stretch the glide slightly, or adjust energy. Full flaps at low altitude significantly limits options.'},
    {id:'ch18q8', question:'Carbon monoxide poisoning in a PA-28-140 is most commonly caused by:',
     options:['Exhaust from other aircraft on the ramp','A cracked exhaust heat exchanger with cabin heat in use','High-altitude operations above 10,000 ft','Fuel contamination with ethanol'],
     correct:1, explanation:'The PA-28-140 heater uses exhaust gas passing through a heat exchanger. A crack in the exchanger allows CO-laden exhaust into the cabin. This is why CO detectors are critical and why you should turn off cabin heat if you suspect any exhaust leak.'},
    {id:'ch18q9', question:'The correct spin recovery mnemonic is:',
     options:['PULL — Power, Up, Level, Look','PARE — Power idle, Ailerons neutral, Rudder opposite, Elevator forward','FAST — Flaps, Ailerons, Stick back, Throttle','CROW — Controls, Rudder, Opposite, Wings level'],
     correct:1, explanation:'PARE: Power idle, Ailerons neutral, Rudder full opposite to spin rotation, Elevator forward to break the stall after rotation stops. Then smoothly recover from the dive.'},
    {id:'ch18q10', question:'You are a VFR pilot and inadvertently enter IMC. The correct immediate action is:',
     options:['Climb above the clouds','Continue — the clouds should thin out','Perform a standard-rate 180° turn using instruments to exit the IMC','Reduce speed to minimum and wait for conditions to improve'],
     correct:2, explanation:'Immediately execute a standard-rate 180° turn using the attitude indicator and turn coordinator. Return to VFR. Do NOT climb into clouds — you may never find VMC above. Continuing into IMC is a leading cause of fatal general aviation accidents.'},
    {id:'ch18q11', question:'At a towered airport with lost communications (squawk 7600), a steady RED light gun signal from the tower means:',
     options:['Cleared to land','Return for landing','Give way and continue circling','Stop if on the ground, give way in the air'],
     correct:3, explanation:'Steady red light gun: in the air means give way to other aircraft and continue circling; on the ground means STOP. Steady green = cleared to land (air) or clear to take off (ground). Flashing red in air = airport unsafe.'},
    {id:'ch18q12', question:'A loose or partially out primer is dangerous because:',
     options:['It allows fuel vapors to ignite in the cabin','It can inject raw fuel into the cylinders or cause a lean mixture, contributing to engine roughness or failure','It blocks the throttle movement','It contaminates the oil system'],
     correct:1, explanation:'A partially extended primer allows fuel to bypass the normal induction system or be pumped into the intake without command, causing either rich running or lean conditions depending on position. Always check primer IN and LOCKED in pre-takeoff and engine failure checklists.'},
    {id:'ch18q13', question:'During an engine fire in flight, cabin heat should be:',
     options:['Turned to maximum to cool the fire','Left in current position','Turned OFF — it pumps exhaust-sourced air directly into the cabin','Used for CO purging'],
     correct:2, explanation:'The PA-28-140 cabin heater draws air from around the exhaust manifold. With an engine fire, turning on heat pumps fire products and CO directly into the cabin. Turn it OFF immediately.'},
    {id:'ch18q14', question:'The PA-28-140 engine failure checklist item "Fuel Selector BOTH" is included because:',
     options:['Only the LEFT tank feeds the engine during normal operations','Running on one tank risks port contamination','The BOTH position ensures fuel from either or both tanks can feed the engine, eliminating single-tank depletion as a cause','It bypasses the fuel strainer'],
     correct:2, explanation:'The PA-28-140 has a fuel selector with BOTH, LEFT, RIGHT, and OFF positions. If the selector was on a single tank (perhaps low or empty), switching to BOTH may restore fuel flow. It is a standard engine failure checklist item.'},
    {id:'ch18q15', question:'Light aircraft that encounter IMC have a very high fatal accident rate primarily because:',
     options:['VFR aircraft lack the structural strength for IMC','Vestibular illusions cause spatial disorientation, leading to loss of control when flying without visual references','ATC cannot track VFR aircraft','Fuel quantity gauges are less accurate in clouds'],
     correct:1, explanation:'The vestibular system (inner ear) cannot reliably detect turns and accelerations — it is easily fooled in IMC. Without outside visual references, pilots develop spatial disorientation and unknowingly enter attitudes (the "graveyard spiral" is most common) from which they cannot recover if not instrument-trained.'},
    {id:'ch18q16', question:'When briefing passengers for a forced landing, you should instruct them to:',
     options:['Open the door fully and prepare to jump','Brace in the seat with seatbelt tight, head down, and crack the door open slightly','Unlock their seatbelts to enable fast exit','Remain calm and let the pilot handle everything without disturbing them'],
     correct:1, explanation:'Crash position: seatbelt tight, feet flat, hands on knees, head down. Crack the door (prevent jamming). Do not exit until aircraft stops. Cracking the door prevents the door from jamming shut in a crash, which can trap occupants.'},
    {id:'ch18q17', question:'The best glide speed ensures:',
     options:['The slowest possible airspeed before stall','The maximum distance traveled per foot of altitude lost','The minimum sink rate (longest time aloft)','The same as Vx (best angle of climb)'],
     correct:1, explanation:'Best glide (Vbg) is the speed for best glide RATIO — maximum horizontal distance per unit of altitude. Minimum sink speed keeps you aloft longest but covers less distance per foot of altitude. These are different speeds.'},
    {id:'ch18q18', question:'Rough engine running that improves with carb heat ON most likely indicates:',
     options:['A failed magneto','Fuel contamination with water','Carburetor ice forming in the throat','Excessive mixture enrichment'],
     correct:2, explanation:'If rough running improves (possibly gets briefly worse then smooths out) with carb heat ON, carburetor ice is the cause. The heat melts the ice, water passes through the engine, and smooth running resumes. This is a very common scenario in humid, mild conditions.'},
    {id:'ch18q19', question:'If an engine fire on the ground persists after mixture cutoff and fuel off, you should:',
     options:['Continue cranking to consume remaining fuel','Keep trying to restart to blow out the fire','Evacuate the aircraft immediately','Apply full power to blow out the fire with prop blast'],
     correct:1, explanation:'Actually — the technique of continuing to crank (option A) can help pull flames into the engine on a flooded-start fire. But if the fire is established and DOES NOT EXTINGUISH after mixture cutoff and fuel off, evacuate immediately. The question says "persists after" those actions — evacuate.'},
    {id:'ch18q20', question:'Squawk 7500 indicates:',
     options:['General emergency / engine failure','Lost communications','Hijacking','VFR flight following request'],
     correct:2, explanation:'7500 = hijacking (unlawful interference). 7600 = lost comms. 7700 = general emergency. 1200 = VFR in uncontrolled airspace. These codes are internationally standardized.'}
  ]
};
MODULES.push(m_ch18);
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'a', encoding='utf-8') as f:
    f.write(part7)
print(f"Part 7 written: {len(part7)} chars")
