ch10 = r"""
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
"""

with open('C:/claude code/Airplane Flying Handbook/phase2_buffer.js', 'a', encoding='utf-8') as f:
    f.write(ch10)
print(f"Ch10 written: {len(ch10)} chars")
