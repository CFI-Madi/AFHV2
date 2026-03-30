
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

// ── Phase 2 SVG: Night Vision — Scotopic vs Photopic ────────────
DIAGRAMS.nightVision = `<svg viewBox="0 0 380 320" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:380px;font-family:Nunito,sans-serif">
  <rect width="380" height="320" fill="#0C1B33" rx="12"/>
  <text x="190" y="22" text-anchor="middle" fill="white" font-size="13" font-weight="bold">Night Vision — Rod vs Cone Distribution</text>
  <!-- Eye cross-section (simplified oval) -->
  <ellipse cx="130" cy="170" rx="90" ry="70" fill="#1E3A5F" stroke="#60A5FA" stroke-width="2"/>
  <!-- Pupil -->
  <circle cx="80" cy="170" r="18" fill="#000" stroke="#94A3B8" stroke-width="1.5"/>
  <circle cx="80" cy="170" r="8" fill="#1E293B"/>
  <!-- Fovea (center of retina - photopic) -->
  <circle cx="175" cy="170" r="12" fill="#F59E0B" opacity="0.9"/>
  <text x="175" y="174" text-anchor="middle" fill="#0C1B33" font-size="8" font-weight="bold">Fovea</text>
  <!-- Peripheral retina (scotopic rods) -->
  <ellipse cx="155" cy="170" rx="70" ry="50" fill="none" stroke="#60A5FA" stroke-width="1" stroke-dasharray="4 3"/>
  <!-- Optic nerve -->
  <line x1="195" y1="175" x2="220" y2="175" stroke="#94A3B8" stroke-width="3"/>
  <text x="235" y="179" fill="#94A3B8" font-size="9">Optic nerve</text>
  <!-- Labels -->
  <text x="175" y="200" text-anchor="middle" fill="#F59E0B" font-size="9" font-weight="bold">CONES (Photopic)</text>
  <text x="175" y="212" text-anchor="middle" fill="#FBBF24" font-size="8">Day/color vision</text>
  <text x="175" y="222" text-anchor="middle" fill="#FBBF24" font-size="8">Useless at night</text>
  <!-- Right panel: off-center technique -->
  <rect x="250" y="35" width="120" height="250" fill="#1E3A5F" rx="10" stroke="#334155" stroke-width="1"/>
  <text x="310" y="56" text-anchor="middle" fill="white" font-size="11" font-weight="bold">Off-Center</text>
  <text x="310" y="69" text-anchor="middle" fill="white" font-size="11" font-weight="bold">Viewing</text>
  <line x1="260" y1="76" x2="360" y2="76" stroke="#334155" stroke-width="1"/>
  <!-- Eyeball diagram for off-center technique -->
  <circle cx="310" cy="115" r="30" fill="#0F172A" stroke="#475569" stroke-width="1.5"/>
  <!-- Fovea marked - center -->
  <circle cx="330" cy="115" r="5" fill="#F59E0B" opacity="0.7"/>
  <!-- Target star (dim object) -->
  <circle cx="283" cy="100" r="3" fill="white" opacity="0.5"/>
  <text x="278" y="97" fill="#94A3B8" font-size="8">★ dim</text>
  <!-- Arrow showing off-center gaze -->
  <line x1="310" y1="115" x2="287" y2="103" stroke="#60A5FA" stroke-width="1.5" marker-end="url(#arrowN)"/>
  <defs>
    <marker id="arrowN" markerWidth="6" markerHeight="6" refX="4" refY="3" orient="auto">
      <polygon points="0 0, 6 3, 0 6" fill="#60A5FA"/>
    </marker>
  </defs>
  <!-- Rod zone highlight -->
  <text x="310" y="160" text-anchor="middle" fill="#60A5FA" font-size="9" font-weight="bold">Look 10°-15°</text>
  <text x="310" y="172" text-anchor="middle" fill="#60A5FA" font-size="9">OFF-CENTER</text>
  <text x="310" y="184" text-anchor="middle" fill="#93C5FD" font-size="8">to use rod cells</text>
  <line x1="260" y1="194" x2="360" y2="194" stroke="#334155" stroke-width="1"/>
  <text x="310" y="210" text-anchor="middle" fill="#60A5FA" font-size="9" font-weight="bold">Rod cells</text>
  <text x="310" y="222" text-anchor="middle" fill="#93C5FD" font-size="8">120M in periphery</text>
  <text x="310" y="234" text-anchor="middle" fill="#93C5FD" font-size="8">Scotopic vision</text>
  <text x="310" y="246" text-anchor="middle" fill="#93C5FD" font-size="8">No color, great</text>
  <text x="310" y="258" text-anchor="middle" fill="#93C5FD" font-size="8">low-light sensitivity</text>
  <line x1="260" y1="266" x2="360" y2="266" stroke="#334155" stroke-width="1"/>
  <text x="310" y="279" text-anchor="middle" fill="#F59E0B" font-size="9">Dark adapt: 30 min</text>
  <text x="310" y="291" text-anchor="middle" fill="#FCA5A5" font-size="9">Bright light resets!</text>
  <!-- Bottom label -->
  <text x="130" y="258" text-anchor="middle" fill="#60A5FA" font-size="10">~120M rod cells</text>
  <text x="130" y="270" text-anchor="middle" fill="#93C5FD" font-size="9">in peripheral retina</text>
  <text x="130" y="282" text-anchor="middle" fill="#FBBF24" font-size="9">~6M cones at fovea</text>
  <text x="130" y="305" text-anchor="middle" fill="#94A3B8" font-size="8">★ Dim object visible off-center, invisible when looked at directly</text>
</svg>`;

