part10 = """
// ============================================================
// ACHIEVEMENTS
// ============================================================
const ACHIEVEMENTS = [
  {id:'first_lesson', title:'First Flight', desc:'Complete your first lesson section', icon:'\U0001f393', xp:25},
  {id:'first_quiz', title:'Written Test Rookie', desc:'Complete your first quiz', icon:'\u270f\ufe0f', xp:25},
  {id:'perfect_quiz', title:'Ace Pilot', desc:'Score 100% on any quiz', icon:'\u2b50', xp:75},
  {id:'ch2_complete', title:'Preflight Pro', desc:'Complete all of Chapter 2 — Ground Operations', icon:'\U0001f527', xp:50},
  {id:'ch3_complete', title:'Stick & Rudder', desc:'Complete all of Chapter 3 — Basic Flight Maneuvers', icon:'\u2708\ufe0f', xp:50},
  {id:'ch5_complete', title:'Stall Buster', desc:'Complete all of Chapter 5 — Upset Prevention & Recovery', icon:'\u26a0\ufe0f', xp:50},
  {id:'ch6_complete', title:'Departure Master', desc:'Complete all of Chapter 6 — Takeoffs & Climbs', icon:'\U0001f4c8', xp:50},
  {id:'ch7_complete', title:'Ground Track Artist', desc:'Complete all of Chapter 7 — Ground Reference Maneuvers', icon:'\U0001f4cd', xp:50},
  {id:'ch8_complete', title:'Pattern Perfect', desc:'Complete all of Chapter 8 — Airport Traffic Patterns', icon:'\U0001f3c1', xp:50},
  {id:'ch9_complete', title:'Greased It', desc:'Complete all of Chapter 9 — Approaches & Landings', icon:'\U0001f6ec', xp:75},
  {id:'ch18_complete', title:'Emergency Ready', desc:'Complete all of Chapter 18 — Emergency Procedures', icon:'\U0001f6a8', xp:75},
  {id:'all_tier1', title:'Tier 1 Complete', desc:'Finish all Tier 1 chapters (2,3,5,6,7,8,9,18)', icon:'\U0001f3c6', xp:200},
  {id:'streak_3', title:'3-Day Streak', desc:'Study 3 days in a row', icon:'\U0001f525', xp:30},
  {id:'streak_7', title:'Weekly Warrior', desc:'Study 7 days in a row', icon:'\U0001f31f', xp:100},
  {id:'first_case', title:'Safety Officer', desc:'Complete your first NTSB case study', icon:'\U0001f4d6', xp:30},
  {id:'all_cases', title:'Accident Analyst', desc:'Complete all 8 NTSB case studies', icon:'\U0001f4ca', xp:150},
  {id:'xp_500', title:'Solo Ready', desc:'Earn 500 XP total', icon:'\U0001f31e', xp:0},
  {id:'xp_1000', title:'Cross-Country Qualified', desc:'Earn 1,000 XP total', icon:'\U0001f5fa\ufe0f', xp:0},
  {id:'xp_2500', title:'Checkride Prep', desc:'Earn 2,500 XP total', icon:'\U0001f4dd', xp:0},
  {id:'daily_7', title:'Daily Challenger', desc:'Complete 7 daily challenges', icon:'\U0001f4c5', xp:50},
  {id:'practice_10', title:'Simulator Hours', desc:'Complete 10 practice quiz sets', icon:'\U0001f9e0', xp:50},
  {id:'quiz_all_ch9', title:'Landing Guru', desc:'Score 80%+ on Chapter 9 quiz (25 questions)', icon:'\U0001f3af', xp:100},
  {id:'no_wrong_3', title:'Clean Sheet', desc:'Answer 3 quiz questions in a row correctly', icon:'\u2705', xp:20},
  {id:'preflight_master', title:'Before First Flight', desc:'Read all 3 sections of Chapter 2', icon:'\U0001f9f9', xp:30},
  {id:'emergency_trained', title:'Expect the Unexpected', desc:'Read all 3 sections of Chapter 18', icon:'\U0001f692', xp:30}
];

// ============================================================
// STORAGE
// ============================================================
const Storage = {
  KEY: 'charlotte_flight_v1',
  defaultState() {
    return {
      xp: 0,
      rank: 0,
      streak: 0,
      lastStudyDate: null,
      sectionsRead: [],
      quizzesCompleted: {},
      casesCompleted: [],
      dailyChallenges: [],
      achievements: [],
      practiceCount: 0,
      correctStreak: 0
    };
  },
  load() {
    try {
      const raw = localStorage.getItem(this.KEY);
      if (!raw) return this.defaultState();
      return Object.assign(this.defaultState(), JSON.parse(raw));
    } catch(e) { return this.defaultState(); }
  },
  save(state) {
    try { localStorage.setItem(this.KEY, JSON.stringify(state)); } catch(e) {}
  }
};
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'a', encoding='utf-8') as f:
    f.write(part10)
print(f"Part 10 written: {len(part10)} chars")
