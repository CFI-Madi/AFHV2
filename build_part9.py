part9a = """
// ============================================================
// DAILY CHALLENGE QUESTIONS
// ============================================================
const DAILY_QUESTIONS = [
  {q:'What is the standard traffic pattern altitude for piston aircraft?',a:'1,000 ft AGL',o:['500 ft AGL','800 ft AGL','1,000 ft AGL','1,500 ft AGL'],c:2},
  {q:'Vx gives you the best angle of climb. What does that maximize?',a:'Altitude gain per unit of horizontal distance',o:['Time in air per unit of fuel','Altitude gain per unit of time','Altitude gain per unit of horizontal distance','Altitude at a given airspeed'],c:2},
  {q:'The PA-28-140 best glide speed is approximately:',a:'73 KIAS',o:['55 KIAS','65 KIAS','73 KIAS','85 KIAS'],c:2},
  {q:'Carburetor icing is most likely with temperatures between 20°F and 70°F and:',a:'High relative humidity',o:['Low humidity','High altitude only','Strong tailwinds','Low relative humidity'],c:0},
  {q:'FAR 91.151 requires day VFR flights to carry fuel to destination plus:',a:'30 minutes at normal cruise',o:['15 minutes','30 minutes at normal cruise','45 minutes','1 hour'],c:1},
  {q:'The CTAF at KJQF is:',a:'122.8 MHz',o:['118.3 MHz','121.5 MHz','122.8 MHz','123.0 MHz'],c:2},
  {q:'A forward slip is used primarily to:',a:'Increase descent rate without increasing airspeed',o:['Correct for crosswind on approach','Increase descent rate without increasing airspeed','Increase airspeed on final','Reduce crosswind component calculation'],c:1},
  {q:'Squawk 7700 indicates:',a:'General emergency',o:['VFR flight','Hijacking','Lost communications','General emergency'],c:3},
  {q:'In a coordinated turn at 60° bank, load factor is:',a:'2.0 G',o:['1.4 G','1.7 G','2.0 G','2.5 G'],c:2},
  {q:'The stall speed in a 60° bank turn is how much higher than wings-level Vso?',a:'41% higher (×1.41)',o:['10% higher','20% higher','41% higher (×1.41)','Double (×2)'],c:2},
  {q:'Best angle of climb (Vx) is used primarily when:',a:'Clearing obstacles after takeoff',o:['Cruise climb for efficiency','Clearing obstacles after takeoff','Soft-field takeoff roll','Maximizing range'],c:1},
  {q:'The three axes of flight and their associated motions are:',a:'Lateral→pitch, Longitudinal→roll, Vertical→yaw',o:['Lateral→roll, Longitudinal→pitch, Vertical→yaw','Lateral→pitch, Longitudinal→roll, Vertical→yaw','Vertical→pitch, Lateral→yaw, Longitudinal→roll','Longitudinal→yaw, Lateral→pitch, Vertical→roll'],c:1},
  {q:'What checklist item is specifically for preventing a PA-28-140 engine failure from a loose primer?',a:'Verify primer IN and LOCKED',o:['Mixture RICH before descent','Verify primer IN and LOCKED','Fuel selector to LEFT tank only','Carb heat ON during taxi'],c:1},
  {q:'Ground reference maneuvers are typically flown at:',a:'600–1,000 ft AGL',o:['200–400 ft AGL','600–1,000 ft AGL','1,500–2,000 ft AGL','3,000 ft AGL and above'],c:1},
  {q:'A teardrop entry to a holding pattern is used when:',a:'Arriving at the fix from the non-entry side',o:['Wind is directly on the nose','Arriving at the fix from the non-entry side','Holding at a VOR at low altitude','ATC specifies teardrop entry explicitly'],c:1},
  {q:'The demonstrated crosswind component for the PA-28-140 is approximately:',a:'17 knots',o:['10 knots','13 knots','17 knots','22 knots'],c:2},
  {q:'A stabilized approach requires all criteria met by:',a:'500 ft AGL (VFR)',o:['1,000 ft AGL','800 ft AGL','500 ft AGL (VFR)','200 ft AGL'],c:2},
  {q:'The PARE recovery mnemonic for spins stands for:',a:'Power, Ailerons, Rudder, Elevator',o:['Power, Ailerons, Rudder, Elevator','Pitch, Attitude, Roll, Exit','Power, Attitude, Recover, Exit','Push, Aileron, Recover, Evaluate'],c:0},
  {q:'Density altitude equals pressure altitude corrected for:',a:'Non-standard temperature',o:['Wind speed','Non-standard temperature','Magnetic variation','Humidity only'],c:1},
  {q:'During a soft-field takeoff, the initial technique is to:',a:'Rotate early to get the nose gear off the soft surface ASAP',o:['Use maximum brakes before rotation','Rotate early to get the nose gear off the soft surface ASAP','Hold the aircraft on the ground until Vy','Apply full back pressure before advancing throttle'],c:1},
  {q:'What is the primary purpose of the pre-takeoff runup?',a:'Verify engine and systems are operating correctly before committing to flight',o:['Heat the oil to operating temperature','Verify engine and systems are operating correctly before committing to flight','Clear the engine of any water contamination','Required by FAR 91 before every flight'],c:1},
  {q:'Wingtip vortices from a large aircraft generally drift:',a:'Outward from the flight path and sink at 300–500 fpm',o:['Upward and inward toward the aircraft','Outward from the flight path and sink at 300–500 fpm','Remain stationary in calm wind','Rise above the aircraft in all conditions'],c:1},
  {q:'METAR cloud coverage "BKN" means:',a:'Broken — 5/8 to 7/8 sky covered',o:['Few — 1/8 to 2/8','Scattered — 3/8 to 4/8','Broken — 5/8 to 7/8 sky covered','Overcast — 8/8'],c:2},
  {q:'For the private pilot, the ACS standard for a power-off 180° accuracy landing is touchdown within:',a:'200 feet of the specified point',o:['100 feet','200 feet of the specified point','400 feet','The first third of the runway only'],c:1},
  {q:'The "impossible turn" refers to:',a:'Attempting to return to the runway after low-altitude engine failure — the turn almost always results in a fatal stall/spin',o:['A 270° pattern entry at non-towered airports','The turn from base to final in strong crosswinds','Attempting to return to the runway after low-altitude engine failure — the turn almost always results in a fatal stall/spin','A 360° turn in the pattern to create spacing'],c:2}
];
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'a', encoding='utf-8') as f:
    f.write(part9a)
print(f"Part 9a written: {len(part9a)} chars")