// ── Ch 10: Night Operations ───────────────────────────────────────
const m_ch10 = {
  id:'ch10', act:2, title:'Night Operations',
  subtitle:'Vision physiology, equipment, illusions, and risk management',
  icon:'\U0001f319', color:'#1D4ED8', bgColor:'#1E3A5F',
  prerequisites:['ch8'], xpReward:140, estimatedMin:40,
  faaRef:'FAA-H-8083-3C Ch 10',
  sections:[
    {
      id:'ch10s1', title:'Night Vision Physiology',
      content:`<div class="lesson-content" style="color:#334155">
<p>Night flying begins with understanding how the human eye works — and doesn't work — in darkness. The physiology of vision directly dictates technique, from scanning procedure to instrument interpretation.</p>
<h3>Two Visual Systems</h3>
<p>The human retina contains two types of photoreceptors:</p>
<div class="diagram-container">
  <div class="diagram-header" style="background:linear-gradient(135deg,#0C1B33,#1E3A5F)">&#127775; Night Vision — Rod vs Cone Distribution</div>
  <div style="padding:16px">${DIAGRAMS.nightVision}</div>
</div>
<ul>
  <li><strong>Cones (~6 million, concentrated in the fovea):</strong> Provide color and detail vision in daylight (photopic vision). Nearly useless in low light. When you look directly at an object, you're using cones.</li>
  <li><strong>Rods (~120 million, concentrated in the periphery):</strong> Provide low-light (scotopic) vision. Highly sensitive — 1,000 times more sensitive to light than cones. Cannot distinguish color. Absent from the very center (fovea) of the retina.</li>
</ul>
<h3>The Critical Implication: Off-Center Viewing</h3>
<p>Because rods are concentrated in the peripheral retina and completely absent from the fovea, looking directly at a dim object (like a star, an unlit obstacle, or a dim aircraft light) makes it disappear. The technique of <strong>off-center viewing</strong> — looking 10–15° to the side of the target — places the image on the rod-rich peripheral retina where it becomes visible.</p>
<div class="callout">&#127775; <strong>Try it tonight:</strong> Find a dim star. Look directly at it — it fades. Look slightly to the side — it reappears. This is exactly what your brain does when scanning for traffic at night. Direct gaze is not effective.</div>
<h3>Dark Adaptation</h3>
<p>Moving from a bright environment to darkness requires approximately <strong>30 minutes</strong> for full dark adaptation of the rod cells. Chemical changes in rhodopsin (the light-sensitive pigment in rods) take time.</p>
<p>Critical rules for dark adaptation:</p>
<ul>
  <li>Exposure to bright light (instrument lights, phone screen, car headlights) resets adaptation rapidly</li>
  <li>Red cockpit lighting preserves dark adaptation better than white — rods are less sensitive to red wavelengths</li>
  <li>Keep cockpit lights at minimum usable brightness</li>
  <li>Avoid looking at bright lights on the ground before night flight</li>
</ul>
<h3>Night Blind Spot</h3>
<p>The optic nerve connection at the back of the retina has no photoreceptors — creating a blind spot in each eye. During daylight, the brain fills it in using both eyes. At night, with reduced visual acuity overall, this blind spot is more significant. Night scanning must use deliberate movements and off-center techniques to compensate.</p>
<div class="danger-callout">&#9888;&#65039; <strong>Empty field myopia:</strong> When there is nothing to focus on (dark night, no horizon, black water), the eyes relax to a focus point of about 2–3 feet. Objects beyond that distance may be completely missed. Active scanning technique combats this.</div>
</div>`
    },
    {
      id:'ch10s2', title:'Night Equipment and Preflight',
      content:`<div class="lesson-content">
<p>Night flight has specific regulatory and equipment requirements above and beyond day VFR. Preparation must be more thorough — once airborne at night, options are more limited and consequences of equipment failure are more severe.</p>
<h3>FAR Requirements for Night VFR (FAR 91.205)</h3>
<p>For night flight, an aircraft must have all day VFR equipment <strong>plus</strong>:</p>
<ul>
  <li><strong>Position lights (nav lights):</strong> Red (left wingtip), green (right wingtip), white (tail). Required sunset to sunrise. "Red right returning" (when approaching an aircraft with red on your right, it's coming toward you).</li>
  <li><strong>Anti-collision light (beacon or strobe):</strong> Required for all certificated aircraft in the US. Should be on whenever the engine is running.</li>
  <li><strong>Landing light:</strong> Required for hire operations; strongly recommended for all night operations.</li>
  <li><strong>Adequate power source:</strong> The electrical system must power all required lights plus instruments.</li>
  <li><strong>Fuses or circuit breakers:</strong> One spare fuse for each type.</li>
</ul>
<div class="callout">&#128161; <strong>The PA-28-140 electrical system:</strong> The Cherokee uses a simple 14V or 28V DC system with an engine-driven alternator and battery. An alternator failure at night is a significant emergency — the battery has limited capacity. Know how to identify alternator failure (ammeter, low voltage light) and the procedure for load shedding.</div>
<h3>Night Preflight — Additional Items</h3>
<ul>
  <li><strong>Flashlight (two, one red-lens backup):</strong> Never rely on cockpit lighting alone</li>
  <li><strong>Verify all external lights:</strong> Walk around with someone inside cycling the lights, or use mirrors</li>
  <li><strong>Cockpit lighting:</strong> Check all instrument and panel lights. Know which lights can be dimmed.</li>
  <li><strong>Chart preparation:</strong> Have charts oriented and highlighted before engine start — difficult to manage charts in a dark cockpit</li>
  <li><strong>Airport/runway lighting familiarity:</strong> Know the KJQF runway edge light system and how CTAF-activated pilot-controlled lighting (PCL) works</li>
</ul>
<h3>Pilot-Controlled Lighting (PCL)</h3>
<p>At KJQF and many non-towered airports, runway and approach lights are activated by keying the CTAF on 122.8 MHz:</p>
<ul>
  <li>7 clicks within 5 seconds = high intensity</li>
  <li>5 clicks = medium intensity</li>
  <li>3 clicks = low intensity</li>
</ul>
<p>Lights stay on for 15 minutes after activation. Re-key before approach if more than 10 minutes have elapsed.</p>
<h3>Night Currency Requirements</h3>
<p>To carry passengers at night (1 hour after sunset to 1 hour before sunrise), you must have made at least <strong>3 takeoffs and 3 landings to a full stop</strong> at night within the preceding 90 days (FAR 61.57).</p>
</div>`
    },
    {
      id:'ch10s3', title:'Night Illusions and Risk Management',
      content:`<div class="lesson-content">
<p>Night flight creates powerful visual illusions that have killed experienced pilots. Understanding these illusions is not academic — it is life-saving. The most dangerous aspect is that each illusion feels completely real and convincing while it is occurring.</p>
<h3>The Black Hole Approach</h3>
<div class="danger-callout">&#9888;&#65039; <strong>Black Hole Approach:</strong> On approach over dark terrain (water, unlit ground) to a runway with no environmental lighting, the pilot has only runway lights for visual reference. The brain interprets this situation as normal but can be dangerously deceived into flying a sub-normal glidepath — below the desired approach path.</div>
<p>The black hole effect causes pilots to aim too short of the runway and fly a dangerously low approach. The fix: always use PAPI/VASI when available at night. If none are available, use vertical navigation (GPS VNAV, VOR approach) and cross-check with altimeter and VSI. Never trust visual glidepath alone in a black hole environment.</p>
<h3>Autokinesis</h3>
<div class="warn-callout">&#9889; <strong>Autokinesis:</strong> When staring at a stationary light in a dark field (a star, a light on a hill), the light appears to move. If a pilot mistakes a fixed ground light for a moving aircraft and attempts to maintain separation from it, they may put themselves in unusual attitudes.</div>
<p>Fix: Do not fixate on a single point of light for extended periods. Use the scanning technique — regular, deliberate eye movements across a wide scan pattern. Confirm movement of lights with reference to a second fixed object.</p>
<h3>False Horizon</h3>
<div class="warn-callout">&#9889; <strong>False Horizon:</strong> A sloping cloud deck, a coastline, or a row of ground lights at an angle can appear to be the natural horizon. The pilot banks to align with the false horizon and enters a spiral or unusual attitude.</div>
<p>Fix: Trust the attitude indicator, not visual sensations. If you cannot identify a clear, reliable natural horizon, transition to instrument reference. This is exactly the scenario that leads to VFR-into-IMC at night.</p>
<h3>Featureless Terrain and Water Landings</h3>
<p>Dark water and unlit terrain provide no visual depth cues. Altitude is effectively invisible. Pilots have flown controlled aircraft into water at cruise speed because the surface looked the same as "sky" below.</p>
<div class="danger-callout">&#9888;&#65039; <strong>Never assume you see terrain at night.</strong> Use your altimeter, GPS, and published minimum altitudes (MEFs on VFR sectional) to ensure terrain clearance. The sectional maximum elevation figure (MEF) in each quadrangle is the highest obstacle plus 100–300 ft buffer.</div>
<h3>Night Approach Technique — KJQF</h3>
<ul>
  <li>Activate PCL on 122.8 MHz before entering the pattern</li>
  <li>Use landing light on final to illuminate the runway environment</li>
  <li>PAPI (if available) and instrument cross-check for glidepath verification</li>
  <li>Maintain instrument scan even in apparent VMC — external visual references at night are unreliable</li>
  <li>Go-around decision criteria are the same as day: unstabilized at 500 ft = go around</li>
</ul>
<h3>Night Risk Summary</h3>
<div class="fact-box"><span style="font-size:24px">&#127775;</span><div><strong>Mitigation checklist for night flight:</strong><br>
• Dark-adapted before takeoff (cockpit dim 30 min prior)<br>
• Off-center scan technique practiced<br>
• Instrument proficiency current<br>
• External light inspection complete<br>
• PCL frequencies noted on kneeboard<br>
• Weather confirmed VFR with significant margin — fog forms rapidly at night<br>
• Personal minimums higher than day minimums<br>
• Never fly in marginal night VFR — deterioration to IMC is rapid and fatal
</div></div>
</div>`
    }
  ],
  quiz:[
    {id:'ch10q1', question:'The primary photoreceptor cells used for night vision are:',
     options:['Cones in the fovea','Rods in the peripheral retina','Both cones and rods equally','Photoreceptor cells in the optic nerve'],
     correct:1, explanation:'Rods are concentrated in the peripheral retina and are 1,000 times more sensitive to light than cones. They provide scotopic (low-light) vision. The fovea (center) contains almost entirely cones, which are nearly useless in low light.'},
    {id:'ch10q2', question:'Off-center viewing at night means looking approximately how far to the side of a dim target?',
     options:['2–3 degrees','5 degrees','10–15 degrees','45 degrees'],
     correct:2, explanation:'Looking 10–15° to the side of a dim target places its image on the rod-rich peripheral retina rather than the cone-dominated fovea. Direct gaze at a dim object makes it invisible or very dim — off-center technique makes it visible.'},
    {id:'ch10q3', question:'Full dark adaptation of the rod cells takes approximately:',
     options:['2–3 minutes','10 minutes','30 minutes','2 hours'],
     correct:2, explanation:'Full dark adaptation requires approximately 30 minutes. Rhodopsin (the light-sensitive pigment in rod cells) takes this long to fully regenerate after exposure to bright light. Even a brief bright light exposure resets the process.'},
    {id:'ch10q4', question:'Pilot-controlled lighting (PCL) at non-towered airports is typically activated by:',
     options:['Calling FSS to request activation','Keying the CTAF frequency a specific number of times within 5 seconds','An automatic sensor at sunset','Calling ATC on 121.5'],
     correct:1, explanation:'PCL is activated by keying the mic on the CTAF frequency: 7 clicks = high intensity, 5 clicks = medium, 3 clicks = low. Lights typically stay on for 15 minutes.'},
    {id:'ch10q5', question:'The "black hole approach" illusion typically causes a pilot to:',
     options:['Fly a higher-than-normal glidepath','Misjudge lateral alignment with the runway','Fly a dangerously low approach path without realizing it','Flare too high above the runway'],
     correct:2, explanation:'The black hole effect (approach over dark, unlit terrain to an isolated runway) tricks the visual system into perceiving a normal glidepath that is actually too low. Without PAPI/VASI, pilots can descend into terrain short of the runway while believing they are on a normal approach.'},
    {id:'ch10q6', question:'FAR requirements for night flight ADDITIONAL to day VFR equipment include:',
     options:['Autopilot and two-axis flight director','Position lights (nav lights) and anti-collision light','IFR-certified flight instruments only','ADS-B Out and Mode C transponder'],
     correct:1, explanation:'For night flight, FAR 91.205 requires position lights (red left, green right, white tail) and anti-collision lights (beacon or strobe) in addition to all day VFR equipment.'},
    {id:'ch10q7', question:'Night VFR passenger currency under FAR 61.57 requires the pilot to have made at least 3 full-stop landings at night within:',
     options:['30 days','60 days','90 days','6 months'],
     correct:2, explanation:'FAR 61.57 requires 3 takeoffs and 3 full-stop landings during the night period (1 hour after sunset to 1 hour before sunrise) within the preceding 90 days to carry passengers at night.'},
    {id:'ch10q8', question:'Autokinesis is a night illusion where:',
     options:['The aircraft\'s lights appear dimmer than they actually are','A stationary light appears to move when stared at for a period of time in a dark field','The runway appears higher than it actually is','Ground fog appears to be the natural horizon'],
     correct:1, explanation:'Autokinesis is the apparent movement of a stationary light in a dark, featureless visual field. A pilot who mistakes a fixed ground light for a moving aircraft and tries to maintain separation may enter unusual attitudes.'},
    {id:'ch10q9', question:'Red cockpit lighting is preferred for night operations because:',
     options:['Red light is easier to read from','Red light preserves dark adaptation — rod cells are less sensitive to red wavelengths','Red light is required by FAR for night flight','Red light reduces eye strain in all lighting conditions'],
     correct:1, explanation:'Rod cells (which provide night vision) contain rhodopsin, which is much less sensitive to red light. Red cockpit lighting allows you to read instruments without significantly destroying dark adaptation.'},
    {id:'ch10q10', question:'Empty field myopia at night causes the pilot\'s eyes to:',
     options:['Focus at infinity, making nearby objects blurry','Relax to a focus distance of about 2–3 feet, missing distant objects','Dilate too much, causing overexposure from instrument lights','Favor one eye over the other, causing parallax errors'],
     correct:1, explanation:'Without objects to focus on (dark night, no horizon), the eyes relax to a natural focus distance of about 2–3 feet. Objects at normal visual distances may be out of focus. Active scanning and deliberately focusing on distant lights counteracts this.'},
    {id:'ch10q11', question:'A false horizon at night can be created by:',
     options:['The aircraft\'s horizon bar failure','A sloping cloud deck or row of ground lights at an angle to the real horizon','Autokinesis of the sun','Turbulence affecting the attitude indicator'],
     correct:1, explanation:'A sloping cloud layer, a coastline with lights, or angled terrain can appear to be the natural horizon at night. If a pilot attempts to align with a false horizon, they may enter a bank and eventually a spiral.'},
    {id:'ch10q12', question:'When flying over dark water at night without instruments, the primary risk is:',
     options:['Engine overheating from loss of reference to temperature','Loss of altitude reference — the water surface and dark sky look identical, CFIT risk','Increased fuel consumption from not seeing the mixture ratio','Navigation error from inability to identify ground features'],
     correct:1, explanation:'Over dark water at night, there are no visual cues for altitude or attitude. Pilots have flown controlled aircraft into water because it was indistinguishable from the sky. CFIT (controlled flight into terrain/water) is the result. Always use instruments over dark featureless terrain.'},
    {id:'ch10q13', question:'The position light color scheme on a standard aircraft (red left, green right, white tail) helps you determine:',
     options:['The aircraft\'s altitude','The aircraft type','The direction the aircraft is traveling relative to you','Whether the aircraft has its landing light on'],
     correct:2, explanation:'If you see red on your left and green on your right (or any combination), you can determine the aircraft\'s direction relative to you. Seeing both red and green means it\'s coming toward you. Seeing white means it\'s moving away.'},
    {id:'ch10q14', question:'The most important night meteorological hazard at KJQF is:',
     options:['Night turbulence from convection','Radiation fog forming rapidly after sunset in light wind conditions','Lightning from thunderstorms','Jet stream at low altitudes'],
     correct:1, explanation:'Radiation fog forms rapidly after sunset on clear, calm nights as the surface radiates heat and cools below the dewpoint. At KJQF (southeastern US, high humidity), radiation fog can close an airport within 30 minutes of sunset. Night go/no-go decisions must include fog potential.'},
    {id:'ch10q15', question:'If you encounter an unexpected night visual illusion (false horizon, autokinesis) the correct response is:',
     options:['Maintain visual reference to the illusion until you identify it','Trust your instruments immediately — transition to instrument scan and ignore the visual sensation','Reduce power and slow down to reduce the effect','Look directly at the suspicious light to confirm it is moving'],
     correct:1, explanation:'When a visual illusion is suspected or confirmed, immediately transition to instrument reference. The spatial disorientation that results from chasing illusions kills pilots. "Trust the instruments" means: attitude indicator first, then altimeter and VSI — regardless of what your eyes are telling you.'}
  ]
};
MODULES.push(m_ch10);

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

