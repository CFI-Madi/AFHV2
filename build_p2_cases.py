cases2 = r"""
// ── Phase 2 NTSB Case Studies ─────────────────────────────────────
CASES.push(
  {
    id:'case9',
    title:'Night Spatial Disorientation',
    subtitle:'Piper PA-28-181, coastal North Carolina',
    category:'Spatial Disorientation / Night IMC',
    hazard:'VFR into dark-night IMC — loss of control',
    severity:'fatal',
    faaRef:'NTSB ERA-type; FAA-H-8083-3C Ch 10, 18',
    icon:'\U0001f319',
    color:'#1D4ED8',
    aircraft:'Piper PA-28-181 Archer',
    pilot:'Private pilot, 285 hours total, not instrument rated',
    date:'Composite scenario based on NTSB accident data',
    brief:'Non-instrument-rated private pilot departed into dark night with IMC forecast. Spatial disorientation led to a fatal graveyard spiral over coastal terrain.',
    weather:'Night, overcast 800 ft BKN, visibility 3 miles in mist, coastal fog advisory in effect',
    narrative:`The pilot departed for an evening cross-country of approximately 90 miles along the North Carolina coast. A weather briefing obtained 4 hours prior showed VFR conditions, but an updated coastal fog advisory had been issued 1 hour before departure. The pilot obtained no second briefing. The aircraft departed into VMC but encountered coastal scud and increasing mist within 20 miles. Radar data showed the aircraft maneuvering at low altitude in an apparent attempt to remain below the cloud bases. At approximately 1,800 ft MSL, the radar track showed a right turn that tightened into a spiral descent. The aircraft contacted water at high speed 4 miles offshore. Wreckage distribution was consistent with high-speed impact in a near-vertical attitude. The pilot had no instrument training. Post-accident, the updated coastal fog advisory would have been available on weather services active at the time.`,
    probableCause:'Continued VFR flight into IMC at night without instrument training or rating. Contributing: failure to obtain updated weather before departure, continued flight into deteriorating conditions, and spatial disorientation resulting in loss of control.',
    lessons:[
      'Night VMC can deteriorate to IMC in minutes — coastal fog is especially unpredictable and rapid',
      'A weather briefing obtained hours before departure is NOT the briefing for the flight — check updated conditions within 1 hour of departure',
      'Non-instrument-rated pilots should have conservative weather personal minimums that provide substantial buffer against IMC',
      'Once in IMC without instrument training, spatial disorientation and loss of control follow within minutes — the only survival strategy is to never enter IMC without the rating and currency'
    ],
    quiz:[
      {id:'case9q1', question:'The pilot\'s fatal error in this scenario was primarily:',
       options:['Not filing a flight plan','Continuing flight into night IMC without instrument training or rating, despite available updated weather information','Flying over water without a life vest','Not activating the ELT before the crash'],
       correct:1, explanation:'Continuing VFR into IMC at night without instrument training is among the most lethal decisions in general aviation. This pilot had access to updated weather (the coastal fog advisory was available) but did not re-brief. Combined with no instrument training, the outcome was predictable.'},
      {id:'case9q2', question:'How long does a weather briefing remain valid for flight planning purposes?',
       options:['24 hours','Until the next TAF issuance','There is no absolute validity period — conditions change continuously. Check within 1 hour of departure and monitor en route','6 hours after the standard briefing time'],
       correct:2, explanation:'A weather briefing has no fixed validity period. Conditions change constantly. A briefing obtained 4 hours before departure may bear no resemblance to current conditions. Always get updated weather within 1 hour of departure and monitor en route.'}
    ]
  },
  {
    id:'case10',
    title:'Gear-Up Landing — Distraction in the Pattern',
    subtitle:'Piper Arrow PA-28R-201, Rowan County, NC',
    category:'Gear-Up Landing / Checklist Failure',
    hazard:'Retractable gear not lowered due to distraction',
    severity:'serious',
    faaRef:'NTSB ERA-type; FAA-H-8083-3C Ch 11',
    icon:'\U0001f6eb',
    color:'#EA580C',
    aircraft:'Piper Arrow PA-28R-201',
    pilot:'Private pilot, 420 hours total, 55 hours in complex aircraft',
    date:'Composite scenario based on NTSB accident data',
    brief:'Pilot with complex endorsement landed gear-up after being distracted by radio calls on downwind. GUMPS checklist was not completed. Substantial aircraft damage, no injuries.',
    weather:'VMC, clear, light winds — no weather factor',
    narrative:`The pilot was returning to the home airport after a short cross-country in his Piper Arrow. On downwind at pattern altitude, an aircraft called inbound on the CTAF and the pilot engaged in a radio exchange while simultaneously managing the aircraft for descent. The gear was not lowered. The pilot reported hearing the gear warning horn but attributed it to a known "glitch" in the aircraft (the horn occasionally triggered without meaning). GUMPS was not completed on base or final. The Arrow landed on its belly at normal approach speed. The propeller struck the runway and was destroyed. The fuselage skin was substantially damaged. The pilot and his passenger were uninjured. Post-accident investigation found no fault with the warning horn system — the horn had been functioning correctly.`,
    probableCause:'Failure to complete the GUMPS landing checklist due to distraction from radio communications. Contributing: pilot\'s dismissal of the gear warning horn as a spurious indication.',
    lessons:[
      'The gear warning horn is never spurious — it means the gear is up. Never dismiss it.',
      'GUMPS must be completed mechanically on downwind, base, and final — no exceptions, regardless of workload',
      'Radio calls in the pattern are a primary distraction source — complete checklist items before keying the mic',
      'Complex aircraft require higher discipline than simple aircraft. Overconfidence from endorsement is common and dangerous.'
    ],
    quiz:[
      {id:'case10q1', question:'The pilot dismissed the gear warning horn as a "glitch." This represents which hazardous attitude?',
       options:['Resignation','Anti-authority — dismissing a system warning as inapplicable','Macho — continuing to land to prove skill','Impulsivity — acting too quickly without assessing'],
       correct:1, explanation:'Dismissing a safety system warning as "not applicable to me" is textbook anti-authority behavior. The gear warning horn is never a nuisance — it exists to prevent exactly this accident. Dismissing it killed the pilot\'s aircraft and could have killed the pilot.'},
      {id:'case10q2', question:'To prevent gear-up landings, GUMPS should be run how many times in the pattern?',
       options:['Once, on final only','Twice — downwind and final','Three times — downwind, base, and final','Only when ATC gives a landing clearance'],
       correct:2, explanation:'GUMPS should be run three times: downwind (initial setup), base (second confirmation), and final (last chance). Three distinct checks create three opportunities to catch an error. Running it only once on final is not sufficient for a checklist with this consequence if missed.'}
    ]
  },
  {
    id:'case11',
    title:'Carburetor Ice on Approach',
    subtitle:'Piper PA-28-151, practice area near KJQF',
    category:'Engine Failure / Carburetor Ice',
    hazard:'Power loss on approach due to carb ice — pilot unfamiliar with carb heat',
    severity:'serious',
    faaRef:'NTSB ERA-type; FAA-H-8083-3C Ch 18',
    icon:'\u2744\ufe0f',
    color:'#1D4ED8',
    aircraft:'Piper PA-28-151 Cherokee Warrior',
    pilot:'Student pilot with CFI, 32 hours total',
    date:'Composite scenario based on NTSB accident data',
    brief:'Carburetor ice accumulated during extended low-power descent. Engine lost significant power on short final. Student did not apply carb heat. Landed short of runway with gear/prop damage, minor injuries.',
    weather:'OAT 55°F, dewpoint 48°F, overcast 4,000 ft, calm winds — classic carb icing conditions',
    narrative:`The student and CFI were conducting practice approaches at a satellite field in marginal carb-icing weather. OAT was 55°F with a dewpoint of 48°F — 7-degree spread, with relatively high humidity. The aircraft had been operating at reduced power (1,500–1,700 RPM) during multiple approaches. On the third approach, the student reported the engine feeling "rough" approximately 2 miles from the threshold. The CFI recognized the roughness and instructed the student to apply carb heat. The student hesitated and applied partial heat. Within 20 seconds the roughness increased significantly as ice melted and temporarily leaned the mixture. The student was alarmed and reduced carb heat. The engine power declined further. On short final the aircraft could not maintain the glidepath. The aircraft landed 150 feet short of the runway in the overrun area. The nose gear collapsed on the rough ground. Both occupants sustained minor injuries.`,
    probableCause:'Carburetor ice accumulation during extended low-power approach operations in favorable icing conditions. Contributing: student\'s incomplete application of carb heat when directed, and failure to apply full carb heat and allow adequate time for ice to clear.',
    lessons:[
      'Carb icing conditions (OAT 20°F–70°F with high humidity) exist frequently in the southeastern US at all altitudes',
      'Carb heat must be applied FULLY and held until engine roughness clears — partial heat can worsen icing',
      'Increased roughness after carb heat application is a good sign — it means ice is melting and passing through',
      'Never reduce carb heat prematurely when roughness increases — that roughness is the cure working, not a new problem'
    ],
    quiz:[
      {id:'case11q1', question:'When carb heat is applied and the engine initially runs MORE roughly, this indicates:',
       options:['The carb heat system is malfunctioning','Ice is melting, becoming water, and passing through the engine as it clears — this is expected and good','The engine is about to fail and power should be reduced','Carb heat should be removed immediately to prevent engine damage'],
       correct:1, explanation:'Initial increased roughness after applying carb heat is expected and GOOD — it confirms ice was present and is now melting. The melt water temporarily disrupts combustion. Hold full carb heat until the engine smooths out. Removing heat at this point re-introduces the ice problem.'},
      {id:'case11q2', question:'The temperature and dewpoint spread most favorable for carburetor ice formation is:',
       options:['Large spread (OAT 80°F, dewpoint 40°F) — lots of moisture','Small spread with OAT between 20°F and 70°F — high relative humidity combined with venturi cooling creates freezing temperatures in the carburetor throat','Only when visible moisture (clouds or rain) is present','Only below freezing OAT'],
       correct:1, explanation:'Carb ice can form at OAT up to 70°F when humidity is high (small dewpoint spread). The venturi in the carburetor creates a temperature drop of 40–70°F — enough to freeze moisture even on a warm day. The small spread in this case (55°F OAT, 48°F dewpoint = 85%+ RH) is ideal carb ice territory.'}
    ]
  },
  {
    id:'case12',
    title:'Energy Mismanagement — Final Approach Overrun',
    subtitle:'Cessna 172S, short field, western NC',
    category:'Energy Management / Go-Around Decision',
    hazard:'High-and-fast approach; failure to go around',
    severity:'serious',
    faaRef:'NTSB ERA-type; FAA-H-8083-3C Ch 4, 9',
    icon:'\u26a1',
    color:'#EA580C',
    aircraft:'Cessna 172S Skyhawk',
    pilot:'Student pilot on supervised solo, 38 hours total',
    date:'Composite scenario based on NTSB accident data',
    brief:'Student pilot arrived high and fast on final at a 2,800-foot rural strip. Elected to continue rather than go around. Landed 600 feet long at 85 KIAS. Overran the runway end into a fence. Substantial damage, minor injuries.',
    weather:'Calm winds, CAVU — no weather factor. Density altitude 4,800 ft (hot summer afternoon at field elevation 2,300 ft MSL)',
    narrative:`The student pilot was on a supervised solo cross-country, his first time into this unfamiliar mountain-area strip. The strip had no instrument approach and no PAPI. On the approach, the student reported feeling uncomfortable but "wanting to make it work." He was approximately 200 ft above the desired glidepath at the 1-mile final point. He added flaps and reduced power but arrived over the threshold at approximately 85 KIAS (normal = 65 KIAS) and approximately 15 feet higher than desirable. He decided to land. The aircraft floated for over 600 feet before touching down. Braking was applied but the density altitude (4,800 ft — not calculated by the student before the flight) increased ground roll substantially. The aircraft exited the runway end at approximately 30 knots and struck a wooden fence, collapsing the nose gear. Both occupants escaped with minor injuries.`,
    probableCause:'Failure to execute a go-around from an unstabilized, high-energy approach. Contributing: unfamiliar airport, failure to calculate density altitude, and pressure to complete the flight rather than go around.',
    lessons:[
      'Density altitude must be calculated before every cross-country to an unfamiliar field — it can dramatically change landing distance',
      'An unstabilized approach requires a go-around by 500 ft AGL — no exceptions, no "making it work"',
      'Landing 600 ft long at 85 KIAS (vs 65 KIAS) at high density altitude is not a minor energy excess — it is a runway overrun waiting to happen',
      'Solo students should be trained that going around at an unfamiliar field is always the correct call — the pressure to "not waste the approach" is a hazardous attitude'
    ],
    quiz:[
      {id:'case12q1', question:'This student arrived at the threshold 20 knots above normal approach speed. Kinetic energy increases with the square of velocity. What does this mean for landing roll?',
       options:['A 30% increase in landing roll — manageable with hard braking','A 70–80% increase in kinetic energy compared to normal, dramatically increasing stopping distance','No significant effect if the flare absorbs the energy','Only relevant if the runway is wet'],
       correct:1, explanation:'At 85 vs 65 KIAS: kinetic energy ratio = (85/65)^2 = 1.71 — about 71% more kinetic energy to dissipate. Combined with 600 ft of float consuming the first quarter of the runway, and high density altitude reducing brake effectiveness, overrun was nearly inevitable after the pilot chose not to go around.'},
      {id:'case12q2', question:'At what point should the student have executed a go-around?',
       options:['When the nose gear collapsed','At touchdown when the runway remaining was assessed','By 500 ft AGL, when the approach was clearly not stabilized to speed and glidepath criteria','After the first bounce'],
       correct:2, explanation:'The stabilized approach criterion requires all criteria met by 500 ft AGL for VFR. The student was 200 ft above glidepath at 1 mile (500+ ft AGL). A go-around at that point was the correct response. Every second after that was adding energy to an already-overcorrectable situation.'}
    ]
  }
);
"""

with open('C:/claude code/Airplane Flying Handbook/phase2_buffer.js', 'a', encoding='utf-8') as f:
    f.write(cases2)
print(f"Cases 9-12 written: {len(cases2)} chars")
