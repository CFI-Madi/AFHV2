part3 = """
// ============================================================
// MODULES
// ============================================================
const MODULES = [

// ======================================================
// CHAPTER 2: GROUND OPERATIONS
// ======================================================
{
  id:'m_ch2', act:1, ch:2,
  title:'Ground Operations',
  subtitle:'Preflight, taxi, runup & post-flight',
  icon:'\U0001f50d', color:'#1D4ED8', bgColor:'#DBEAFE',
  xpReward:100, estimatedMin:14,
  faaRef:'FAA-H-8083-3C Ch. 2',
  sections:[
    {
      id:'s_ch2_1',
      title:'Preflight Assessment & Required Documents',
      content:`
        <p>Safe flight begins on the ground. Experienced pilots know that a thorough preflight is not a formality\u2014it is the last opportunity to catch a problem before it becomes an emergency.</p>
        <div class="fact-box"><span style="font-size:26px">\U0001f4c4</span><div><strong>AROW \u2014 Required Documents on Board</strong><br>Every flight requires four documents in the aircraft:<br>
        <span class="data-tag">A</span> <strong>Airworthiness Certificate</strong> \u2014 issued by FAA, must be displayed near the entrance<br>
        <span class="data-tag">R</span> <strong>Registration Certificate</strong> \u2014 expires every 3 years; keep current<br>
        <span class="data-tag">O</span> <strong>Operating Limitations</strong> \u2014 the POH/AFM and any placards<br>
        <span class="data-tag">W</span> <strong>Weight and Balance</strong> \u2014 current empty weight data for the specific aircraft</div></div>
        <p>Beyond documents, several <strong>airworthiness inspections</strong> must be current:</p>
        <div style="background:#F8FAFF;border-radius:14px;padding:16px;margin:14px 0">
          <div style="display:grid;gap:8px">
            <div style="display:flex;align-items:center;gap:10px"><span class="data-tag">Annual</span><span style="font-size:14px">Every 12 <em>calendar months</em> \u2014 required for all civil aircraft</span></div>
            <div style="display:flex;align-items:center;gap:10px"><span class="data-tag">100-hr</span><span style="font-size:14px">Required for aircraft used for hire or flight instruction for hire</span></div>
            <div style="display:flex;align-items:center;gap:10px"><span class="data-tag">ELT</span><span style="font-size:14px">Battery: replace every 12 months OR after 1 cumulative hour of use OR at 50% of battery life</span></div>
            <div style="display:flex;align-items:center;gap:10px"><span class="data-tag">Transponder</span><span style="font-size:14px">Every 24 calendar months (14 CFR 91.413)</span></div>
            <div style="display:flex;align-items:center;gap:10px"><span class="data-tag">Pitot-Static</span><span style="font-size:14px">Every 24 calendar months for IFR flight (14 CFR 91.411)</span></div>
          </div>
        </div>
        <div class="callout">\U0001f9e0 Memory aid for annual/100-hr: The annual is required for all civil aircraft. The 100-hr only applies when the aircraft is used for hire. An aircraft can legally fly with an overdue 100-hr inspection if not used for hire, but <em>never</em> with an overdue annual.</div>
        ${DIAGRAMS.walkaround}
        <p>The walkaround should be performed in a consistent direction every flight. On a PA-28, the standard sequence begins at the cockpit (documents, controls, fuel selector), moves to the left wing (fuel, leading edge, stall warning), continues around the nose (propeller, oil, air filter), checks the right wing and fuselage, and finishes at the empennage.</p>
        <div class="warn-callout">\u26a0\ufe0f <strong>Critical PA-28 item:</strong> Fuel caps. After fueling, verify both caps are fully seated and locked. An improperly seated fuel cap at altitude causes fuel loss, and the resulting asymmetric fuel state is easily missed until one engine quits. This is not hypothetical\u2014fuel cap accidents recur every year.</div>
      `
    },
    {
      id:'s_ch2_2',
      title:'Engine Start, Taxiing & Before-Takeoff Check',
      content:`
        <p>The before-start and taxi phase sets the tone for the entire flight. A hurried runup almost always means something gets missed.</p>
        <p><strong>Engine Starting (carbureted, PA-28 type):</strong> Follow the POH exactly. For a warm engine start, typically: mixture rich, throttle cracked slightly, primer in and locked, ignition to START. For a cold start: use the primer per POH (usually 3\u20135 strokes, none in hot weather). Carb heat is OFF during start\u2014it is only used in flight at reduced power settings.</p>
        <div class="callout">\U0001f6a8 <strong>After start:</strong> Oil pressure should rise within 30 seconds. If it does not, shut down immediately. Cold weather extends this slightly, but a persistent zero reading means shut down and investigate before taxiing anywhere.</div>
        <p><strong>Taxiing:</strong></p>
        <div style="background:#F8FAFF;border-radius:14px;padding:14px;margin:12px 0">
          <p style="margin:0 0 8px;font-weight:700;color:#0C1B33">Airport Surface Markings (know these cold):</p>
          <div style="display:grid;gap:6px;font-size:14px">
            <div><span class="data-tag" style="background:#F59E0B">Yellow</span> \u2014 all taxiway markings (centerline = solid yellow, edge = double solid yellow)</div>
            <div><span class="data-tag">White</span> \u2014 all runway markings (centerline dashed, threshold solid, touchdown zone)</div>
            <div><span class="data-tag" style="background:#DC2626">Hold Short</span> \u2014 two solid yellow + two dashed yellow lines. <em>Solid side faces runway.</em> NEVER cross without clearance.</div>
            <div><span class="data-tag" style="background:#475569">ILS Critical</span> \u2014 additional hold short bars near instrument runway approaches</div>
          </div>
        </div>
        <p><strong>Before-Takeoff Runup:</strong> Position clear of the runway (never in the runup area facing the runway), engine warm, brakes set. The mnemonic <strong>CIGARS</strong> covers the essentials at many schools:</p>
        <div style="display:grid;gap:6px;padding:14px;background:#DBEAFE;border-radius:14px;margin:12px 0;font-size:14px">
          <div><strong>C</strong> \u2014 Controls: full travel, correct movement</div>
          <div><strong>I</strong> \u2014 Instruments: set altimeter, heading indicator, T&B caged/erect</div>
          <div><strong>G</strong> \u2014 Gas: fuel selector BOTH (or fullest), primer in and locked</div>
          <div><strong>A</strong> \u2014 Attitude indicator / Annunciators: clear</div>
          <div><strong>R</strong> \u2014 Run-up: 1800 RPM, mag check (&le;125 RPM drop per mag, &le;50 RPM differential), carb heat check, engine instruments green</div>
          <div><strong>S</strong> \u2014 Seatbelts, Squawk (transponder to ALT), Switches (lights, strobes on)</div>
        </div>
        <div class="danger-callout">\U0001f534 <strong>Magneto check:</strong> A drop greater than the POH limit (typically ~125 RPM per magneto) or a rough-running engine on either magneto is a NO-GO condition. Do not attempt to "clear" a fouled plug with aggressive power changes and then depart \u2014 get maintenance to look at it.</div>
      `
    },
    {
      id:'s_ch2_3',
      title:'After Landing, Parking & Post-Flight',
      content:`
        <p>The post-landing phase is statistically underestimated for risk. Pilots are fatigued, workload drops, and complacency sets in\u2014which is exactly when taxi incursions and ground damage happen.</p>
        <p><strong>After Landing Flow (before turning off the active runway):</strong></p>
        <div style="background:#F8FAFF;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:6px">
            <div>\u2705 Flaps \u2014 retract (reduces drag for taxi, prevents damage from jet blast)</div>
            <div>\u2705 Carb heat \u2014 OFF (carb heat enriches mixture; OFF for taxi)</div>
            <div>\u2705 Transponder \u2014 ALT (some operators switch to standby; check local procedures)</div>
            <div>\u2705 Lights \u2014 strobes off on some POHs, keep landing light on until clear of runway</div>
            <div>\u2705 Radio \u2014 at non-towered airport, announce "clear of runway [#], [airport name] traffic"</div>
          </div>
        </div>
        <p><strong>At non-towered KJQF:</strong> Always announce your position and intentions on the CTAF when clearing the runway. Other pilots in the pattern are listening for this\u2014especially if they are on a long final behind you. A "clear of Runway 2" call lets them know the runway is clear to land.</p>
        <p><strong>Engine Shutdown:</strong> Allow the engine to cool for 1\u20132 minutes at idle (1000 RPM) before shutdown. This is especially important for turbocharged aircraft (not PA-28-140) but good practice for any engine. Mixture to idle cutoff\u2014do not use the ignition switch to stop the engine (this leaves fuel in the cylinders).</p>
        <div class="callout">\U0001f512 <strong>Securing the aircraft:</strong> Control lock in, parking brake set (or chocks), aircraft tied down (three points: both wings and tail), pitot cover installed, fuel caps verified, cockpit locked. At KJQF tie-downs, check that the rings are secure before attaching\u2014KJQF is in the Charlotte area where summer afternoon convective activity can produce sudden strong gusts.</div>
        <p><strong>Post-Flight Inspection:</strong> A brief walkaround to identify any squawks\u2014new oil drips, bird strikes, flat tire, unusual wear\u2014caught now save the next pilot from discovering the problem at run-up or, worse, in flight. Log any discrepancies in the aircraft maintenance log and notify the FBO or maintenance.</p>
      `
    }
  ],
  quiz:[
    {id:'q_ch2_1',question:'What does the acronym AROW represent for required aircraft documents?',options:['Airspeed, Radio, Oil, Weather','Airworthiness Certificate, Registration, Operating Limitations (POH/AFM), Weight & Balance','Annual inspection, Registration, Owner manual, W&B','Altimeter, Radio, Oil quantity, Winds aloft'],correct:1,explanation:'AROW is the standard memory aid: Airworthiness Certificate (displayed near entrance, must be in the aircraft), Registration (must be current, valid 3 years), Operating Limitations (the POH/AFM plus any placards), and Weight & Balance data. All four must be on board every flight per 14 CFR 91.9 and 91.203.'},
    {id:'q_ch2_2',question:'An aircraft\'s annual inspection is required every:',options:['12 flight hours','12 calendar months','100 flight hours','24 calendar months'],correct:1,explanation:'Per 14 CFR 91.409, the annual inspection is required every 12 calendar months. "Calendar months" means by the last day of the 12th month from the last annual, regardless of how many hours have been flown. An overdue annual makes the aircraft unairworthy.'},
    {id:'q_ch2_3',question:'An ELT battery must be replaced when it has been in cumulative use for more than 1 hour OR when it has reached what percentage of its useful life?',options:['25%','50%','75%','100%'],correct:1,explanation:'Per 14 CFR 91.207(d), ELT batteries must be replaced or recharged (if rechargeable) when: (1) used for more than 1 cumulative hour, or (2) the battery has reached 50% of its useful life. The replacement date must be marked on the outside of the ELT and in the aircraft maintenance record.'},
    {id:'q_ch2_4',question:'Runway hold short markings consist of:',options:['Two solid white lines across the taxiway','Two solid yellow lines and two dashed yellow lines, with solid lines on the runway side','One red line and one white line','A single dashed yellow line'],correct:1,explanation:'Hold short markings are two solid yellow lines plus two dashed yellow lines. The critical memory rule: the SOLID lines face the runway. You hold SHORT of the solid lines. If you are approaching the runway, the solid lines are the ones you must not cross without clearance. The dashed side faces away from the runway.'},
    {id:'q_ch2_5',question:'During a runup magneto check, what result indicates a potential problem?',options:['A 75 RPM drop on one magneto with smooth running','A 125 RPM drop on one magneto with smooth running','A rough-running engine or RPM drop exceeding the POH limit (typically ~125 RPM) on either magneto','A 30 RPM difference between the two magnetos'],correct:2,explanation:'Always refer to your specific aircraft POH for exact limits, but the typical standard is: max drop per magneto ~125 RPM, max differential between magnetos ~50 RPM. Rough running on either magneto (even within the RPM drop limit) is also a no-go. A rough mag could indicate a fouled plug, which may clear itself at altitude or may not — get maintenance to inspect it.'},
    {id:'q_ch2_6',question:'Applying carburetor heat during the runup and observing the RPM drop slightly then recover to near the original value indicates:',options:['The carburetor heat system has failed','No carburetor ice was present — this is the normal result','Severe carburetor ice requiring immediate shutdown','A magneto problem'],correct:1,explanation:'When carb heat is applied, the system introduces warm (unfiltered) air to the carburetor, which is less dense than normal — causing a slight RPM drop from the richer, less efficient mixture. If the RPM then rises back toward the original value (but slightly below due to the warmer air), this confirms the carb heat is working and no ice was present. If ice WAS present, the RPM would drop further briefly (as ice melts, causing a very rich mixture), then rise above the original as the ice clears.'},
    {id:'q_ch2_7',question:'A displaced threshold on a runway indicates:',options:['The runway is permanently closed','The pavement before the displaced threshold may be used for takeoff, taxi, and rollout, but NOT for landing','The runway has an ILS approach available','Takeoff is prohibited from that end'],correct:1,explanation:'A displaced threshold (marked with white arrows and a solid white bar across the runway) means landing aircraft must not touch down before that point. However, the pavement before the displaced threshold is available for takeoff ground roll, taxi, and rollout after landing from the opposite direction. Common reasons for displacement: obstacles on the approach path, pavement condition, or noise abatement.'},
    {id:'q_ch2_8',question:'Taxiway centerline markings are:',options:['Solid white lines','Double dashed white lines','Solid yellow lines','Dashed yellow lines'],correct:2,explanation:'All taxiway markings are yellow. Taxiway centerline = solid yellow line. Taxiway edge = double solid yellow lines. Runway markings are white. This yellow/white distinction is fundamental: if you see white markings beneath your wheels while taxiing, you are on a runway. Always know which surface you are on.'},
    {id:'q_ch2_9',question:'At non-towered KJQF, a pilot should transmit position and intentions on:',options:['121.5 MHz (Guard frequency)','The published CTAF (Common Traffic Advisory Frequency) for KJQF','122.75 MHz (air-to-air)','The nearest approach control frequency'],correct:1,explanation:'At non-towered airports, pilots self-announce on the CTAF. The CTAF frequency for a specific airport is published in the Chart Supplement (formerly A/FD), on sectional charts, and in ForeFlight/Garmin Pilot. At KJQF, the CTAF is the frequency that all traffic uses. Transmit at least: 10 miles out inbound, entering the pattern, each leg of the pattern, and clearing the runway.'},
    {id:'q_ch2_10',question:'Before starting the engine, the primer should be:',options:['Left open for carburetor cooling','Pushed fully in and locked — a loose primer allows raw fuel to enter the intake','Extended for easy access during the first runup','Only used in temperatures below 50°F'],correct:1,explanation:'After priming, the primer must be fully IN and LOCKED (twisted to lock position). A loose primer allows unmetered raw fuel to be sucked into the intake during engine operation, causing a rich mixture and potential rough running or engine damage. "Primer in and locked" is a standard checklist item for this reason.'},
    {id:'q_ch2_11',question:'After engine start, oil pressure should rise within approximately:',options:['30 seconds (shut down if no rise)','5 minutes','10 minutes','Oil pressure is only checked at the runup'],correct:0,explanation:'Oil pressure should indicate within 30 seconds of engine start (slightly longer in very cold temperatures). If oil pressure has not risen within 30 seconds, shut down the engine immediately and investigate. Running without oil pressure will destroy an engine within seconds to minutes. This is one of the most critical post-start checks.'},
    {id:'q_ch2_12',question:'The CIGARS mnemonic for the before-takeoff check covers which items?',options:['Cockpit, Instruments, Gear, Altimeter, Radios, Switches','Controls, Instruments, Gas (fuel), Attitude indicators/Annunciators, Run-up, Seatbelts/Squawk/Switches','Carburetor heat, Ignition, Gauges, Airspeed, RPM, Seats','Communications, Ident, GPS, Avionics, Runway, Strobe'],correct:1,explanation:'CIGARS: Controls (full travel check), Instruments (set altimeter, HI, check all), Gas (fuel selector BOTH, quantity, primer locked), Attitude indicator & Annunciators (erect, no warnings), Run-up (mag check, carb heat, engine instruments in green), Seatbelts & Squawk & Switches (transponder ALT, lights on). Your specific school or POH may use a different mnemonic — always follow your checklist.'},
    {id:'q_ch2_13',question:'During engine shutdown, the correct procedure is:',options:['Move ignition switch to OFF to stop the engine','Move mixture control to IDLE CUTOFF to stop the engine, then ignition to OFF','Apply full carburetor heat to stop combustion','Pull the throttle to idle and wait for the engine to stop'],correct:1,explanation:'Always stop the engine using the mixture control (to IDLE CUTOFF). This removes fuel, starving the engine, and ensures no fuel remains in the cylinders that could cause diesel-style firing when cold. Using the ignition switch to stop the engine leaves fuel in the cylinders — a fire hazard and bad for the engine. After the engine stops via mixture: ignition to OFF, avionics master off, master off.'},
    {id:'q_ch2_14',question:'What is the purpose of a post-flight inspection after landing?',options:['Required by FAA regulations before closing the flight plan','To identify any squawks (damage, leaks, wear) while the details of the flight are fresh, protecting the next crew from discovering problems at run-up or in flight','To satisfy insurance requirements','Only required for commercial operations'],correct:1,explanation:'A post-flight walkaround is not legally required but is professionally critical. You are the last person to have flown the aircraft and the first to inspect it afterward. A new oil drip, a ding from a ramp vehicle, a bird strike in the spinner — caught on the ground rather than discovered by the next pilot at 2,000 ft. Logging discrepancies in the aircraft maintenance log creates a legal record and protects the pilot from liability.'},
    {id:'q_ch2_15',question:'At KJQF, after landing and clearing the runway, what is the correct radio call?',options:['No call necessary after clearing the runway at a non-towered airport','Announce "clear of runway [number], [airport name] traffic" on the CTAF','Contact Charlotte Douglas approach on 124.4','Switch to 121.5 and monitor Guard'],correct:1,explanation:'At any non-towered airport, including KJQF, announcing clear of the active runway on the CTAF is essential. Other pilots in the pattern are listening for this call to know the runway is clear. A pilot on a long final may have been holding off to let you clear — your "clear of 2" call is their confirmation it is safe to land. This is one of the most critical non-towered radio calls.'}
  ]
},

// ======================================================
// CHAPTER 3: BASIC FLIGHT MANEUVERS
// ======================================================
{
  id:'m_ch3', act:1, ch:3,
  title:'Basic Flight Maneuvers',
  subtitle:'Four fundamentals, turns, climbs & descents',
  icon:'\U0001f4d0', color:'#0284C7', bgColor:'#E0F2FE',
  xpReward:150, estimatedMin:16,
  faaRef:'FAA-H-8083-3C Ch. 3',
  sections:[
    {
      id:'s_ch3_1',
      title:'The Four Fundamentals & Attitude Flying',
      content:`
        <p>All flying\u2014from first lesson to checkride\u2014builds on four basic skills. Master these and every advanced maneuver becomes a combination of them.</p>
        <div class="fact-box"><span style="font-size:26px">\U0001f4d0</span><div><strong>The Four Fundamentals</strong><br>1. Straight-and-level flight<br>2. Turns<br>3. Climbs<br>4. Descents<br><em>Every flight maneuver is a combination of these four.</em></div></div>
        ${DIAGRAMS.threeAxes}
        <p>The airplane has three axes of rotation, all passing through the center of gravity (CG):</p>
        <div style="background:#F8FAFF;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:8px">
            <div><strong style="color:#1D4ED8">Lateral axis (Pitch)</strong> \u2014 controlled by elevator. Runs wingtip to wingtip.</div>
            <div><strong style="color:#16A34A">Longitudinal axis (Roll)</strong> \u2014 controlled by ailerons. Runs nose to tail.</div>
            <div><strong style="color:#DC2626">Vertical axis (Yaw)</strong> \u2014 controlled by rudder. Runs top to bottom through the fuselage.</div>
          </div>
        </div>
        <p><strong>Attitude Flying \u2014 Outside-In:</strong> The primary attitude reference is the <em>natural horizon</em> outside the cockpit. Instruments verify and supplement\u2014they do not replace the horizon in VMC. This is called <strong>integrated flight instruction</strong>: establish the attitude by looking outside, confirm on instruments, return outside.</p>
        <div class="callout">\U0001f440 <strong>The scan habit:</strong> Spend 80\u201390% of your visual time outside in VMC. Instruments are a check, not a crutch. Your attitude indicator should be a confirmation of what you see out the window, not the source of truth when the horizon is visible.</div>
        <p><strong>Control Pressures vs. Movements:</strong> You <em>move</em> a control to establish an attitude, then <em>hold pressure</em> to maintain it. "Chasing" the controls (constant back-and-forth inputs) is a student habit to eliminate early. Establish, trim, release.</p>
        <p><strong>Trim:</strong> Trim the aircraft to fly hands-off at the desired attitude. Proper trim removes sustained control pressure. Poor trim technique means you are fighting the aircraft all flight\u2014you will be too fatigued for good instrument cross-checking and decision-making when you need it most.</p>
      `
    },
    {
      id:'s_ch3_2',
      title:'Straight-and-Level Flight & Level Turns',
      content:`
        <p>Straight-and-level flight sounds trivial. It is not. A pilot who cannot hold altitude \u00b150 ft and heading \u00b110\u00b0 in cruise is not ready for the traffic pattern\u2014and the ACS will catch it.</p>
        <p><strong>Maintaining Level Flight:</strong> Reference the horizon for pitch. Verify altitude on altimeter. If altitude is drifting up: slightly reduce back pressure or trim slightly nose-down. If descending: slight back pressure, check power. Small inputs, then wait\u2014the airplane needs time to respond.</p>
        <p><strong>Bank Angle Categories:</strong></p>
        <div style="background:#F8FAFF;border-radius:14px;padding:14px;margin:12px 0">
          <div style="display:grid;gap:6px;font-size:14px">
            <div><span class="data-tag">Shallow</span> <strong>&lt;20\u00b0</strong> \u2014 tendency to roll back to level; requires slight back-pressure</div>
            <div><span class="data-tag">Medium</span> <strong>20\u201345\u00b0</strong> \u2014 no tendency to steepen or shallow; most traffic pattern turns</div>
            <div><span class="data-tag">Steep</span> <strong>&gt;45\u00b0</strong> \u2014 tendency to steepen (overbanking); requires opposite aileron and significant back pressure</div>
          </div>
        </div>
        <p><strong>Load Factor in Turns:</strong> Banking increases load factor (G). More G means a higher <em>effective weight</em> that the wings must support\u2014which means the stall speed increases.</p>
        <div style="background:#FEF3C7;border-radius:14px;padding:14px;margin:12px 0">
          <div style="font-weight:700;color:#92400E;margin-bottom:8px">\u26a0\ufe0f Load Factor Chart \u2014 Memorize for Checkride</div>
          <div style="display:grid;gap:4px;font-family:'Space Mono',monospace;font-size:13px">
            <div>30\u00b0 bank \u2192 1.15 g \u2192 stall speed \u00d7 1.07</div>
            <div>45\u00b0 bank \u2192 1.41 g \u2192 stall speed \u00d7 1.19</div>
            <div>60\u00b0 bank \u2192 2.00 g \u2192 stall speed \u00d7 1.41</div>
            <div>75\u00b0 bank \u2192 3.86 g \u2192 stall speed \u00d7 1.97</div>
          </div>
        </div>
        <p><strong>Adverse Yaw:</strong> When you apply aileron to bank left, the left aileron deflects up (reducing lift) and the right aileron deflects down (increasing lift on the rising wing). The down aileron also creates more drag on the right wing, yawing the nose RIGHT\u2014opposite to the intended turn direction. This is <strong>adverse yaw</strong>. Counter it with coordinated rudder pressure in the direction of the turn.</p>
        <div class="callout">\u26bd <strong>Ball in the center:</strong> The inclinometer ball shows coordination. "Step on the ball"\u2014if the ball is left, add left rudder. If right, add right rudder. An uncoordinated airplane is an accident waiting to happen at low altitude.</div>
        <p><strong>Overbanking tendency</strong> in steep turns: the outside wing travels a larger radius, goes faster, generates more lift, and tends to roll the bank steeper. Correct with slight opposite aileron\u2014but keep the turn coordinated with rudder. Back pressure prevents altitude loss (the reduced vertical lift component must be compensated with more total lift).</p>
      `
    },
    {
      id:'s_ch3_3',
      title:'Climbs, Descents & Trim for Hands-Off Flight',
      content:`
        <p>Efficient energy management starts here: knowing which climb speed to use and why, and how to transition to a descent without chasing the airplane around the sky.</p>
        <p><strong>Two Critical Climb Speeds (know both, use correctly):</strong></p>
        <div style="background:#DBEAFE;border-radius:14px;padding:16px;margin:12px 0">
          <div style="display:grid;gap:10px">
            <div>
              <span class="data-tag">Vy \u2014 Best Rate</span>
              <p style="margin:6px 0 0;font-size:14px">Maximum altitude gain per unit of <em>time</em>. Used for: normal departure climb, reaching cruise altitude in minimum time. Looks like: moderate pitch-up attitude, nose just above horizon.</p>
            </div>
            <div>
              <span class="data-tag">Vx \u2014 Best Angle</span>
              <p style="margin:6px 0 0;font-size:14px">Maximum altitude gain per unit of <em>distance</em>. Used for: clearing an obstacle on departure. Looks like: noticeably steeper pitch attitude, slower airspeed, higher drag. Only use as long as necessary\u2014the airplane is slow and the engine is hot.</p>
            </div>
          </div>
        </div>
        <div class="warn-callout">\u26a0\ufe0f <strong>Common Vx mistake:</strong> Holding Vx far beyond obstacle clearance. Vx has the lowest airspeed margin above stall in the climb configuration. Engine failure at Vx leaves very little cushion. Accelerate to Vy as soon as the obstacle is clear.</div>
        <p>Both Vx and Vy are published in your POH for your specific aircraft. They change with altitude: Vy decreases and Vx increases with altitude, until they meet at the airplane's <em>absolute ceiling</em>.</p>
        <p><strong>Descents:</strong> Reduce power first (or simultaneously), maintain heading and altitude briefly to let speed bleed slightly, then ease the nose down to the descent attitude. The reverse\u2014pushing the nose down first\u2014produces an overspeed and then requires aggressive pitch-up to recover to the proper descent rate.</p>
        <p><strong>Gliding Descent (power off):</strong> Best glide speed (<span class="data-tag">Vglide</span>) produces the flattest glide angle\u2014maximum forward distance per foot of altitude lost. Slower or faster than Vglide shortens your glide range. <em>This speed becomes your immediate response to an engine failure.</em> Know it before you need it.</p>
        <p><strong>Trim for Hands-Off:</strong> After establishing any steady-state attitude (cruise, climb, descent), trim until the aircraft maintains that attitude without control pressure. Test it: release the controls briefly. If the nose pitches up, trim nose-down. If it drops, trim nose-up. A well-trimmed airplane is a stable platform for instrument cross-checking, radio calls, and navigation.</p>
        <div class="callout">\U0001f9e0 <strong>Trim the thought:</strong> "Trim to fly the airplane, not to chase it." Set power, set attitude, trim, release. This habit will save your life during a single-pilot IMC approach someday.</div>
      `
    }
  ],
  quiz:[
    {id:'q_ch3_1',question:'The "four fundamentals" of flight are:',options:['Pitch, roll, yaw, and power management','Straight-and-level flight, turns, climbs, and descents','Takeoff, cruise, descent, and landing','Pre-flight, start, taxi, and departure'],correct:1,explanation:'The four fundamentals are the building blocks of all flight maneuvers: straight-and-level flight, turns, climbs, and descents. Every maneuver in the ACS is a variation or combination of these four. A pilot who has mastered the four fundamentals can perform any maneuver by breaking it down into its components.'},
    {id:'q_ch3_2',question:'In coordinated flight, the inclinometer ball should be:',options:['Deflected left (outside of turn)','Deflected right (inside of turn)','Centered','The ball position is irrelevant in visual flight'],correct:2,explanation:'Coordinated flight means the ball is centered. The ball indicates whether the aircraft is in a slip or skid. A slip (ball toward low wing) means not enough rudder for the bank. A skid (ball away from low wing) means too much rudder. The mnemonic "step on the ball" works for correction: if the ball is left, left rudder; if right, right rudder. Uncoordinated flight at low altitude is a leading cause of fatal stall/spin accidents.'},
    {id:'q_ch3_3',question:'The primary attitude reference in visual flight conditions is:',options:['The attitude indicator (AI)','The altimeter','The natural horizon outside the cockpit','The heading indicator'],correct:2,explanation:'In VMC, the pilot establishes and maintains attitude by reference to the natural horizon. Instruments verify and supplement. This is integrated flight instruction: look outside to set attitude, glance inside to verify, look outside again. Over-reliance on instruments in VMC is a habit that leads to loss of situational awareness and contributes to CFIT accidents.'},
    {id:'q_ch3_4',question:'Adverse yaw during aileron application is caused by:',options:['Engine torque changing direction in turns','The down-going aileron creating more induced drag than the up-going aileron, yawing the nose opposite to the intended turn','P-factor during turning flight','Weight distribution in the wings'],correct:1,explanation:'When right aileron is applied (bank right), the left aileron deflects down to raise the left wing. The down aileron increases lift but also increases induced drag on that wing, yawing the nose LEFT — opposite to the intended right turn. This is adverse yaw. It is countered by applying right rudder simultaneously with right aileron. Without coordination, the resulting skid is dangerous at low altitude.'},
    {id:'q_ch3_5',question:'At a 60° bank angle, the load factor is approximately:',options:['1.0 g (same as wings-level)','1.4 g','2.0 g','3.0 g'],correct:2,explanation:'Load factor = 1/cos(bank angle). At 60°: 1/cos(60°) = 1/0.5 = 2.0 g. This means the wings must produce twice the lift of wings-level flight. Since each pilot, seat, and airframe component experiences 2 g, the stall speed increases by the square root of the load factor: √2 × 1.41. A 60° banked turn stalls at 41% higher airspeed than wings-level.'},
    {id:'q_ch3_6',question:'In a banked turn, stall speed increases because:',options:['Engine power decreases in turns','The higher load factor requires more lift to maintain altitude, requiring higher airspeed before critical AoA is exceeded','Bank angle reduces propeller efficiency','The pitot tube reads incorrectly in a bank'],correct:1,explanation:'Stall always occurs at the critical angle of attack, not a fixed airspeed. In a turn, the wings must support the aircraft\'s weight plus centrifugal force (increased G). To generate more lift without changing AoA (which is limited by the critical AoA), airspeed must be higher. At the lower airspeeds typical of traffic pattern turns, this increased stall speed brings the aircraft dangerously close to stall — especially in a steep base-to-final turn.'},
    {id:'q_ch3_7',question:'Best rate of climb (Vy) produces:',options:['Maximum altitude gain per unit of horizontal distance flown','Maximum altitude gain per unit of time','Minimum distance to clear a departure-end obstacle','The shallowest possible climb angle'],correct:1,explanation:'Vy is best rate of climb: maximum altitude gain per unit of time. It is used for normal departure climbs to reach cruise altitude in minimum time. Vx is best angle of climb: maximum altitude per unit of distance, used for obstacle clearance. Both are published in the POH and decrease/increase respectively with altitude until meeting at the aircraft\'s absolute ceiling.'},
    {id:'q_ch3_8',question:'Vx (best angle of climb) is specifically used when:',options:['You need to reach altitude as quickly as possible','An obstacle must be cleared in the minimum horizontal distance','You are above 3,000 ft MSL','During all takeoffs as a safety measure'],correct:1,explanation:'Vx is used when a specific obstacle must be cleared in the minimum horizontal distance. Because Vx is slower than Vy, it has a lower margin above stall and generates more heat in the engine (higher power-to-airspeed ratio). Use Vx only as long as necessary to clear the obstacle, then accelerate to Vy. Holding Vx unnecessarily is a safety risk.'},
    {id:'q_ch3_9',question:'Overbanking tendency in steep turns (>45°) occurs because:',options:['Engine torque increases during steep turns','The outside wing travels a larger radius at higher speed, generates more lift, and tends to roll the bank steeper','The propeller gyroscopic effect acts against the turn','Aileron effectiveness is reduced above 45° bank'],correct:1,explanation:'In a steep turn, the outside wing is on a larger radius than the inside wing, so it moves faster and generates more lift. This asymmetric lift tends to increase the bank angle — overbanking. The correction is slight opposite aileron to hold the desired bank, while maintaining coordination with rudder and back pressure to hold altitude. This requires simultaneous management of three control axes.'},
    {id:'q_ch3_10',question:'During a glide with power at idle, the pilot maintains glide airspeed primarily by:',options:['Adjusting throttle position','Adjusting pitch attitude (nose position relative to the horizon)','Using flaps to control the descent rate','Applying back pressure to slow the descent rate'],correct:1,explanation:'In a glide (or any steady-state attitude), pitch controls airspeed. Lower the nose: airspeed increases. Raise the nose: airspeed decreases. Power controls the rate of climb or descent (when added to a glide, you climb; when removed from level flight, you descend). This power/pitch relationship is fundamental to all flight maneuvers.'},
    {id:'q_ch3_11',question:'An airplane at 45° bank in a level turn requires approximately what percentage more lift than in straight-and-level flight?',options:['0% — bank angle doesn\'t affect lift required','19% more lift','41% more lift','100% more lift'],correct:2,explanation:'Load factor at 45° bank = 1/cos(45°) = 1/0.707 = 1.414. This means 41.4% more lift must be generated. The wings achieve this by either increasing AoA (which raises stall risk) or increasing airspeed (which is why a properly flown 45° banked level turn requires maintaining airspeed — the back pressure adds AoA, and if too slow, the critical AoA is exceeded.'},
    {id:'q_ch3_12',question:'The purpose of trim is:',options:['To adjust engine power for cruise','To remove sustained control pressure, allowing the aircraft to fly at the desired attitude without continuous pilot input','To align the heading indicator with the magnetic compass','To configure the aircraft for different flap settings'],correct:1,explanation:'Trim removes sustained control pressures. After establishing a pitch attitude, trim until the aircraft holds that attitude with neutral stick/yoke pressure. A well-trimmed airplane frees the pilot\'s attention for scanning, radio calls, and navigation. A poorly trimmed aircraft is constantly drifting — the pilot is in a continuous correction loop, fatigued, and unable to maintain situational awareness.'},
    {id:'q_ch3_13',question:'The three axes of an airplane all pass through the:',options:['Geographic center of the fuselage','Center of gravity (CG)','Propeller hub','Center of the main spar'],correct:1,explanation:'All three axes of rotation pass through the center of gravity (CG). This is why CG position matters so much — when the CG is within limits, the axes are at the design positions and the aircraft handles predictably. An out-of-limits CG (especially aft) changes the stability characteristics and control effectiveness, potentially making the aircraft uncontrollable.'},
    {id:'q_ch3_14',question:'When establishing a descent from cruise, the recommended sequence is:',options:['Reduce power first (or simultaneously with pitch), then ease the nose down to descent attitude','Push the nose down first to initiate descent, then reduce power to prevent overspeed','Maintain altitude while reducing power until the airspeed drops, then push the nose down','Apply full carburetor heat, then reduce power, then pitch down'],correct:0,explanation:'The recommended technique is to reduce power (or simultaneously) as you ease the nose to the descent attitude. Pushing the nose down first while at cruise power causes an overspeed — the aircraft accelerates through the descent pitch before power is reduced. The exact technique (power first vs. simultaneous) is aircraft-specific; your POH and instructor will specify the preferred sequence for your aircraft.'},
    {id:'q_ch3_15',question:'Why does Vx (best angle of climb) become less important and Vy more useful as the aircraft climbs higher?',options:['At altitude, Vx and Vy converge — both become the same airspeed at the absolute ceiling','The engine produces more power at altitude, allowing normal Vy to clear any obstacle','Vx is only published for sea level in the POH','Vy does not change with altitude while Vx stays constant'],correct:0,explanation:'With increasing altitude, Vx increases (slower air requires higher AoA for best angle) and Vy decreases (less excess power available for rate of climb). They converge at the aircraft\'s absolute ceiling — the altitude at which the maximum climb rate is zero (the airplane can only maintain level flight at one speed). Below the absolute ceiling, there is always some altitude where Vx equals Vy. Knowing this helps understand why high-altitude performance is so different from sea-level performance.'}
  ]
},
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'a', encoding='utf-8') as f:
    f.write(part3)
print(f"Part 3 written: {len(part3)} chars")