// ── Phase 2 Achievements ─────────────────────────────────────────
ACHIEVEMENTS.push(
  {id:'ch1_complete',  title:'Rules of the Air',    desc:'Complete Chapter 1 — Introduction to Flight Training', icon:'\U0001f4cb', xp:40},
  {id:'ch4_complete',  title:'Energy Manager',      desc:'Complete Chapter 4 — Energy Management', icon:'\u26a1', xp:50},
  {id:'ch10_complete', title:'Night Owl',            desc:'Complete Chapter 10 — Night Operations', icon:'\U0001f319', xp:60},
  {id:'ch11_complete', title:'Complex Endorsed',     desc:'Complete Chapter 11 — Transition to Complex', icon:'\U0001f6e9\ufe0f', xp:75},
  {id:'ch12_complete', title:'Twin Awareness',       desc:'Complete Chapter 12 — Multiengine Transition', icon:'\U0001f6eb', xp:60},
  {id:'all_tier2',     title:'Tier 2 Scholar',       desc:'Finish all Tier 2 chapters (1,4,10,11,12)', icon:'\U0001f3d6\ufe0f', xp:250},
  {id:'case12_done',   title:'Energy Analyst',       desc:'Complete all 12 NTSB case studies', icon:'\U0001f4ca', xp:100},
  {id:'night_quiz',    title:'Dark Sector',          desc:'Score 80%+ on the Night Operations quiz', icon:'\u2b50', xp:75},
  {id:'xp_5000',       title:'Airline Bound',        desc:'Earn 5,000 XP total', icon:'\U0001f6eb', xp:0}
);

