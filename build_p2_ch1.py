ch1 = r"""
// ── Phase 2 SVG: PAVE / ADM Risk Model ──────────────────────────
DIAGRAMS.paveModel = `<svg viewBox="0 0 380 280" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:380px;font-family:Nunito,sans-serif">
  <rect width="380" height="280" fill="#F8FAFF" rx="12"/>
  <text x="190" y="22" text-anchor="middle" fill="#0C1B33" font-size="13" font-weight="bold">PAVE Risk Assessment Checklist</text>
  <!-- Pilot box -->
  <rect x="10" y="32" width="175" height="110" rx="12" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="2"/>
  <text x="97" y="54" text-anchor="middle" fill="#1D4ED8" font-size="14" font-weight="900">P — Pilot</text>
  <text x="22" y="72" fill="#1E3A5F" font-size="10">• Personal minimums met?</text>
  <text x="22" y="86" fill="#1E3A5F" font-size="10">• Currency (90-day, IFR, night)</text>
  <text x="22" y="100" fill="#1E3A5F" font-size="10">• IMSAFE checklist complete</text>
  <text x="22" y="114" fill="#1E3A5F" font-size="10">• Recent experience in type</text>
  <text x="22" y="128" fill="#1E3A5F" font-size="10">• Fatigue / stress / medications</text>
  <!-- Aircraft box -->
  <rect x="195" y="32" width="175" height="110" rx="12" fill="#DCFCE7" stroke="#16A34A" stroke-width="2"/>
  <text x="282" y="54" text-anchor="middle" fill="#16A34A" font-size="14" font-weight="900">A — Aircraft</text>
  <text x="207" y="72" fill="#14532D" font-size="10">• ADs complied with?</text>
  <text x="207" y="86" fill="#14532D" font-size="10">• Annual / 100-hr current</text>
  <text x="207" y="100" fill="#14532D" font-size="10">• Equipment for the flight?</text>
  <text x="207" y="114" fill="#14532D" font-size="10">• Performance margins met?</text>
  <text x="207" y="128" fill="#14532D" font-size="10">• MEL items and limitations</text>
  <!-- enVironment box -->
  <rect x="10" y="152" width="175" height="110" rx="12" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>
  <text x="97" y="174" text-anchor="middle" fill="#B45309" font-size="14" font-weight="900">V — enVironment</text>
  <text x="22" y="192" fill="#78350F" font-size="10">• Weather: VFR mins met?</text>
  <text x="22" y="206" fill="#78350F" font-size="10">• Terrain and airspace</text>
  <text x="22" y="220" fill="#78350F" font-size="10">• Destination airport condition</text>
  <text x="22" y="234" fill="#78350F" font-size="10">• NOTAMs reviewed</text>
  <text x="22" y="248" fill="#78350F" font-size="10">• Density altitude calculated</text>
  <!-- External pressures box -->
  <rect x="195" y="152" width="175" height="110" rx="12" fill="#FFE4E6" stroke="#F43F5E" stroke-width="2"/>
  <text x="282" y="174" text-anchor="middle" fill="#9F1239" font-size="14" font-weight="900">E — External</text>
  <text x="207" y="192" fill="#881337" font-size="10">• Passenger pressure to go?</text>
  <text x="207" y="206" fill="#881337" font-size="10">• Schedule / time pressure</text>
  <text x="207" y="220" fill="#881337" font-size="10">• "Get-there-itis" present?</text>
  <text x="207" y="234" fill="#881337" font-size="10">• External forces on decision</text>
  <text x="207" y="248" fill="#881337" font-size="10">• Alternative plans ready?</text>
</svg>`;

// ── Ch 1: Introduction to Flight Training ────────────────────────
const m_ch1 = {
  id:'ch1', act:1, title:'Introduction to Flight Training',
  subtitle:'Regulations, learning, ADM, and risk management',
  icon:'\U0001f393', color:'#1D4ED8', bgColor:'#DBEAFE',
  prerequisites:[], xpReward:80, estimatedMin:25,
  faaRef:'FAA-H-8083-3C Ch 1',
  sections:[
    {
      id:'ch1s1', title:'Learning to Fly — The Regulatory Framework',
      content:`<div class="lesson-content">
<p>Learning to fly is governed by a structured regulatory framework designed to ensure that every certificated pilot meets a consistent standard of knowledge, skill, and risk awareness. Understanding this framework is not just a test requirement — it defines the rules you will operate under for your entire flying career.</p>
<h3>The Pilot Certificate Hierarchy</h3>
<p>The FAA issues pilot certificates in tiers, each requiring progressive knowledge and skill:</p>
<ul>
  <li><strong>Student Pilot Certificate:</strong> Required to solo. No written test, but a medical and endorsement from a CFI. Issued under FAR Part 61.</li>
  <li><strong>Recreational Pilot:</strong> Limited to 180 HP aircraft, Class G/E airspace, day VFR, within 50 nm of home airport. Rarely pursued.</li>
  <li><strong>Private Pilot Certificate (PPL):</strong> The primary goal for most new pilots. Allows flight for personal or business travel (not for hire). Requires 40 hours under Part 61 (35 under Part 141), including 10 solo hours.</li>
  <li><strong>Instrument Rating:</strong> Adds privilege to fly in IMC under IFR. Requires PPL, 50 PIC cross-country hours, 40 hours of actual or simulated instrument time.</li>
  <li><strong>Commercial Pilot Certificate:</strong> Allows flight for compensation. Requires 250 hours total time under Part 61.</li>
</ul>
<h3>Part 61 vs. Part 141</h3>
<p>Flight training can occur under two FAR structures:</p>
<ul>
  <li><strong>Part 61:</strong> Flexible, self-paced training with a CFI. No fixed curriculum structure required. Minimum 40 hours for PPL. Majority of small flight schools and CFIs operate under Part 61.</li>
  <li><strong>Part 141:</strong> FAA-approved structured curriculum at an approved school. Minimum 35 hours for PPL. More structured with stage checks and standardized syllabi. Required for some airline pathways.</li>
</ul>
<div class="callout">📋 <strong>At KJQF under Part 61:</strong> You will need a minimum of 40 flight hours, including 20 hours of dual instruction and 10 hours of solo flight, with specific cross-country and night requirements. Your actual time will likely be higher — the national average is around 65–70 hours to certificate.</div>
<h3>The Knowledge Test (Written)</h3>
<p>Before your practical test (checkride), you must pass the FAA Private Pilot Knowledge Test — a 60-question multiple-choice exam drawn from the FAA question bank. Minimum passing score: <strong>70%</strong>. Valid for 24 months. The test covers regulations, airspace, weather, aircraft systems, navigation, and aeronautical decision making.</p>
<h3>The Required Documents — ARROW</h3>
<p>Before every flight, verify the aircraft has its required documents aboard. The mnemonic <strong>ARROW</strong>:</p>
<ul>
  <li><strong>A</strong> — Airworthiness Certificate (never expires, must be displayed)</li>
  <li><strong>R</strong> — Registration Certificate (3-year renewal)</li>
  <li><strong>R</strong> — Radio Station License (required for international flight)</li>
  <li><strong>O</strong> — Operating Limitations (POH/AFM in the aircraft)</li>
  <li><strong>W</strong> — Weight and Balance data</li>
</ul>
<h3>IMSAFE Personal Checklist</h3>
<p>Before every flight, the pilot must self-evaluate fitness to fly:</p>
<ul>
  <li><strong>I</strong>llness — Any symptoms today?</li>
  <li><strong>M</strong>edication — Any drugs (Rx or OTC) that could impair?</li>
  <li><strong>S</strong>tress — Significant emotional stress affecting focus?</li>
  <li><strong>A</strong>lcohol — 8 hours since last drink (FAA); 12–24 hours is professional standard. BAC below 0.04%</li>
  <li><strong>F</strong>atigue — Well-rested? Less than 8 hours of sleep = impaired performance</li>
  <li><strong>E</strong>ating — Well fed? Hypoglycemia degrades decision-making</li>
</ul>
<div class="danger-callout">\u26a0\ufe0f <strong>Alcohol and flying:</strong> FAR 91.17 prohibits flight within 8 hours of consuming alcohol and while BAC is 0.04% or greater. But the physiological reality is that impairment begins with the first drink and continues well beyond 8 hours for heavy consumption. The professional standard is 12–24 hours.</div>
</div>`
    },
    {
      id:'ch1s2', title:'The Learning Process & ADM',
      content:`<div class="lesson-content">
<p>Flight training is more than accumulating hours. Understanding how you learn — and the cognitive biases that affect pilot decision making — makes you a safer, faster-progressing pilot.</p>
<h3>How Skills Are Learned</h3>
<p>Skill acquisition follows a predictable progression:</p>
<ol>
  <li><strong>Cognitive stage:</strong> You are consciously thinking about every input. Control movements are deliberate and often awkward. Flying feels like you're managing a dozen things at once.</li>
  <li><strong>Associative stage:</strong> Patterns form. You stop thinking about each input separately and begin associating actions with outcomes. The approach starts to "feel" consistent.</li>
  <li><strong>Automatic stage:</strong> Skilled performance becomes automatic, freeing mental capacity for higher-level tasks like navigation, radio calls, and traffic scan.</li>
</ol>
<p>Most Private Pilot skills reach the associative stage by checkride. True automaticity comes with hundreds of hours.</p>
<h3>Aeronautical Decision Making (ADM)</h3>
<p>ADM is the systematic approach to the mental process of evaluating a situation and determining the best course of action. It is the cognitive process that separates safe pilots from accident statistics.</p>
<p>The FAA's <strong>DECIDE model</strong> provides a structured ADM framework:</p>
<ul>
  <li><strong>D</strong>etect — Recognize that a change has occurred (weather worsening, low fuel, etc.)</li>
  <li><strong>E</strong>stimate — Assess the need to react</li>
  <li><strong>C</strong>hoose — Choose an outcome (continue, divert, return, land)</li>
  <li><strong>I</strong>dentify — Identify the actions needed</li>
  <li><strong>D</strong>o — Implement the actions</li>
  <li><strong>E</strong>valuate — Evaluate the effects — is the situation improving?</li>
</ul>
<h3>Hazardous Attitudes</h3>
<p>The FAA identifies five hazardous attitudes that impair ADM. Every pilot should recognize these in themselves:</p>
<ul>
  <li><strong>Anti-authority:</strong> "Don't tell me what to do." Rules and regulations are seen as obstacles. <em>Antidote: Follow the rules — they are usually right.</em></li>
  <li><strong>Impulsivity:</strong> "Do something — quickly!" Acting without thinking through options. <em>Antidote: Not so fast. Think first.</em></li>
  <li><strong>Invulnerability:</strong> "It won't happen to me." Underestimating risk because accidents always happen to others. <em>Antidote: It could happen to me.</em></li>
  <li><strong>Macho:</strong> "I can do it." Taking unnecessary risks to prove ability. <em>Antidote: Taking chances is foolish.</em></li>
  <li><strong>Resignation:</strong> "What's the use?" Giving up control when things go wrong. <em>Antidote: I am not helpless — I can make a difference.</em></li>
</ul>
<div class="callout">&#127775; <strong>Self-assessment:</strong> Before your next flight, honestly identify which hazardous attitude you are most prone to. Awareness is the first step in mitigation.</div>
<h3>Situational Awareness</h3>
<p>Situational awareness (SA) is knowing what is happening around you at all times — where you are, where you're going, what the aircraft is doing, and what threats are developing. SA loss is a precursor to most accidents. Threats to SA:</p>
<ul>
  <li>Task saturation (doing too many things at once)</li>
  <li>Channelized attention (fixating on one problem)</li>
  <li>Distraction (passenger question, unfamiliar radio call)</li>
  <li>Complacency (familiarity breeding inattention)</li>
</ul>
</div>`
    },
    {
      id:'ch1s3', title:'Risk Management & the PAVE Checklist',
      content:`<div class="lesson-content">
<p>Risk management is the systematic process of identifying hazards, assessing the risks they create, and implementing mitigations. For a Part 61 private pilot student at KJQF, risk management is the daily practice of deciding whether a planned flight is appropriate given all current factors.</p>
<h3>The PAVE Framework</h3>
<p>PAVE is a pre-flight risk assessment tool that systematically examines four risk categories:</p>
<div class="diagram-container">
  <div class="diagram-header">&#9745; PAVE Risk Checklist</div>
  <div style="padding:16px">${DIAGRAMS.paveModel}</div>
</div>
<h3>Personal Minimums</h3>
<p>FAA legal minimums (e.g., 3SM visibility day VFR in Class G) represent the absolute floor of legality — not a target for student pilots. Personal minimums should be significantly more conservative:</p>
<ul>
  <li><strong>Visibility:</strong> A new PPL student should operate with at least 5SM visibility, not the legal 3SM minimum</li>
  <li><strong>Ceiling:</strong> 3,000 ft AGL minimum for students; higher for cross-country</li>
  <li><strong>Crosswind:</strong> No more than 75% of demonstrated crosswind until 50+ hours experience</li>
  <li><strong>Night:</strong> Not solo at night until specifically trained and endorsed</li>
  <li><strong>Wind:</strong> Calm to 10 knots for early solos; build up gradually</li>
</ul>
<div class="callout">&#128161; <strong>Personal minimums are not weakness — they are engineering.</strong> Setting limits in advance removes in-flight pressure to "push through." Write your minimums down, share them with your family, and stick to them regardless of schedule pressure.</div>
<h3>Single-Pilot Resource Management (SRM)</h3>
<p>In multi-crew aviation, Crew Resource Management (CRM) distributes tasks and cross-checks between pilots. As a single pilot, SRM means using all available resources — passengers (as lookouts), avionics, ATC, preflight planning — to manage workload.</p>
<p>Key SRM practices:</p>
<ul>
  <li>Use ATC flight following for cross-countries — a second set of eyes and radar coverage</li>
  <li>Brief passengers: "Tell me if you see other aircraft" — they can help with visual scan</li>
  <li>Checklist discipline: Never fly from memory alone for critical items</li>
  <li>Automation management: Even a basic GPS/moving map reduces navigational workload</li>
</ul>
<h3>The 5P Model</h3>
<p>An alternative to PAVE, the 5P model provides a continuous (not just pre-flight) risk check:</p>
<ul>
  <li><strong>P</strong>lan — Is the original plan still valid?</li>
  <li><strong>P</strong>lane — Is the aircraft performing normally?</li>
  <li><strong>P</strong>ilot — Am I still sharp?</li>
  <li><strong>P</strong>assengers — Are they affecting my decisions?</li>
  <li><strong>P</strong>rogramming — Is the avionics/GPS reflecting my current plan?</li>
</ul>
<p>Apply the 5P check at key decision gates: pre-departure, top of climb, mid-route, beginning of descent, and final approach. Any "no" answer triggers a reassessment.</p>
</div>`
    }
  ],
  quiz:[
    {id:'ch1q1', question:'Under FAR Part 61, the minimum flight experience required for a Private Pilot Certificate is:',
     options:['20 hours total, 10 hours solo','40 hours total, including 20 hours dual and 10 hours solo','35 hours total, including 15 hours dual','50 hours total, 20 hours cross-country'],
     correct:1, explanation:'Part 61 requires 40 hours total including at least 20 hours of flight training with an instructor and 10 hours of solo flight, plus specific requirements for cross-country, night, and instrument time.'},
    {id:'ch1q2', question:'The ARROW mnemonic for required aircraft documents includes:',
     options:['Airworthiness, Registration, Radio, Operating limitations, Weight & Balance','Altimeter, Registration, Radio, Owner manual, Weight chart','Airworthiness, Runway charts, Radio, Operations, Weight limits','Annual inspection, Registration, Radio, Operations, Written test'],
     correct:0, explanation:'ARROW: Airworthiness certificate, Registration, Radio station license (for international), Operating limitations (POH/AFM), Weight and balance data. All must be on board.'},
    {id:'ch1q3', question:'The FAA minimum score to pass the Private Pilot Knowledge Test is:',
     options:['80%','75%','70%','65%'],
     correct:2, explanation:'The FAA Private Pilot Knowledge Test requires a minimum score of 70%. The test consists of 60 questions and is valid for 24 months from the date of testing.'},
    {id:'ch1q4', question:'FAR 91.17 prohibits pilot-in-command duties within how many hours of consuming alcohol?',
     options:['4 hours','6 hours','8 hours','12 hours'],
     correct:2, explanation:'FAR 91.17 requires 8 hours between last alcohol consumption and acting as PIC. Additionally, BAC must be below 0.04%. Professional standard is 12–24 hours.'},
    {id:'ch1q5', question:'The IMSAFE checklist is used to evaluate:',
     options:['Aircraft airworthiness before flight','Pilot personal fitness to fly','Instrument currency requirements','Approach minimums for the destination'],
     correct:1, explanation:'IMSAFE evaluates Illness, Medication, Stress, Alcohol, Fatigue, and Eating — all personal factors affecting the pilot\'s fitness to fly safely.'},
    {id:'ch1q6', question:'A pilot who says "Don\'t tell me what to do — those rules don\'t apply to me" is displaying which hazardous attitude?',
     options:['Macho','Invulnerability','Anti-authority','Impulsivity'],
     correct:2, explanation:'Anti-authority is characterized by resentment of rules, regulations, and authority. The antidote is recognizing that rules exist for good reasons and following them.'},
    {id:'ch1q7', question:'What is the primary difference between Part 61 and Part 141 flight training?',
     options:['Part 141 has higher hour requirements than Part 61','Part 141 uses an FAA-approved structured curriculum; Part 61 is more flexible — minimum 35 vs 40 hours for PPL','Part 61 requires an FAA-certified school; Part 141 allows any CFI','Part 141 is only for commercial certificate candidates'],
     correct:1, explanation:'Part 141 requires FAA approval of a structured curriculum with stage checks, allowing a reduced minimum of 35 hours for PPL. Part 61 is flexible and CFI-taught without a structured school requirement, minimum 40 hours.'},
    {id:'ch1q8', question:'The first step of the DECIDE model for aeronautical decision making is:',
     options:['Choose an outcome','Evaluate the effects','Detect that a change has occurred','Identify corrective actions'],
     correct:2, explanation:'DECIDE: Detect the change, Estimate need to react, Choose outcome, Identify actions, Do the actions, Evaluate effects. Detection of a change or problem is always the first step.'},
    {id:'ch1q9', question:'Personal minimums for a new private pilot student should be:',
     options:['Identical to FAA legal VFR minimums','Significantly more conservative than FAA legal minimums','More aggressive to build experience quickly','Set by ATC based on local airport conditions'],
     correct:1, explanation:'Personal minimums should be considerably more conservative than the legal minimums. FAA legal VFR minimums (3SM, 1,000 ft AGL) represent the absolute legal floor — not a target for inexperienced pilots.'},
    {id:'ch1q10', question:'A pilot who continues into deteriorating weather thinking "It won\'t happen to me" is displaying:',
     options:['Anti-authority','Invulnerability','Macho','Resignation'],
     correct:1, explanation:'Invulnerability is the belief that accidents happen to others, not to me. The antidote is acknowledging honestly: "It could happen to me." This attitude is a significant factor in VFR-into-IMC accidents.'},
    {id:'ch1q11', question:'The PAVE risk checklist evaluates which four categories?',
     options:['Power, Aircraft, Visibility, Equipment','Pilot, Aircraft, enVironment, External pressures','Planning, Avionics, Vertical speed, Equipment','Pilot, Altitude, Visibility, Emergency planning'],
     correct:1, explanation:'PAVE: Pilot fitness, Aircraft condition and limitations, enVironment (weather, terrain, airspace), External pressures (schedule, passengers, "get-there-itis"). All four must be evaluated before every flight.'},
    {id:'ch1q12', question:'Situational awareness (SA) loss is most commonly caused by:',
     options:['Flying at night','Task saturation, channelized attention, distraction, or complacency','Equipment malfunction','Lack of a flight plan'],
     correct:1, explanation:'SA is degraded by task saturation (too much to do), channelized attention (fixating on one thing), distraction, and complacency. Maintaining SA requires conscious effort throughout every flight.'},
    {id:'ch1q13', question:'The Airworthiness Certificate aboard an aircraft:',
     options:['Must be renewed annually','Is valid only when an annual inspection is current','Never expires and must be displayed in the aircraft','Is issued to the pilot, not the aircraft'],
     correct:2, explanation:'An Airworthiness Certificate never expires as long as the aircraft is maintained per FAR requirements. It must be displayed in the aircraft at all times. The annual inspection is a separate maintenance requirement.'},
    {id:'ch1q14', question:'Single-Pilot Resource Management (SRM) differs from multi-crew CRM in that:',
     options:['SRM requires a co-pilot','SRM uses all available resources (ATC, avionics, passengers, planning) to manage workload for one pilot','SRM only applies to IFR operations','SRM replaces the need for checklists'],
     correct:1, explanation:'SRM adapts CRM concepts to the single-pilot environment. All resources — ATC, avionics, GPS, passengers, preflight planning — are tools to manage workload and maintain situational awareness without a co-pilot.'},
    {id:'ch1q15', question:'The 5P model (Plan, Plane, Pilot, Passengers, Programming) should be applied:',
     options:['Only before departure','Only in actual IMC','Continuously at key decision points throughout the flight','Only when a problem is already apparent'],
     correct:2, explanation:'The 5P check is applied continuously at key decision gates: pre-departure, top of climb, mid-route, beginning of descent, final approach. Any "no" answer to a 5P question triggers reassessment of the plan.'}
  ]
};
MODULES.push(m_ch1);
"""

with open('C:/claude code/Airplane Flying Handbook/phase2_buffer.js', 'a', encoding='utf-8') as f:
    f.write(ch1)
print(f"Ch1 written: {len(ch1)} chars")
