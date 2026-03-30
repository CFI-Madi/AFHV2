part4 = """
// ======================================================
// CHAPTER 5: UPSET PREVENTION & RECOVERY TRAINING
// ======================================================
{
  id:'m_ch5', act:1, ch:5,
  title:'Upset Prevention & Recovery',
  subtitle:'LOC-I, slow flight, stalls & spin awareness',
  icon:'\u26a0\ufe0f', color:'#DC2626', bgColor:'#FEF2F2',
  xpReward:150, estimatedMin:18,
  faaRef:'FAA-H-8083-3C Ch. 5',
  sections:[
    {
      id:'s_ch5_1',
      title:'Loss of Control \u2014 The Number One Killer',
      content:`
        <p>Loss of control in flight (LOC-I) kills more general aviation pilots than any other category. It is not primarily a weather problem or a mechanical problem. It is a <em>pilot skill and awareness</em> problem\u2014and it is preventable.</p>
        <div class="danger-callout">\U0001f534 <strong>The Statistic:</strong> LOC-I is the leading cause of fatal GA accidents in the United States, accounting for approximately 40% of fatal accidents in recent years. The NTSB has identified it as the top priority for GA safety improvement. You are training specifically to prevent it.</div>
        <p><strong>What is an airplane upset?</strong> An unintended departure from normal flight: bank angle exceeding 45\u00b0, pitch exceeding +25\u00b0 nose-up or -10\u00b0 nose-down, or any AoA approaching the critical value\u2014regardless of airspeed, attitude indicator reading, or configuration.</p>
        <p><strong>High-risk situations for LOC-I (memorize these):</strong></p>
        <div style="background:#FEF2F2;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:8px">
            <div>\u274c Uncoordinated flight at low altitude \u2014 especially the base-to-final turn</div>
            <div>\u274c Distraction during ground reference maneuvers</div>
            <div>\u274c Go-arounds at low altitude with full flaps</div>
            <div>\u274c Wake turbulence encounters</div>
            <div>\u274c High workload phases (departure, approach) with reduced attention to flight path</div>
            <div>\u274c VFR into IMC \u2014 spatial disorientation</div>
            <div>\u274c Maneuvering flight at low altitude (most common LOC-I phase of flight)</div>
          </div>
        </div>
        <p><strong>Angle of Attack awareness:</strong> Stall is not about airspeed\u2014it is about <em>angle of attack</em>. An airplane can stall at any airspeed, in any attitude, under any power setting, if the critical AoA is exceeded. This means the airspeed indicator does not protect you from a stall. The only protection is understanding and managing AoA.</p>
        ${DIAGRAMS.aoaCurve}
        <p>Note from the curve: lift increases linearly with AoA from 0\u00b0 to about 15\u00b0, where it peaks (Clmax). Beyond Clmax, the boundary layer separates from the wing and lift drops sharply. <strong>The stall break is the loss of that boundary layer airflow\u2014and it happens in milliseconds.</strong></p>
        <div class="callout">\U0001f9e0 The cure for LOC-I is not reaction speed\u2014it is prevention. A pilot who understands AoA, maintains coordination, and flies precise attitudes does not need a fast reaction because the airplane never gets close to the edge.</div>
      `
    },
    {
      id:'s_ch5_2',
      title:'Slow Flight \u2014 Flying at the Edge of the Envelope',
      content:`
        <p>Slow flight teaches you what the airplane feels like when it is on the aerodynamic edge. The lesson is not just how to fly slowly\u2014it is to recognize the <em>onset</em> of degraded performance before the break occurs.</p>
        <p><strong>Minimum controllable airspeed (MCA):</strong> The airspeed at which any further reduction in speed or increase in load factor would cause an immediate stall. The aircraft is fully configured (gear down if retractable, flaps at landing setting), power is applied to maintain altitude, and controls are mushy but effective.</p>
        <p><strong>What you will notice in slow flight:</strong></p>
        <div style="background:#FEF3C7;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:6px">
            <div>\u26a0\ufe0f <strong>Sluggish controls</strong> \u2014 large input for small response; ailerons especially ineffective</div>
            <div>\u26a0\ufe0f <strong>High pitch attitude</strong> with high power setting \u2014 the aircraft is fighting gravity with AoA</div>
            <div>\u26a0\ufe0f <strong>Stall warning horn</strong> may sound intermittently \u2014 you are very near critical AoA</div>
            <div>\u26a0\ufe0f <strong>High induced drag</strong> \u2014 requires substantial power just to maintain altitude</div>
            <div>\u26a0\ufe0f <strong>Buffet</strong> may be felt through the airframe \u2014 pre-stall aerodynamic warning</div>
          </div>
        </div>
        <p><strong>The backside of the power curve:</strong> In slow flight, the aircraft is operating on the "backside of the power curve" \u2014 the region where adding back pressure INCREASES drag faster than it increases lift, causing descent rather than climb. To arrest a descent in this regime, you must <em>add power</em>, not just pull back. Pulling back without adding power accelerates the stall.</p>
        <div class="danger-callout">\U0001f534 <strong>The killer combination:</strong> Low altitude + low airspeed + distraction + uncoordinated turn = stall/spin with insufficient altitude for recovery. The base-to-final turn is exactly this scenario. This kills pilots every year\u2014including pilots with hundreds of hours.</div>
        <p><strong>PA-28 slow flight technique:</strong> Reduce power to establish a slow descent, extend flaps in increments, simultaneously add power to arrest the descent. Establish the configured speed (MCA per ACS standards). Practice turns, climbs, and descents in this configuration. Recognize what "close to the edge" feels and looks like from outside the airplane.</p>
      `
    },
    {
      id:'s_ch5_3',
      title:'Stalls \u2014 Types, Recognition & Recovery',
      content:`
        <p>Stall training exists not to teach you to fly slowly\u2014it exists to teach you to recognize and recover <em>immediately</em> from an unintended stall at any altitude, any attitude, any configuration.</p>
        <p><strong>Types of stalls you will practice:</strong></p>
        <div style="background:#F8FAFF;border-radius:14px;padding:14px;margin:12px 0">
          <div style="display:grid;gap:12px;font-size:14px">
            <div>
              <strong>Power-Off Stall (Approach-to-Landing)</strong>
              <p style="margin:4px 0">Simulates a stall in the landing configuration. Entry: slow to approach speed, flaps extended, power reduced, pitch to maintain altitude until stall. Break occurs with a nose drop or wing roll (if uncoordinated). Recovery: forward stick to reduce AoA, add full power, retract flaps incrementally.</p>
            </div>
            <div>
              <strong>Power-On Stall (Departure)</strong>
              <p style="margin:4px 0">Simulates a stall during climbout. Entry: reduce to takeoff speed, apply full power, pitch to climb attitude, hold until stall. Left yaw (P-factor + torque) makes the left wing more likely to drop. Recovery: forward stick, right rudder, maintain or add power, climb out.</p>
            </div>
            <div>
              <strong>Accelerated Stall (in turns)</strong>
              <p style="margin:4px 0">Demonstrates that stall can occur at higher-than-normal airspeeds in a turn due to increased load factor. Entry: 45\u00b0 banked turn, then increase back pressure until stall. Recovery identical: reduce AoA first. This is the base-to-final stall scenario.</p>
            </div>
          </div>
        </div>
        <p><strong>Stall Recognition Cues (in order of appearance):</strong></p>
        <div style="display:grid;gap:4px;font-size:14px;padding:12px 16px;background:#DBEAFE;border-radius:12px;margin:12px 0">
          <div>1. Decreasing airspeed, increasing pitch attitude</div>
          <div>2. Stall warning horn or light activates (typically 5\u201310 kts before stall)</div>
          <div>3. Mushy or sluggish control response</div>
          <div>4. Aerodynamic buffet through the airframe (pre-stall buffet)</div>
          <div>5. The stall break \u2014 nose drops and/or wing rolls (often suddenly)</div>
        </div>
        <p><strong>Recovery \u2014 The ACS Standard Sequence:</strong></p>
        <div style="background:#D1FAE5;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="font-weight:700;color:#065F46;margin-bottom:8px">\u2705 Stall Recovery (current ACS standards)</div>
          <div style="display:grid;gap:6px">
            <div><strong>1.</strong> Reduce angle of attack (forward pressure/stick) \u2014 <em>this is the critical step</em></div>
            <div><strong>2.</strong> Add power (full or as needed) \u2014 prevents altitude loss during recovery</div>
            <div><strong>3.</strong> Coordinate (rudder) \u2014 stop any yaw/roll tendency</div>
            <div><strong>4.</strong> Level wings</div>
            <div><strong>5.</strong> Recover altitude (pitch to climb attitude after positive airspeed established)</div>
          </div>
        </div>
        <div class="danger-callout">\U0001f534 <strong>Secondary stall:</strong> If you apply back pressure too soon after the initial recovery (before airspeed is safely above stall), the nose comes up before the wings have flying speed again\u2014and you stall a second time. Often occurs at lower altitude than the first stall. The cure: complete the recovery and verify positive climb rate before pitching up.</div>
        <p><strong>Spin Awareness:</strong> A spin develops when the aircraft stalls in uncoordinated flight\u2014one wing stalls before the other, creating autorotation. At traffic pattern altitude (500\u20131,000 ft AGL), there is generally insufficient altitude to recover from a spin. This is why spin entry on the base-to-final turn is almost always fatal. The prevention is absolute coordination in the pattern.</p>
      `
    }
  ],
  quiz:[
    {id:'q_ch5_1',question:'Loss of control in flight (LOC-I) is:',options:['Rare and primarily associated with commercial aviation accidents','The leading cause of fatal general aviation accidents in the US, accounting for approximately 40% of fatal accidents','A weather-related phenomenon that only affects IFR flights','A problem largely solved by modern glass-panel avionics'],correct:1,explanation:'LOC-I is the number-one killer in GA. The NTSB and FAA have identified it as the top safety priority. It occurs in all phases of flight but is most common during maneuvering flight (low altitude turns, ground reference maneuvers, base-to-final). The overwhelming majority of LOC-I accidents are survivable if the pilot has been properly trained in stall/spin recognition and recovery — which is exactly why this training exists.'},
    {id:'q_ch5_2',question:'A stall occurs when:',options:['Airspeed drops below the stall speed listed in the POH for that configuration','The wing exceeds its critical angle of attack, causing boundary layer separation regardless of airspeed, attitude, or power setting','The aircraft encounters turbulence that disrupts airflow','Power is reduced to idle and the aircraft decelerates'],correct:1,explanation:'Stall is defined by exceeding the critical angle of attack — NOT by reaching a specific airspeed. The stall speed in the POH assumes 1-g, wings-level, coordinated flight in that configuration. In any other condition (banked, uncoordinated, high-g), the stall can occur at higher airspeeds. An aircraft can stall at cruise airspeed in a sufficiently steep, uncoordinated turn. This is why "I was above stall speed" is not a reliable protection.'},
    {id:'q_ch5_3',question:'Which phase of flight produces the most LOC-I accidents in general aviation?',options:['Cruise flight at altitude','Instrument approaches in IMC','Maneuvering flight (low altitude turns, ground reference, pattern work)','Cross-country cruise at low altitude'],correct:2,explanation:'Maneuvering flight is the most common LOC-I phase. This includes traffic pattern work, ground reference maneuvers, and low-altitude turns. The combination of low altitude (no recovery room), reduced airspeed (near stall), high pilot workload (configuration, radio, looking outside), and potential distraction creates the perfect LOC-I environment. The base-to-final turn accounts for a disproportionate share of fatal LOC-I accidents.'},
    {id:'q_ch5_4',question:'The FIRST control input in stall recovery, per current ACS standards, is:',options:['Add full power immediately','Level the wings with aileron','Reduce angle of attack (forward pressure on the stick/yoke) — this is the critical action','Apply full right rudder'],correct:2,explanation:'The first and most critical stall recovery action is reducing the angle of attack. This unloads the wing and restores airflow over the airfoil. Power helps prevent altitude loss but does not by itself recover from the stall. Wings-level is important but secondary to AoA reduction — if you level wings while still at critical AoA, you just stall straight ahead. Sequence: reduce AoA → add power → coordinate → level wings → recover altitude.'},
    {id:'q_ch5_5',question:'In a power-on departure stall, which tendency makes the left wing more likely to drop?',options:['The left fuel tank is usually heavier during early flight','P-factor (asymmetric disc loading) and torque create left-turning and left-rolling tendencies during the high-power, high-AoA stall entry','Pilots typically look left during departure, shifting weight','The left magneto loses power first during stalls'],correct:1,explanation:'At full power and high angle of attack, P-factor creates a significant left-yawing tendency (the descending blade on the right produces more thrust). Engine torque also rolls the aircraft left. These forces mean the left wing tends to stall first and drop in a power-on stall. Right rudder input during the departure stall entry and recovery is essential. This is also why the left base-to-final turn is particularly dangerous — added P-factor makes left roll/stall tendency worse.'},
    {id:'q_ch5_6',question:'"Slow flight" is performed at what airspeed condition?',options:['Any speed below cruise','At or near minimum controllable airspeed (MCA) where any speed reduction or load increase causes immediate stall','10 knots above the published Vso','At approach speed with landing flaps'],correct:1,explanation:'Slow flight in ACS standards means flight at minimum controllable airspeed — right at the edge of controlled flight. The aircraft is configured (flaps as required), power-on to maintain altitude, and the airspeed is as low as possible while still maintaining positive control. Any reduction in airspeed, addition of bank, or rearward pitch input immediately produces a stall. The purpose is to develop recognition of the pre-stall environment.'},
    {id:'q_ch5_7',question:'What does "operating on the backside of the power curve" mean?',options:['Flying behind the engine power output curve means the engine is about to fail','At very low airspeeds, induced drag increases faster than lift with additional back pressure — adding back pressure causes descent rather than climb; power is required to climb','The throttle is pushed full forward past the normal operating range','Flying at airspeeds above Vne'],correct:1,explanation:'The "backside of the power curve" (region of reversed command) is the low-speed regime where induced drag dominates. Here, to go faster you need LESS back pressure (lower AoA, less drag), and to maintain altitude you need MORE power. Pulling back without adding power creates a vicious cycle: higher AoA → more induced drag → more speed loss → even higher AoA required → stall. Students often try to "hold the nose up" in slow flight instead of adding power — this is the backside trap.'},
    {id:'q_ch5_8',question:'An accelerated stall can occur at airspeeds above normal 1-g stall speed because:',options:['High-speed airflow is turbulent and disrupts lift at random speeds','Increased load factor from bank angle requires more lift, which requires more AoA, which can reach the critical AoA at higher airspeeds','The airspeed indicator reads incorrectly during turns','The engine creates vibration that disrupts airflow above a certain speed'],correct:1,explanation:'In a banked, level turn, the wings must support the aircraft\'s weight plus centrifugal force (G increases). More G = more lift required = higher AoA required at any given airspeed. If the pilot adds back pressure in a steep turn (as in an overshoot base-to-final correction), the AoA can reach the critical angle at airspeeds well above the published 1-g stall speed. This is the accelerated stall — the classic base-to-final killer.'},
    {id:'q_ch5_9',question:'Stall buffet felt through the airframe just before the stall break is caused by:',options:['Engine vibration at high AoA settings','Turbulent separated airflow from the wing striking the horizontal stabilizer — an aerodynamic warning of impending stall','Gear or flap vibration in the pre-stall regime','Air compressibility effects at stall speed'],correct:1,explanation:'Pre-stall buffet occurs when the turbulent separated airflow that is beginning to break away from parts of the wing impinges on the tail surfaces, especially the horizontal stabilizer. It is a tactile warning — felt through the controls and airframe — that the critical AoA is being approached. It is the aircraft\'s last warning before the break. Pilots should train to recognize this buffet and respond immediately with AoA reduction.'},
    {id:'q_ch5_10',question:'A "secondary stall" occurs when:',options:['The aircraft stalls a second time on the same flight','The pilot applies back pressure too soon after stall recovery before adequate airspeed has been regained, stalling again at lower altitude','The aircraft encounters a second area of turbulence','Both magnetos fail during stall recovery'],correct:1,explanation:'After stall recovery, the instinct is to immediately pull up to stop the altitude loss. But if the nose is raised before the wings have enough airspeed to generate lift without exceeding the critical AoA, the aircraft stalls again — the secondary stall. It typically occurs at lower altitude than the first stall and is more dangerous for that reason. Correct technique: hold the recovery attitude until positive rate of climb is confirmed, THEN pitch up to climb attitude.'},
    {id:'q_ch5_11',question:'A spin develops when:',options:['Both engines fail (multiengine aircraft) causing autorotation','The aircraft stalls in uncoordinated flight — one wing stalls before the other, creating differential lift/drag and autorotation','The aircraft exceeds Vne and loses structural integrity','Fuel imbalance causes asymmetric weight distribution'],correct:1,explanation:'A spin requires two conditions: a stall AND uncoordinated flight (yaw). The yaw causes one wing to travel faster (more lift, less drag) than the other (stalled, high drag). The stalled wing drops and the nose slices toward it while both wings autorotate. At traffic pattern altitude, there is almost no altitude available for spin recovery — the typical fully-developed spin recovery requires 1,000+ ft. This is why uncoordinated turns at pattern altitude are so lethal.'},
    {id:'q_ch5_12',question:'The stall warning system in a typical training aircraft activates at approximately what margin above the actual stall?',options:['Exactly at the stall airspeed','5-10 knots above the actual stall airspeed','20-25 knots above the actual stall airspeed','Only during intentional stall maneuvers at altitude'],correct:1,explanation:'Stall warning systems (horn, light, or vane) are designed to activate 5-10 knots above the actual stall — giving the pilot a warning window to respond before the stall break. However, this margin is only calibrated for 1-g, coordinated, wings-level flight in that configuration. In an accelerated stall (banked turn with back pressure), the stall warning may activate at higher airspeeds OR may not give adequate warning time before the break.'},
    {id:'q_ch5_13',question:'Why is the base-to-final turn statistically the most common location for fatal stall/spin accidents?',options:['ATC instructions distract pilots during this turn','The turn combines multiple risk factors: low altitude, reduced airspeed, potential distraction, and tendency to use uncoordinated flight to correct an overshoot','Wind shear is most common at base-to-final altitude','Pilots are looking for the runway and neglect instruments'],correct:1,explanation:'The base-to-final turn concentrates every LOC-I risk factor: (1) very low altitude (300-600 ft AGL), (2) reduced airspeed near approach speed (close to stall speed), (3) high workload (configuration, radio, runway identification), (4) psychological pressure if overshooting (tendency to steepen the turn and add back pressure — the accelerated stall entry), and (5) classic incorrect response to overshoot: rudder skid instead of bank, which is uncoordinated and stalls the inside wing.'},
    {id:'q_ch5_14',question:'Maneuvering speed (Va) is relevant to upset/stall training because:',options:['At Va, the aircraft cannot stall under any circumstances','At or below Va, the aircraft will stall before structural damage occurs from a single full control deflection — protecting the airframe but not preventing the stall','Va is the speed at which ailerons are most effective for upset recovery','Va is the maximum speed for flap extension'],correct:1,explanation:'Va (design maneuvering speed) means that at this airspeed or below, a single full control deflection will cause a stall before structural damage. Above Va, you could potentially exceed structural limits with full control input (in severe turbulence or aggressive maneuvering). Va protects the AIRFRAME, not the pilot — the aircraft still stalls. Also important: Va decreases with weight. A lighter aircraft has a lower Va than published in the POH for max gross weight.'},
    {id:'q_ch5_15',question:'The correct response when you recognize an incipient stall with a left wing dropping in an uncoordinated turn is:',options:['Apply left aileron to raise the left wing, then reduce power','Apply forward stick/yoke to reduce AoA, coordinate with rudder (right rudder to stop left yaw), add power, then level wings after AoA is reduced','Push full right aileron to level wings immediately','Pull back and add full power simultaneously'],correct:1,explanation:'The sequence matters critically: (1) FIRST reduce AoA (forward stick) — this is mandatory before doing anything else; (2) apply rudder to coordinate and stop the yaw/roll (right rudder if left wing is dropping in a left skid); (3) add power; (4) level wings after AoA is reduced. Applying aileron first (opposite to the low wing) in a cross-control stall can worsen the roll — the stalled aileron on the low wing adds drag and deepens the stall on that wing. AoA first, always.'}
  ]
},

// ======================================================
// CHAPTER 6: TAKEOFFS AND DEPARTURE CLIMBS
// ======================================================
{
  id:'m_ch6', act:2, ch:6,
  title:'Takeoffs & Departure Climbs',
  subtitle:'Normal, crosswind, short-field, soft-field',
  icon:'\U0001f6eb', color:'#16A34A', bgColor:'#DCFCE7',
  xpReward:125, estimatedMin:15,
  faaRef:'FAA-H-8083-3C Ch. 6',
  sections:[
    {
      id:'s_ch6_1',
      title:'Normal Takeoff & Initial Climb',
      content:`
        <p>Takeoff is the most demanding phase for workload per unit of time in light aircraft. The aircraft transitions from a ground vehicle to an aircraft in ~15 seconds, and every deviation from technique is amplified by proximity to the ground.</p>
        <p><strong>Before Entering the Runway:</strong> Position check (correct runway!), traffic check (both directions on the runway and final approach), lights (strobes, landing light on), transponder to ALT, final radio call (KJQF: "[N-number] departing Runway [#] [airport name]").</p>
        <div class="callout">\U0001f6a8 <strong>KJQF-specific:</strong> Chesterfield County is non-towered. Always check for traffic on final <em>before</em> pulling onto the runway. The standard is to be able to see the final approach path is clear to at least 3 miles (or to the horizon) before entering. A "position and hold" call does not exist here\u2014you enter and immediately begin the takeoff roll or you hold short.</div>
        <p><strong>Normal Takeoff Roll:</strong></p>
        <div style="background:#F8FAFF;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:8px">
            <div>1. Align on centerline, hold brakes</div>
            <div>2. Advance throttle <strong>smoothly to full power</strong> \u2014 not a jab, a deliberate steady push over 1\u20132 seconds</div>
            <div>3. Check engine instruments (oil pressure, RPM, manifold pressure if equipped) in the first few hundred feet</div>
            <div>4. <strong>Right rudder</strong> to counteract left-turning tendencies (P-factor, torque, spiraling slipstream)</div>
            <div>5. Track the centerline \u2014 use rudder for directional control, differential braking as last resort</div>
            <div>6. At Vr (rotation speed per POH), apply smooth back pressure to lift-off attitude</div>
            <div>7. After positive climb established and runway behind: retract flaps if used, establish Vy</div>
          </div>
        </div>
        <p><strong>The Four Left-Turning Tendencies</strong> all act simultaneously at full power:</p>
        <div style="background:#FEF3C7;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:6px">
            <div><strong>P-Factor:</strong> Descending blade (right side) has higher AoA at high pitch attitudes \u2192 more thrust \u2192 yaw left</div>
            <div><strong>Torque:</strong> Engine rotates propeller clockwise (from cockpit) \u2192 reaction rolls aircraft left</div>
            <div><strong>Spiraling Slipstream:</strong> Propwash spirals around the fuselage, strikes the left side of the vertical tail \u2192 yaw left</div>
            <div><strong>Gyroscopic Precession:</strong> Propeller disc acts as gyroscope; pitching up applies a force 90\u00b0 ahead in the direction of rotation \u2192 yaw left during rotation</div>
          </div>
        </div>
        ${DIAGRAMS.shortFieldProfile}
        <p><strong>Ground Effect:</strong> When the aircraft is within approximately one wingspan of the ground, induced drag is significantly reduced and lift is enhanced. This allows the aircraft to become airborne at an airspeed that may not sustain flight out of ground effect. Do not climb out of ground effect until the aircraft has accelerated to a speed that will sustain free flight\u2014typically Vy or at least Vx if obstacle clearance is required.</p>
      `
    },
    {
      id:'s_ch6_2',
      title:'Crosswind Takeoff Technique',
      content:`
        <p>KJQF\u2019s runway orientation is approximately 020\u00b0/200\u00b0. Charlotte-area summer afternoon winds frequently veer to the southwest as convective activity develops\u2014putting a crosswind on both runway ends. Crosswind takeoff is a daily skill here.</p>
        <p><strong>Crosswind Component:</strong> To determine how much crosswind you have, you need two things: the angle between the wind and the runway, and the wind speed. Crosswind component = wind speed \u00d7 sin(\u03b8), where \u03b8 is the angle between wind direction and runway heading. Headwind component = wind speed \u00d7 cos(\u03b8).</p>
        <div style="background:#DBEAFE;border-radius:14px;padding:14px;margin:12px 0;font-size:13px;font-family:monospace">
          <div style="font-weight:700;margin-bottom:8px;font-family:'Nunito',sans-serif;font-size:14px">Quick Mental Cross-Check (approximate):</div>
          <div>Wind 30\u00b0 off runway \u2192 50% crosswind / 87% headwind</div>
          <div>Wind 45\u00b0 off runway \u2192 71% / 71% (equal components)</div>
          <div>Wind 60\u00b0 off runway \u2192 87% crosswind / 50% headwind</div>
          <div>Wind 90\u00b0 off runway \u2192 100% crosswind / 0% headwind</div>
        </div>
        <p><strong>Crosswind Takeoff Technique:</strong></p>
        <div style="background:#F8FAFF;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:8px">
            <div>1. <strong>Full aileron into the wind</strong> at the start of the roll (prevents the upwind wing from rising and weathervaning)</div>
            <div>2. As airspeed increases and aileron effectiveness builds, <strong>gradually reduce aileron</strong> to approximately half by rotation speed</div>
            <div>3. Track the runway centerline with <strong>rudder</strong></div>
            <div>4. At Vr, lift off normally \u2014 the upwind main wheel will lift off first</div>
            <div>5. After liftoff: either <strong>crab into wind</strong> to maintain runway track, or use <strong>wing-low/slip</strong> technique (less common on departure than arrival)</div>
          </div>
        </div>
        <div class="warn-callout">\u26a0\ufe0f <strong>Maximum demonstrated crosswind:</strong> The PA-28 POH lists a maximum demonstrated crosswind component (typically ~17 kt). This is NOT a hard structural limit\u2014it is the highest crosswind the manufacturer tested. Many experienced pilots safely handle higher crosswinds in appropriate conditions. As a student, treat the published figure as an absolute limit until experience and judgment develop.</div>
        <p><strong>The skip/bounce problem:</strong> If the aircraft bounces back into the air before reaching flying speed in a crosswind, do not attempt to force it down. Apply directional control (rudder/aileron) and either continue the takeoff roll (if enough runway remains) or execute a rejected takeoff if still slow. Touching back down sideways with the gear loaded is the runway excursion scenario.</p>
      `
    },
    {
      id:'s_ch6_3',
      title:'Short-Field, Soft-Field & Rejected Takeoff',
      content:`
        <p>These specialized takeoff techniques are ACS requirements and, more importantly, real-world survival skills. KJQF\u2019s Runway 2 is 5,000 ft\u2014plenty of room. But the day you fly into a 2,800 ft grass strip with trees at the departure end, you will need these techniques cold.</p>
        <p><strong>Short-Field Takeoff (obstacle clearance required):</strong></p>
        <div style="background:#DCFCE7;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:6px">
            <div>\u2705 <strong>Full power before brake release</strong> \u2014 build RPM to maximum while holding brakes</div>
            <div>\u2705 <strong>Brakes release smoothly</strong> \u2014 no power reduction, maintain centerline with rudder</div>
            <div>\u2705 <strong>Flap setting per POH</strong> \u2014 typically 0\u201310\u00b0 for PA-28 (check your aircraft)</div>
            <div>\u2705 <strong>Rotate at Vr, climb at Vx</strong> until obstacle is cleared, then accelerate to Vy</div>
            <div>\u2705 <strong>Retract flaps incrementally</strong> in positive climb, never all at once on takeoff</div>
          </div>
        </div>
        <p><strong>Soft-Field Takeoff (grass, turf, snow, mud):</strong> The goal is to transfer weight from wheels to wings as early as possible, reducing rolling resistance on the soft surface.</p>
        <div style="background:#FEF3C7;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:6px">
            <div>\u2705 Taxi onto the runway without stopping (stopping on soft surface may get stuck)</div>
            <div>\u2705 Apply back pressure as rolling begins \u2014 get the nosewheel light immediately</div>
            <div>\u2705 Aircraft lifts off at minimum airspeed, possibly well below normal rotation speed</div>
            <div>\u2705 Remain in ground effect (1\u20132 ft AGL) and accelerate to at least Vy before climbing</div>
            <div>\u2705 Do NOT rotate steeply out of ground effect while still at minimum airspeed</div>
          </div>
        </div>
        <div class="danger-callout">\U0001f534 <strong>Soft-field trap:</strong> The aircraft lifts off very early in the roll (possibly at 40 knots). If the pilot pulls back and climbs steeply, the aircraft exits ground effect at too slow an airspeed, loses the lift enhancement of ground effect, and settles back to the surface\u2014possibly in the trees at the departure end. Stay in ground effect until safely at Vy.</div>
        <p><strong>Rejected Takeoff (RTO):</strong> The decision to abort must be made decisively and early. Once past the decision point (typically well below rotation speed), aborting may not stop the aircraft before the runway end.</p>
        <div style="background:#FEF2F2;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:6px">
            <div>RTO execution: <strong>Throttle to idle</strong> \u2192 <strong>Maintain centerline</strong> \u2192 <strong>Maximum braking</strong> \u2192 Flaps up (reduces lift, puts more weight on brakes)</div>
            <div>Causes for RTO: engine failure, abnormal engine indication, blown tire, runway incursion ahead, loss of directional control</div>
            <div>After any RTO: taxi clear, perform engine/aircraft inspection before any further attempt</div>
          </div>
        </div>
      `
    }
  ],
  quiz:[
    {id:'q_ch6_1',question:'During takeoff roll in a single-engine airplane, right rudder is applied to counteract:',options:['Gyroscopic precession only','All four left-turning tendencies: P-factor, torque, spiraling slipstream, and gyroscopic precession','Crosswind from the right side','Propwash over the left aileron'],correct:1,explanation:'All four left-turning tendencies act simultaneously at full power. P-factor (asymmetric thrust from the descending right blade), torque (engine reaction opposing propeller rotation), spiraling slipstream (propwash striking the left vertical tail), and gyroscopic precession (gyroscope response to pitching during rotation) all combine to yaw and roll the aircraft left. Right rudder is required from the moment of full power application throughout the climb until the nose is lowered at cruise altitude.'},
    {id:'q_ch6_2',question:'Ground effect on takeoff is characterized by:',options:['Reduced propeller efficiency below one wingspan height','Increased lift and reduced induced drag when the aircraft is within approximately one wingspan of the ground surface','Engine power increase due to denser air near the surface','Reduced crosswind effect on the aircraft'],correct:1,explanation:'Ground effect occurs when the aircraft is within approximately one wingspan of the ground. The ground interrupts the wingtip vortices, reducing induced drag by up to 50% and increasing lift efficiency. This allows the aircraft to become airborne at a lower airspeed than would sustain flight out of ground effect. The danger: a pilot who lifts off at 50 knots (possible in ground effect) but then climbs out while still at 50 knots may find the aircraft cannot maintain altitude once clear of ground effect.'},
    {id:'q_ch6_3',question:'During a crosswind takeoff, aileron into the wind is used:',options:['Full throughout the entire takeoff roll to prevent weathervaning','Full at the start of the roll (when airspeed is low and aileron is least effective) then gradually reduced as airspeed and aileron effectiveness increase','Only after reaching rotation speed','Only on soft-field surfaces to reduce rolling resistance'],correct:1,explanation:'At low airspeed on a crosswind takeoff, aileron is relatively ineffective — but you still apply full aileron into the wind at the start of the roll to prevent the upwind wing from rising and weathervaning. As the aircraft accelerates, aileron effectiveness increases dramatically — so you gradually reduce the into-wind aileron to prevent over-banking at liftoff. By rotation speed, aileron input is reduced to approximately what is needed to keep the upwind wing from rising.'},
    {id:'q_ch6_4',question:'Short-field takeoff technique differs from normal takeoff primarily in that:',options:['Less power is used to preserve engine life','Maximum power is applied before brake release, and the aircraft uses Vx (best angle) after liftoff until the obstacle is cleared, then accelerates to Vy','Flaps are always fully extended regardless of aircraft','The nosewheel is kept on the ground as long as possible'],correct:1,explanation:'Short-field technique maximizes performance for obstacle clearance. Key differences from normal: (1) full power built up with brakes held before release, (2) Vx (best angle of climb) used from liftoff until obstacle is clear, (3) specific flap setting per POH (often 0-10°), (4) precise airspeed control to +0/-5 knots of Vx. After obstacle clearance: accelerate to Vy and retract flaps incrementally. The combination of pre-release full power and Vx climb minimizes both ground roll and obstacle clearance distance.'},
    {id:'q_ch6_5',question:'The primary goal of soft-field takeoff technique is to:',options:['Minimize runway length used, regardless of surface condition','Transfer weight from wheels to wings as early as possible to reduce rolling resistance on the soft surface, then accelerate in ground effect before climbing out','Apply maximum braking during the initial roll to control speed','Use maximum flap extension to generate maximum lift immediately'],correct:1,explanation:'On soft surfaces, every second of weight on the wheels means more rolling resistance, more chance of a wheel sinking, and more drag. Soft-field technique loads the wing as early as possible (back pressure from the start of the roll) to get the nosewheel light, then lifts off at minimum speed. The critical next step: stay in ground effect (1-2 feet AGL) and accelerate to at least Vy BEFORE climbing out of ground effect. Exiting ground effect too slowly causes the aircraft to settle back to the surface.'},
    {id:'q_ch6_6',question:'The maximum demonstrated crosswind component published in the POH represents:',options:['The absolute structural crosswind limit; exceeding it will damage the aircraft','The highest crosswind tested by the manufacturer during certification — a guideline, not a hard regulatory limit','The legal maximum for student pilots only','The crosswind limit above which a landing cannot be attempted'],correct:1,explanation:'The maximum demonstrated crosswind is a test-pilot-determined guideline: the highest crosswind at which the aircraft was evaluated during certification. It is NOT a hard structural limit. Many experienced pilots safely operate in crosswinds modestly above this value in appropriate conditions. However, as a student or relatively inexperienced pilot, treat it as a firm limit until judgment and skill develop. If conditions exceed your personal limit, divert or wait.'},
    {id:'q_ch6_7',question:'A rejected takeoff (RTO) should be executed:',options:['Any time after rotation if the aircraft climbs too steeply','At any point during the takeoff roll when a problem is recognized, with the understanding that very late aborts may not stop before the runway end','Only if an engine fails — other problems should be handled in flight','After rotation if the aircraft cannot maintain Vy climb rate'],correct:1,explanation:'RTOs can be executed at any point in the takeoff roll, but the decision must be made decisively. Late RTOs (near or beyond rotation speed) may not allow stopping before the runway end. Smart takeoff planning includes a "decision point" where a go/no-go commitment is made — typically well before rotation speed. After the decision point, aborting may be more dangerous than continuing. Before that point: any abnormal indication = abort.'},
    {id:'q_ch6_8',question:'After liftoff in a soft-field takeoff, the correct procedure is:',options:['Immediately climb at Vx to clear any obstacles','Remain in ground effect at 1-2 feet AGL and accelerate to at least Vy before climbing out of ground effect','Apply maximum back pressure to avoid settling back on the soft surface','Retract all flaps immediately to reduce drag'],correct:1,explanation:'After soft-field liftoff, the aircraft is airborne but possibly at a very slow airspeed — below what would sustain flight outside of ground effect. Remaining in ground effect (1-2 feet AGL) allows the aircraft to accelerate in the dramatically reduced drag environment of ground effect. Once Vy (or at minimum Vx if obstacles require it) is reached, climb out normally. Pulling back immediately and climbing steeply exits ground effect at low speed, potentially causing a climb arrest and collision with departure-end obstacles.'},
    {id:'q_ch6_9',question:'Which factor most dramatically increases takeoff distance on a hot summer afternoon at a mountain airport?',options:['A slight headwind component of 5 knots','High density altitude — the combination of field elevation and high temperature','Wet grass runway instead of dry pavement','A slightly nose-heavy center of gravity'],correct:1,explanation:'Density altitude is the dominant factor in performance degradation. High temperature + high elevation = low air density = reduced engine power, reduced propeller efficiency, and reduced aerodynamic lift. At DA 8,000 ft, takeoff roll can be 2-3 times the sea-level value. The PA-28-140 on a 100°F day at a 5,000 ft airport may have a density altitude approaching 9,000-10,000 ft — performance charts are not optional in this environment. A 5-kt headwind helps but cannot compensate for 3,000+ ft of density altitude.'},
    {id:'q_ch6_10',question:'During normal takeoff roll, the pilot should advance the throttle:',options:['As rapidly as possible — maximum power sooner is always better','Smoothly and steadily to full power over 1-2 seconds — not a jab','To 75% power first, then full power after checking instruments','In steps: idle → 50% → 75% → full power, pausing at each setting'],correct:1,explanation:'Smooth, deliberate throttle advancement has two purposes: (1) it prevents the engine from loading up (stumbling) from an abrupt fuel increase, especially in cold weather, and (2) it gives the pilot a moment to verify engine instruments are in the green before committing to the takeoff. A jab to full power may cause momentary hesitation. Smooth advancement is a professional habit that adds nothing to the takeoff distance but prevents abrupt rpm changes that mask instrument problems.'},
    {id:'q_ch6_11',question:'Vx and Vy both change with altitude. Which correctly describes their behavior?',options:['Both increase with altitude until meeting at the service ceiling','Vx increases with altitude, Vy decreases with altitude — they converge at the absolute ceiling where climb rate is zero','Vy increases with altitude because thinner air requires faster flight for best rate','Both remain constant throughout the aircraft\'s operating altitude range'],correct:1,explanation:'Vx increases with altitude (less excess thrust margin requires higher AoA for best angle), while Vy decreases (less excess power available reduces the airspeed for best rate of climb). They converge at the absolute ceiling — the altitude at which even the best speed provides zero rate of climb. Below the absolute ceiling, Vx < Vy. The convergence also means that obstacle clearance becomes increasingly difficult at high altitude because the difference between Vx and Vy shrinks.'},
    {id:'q_ch6_12',question:'The correct flap configuration for a short-field takeoff in a PA-28 type aircraft is:',options:['No flaps — flaps increase drag and hurt short-field performance','Full flaps — maximum lift at liftoff','Per the POH for your specific aircraft — typically 0-10° for the PA-28 (POH determines the best configuration)','50% flaps to balance lift and drag'],correct:2,explanation:'Short-field flap setting must come from your specific aircraft\'s POH. For the PA-28 family, the recommended short-field flap setting varies by model but is often 0° (clean) or a small extension (10° or 1st notch). The reason more flap is not always better: flaps increase drag significantly at higher airspeeds during the climb — the reduction in obstacle clearance climb performance may exceed the benefit of increased liftoff lift. Always use the POH-specified setting.'},
    {id:'q_ch6_13',question:'At KJQF (non-towered), the required radio call before entering the runway for departure is:',options:['No radio call required at non-towered airports','Request takeoff clearance from KJQF Unicom on 122.8','Self-announce position and intentions on the CTAF: "[N-number] departing Runway [#], [airport name]"','Announce ONLY after entering the runway and beginning the roll'],correct:2,explanation:'At KJQF and all non-towered airports, self-announce on the CTAF before entering the runway. The standard call includes your N-number, aircraft type (on initial calls), position (runway XX, airport name), and intentions (departing). This alerts pattern traffic (especially on final) and traffic holding short on other taxiways. An unannounced runway entry is one of the leading causes of runway incursions at non-towered airports.'},
    {id:'q_ch6_14',question:'During rejected takeoff execution, flaps should be:',options:['Left in the takeoff position to maintain aerodynamic stability','Retracted as soon as the decision is made — raising flaps puts more weight on the braking wheels and increases deceleration','Deployed to full to create drag and help slow the aircraft','Only retracted after coming to a complete stop'],correct:1,explanation:'During an RTO, flap retraction is important: with flaps deployed, the wings generate lift, reducing the weight on the main gear and reducing braking effectiveness. Retracting flaps "dumps" the lift, putting full aircraft weight on the brakes and increasing stopping force. This is the same principle as spoiler deployment on jet airliners during landing rollout. The sequence: throttle idle → maintain centerline → maximum braking → flaps up.'},
    {id:'q_ch6_15',question:'Noise abatement procedures at an airport should be followed:',options:['Only when legally required by FAR','When published and when operationally safe — but flight safety always takes precedence over noise abatement compliance','Only if ATC specifically requests it','Only by commercial aircraft, not general aviation'],correct:1,explanation:'Noise abatement procedures (e.g., specific departure headings, power reduction altitudes, restricted hours) should be followed when published and when it is safe to do so. However, 14 CFR 91.13 prohibits careless or reckless operation, and ATC clearances can always be modified for safety. If a noise abatement departure requires a power reduction at 500 ft AGL and engine roughness appears, safety comes first. Noise abatement is a good-neighbor policy, not a regulation that overrides airmanship judgment.'}
  ]
},

// ======================================================
// CHAPTER 7: GROUND REFERENCE MANEUVERS
// ======================================================
{
  id:'m_ch7', act:2, ch:7,
  title:'Ground Reference Maneuvers',
  subtitle:'Drift correction, rectangular course, turns around a point, S-turns',
  icon:'\U0001f4cf', color:'#7C3AED', bgColor:'#F5F3FF',
  xpReward:125, estimatedMin:14,
  faaRef:'FAA-H-8083-3C Ch. 7',
  sections:[
    {
      id:'s_ch7_1',
      title:'Drift, Ground Track Control & Wind Correction',
      content:`
        <p>Ground reference maneuvers bridge a critical gap: you have learned to fly the airplane by attitude\u2014now you must learn to fly a precise ground track while the wind is constantly trying to push you off course.</p>
        <p><strong>Why Ground Reference Maneuvers Matter:</strong> Every traffic pattern is a rectangular course. Every approach is a ground track that must be maintained precisely. The fundamental skill is the same: recognize drift, apply wind correction angle (WCA), maintain a constant altitude, and scan for traffic\u2014all simultaneously at low altitude.</p>
        <p><strong>Wind Correction Angle (WCA):</strong> When flying a desired ground track that is not directly into or away from the wind, the aircraft must be headed into the wind component to compensate for drift. If the wind is from the west and you\u2019re flying north, you crab slightly to the west (heading west of north) so that wind + crab = desired north ground track.</p>
        <div class="callout">\U0001f50d <strong>Visualizing drift:</strong> Look at your wingtip and pick a reference point on the ground. If it is moving forward (from behind the wing toward the nose), the wind is pushing you past your intended track. Crab into the wind until the reference point stops moving.</div>
        <p><strong>Ground Speed Variation with Wind:</strong> A constant groundspeed requires varying bank angles and therefore WCA in turns. Aircraft on a downwind leg (wind behind) are moving fastest over the ground. Aircraft on upwind legs are slowest. The bank angle in turns must vary with ground speed to maintain a constant radius from the reference point.</p>
        <div style="background:#F5F3FF;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="font-weight:700;color:#4C1D95;margin-bottom:8px">Ground Speed \u2192 Bank Angle Relationship:</div>
          <div style="display:grid;gap:6px">
            <div>\U0001f4a8 <strong>Downwind</strong> (fastest over ground) \u2192 Steeper bank in turns \u2192 More WCA on crosswind legs</div>
            <div>\U0001f6a7 <strong>Crosswind</strong> (medium ground speed) \u2192 Medium bank in turns \u2192 WCA toward or away from reference</div>
            <div>\U0001f40c <strong>Upwind</strong> (slowest over ground) \u2192 Shallower bank in turns \u2192 Less WCA on crosswind legs</div>
          </div>
        </div>
        <p><strong>Altitude and Traffic Scan:</strong> Ground reference maneuvers are flown at 600\u20131,000 ft AGL \u2014 low enough for ground reference but high enough for stall recovery. The training challenge is dividing attention between the ground reference, the aircraft attitude, the altitude, and the collision avoidance scan. Fixating on the reference point while ignoring altitude and traffic is the LOC-I precursor.</p>
        <div class="danger-callout">\U0001f534 <strong>Critical habit:</strong> Every 15-20 seconds during ground reference maneuvers, bring your eyes inside to check altitude and heading, then scan the full sky before returning to the reference. The ground reference will not disappear in 5 seconds. A traffic conflict can.</div>
      `
    },
    {
      id:'s_ch7_2',
      title:'Rectangular Course & Turns Around a Point',
      content:`
        <p><strong>Rectangular Course:</strong> The simplest ground reference maneuver\u2014and the most directly applicable to traffic pattern work. Fly a rectangular path around a field, road, or farm, maintaining a constant distance from each side, at constant altitude, using wind correction angles on each leg.</p>
        ${DIAGRAMS.rectangularCourse}
        <p><strong>Rectangular Course Technique:</strong></p>
        <div style="background:#F8FAFF;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:8px">
            <div><strong>Entry:</strong> Enter on a downwind leg at a 45\u00b0 angle, about 1/4 to 1/2 mile from the field</div>
            <div><strong>Downwind leg:</strong> Maximum ground speed, steepest bank in turns (30\u201335\u00b0), crab slightly into wind to maintain parallel track</div>
            <div><strong>Downwind-to-base turn:</strong> Steepest turn of the maneuver \u2014 high ground speed on downwind</div>
            <div><strong>Base leg:</strong> Full crosswind \u2014 maximum WCA, bank varies with ground speed through the turn</div>
            <div><strong>Upwind leg:</strong> Slowest ground speed, shallowest bank in turns (15\u201320\u00b0)</div>
          </div>
        </div>
        <p><strong>Why It Trains Traffic Pattern Skills:</strong> The rectangular course produces the same wind correction challenges as the traffic pattern: maintaining a consistent distance from the runway (replaced here by the field boundary), adjusting bank for wind-varying ground speed in turns, and precise altitude control. A student who cannot fly a rectangular course will fly a sloppy traffic pattern.</p>
        <p><strong>Turns Around a Point:</strong> The aircraft flies a circle of constant ground radius around a fixed ground reference point. The challenge: as the aircraft moves downwind (ground speed increases), the tendency is to fly a wider arc. As it turns upwind (ground speed decreases), the arc tightens. Constant radius requires continuously varying bank angle and WCA.</p>
        <div style="background:#DBEAFE;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="font-weight:700;color:#1D4ED8;margin-bottom:6px">Turns Around a Point \u2014 Bank Variation Summary:</div>
          <div>When the aircraft is downwind of the point: steepest bank, aircraft heading most crosswind</div>
          <div style="margin-top:4px">When the aircraft is upwind of the point: shallowest bank, aircraft heading most crosswind (other direction)</div>
          <div style="margin-top:4px">The bank angle change is gradual and continuous throughout the 360\u00b0</div>
        </div>
      `
    },
    {
      id:'s_ch7_3',
      title:'S-Turns Across a Road & Common Errors',
      content:`
        <p><strong>S-Turns Across a Road:</strong> The aircraft makes alternating half-circles on each side of a straight-line road. Each semicircle must be equal in radius and altitude. The maneuver begins perpendicular to the road, with the first turn into the wind (this produces the tightest initial bank since ground speed is highest on the downwind half).</p>
        <p><strong>S-Turn Key Points:</strong></p>
        <div style="background:#F8FAFF;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:6px">
            <div>1. Cross the road wings-level and perpendicular to it</div>
            <div>2. Enter the downwind semicircle (aircraft is heading downwind when beginning): bank starts steep and decreases as the aircraft turns into the wind</div>
            <div>3. Re-cross the road wings-level, perpendicular</div>
            <div>4. Enter the upwind semicircle: bank starts shallow (aircraft slow heading into wind) and steepens as it turns downwind</div>
            <div>5. Wings-level crossing at the road is the coordination/timing test</div>
          </div>
        </div>
        <p><strong>Common Errors in All Ground Reference Maneuvers:</strong></p>
        <div style="background:#FEF2F2;border-radius:14px;padding:14px;margin:12px 0;font-size:14px">
          <div style="display:grid;gap:8px">
            <div>\u274c <strong>Fixating on the reference point</strong> \u2014 not scanning for traffic; not monitoring altitude</div>
            <div>\u274c <strong>Forgetting to maintain altitude</strong> \u2014 descending during ground reference maneuvers is a LOC-I precursor</div>
            <div>\u274c <strong>Constant bank angle</strong> \u2014 not varying bank with ground speed; results in inconsistent radius</div>
            <div>\u274c <strong>Ignoring adverse yaw / uncoordinated turns</strong> \u2014 the low-altitude uncoordinated turn is the stall/spin scenario</div>
            <div>\u274c <strong>Overbanking to catch a drift error</strong> \u2014 excessive corrective bank at low altitude narrows stall margin</div>
          </div>
        </div>
        <div class="danger-callout">\U0001f534 <strong>The fatal error in ground reference maneuvers:</strong> Several CFI-student fatal accidents have occurred during turns around a point where the student lost altitude while distracted by the reference point. The CFI\u2019s correction input and the student\u2019s conflicting input created an uncoordinated, low-energy situation near the ground. Maintain altitude discipline with the same rigor as airspeed discipline.</div>
        <p><strong>Elementary Eights:</strong> An advanced form combining the principles above. Eights along a road fly figure-8 patterns with the axis along a road. Eights across a road combine two S-turns that create the figure-8 across the road. These develop smooth, coordinated transitions between turns with continuous attention management.</p>
      `
    }
  ],
  quiz:[
    {id:'q_ch7_1',question:'The primary training objective of ground reference maneuvers is to develop the ability to:',options:['Maintain precise airspeed during turning flight','Maintain a predetermined ground track relative to surface features while compensating for wind drift, at constant altitude','Practice instrument cross-checking at low altitude','Navigate using ground references instead of GPS'],correct:1,explanation:'Ground reference maneuvers train the core skill required for all traffic pattern and approach work: tracking a specific ground path while the wind tries to push you off course. The student must simultaneously control the aircraft\'s attitude, altitude, and heading while dividing attention between the ground reference and the collision avoidance scan — all at low altitude where errors have immediate consequences.'},
    {id:'q_ch7_2',question:'Ground reference maneuvers are typically performed at what altitude AGL?',options:['100-300 ft AGL (low-level flying)','300-500 ft AGL','600-1,000 ft AGL','3,000-5,000 ft AGL'],correct:2,explanation:'Ground reference maneuvers are performed at 600-1,000 ft AGL. This altitude is: (1) low enough for ground features to be clearly visible and to train genuine low-altitude wind correction, (2) high enough to allow stall recovery if the maneuver goes wrong, and (3) consistent with traffic pattern altitudes the maneuvers are designed to simulate. Above 1,000 ft, the wind correction challenge diminishes and the practical connection to traffic patterns is lost.'},
    {id:'q_ch7_3',question:'On the downwind side of a turns-around-a-point maneuver, bank angle should be:',options:['Shallowest — the aircraft is moving fastest and a steeper bank would overshoot the circle','Steepest — the higher ground speed requires more bank to maintain the constant radius at higher speed over the ground','Constant regardless of wind — only heading changes compensate for drift','Zero — the aircraft should fly straight to maintain ground speed'],correct:1,explanation:'Ground speed determines how quickly the aircraft is sweeping around the reference point. On the downwind side, ground speed is highest — the aircraft sweeps around the point fastest. To maintain a constant radius, bank angle must be steepest here. On the upwind side, ground speed is slowest and bank angle is shallowest. The variation is continuous throughout the circle, requiring coordinated, smooth bank adjustments every few degrees of turn.'},
    {id:'q_ch7_4',question:'In a rectangular course, which turn requires the steepest bank angle?',options:['The upwind-to-crosswind turn (slowest ground speed)','The downwind-to-base turn (highest ground speed on the downwind leg)','All turns use the same bank angle','The base-to-final turn (shortest leg)'],correct:1,explanation:'The downwind-to-base turn is made at the highest ground speed of the maneuver — the aircraft has been flying with the wind on the downwind leg and is at maximum ground speed when it turns base. This requires the steepest bank to maintain the desired distance from the field. The pattern is directly analogous to the traffic pattern: the downwind-to-base turn is the most demanding turn for wind correction and bank angle management.'},
    {id:'q_ch7_5',question:'In an S-turn across a road, the aircraft should cross the road:',options:['In a bank angle matching the crosswind component','Wings-level and perpendicular to the road, immediately beginning the turn into the next semicircle','At 45 degrees to the road for best wind correction angle','At minimum airspeed to minimize drift during the crossing'],correct:1,explanation:'Crossing the road wings-level and exactly perpendicular is the technical standard for S-turns. The perpendicular crossing shows that the preceding semicircle was the correct size and that the aircraft is positioned correctly to begin the next semicircle. A non-perpendicular crossing indicates that the preceding semicircle was too small or too large, or that the aircraft was not tracking properly. The wings-level crossing is the "grading point" that reveals the quality of the entire preceding semicircle.'},
    {id:'q_ch7_6',question:'The most common error in turns around a point that can lead to LOC-I is:',options:['Using too shallow a bank angle throughout','Fixating on the reference point while altitude decreases unnoticed, leading to low-altitude uncoordinated turns and potential stall/spin','Flying the turns too slowly (risk of overspeed)','Losing the visual reference point in poor visibility'],correct:1,explanation:'Fixation on the reference point while altitude decreases is the critical error. When altitude is lost and the instructor (or the pilot themselves) notices, the correction typically involves a steeper turn and potentially a pull-up — in an uncoordinated, low-energy situation at low altitude. Multiple fatal accidents have occurred during ground reference instruction. The discipline: check altitude and airspeed every 15-20 seconds, regardless of how well the maneuver appears to be going.'},
    {id:'q_ch7_7',question:'Wind correction angle (WCA) is largest on which portion of a rectangular course?',options:['On the upwind leg (directly into the headwind)','On the crosswind legs — the full wind is perpendicular to the flight path, creating maximum lateral drift','On the downwind leg (directly downwind)','WCA is constant throughout the rectangular course'],correct:1,explanation:'WCA is the angle between aircraft heading and desired ground track. When flying directly upwind or downwind, there is no lateral drift — WCA is zero (aircraft heading equals desired track). On the crosswind legs, the wind is fully perpendicular to the desired track, creating maximum lateral drift and requiring the largest WCA. The pilot must crab into the wind on both crosswind legs, with the crab direction opposite on each leg.'},
    {id:'q_ch7_8',question:'Ground reference maneuvers develop skills that directly transfer to which routine flying task?',options:['IFR approaches in IMC','The traffic pattern — especially wind correction on downwind, base, and final legs','High-altitude cruise navigation','Instrument departure procedures'],correct:1,explanation:'The rectangular course is the traffic pattern. Turns around a point develop the same bank variation skills required for variable-wind traffic patterns. S-turns develop the perpendicular crossing technique used on a precision final approach path. Every ground reference maneuver has a direct traffic pattern or approach equivalent. A student who masters ground reference maneuvers finds the traffic pattern significantly easier because the wind correction instincts are already formed.'},
    {id:'q_ch7_9',question:'During a turns-around-a-point maneuver, which position of the aircraft relative to the reference point requires the SHALLOWEST bank?',options:['When directly downwind of the point (maximum ground speed)','When directly upwind of the point (minimum ground speed, aircraft turning most slowly over the ground)','When exactly perpendicular to the wind (crosswind position)','Bank angle is constant throughout the maneuver'],correct:1,explanation:'Upwind of the point is where ground speed is lowest — the aircraft is fighting the headwind. Because the aircraft sweeps around the reference point most slowly here, it needs less bank to maintain the constant radius. Shallow bank + high AoA correction for altitude holding = the upwind position is where the pilot is often most "behind" the aircraft. Good technique requires anticipating the upcoming steeper bank as the aircraft turns downwind.'},
    {id:'q_ch7_10',question:'Why is altitude discipline especially critical during ground reference maneuvers?',options:['ATC requires constant altitude in the practice area','The maneuvers are performed at 600-1,000 ft AGL — insufficient altitude for stall recovery if the aircraft also enters an uncoordinated stall during a low-altitude correction','Ground reference maneuvers disturb the altimeter due to maneuvering','FAA inspectors monitor altitude compliance via radar'],correct:1,explanation:'The combination of low altitude and the high cognitive load of ground reference maneuvers creates the perfect LOC-I scenario. When altitude decreases unnoticed and is then corrected with an abrupt, possibly uncoordinated turn-and-pull, the aircraft is in slow flight at low altitude in an uncoordinated stall entry. The maneuvers are performed at the same altitude as the traffic pattern precisely because they simulate pattern work — and the same altitude-discipline habits must carry over to the pattern.'},
    {id:'q_ch7_11',question:'An elementary "eight along a road" consists of:',options:['Eight consecutive 360° turns around a road','Two interconnected circles centered on a road, forming a figure-8 pattern with the axis along the road','Four S-turns across a road','A figure-8 path where the aircraft crosses the road four times'],correct:1,explanation:'Eights along a road create a figure-8 with the road as the axis of symmetry — each lobe is a 360° circle centered on a point along the road. The aircraft flies one complete circle around the left point, then transitions to a complete circle around the right point. Wind correction angle and bank angle variation are required throughout. This is more demanding than S-turns or rectangular course because both circles must be equal and the transition must be smooth.'},
    {id:'q_ch7_12',question:'Before beginning any ground reference maneuver, the pilot should:',options:['Advise ATC of the practice area and maneuver type','Clear the area with clearing turns (two 90° or one 180° turn) and confirm no traffic, then select the appropriate altitude and reference','Confirm the maximum bank angle will not exceed 30°','Reduce power to slow speed so the maneuver can be better observed'],correct:1,explanation:'Clearing turns are mandatory before any maneuver in the practice area. A 90°-90° or 180° turn allows the pilot to visually clear the sky in front, to the sides, and below (especially ahead of the previous heading). Ground reference areas are near airports and often share airspace with other training aircraft at similar altitudes. The clearing turn is not bureaucratic procedure — it is the look-before-you-leap habit that prevents mid-air collisions.'},
    {id:'q_ch7_13',question:'When flying a rectangular course in a 15-knot wind from the north, which side of the rectangle has the highest ground speed?',options:['The north leg (into the headwind)','The south leg (with the tailwind) — aircraft + tailwind = maximum ground speed','Both east and west legs (crosswind)','All legs have the same ground speed since airspeed is constant'],correct:1,explanation:'Ground speed = true airspeed + or - wind component. On the south leg (flying south with the north wind behind you), the tailwind directly adds to true airspeed, producing maximum ground speed. This leg requires: (1) steepest bank in the following turn (into the west or east), (2) greatest WCA on the preceding crosswind leg to maintain a straight southward track. Traffic pattern equivalent: the downwind leg (flying parallel to the runway with the wind) is your "south leg" here.'},
    {id:'q_ch7_14',question:'A student continuously exits ground reference maneuvers with altitude below the starting altitude. The most likely cause is:',options:['Density altitude causing the aircraft to climb less efficiently','Fixating on the ground reference and not correcting for gradual altitude loss during the maneuver — a result of attention management failure','Excessive airspeed on the downwind side increasing descent rate','Normal altitude variation from wind effect on the aircraft'],correct:1,explanation:'Gradual altitude loss during ground reference maneuvers is almost always an attention management problem — the student is focused on the reference point and wind correction at the expense of altitude monitoring. The fix is not to prioritize altitude over the reference, but to discipline the scan to include altitude at regular intervals (every 15-20 seconds). The ACS standard for ground reference maneuver altitude is ±100 feet. Consistently losing altitude is a failing standard and a safety concern.'},
    {id:'q_ch7_15',question:'The LOC-I risk specific to ground reference maneuvers (that is not equally present in stall training) is:',options:['Higher bank angles than stall training','The combination of low-altitude maneuvering, attention divided between reference and aircraft, and the tendency to apply abrupt uncoordinated corrections when drifting off track','Engine power management at low altitude','Decreased visibility due to low altitude proximity to terrain'],correct:1,explanation:'Ground reference maneuvers combine the worst elements for LOC-I: (1) low altitude with little margin for recovery, (2) divided attention (reference + aircraft + traffic scan), and (3) the student\'s tendency to make abrupt corrections when drifting. An abrupt bank and pull at low airspeed in an uncoordinated condition = spin entry. Stall training is performed at safe altitude specifically to train recovery. Ground reference maneuvers are where the risks are real and the recovery margin is thin — which is exactly why disciplined technique is non-negotiable.'}
  ]
},
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'a', encoding='utf-8') as f:
    f.write(part4)
print(f"Part 4 written: {len(part4)} chars")