// Patch checkAchievements to handle Phase 2 chapter completions
const _origCheckAch = GameEngine.checkAchievements.bind(GameEngine);
GameEngine.checkAchievements = function() {
  _origCheckAch();
  const s = this.state;
  const earned = (id) => s.achievements.includes(id);
  const earn = (id) => {
    if (!earned(id)) {
      s.achievements.push(id);
      const ach = ACHIEVEMENTS.find(a => a.id === id);
      if (ach && ach.xp > 0) { s.xp += ach.xp; this.updateRank(); }
      this.showAchievementPopup(id);
    }
  };
  const chapDone2 = (ch) => {
    const m = MODULES.find(x => x.id === ch || x.id === 'm_' + ch);
    if (!m) return false;
    return m.sections.every(sec => s.sectionsRead.includes(sec.id));
  };
  ['ch1','ch4','ch10','ch11','ch12'].forEach(ch => {
    if (chapDone2(ch)) earn(ch + '_complete');
  });
  if (['ch1','ch4','ch10','ch11','ch12'].every(ch => chapDone2(ch))) earn('all_tier2');
  if (s.casesCompleted.length >= 12) earn('case12_done');
  const ch10q = s.quizzesCompleted['ch10'];
  if (ch10q && ch10q.pct >= 80) earn('night_quiz');
  if (s.xp >= 5000) earn('xp_5000');
  this.save();
};
