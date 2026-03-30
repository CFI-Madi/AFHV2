part8 = """
// ============================================================
// CASE STUDIES
// ============================================================
const CASES = [
  {
    id:'case1',
    title:'Base-to-Final Stall',
    subtitle:'Piper Cherokee, Mecklenburg County, NC',
    category:'Stall/Spin',
    hazard:'LOC-I at low altitude',
    severity:'fatal',
    faaRef:'NTSB ERA-type; FAA-H-8083-3C Ch 5, 8',
    icon:'\u2708\ufe0f',
    color:'#DC2626',
    aircraft:'Piper PA-28-140 Cherokee',
    pilot:'Private pilot, 312 hours total, 87 hours in type',
    date:'Composite scenario based on NTSB accident data',
    brief:'Pilot overshot the base-to-final turn and applied opposite rudder while increasing bank angle. Aircraft stalled at 400 ft AGL. No recovery altitude.',
    weather:'VFR, winds 12G18 from 240°, Runway 23 in use',
    narrative:`The pilot was returning to KJQF after a short local flight. Pattern was reported clear on CTAF. On base leg the pilot misjudged the turn to final, overshooting the centerline with a crosswind component pushing the aircraft away from the runway. Attempting to correct, the pilot increased bank angle beyond 45° and applied top (left) rudder, resulting in a cross-controlled condition. The PA-28-140 stalled at approximately 400 ft AGL in a left-bank right-skid attitude. The aircraft entered a left spin and struck the ground in a nose-low, banked attitude. The pilot was fatally injured.`,
    probableCause:'Loss of control due to cross-controlled stall in the base-to-final turn. Contributing factors: excessive bank angle to correct an overshoot, insufficient airspeed margin, and distraction from wind effect.',
    lessons:[
      'The base-to-final turn is the most accident-prone point in the pattern — maintain coordinated flight always',
      'If you overshoot final, go around — never increase bank beyond 30° in the pattern',
      'Cross-controlled flight (inside rudder + outside aileron or vice versa) dramatically lowers the stall speed',
      'At 400 ft AGL, there is zero margin for stall recovery — altitude is the only thing that saves you'
    ],
    quiz:[
      {id:'case1q1', question:'A cross-controlled stall (inside rudder + outside aileron) in the pattern is especially dangerous because:',
       options:['It only occurs in left-hand patterns','It stalls at a higher angle of attack but lower airspeed than a coordinated stall, with an abrupt roll and spin entry','It gives the pilot additional warning through buffeting','It only occurs with flaps extended'],
       correct:1, explanation:'Cross-controlled stalls occur at higher indicated airspeed than a wings-level stall, giving less warning. The uncoordinated condition creates asymmetric lift, causing an abrupt roll toward the stalled (high-AoA) wing — classic spin entry.'},
      {id:'case1q2', question:'The correct response to overshooting the base-to-final turn is:',
       options:['Increase bank angle to "slice" back to centerline','Apply inside (bottom) rudder to increase turn rate','Go around — re-enter the pattern','Reduce power to descend faster and get aligned'],
       correct:2, explanation:'If you overshoot final and cannot safely correct with a shallow bank, go around. Never increase bank angle past 30° in the pattern, and never apply inside rudder (uncoordinated) to steepen the turn.'}
    ]
  },
  {
    id:'case2',
    title:'Crosswind Runway Excursion',
    subtitle:'Cessna 172, Rowan County Airport, NC',
    category:'Loss of Directional Control',
    hazard:'Crosswind landing rollout',
    severity:'serious',
    faaRef:'NTSB ERA-type; FAA-H-8083-3C Ch 9',
    icon:'\U0001f4a8',
    color:'#EA580C',
    aircraft:'Cessna 172S',
    pilot:'Student pilot on solo, 45 hours total',
    date:'Composite scenario based on NTSB accident data',
    brief:'Student pilot on solo cross-country lost directional control during crosswind landing rollout when wind gusted. Aircraft departed runway surface into a grass drainage ditch, collapsing the nose gear.',
    weather:'Wind 300° at 14G22, Runway 27 in use (crosswind ~12 knots from right)',
    narrative:`The student pilot, cleared for solo cross-country, arrived at the destination airport with a reported crosswind component of 10–14 knots — near the student's demonstrated ability. The student correctly set up for a crosswind approach using wing-low technique. Touchdown was reported good by a witness. However, as the aircraft decelerated through approximately 30 knots on rollout, a gust pushed the aircraft left. The student did not maintain full upwind (right) aileron or right rudder, and the aircraft weathervaned into the wind, departing the runway left into a drainage ditch. The nose gear collapsed. The student was uninjured.`,
    probableCause:'Failure to maintain adequate directional control during the landing rollout in gusting crosswind conditions. Contributing factor: student\'s limited experience with gusty crosswind conditions.',
    lessons:[
      'Crosswind control inputs must be MAINTAINED and INCREASED throughout the rollout as airspeed decreases',
      'As speed decreases, aileron effectiveness decreases — more input is needed to counter the same wind force',
      'Know your demonstrated crosswind limit — and add buffer for gusts',
      'A CFI should not solo students in conditions near their limits without direct supervision'
    ],
    quiz:[
      {id:'case2q1', question:'As a crosswind landing aircraft decelerates during rollout, the required aileron input to counter the wind should:',
       options:['Decrease as the wing surfaces are no longer generating lift','Stay constant throughout','Increase — less aerodynamic effectiveness requires more deflection to achieve the same effect','Be replaced by brake input only'],
       correct:2, explanation:'As airspeed decreases, aileron effectiveness decreases proportionally. More aileron deflection is needed to generate the same control moment. Full upwind aileron is needed throughout rollout.'},
      {id:'case2q2', question:'A gusting crosswind adds which primary challenge beyond a steady crosswind?',
       options:['It changes the crosswind component direction','Gusts create sudden, unexpected side forces requiring immediate pilot response — if the pilot is slow to react, the aircraft weathervanes','It reduces the headwind component','It makes ATIS unreliable'],
       correct:1, explanation:'Gusts create sudden, unpredictable increases in crosswind force. During rollout, a gust can turn the aircraft faster than a slow pilot response can counter. This is why students need extra margin below demonstrated crosswind limits.'}
    ]
  },
  {
    id:'case3',
    title:'Engine Failure After Takeoff — Wrong Decision',
    subtitle:'Piper PA-28-181, KCLT vicinity, NC',
    category:'Engine Failure / Pilot Decision',
    hazard:'Attempted return to runway below safe altitude',
    severity:'fatal',
    faaRef:'NTSB EXA-type; FAA-H-8083-3C Ch 18',
    icon:'\U0001f6a8',
    color:'#DC2626',
    aircraft:'Piper PA-28-181 Archer',
    pilot:'Private pilot, 891 hours total, 240 hours in type',
    date:'Composite scenario based on NTSB accident data',
    brief:'Pilot experienced engine roughness immediately after takeoff, attempted 180° turn to return to runway at 400 ft AGL. Aircraft stalled and spun into terrain.',
    weather:'VMC, calm winds, clear',
    narrative:`The pilot departed on a local flight. Witnesses reported engine roughness beginning at approximately 300–400 ft AGL. Rather than landing straight ahead on the departure end of the runway or in a field ahead, the pilot initiated a left turn back toward the runway. At approximately 400 ft AGL and in a 45° bank, the aircraft stalled and entered a left spin. Rotation continued for approximately 1.5 turns before impact. The pilot was fatally injured. Post-accident investigation found carburetor ice consistent with the conditions — the morning was cool with high humidity. The engine would likely have been restored with carb heat, but the pilot never had the opportunity.`,
    probableCause:'Loss of aircraft control during an attempted low-altitude turn back to the runway following partial power loss. Spatial disorientation and fixation on returning to the runway distracted the pilot from aircraft control.',
    lessons:[
      'Below ~1,000 ft AGL, never attempt to return to the runway — the physics make it nearly always unsurvivable',
      'Partial power loss does not always mean you must land immediately — consider carb heat, troubleshoot while maintaining best glide',
      'The "impossible turn" has claimed hundreds of pilots — the accident record is unambiguous',
      'Land straight ahead in the best available area — even a mediocre forced landing is survivable; a stall/spin at 400 ft is not'
    ],
    quiz:[
      {id:'case3q1', question:'Why does the "impossible turn" — attempting to return to the runway from 400 ft AGL after engine failure — almost always result in a fatal accident?',
       options:['The turn radius requires more runway than is available','The bank angle required to execute a 200°+ turn in the available altitude reduces lift, and a slow/distracted pilot stalls the aircraft above the turn','ATC will not provide traffic separation for the maneuver','The aircraft cannot maintain altitude in the turn'],
       correct:1, explanation:'The turn from pattern altitude back to the runway requires a 200°+ change of direction, typically needing bank angles of 45° or more. At slow climb speed near Vx/Vy in a steep bank, stall speed is elevated and margin is minimal. The result is almost always a stall/spin with zero recovery altitude.'},
      {id:'case3q2', question:'The morning conditions (cool temperature, high humidity) in this accident point to what likely cause of the engine roughness?',
       options:['Magneto failure','Fuel contamination','Carburetor ice','Loose primer'],
       correct:2, explanation:'Cool temperatures combined with high humidity are ideal carburetor ice conditions. Carb ice forms in the venturi throat without warning and can cause significant power loss. Application of carb heat would likely have resolved it — but the pilot never attempted it, fixated instead on returning to the runway.'}
    ]
  },
  {
    id:'case4',
    title:'Fuel Exhaustion — PA-28-140',
    subtitle:'Piper PA-28-140, Cabarrus County area, NC',
    category:'Fuel Management',
    hazard:'Engine failure due to fuel exhaustion',
    severity:'serious',
    faaRef:'NTSB FAT-type; FAA-H-8083-3C Ch 18',
    icon:'\u26fd',
    color:'#EA580C',
    aircraft:'Piper PA-28-140 Cherokee',
    pilot:'Private pilot, 203 hours total, 89 hours in type',
    date:'Composite scenario based on NTSB accident data',
    brief:'Pilot conducted an extended cross-country without accounting for fuel reserve. Engine failed 14 miles from destination. Forced landing in a field with minor injuries.',
    weather:'VFR, light winds, clear — no weather factor',
    narrative:`The pilot departed on a 3-leg cross-country. The first two legs were longer than planned due to headwinds. The pilot did not recalculate fuel required for the third leg. Fuel gauges were "near empty" but the pilot believed enough fuel remained to complete the final 25-minute leg. The engine lost power 14 miles from destination. The pilot executed a forced landing in a plowed field; the aircraft nosed over due to the soft surface. The pilot and passenger sustained minor injuries. Post-accident inspection found zero usable fuel remaining in both tanks. The PA-28-140 has approximately 50 usable gallons total (two 25-gallon tanks), burning approximately 8–9 gph at cruise power.`,
    probableCause:'Improper preflight fuel planning and failure to obtain additional fuel during the trip when significant headwinds were encountered. Contributing factor: overreliance on fuel gauges, which are notoriously inaccurate in small aircraft.',
    lessons:[
      'Fuel gauges in small aircraft are NOT required to be accurate except when showing EMPTY — always calculate fuel based on time and burn rate',
      'FAR 91.151: Day VFR requires fuel to destination plus 30 minutes at normal cruise; plan more than the legal minimum',
      'Any significant headwind alters fuel burn — recalculate en route',
      'The PA-28-140 burns ~8–9 gph at 75% power — know your aircraft\'s specific fuel burn and always verify pre-flight'
    ],
    quiz:[
      {id:'case4q1', question:'FAR 91.151 requires VFR day flights to carry enough fuel to fly to the destination and then for:',
       options:['20 minutes at cruise power','30 minutes at normal cruise','45 minutes at normal cruise','1 hour at cruise power'],
       correct:1, explanation:'FAR 91.151: Day VFR — fuel to destination plus 30 minutes at normal cruise power. Night VFR — plus 45 minutes. These are minimums; wise pilots plan for significantly more margin, especially with variable winds.'},
      {id:'case4q2', question:'Why are small aircraft fuel gauges unreliable for navigation planning?',
       options:['They measure volume, not weight','FAA only requires them to be accurate at the EMPTY indication — they can be significantly off at other readings','They are affected by altitude changes','They only work on the ground'],
       correct:1, explanation:'FAA requires fuel gauges to be accurate only at empty. A gauge reading "half" could indicate 40% or 60% of fuel — you cannot rely on it for planning. Always plan using time × fuel flow from a known full quantity.'}
    ]
  },
  {
    id:'case5',
    title:'Runway Incursion at Non-Towered Airport',
    subtitle:'KJQF, Chesterfield County Airport, SC',
    category:'Runway Incursion / CRM',
    hazard:'Traffic conflict on runway',
    severity:'serious',
    faaRef:'NTSB SEA-type; FAA-H-8083-3C Ch 2, 8',
    icon:'\U0001f6eb',
    color:'#F59E0B',
    aircraft:'Piper PA-28-140 and Cessna 172',
    pilot:'Two aircraft involved; both Private pilots',
    date:'Composite scenario based on NTSB accident data',
    brief:'Two aircraft had a near-collision on Runway 23 at KJQF. Landing aircraft had to execute a go-around over a departing aircraft that had taken the runway without adequate separation.',
    weather:'VFR, light and variable winds',
    narrative:`Aircraft 1 (PA-28-140) announced final for Runway 23 on CTAF. Aircraft 2 (C-172) was holding short Runway 23. Aircraft 2 announced "taking the runway" without explicitly confirming the landing aircraft's position or distance. Aircraft 1 was approximately 0.5 mile final when Aircraft 2 began its takeoff roll. Aircraft 1 saw Aircraft 2 and executed an immediate go-around, passing over Aircraft 2 with approximately 50 feet of vertical separation at the runway threshold. No contact. Investigation found Aircraft 2 had incorrectly assessed Aircraft 1's distance as "further away." Aircraft 2's pilot reported not hearing the "final" call.`,
    probableCause:'Failure to ensure adequate separation before entering the runway at a non-towered airport. Contributing: CTAF monitoring lapse and poor distance estimation.',
    lessons:[
      'At non-towered airports, announcing does not substitute for visual verification — look before taking the runway',
      'A landing aircraft on final has established priority in the pattern — assess their distance accurately before departing',
      '"Traffic in sight" is a mental commitment — if you cannot see the traffic, do not assume the runway is clear',
      'Go-arounds save lives — the pilot of Aircraft 1 executed exactly the right response'
    ],
    quiz:[
      {id:'case5q1', question:'At a non-towered airport, before taking the active runway for departure you should:',
       options:['Announce your intention and begin rolling','Announce, visually scan the final approach course for traffic, confirm runway is clear, then enter','Wait for ATC clearance','Set transponder to 1200 and proceed'],
       correct:1, explanation:'At non-towered airports, ATC does not provide separation. You must announce AND visually verify. Look down final — do not rely solely on radio calls since aircraft may not be communicating or you may have missed a call.'},
      {id:'case5q2', question:'A landing aircraft on final has which right of way status relative to a departing aircraft?',
       options:['The departing aircraft has priority as it has more energy','The landing aircraft has the right of way — an aircraft on final approach has priority over aircraft taxiing or holding','Both have equal priority and must self-separate by radio','It depends on aircraft size'],
       correct:1, explanation:'An aircraft on final approach has priority over ground traffic. FAR 91.113 establishes right-of-way rules, and a landing aircraft in the pattern established on final takes priority over a departing aircraft that has not yet taken the runway.'}
    ]
  },
  {
    id:'case6',
    title:'Loss of Control — Ground Reference',
    subtitle:'Piper Cherokee, training area, NC',
    category:'LOC / Ground Reference Maneuver',
    hazard:'Distraction and low altitude during ground reference maneuver',
    severity:'serious',
    faaRef:'NTSB SEA-type; FAA-H-8083-3C Ch 7',
    icon:'\U0001f4cd',
    color:'#7C3AED',
    aircraft:'Piper PA-28-140',
    pilot:'Student pilot with CFI aboard, 28 hours total',
    date:'Composite scenario based on NTSB accident data',
    brief:'During turns around a point, the student became fixated on the ground reference and allowed altitude to decrease to 400 ft AGL. Bank angle reached 60° in the downwind segment. CFI recovered with insufficient altitude.',
    weather:'Clear, winds 15 knots from south',
    narrative:`The student was practicing turns around a point at approximately 1,000 ft AGL. In the downwind segment, where a strong tailwind greatly increased groundspeed and required a steeper bank to maintain track, the student increased bank to approximately 60° while simultaneously allowing the nose to drop. Altitude decreased from 1,000 ft to approximately 400 ft before the CFI took control. The steep bank combined with nose-low attitude created a developing spiral. The CFI recovered from the spiral at 350 ft AGL with minimal margin. Post-flight analysis confirmed the student was watching the point on the ground, not monitoring altitude or airspeed.`,
    probableCause:'Student fixation on the ground reference point led to neglect of altitude, airspeed, and bank angle. CFI was slow to recognize the developing situation.',
    lessons:[
      'Ground reference maneuvers must be performed at proper altitude (600–1,000 ft AGL recommended) and never below 500 ft AGL',
      'Scan: ground reference → instruments → ground reference. Never fixate on the ground for more than 2–3 seconds',
      'In a tailwind segment, groundspeed is highest — steeper bank is required, but it must be accompanied by nose-up back pressure to maintain altitude',
      'The spiral is a common unintended result of steep bank + nose-low attitude — recognize and recover early'
    ],
    quiz:[
      {id:'case6q1', question:'During turns around a point, the steepest bank occurs in which wind segment?',
       options:['Headwind — the aircraft is slow over the ground','Crosswind — the wind is perpendicular to the track','Tailwind — the aircraft is moving fastest over the ground and covers the most arc per unit time','The bank is constant throughout the maneuver'],
       correct:2, explanation:'In the tailwind segment, groundspeed is highest, meaning the aircraft covers the turning arc fastest. To maintain a constant radius around the point, a steeper bank is required to keep up with the angular rate.'},
      {id:'case6q2', question:'Ground reference maneuvers should be practiced at what altitude AGL?',
       options:['200–400 ft AGL for best visual reference','600–1,000 ft AGL','At least 3,000 ft AGL for safety','Pattern altitude only'],
       correct:1, explanation:'FAA recommends 600–1,000 ft AGL for ground reference maneuvers. This provides adequate visual reference to the ground feature while maintaining safe recovery altitude. Never descend below 500 ft AGL during training maneuvers.'}
    ]
  },
  {
    id:'case7',
    title:'Landing Long — Overrun',
    subtitle:'Cessna 172, short grass strip, NC Mountains',
    category:'Runway Excursion / Performance Planning',
    hazard:'Failure to go-around from long, fast landing',
    severity:'serious',
    faaRef:'NTSB MIA-type; FAA-H-8083-3C Ch 9',
    icon:'\U0001f33f',
    color:'#16A34A',
    aircraft:'Cessna 172N',
    pilot:'Private pilot, 520 hours, 10 hours in this aircraft',
    date:'Composite scenario based on NTSB accident data',
    brief:'Pilot landed long and fast on a 2,400-foot grass strip at a mountain airport. Elected not to go-around when high. Ran off the departure end and struck a fence. One serious injury.',
    weather:'Hot (DA 7,500 ft), light tailwind, 2,400 ft grass strip at 3,100 ft MSL',
    narrative:`The pilot was landing at a private mountain grass strip unfamiliar to him. Density altitude was approximately 7,500 ft. The pilot arrived high on final and elected to "salvage" the landing rather than go-around. Touchdown occurred 800 feet beyond the runway threshold with approximately 75 knots airspeed. Braking was applied but the aircraft overran the 2,400-foot strip, struck a fence post at the departure end, and sustained substantial damage. The passenger sustained a serious arm fracture. Review of POH performance charts for the C-172N at the given density altitude and weight indicated a required landing distance of approximately 2,100 feet over a 50-foot obstacle — leaving only 300 feet margin, before accounting for the long landing.`,
    probableCause:'Failure to execute a go-around from an unstabilized, long, fast approach. Contributing: density altitude effect on landing performance, unfamiliar airport, and pilot decision to continue an unstabilized approach.',
    lessons:[
      'High density altitude dramatically reduces aircraft performance — compute landing distance for every flight, not just for flight planning',
      '800 feet of float consumed nearly one-third of the runway before braking even began',
      'The decision to go-around must be made by 500 ft AGL — beyond that the window is closing rapidly',
      '"Salvaging" an unstabilized approach is one of the most common links in fatal accident chains'
    ],
    quiz:[
      {id:'case7q1', question:'Density altitude is a function of:',
       options:['Pressure altitude and temperature','MSL elevation and humidity only','Magnetic variation and wind','Airport elevation only'],
       correct:0, explanation:'Density altitude = pressure altitude corrected for non-standard temperature. High temperature and/or high altitude reduce air density, which reduces engine power and aerodynamic lift — increasing takeoff roll, reducing climb rate, and increasing landing speed.'},
      {id:'case7q2', question:'A pilot who lands 800 feet beyond the threshold at 75 knots (instead of the normal 65 knots and threshold crossing) will experience approximately what increase in landing roll?',
       options:['5–10% increase','15–25% increase','A 35–50% or greater increase due to higher speed and reduced stopping distance','Negligible difference if hard braking is applied'],
       correct:2, explanation:'Kinetic energy scales with the SQUARE of speed. 75 vs 65 knots = (75/65)² ≈ 1.33× the kinetic energy. Combined with 800 feet less runway available, the situation is severe — often unsurvivable on short strips.'}
    ]
  },
  {
    id:'case8',
    title:'VFR into IMC — Night Flight',
    subtitle:'Piper Cherokee 180, coastal NC',
    category:'Inadvertent IMC / Spatial Disorientation',
    hazard:'VFR flight into night IMC',
    severity:'fatal',
    faaRef:'NTSB ATL-type; FAA-H-8083-3C Ch 18',
    icon:'\U0001f319',
    color:'#1D4ED8',
    aircraft:'Piper PA-28-180 Cherokee',
    pilot:'Private pilot, night current, 445 hours total',
    date:'Composite scenario based on NTSB accident data',
    brief:'Pilot departed VFR at night into coastal scud and fog. Spatial disorientation led to a graveyard spiral. Aircraft broke up in flight. Pilot fatally injured.',
    weather:'Night, coastal fog, broken ceiling 800 ft, visibility 1/2 mile in mist — deteriorating',
    narrative:`The pilot departed for a night cross-country flight along the coastal plain of North Carolina. Pre-departure weather showed coastal fog advisory with potential for rapid deterioration. The pilot filed no flight plan and did not receive a weather briefing from FSS. Shortly after departure, the aircraft encountered low-lying coastal fog and mist. Witnesses on the ground reported the aircraft's lights making erratic maneuvers. Radar data showed the aircraft in a right spiral that increased from a slight descent to a 4,000 fpm descent over 90 seconds. The aircraft exceeded Vne during the spiral. Wreckage was distributed over a 300-meter area consistent with in-flight breakup. The pilot was fatally injured.`,
    probableCause:'Continued VFR flight into IMC conditions at night, leading to spatial disorientation and uncontrolled descent. Contributing: failure to obtain weather briefing, failure to file flight plan.',
    lessons:[
      'Night VFR into IMC is among the most lethal of all accident scenarios — there is essentially no visual recovery from spatial disorientation without instrument training',
      'Coastal and mountain fog can form within minutes and is often not captured by METAR',
      'The "get-there-itis" pressure of night flights in deteriorating weather must be recognized and resisted — no flight is worth your life',
      'Get a weather briefing every time; check PIREPs; know your personal minimums and ADD buffer'
    ],
    quiz:[
      {id:'case8q1', question:'Spatial disorientation is especially dangerous because:',
       options:['It only occurs in turbulent conditions','The pilot\'s vestibular system creates compelling physical sensations of coordinated flight that contradict what the instruments show — the pilot trusts their body over the panel','It prevents radio communication','It only affects night current pilots'],
       correct:1, explanation:'The vestibular system cannot detect slow turns — the graveyard spiral begins with a gradual, undetected bank that builds until the pilot "feels" it as a straight descent. By then, the instinct to pull back (which tightens the spiral) is almost irresistible without instrument training.'},
      {id:'case8q2', question:'What would have most likely prevented this accident?',
       options:['A later departure time','Flying at a higher altitude','Obtaining a weather briefing, recognizing the deteriorating coastal fog, and postponing or canceling the flight','Filing a flight plan'],
       correct:2, explanation:'A weather briefing would have revealed the coastal fog advisory. The decision to go or no-go based on accurate weather information is the critical link. The accident chain starts with the decision to launch without adequate weather knowledge.'}
    ]
  }
];
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'a', encoding='utf-8') as f:
    f.write(part8)
print(f"Part 8 written: {len(part8)} chars")
