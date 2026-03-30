ach2 = r"""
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
"""

with open('C:/claude code/Airplane Flying Handbook/phase2_buffer.js', 'a', encoding='utf-8') as f:
    f.write(ach2)
print(f"Phase 2 achievements written: {len(ach2)} chars")
