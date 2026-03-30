import os

FILE_PATH = 'C:/claude code/Airplane Flying Handbook/phase3_buffer.js'

content = r"""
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
"""

with open(FILE_PATH, 'a', encoding='utf-8') as f:
    f.write(content)

size = os.path.getsize(FILE_PATH)
print(f"phase3_buffer.js file size: {size} bytes ({size / 1024:.2f} KB)")
