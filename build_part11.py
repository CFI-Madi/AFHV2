part11 = """
// ============================================================
// GAME ENGINE
// ============================================================
const RANKS = [
  {name:'Student Pilot',   minXP:0,    icon:'\\U0001f393', color:'#64748B'},
  {name:'Solo Pilot',      minXP:300,  icon:'\\u2708\\ufe0f', color:'#16A34A'},
  {name:'Private Pilot',   minXP:800,  icon:'\\U0001f3c5', color:'#1D4ED8'},
  {name:'Instrument Rated',minXP:1800, icon:'\\U0001f6e9\\ufe0f', color:'#7C3AED'},
  {name:'Commercial Pilot',minXP:3500, icon:'\\U0001f4ba', color:'#EA580C'},
  {name:'ATP Captain',     minXP:6000, icon:'\\U0001f451', color:'#DC2626'}
];

const GameEngine = {
  state: null,
  init() {
    this.state = Storage.load();
    this.updateStreak();
  },
  save() { Storage.save(this.state); },
  addXP(amount, label) {
    this.state.xp += amount;
    this.updateRank();
    this.save();
    this.showXPPopup(amount, label);
  },
  updateRank() {
    let r = 0;
    for (let i = 0; i < RANKS.length; i++) {
      if (this.state.xp >= RANKS[i].minXP) r = i;
    }
    this.state.rank = r;
  },
  getRank() { return RANKS[this.state.rank]; },
  getNextRank() { return RANKS[this.state.rank + 1] || null; },
  markSectionRead(sectionId) {
    if (!this.state.sectionsRead.includes(sectionId)) {
      this.state.sectionsRead.push(sectionId);
      this.addXP(30, '+30 XP');
      this.checkAchievements();
    }
    this.save();
  },
  isSectionRead(sectionId) { return this.state.sectionsRead.includes(sectionId); },
  completeQuiz(moduleId, score, total) {
    const pct = Math.round((score / total) * 100);
    const prev = this.state.quizzesCompleted[moduleId];
    const xpEarned = prev ? Math.max(0, pct - (prev.pct || 0)) : pct;
    this.state.quizzesCompleted[moduleId] = {score, total, pct, date: Date.now()};
    if (xpEarned > 0) this.addXP(Math.round(xpEarned * 1.5), '+' + Math.round(xpEarned * 1.5) + ' XP');
    this.state.practiceCount = (this.state.practiceCount || 0) + 1;
    this.checkAchievements();
    this.save();
    return pct;
  },
  completeCase(caseId, score, total) {
    if (!this.state.casesCompleted.includes(caseId)) {
      this.state.casesCompleted.push(caseId);
      this.addXP(60, '+60 XP');
    }
    this.checkAchievements();
    this.save();
  },
  completeDailyChallenge(questionIndex) {
    const today = new Date().toDateString();
    if (!this.state.dailyChallenges) this.state.dailyChallenges = [];
    const key = today + '_' + questionIndex;
    if (!this.state.dailyChallenges.includes(key)) {
      this.state.dailyChallenges.push(key);
      this.addXP(50, '+50 XP Daily!');
      this.checkAchievements();
    }
    this.save();
  },
  getDailyQuestion() {
    const d = new Date();
    const dayNum = Math.floor(d.getTime() / 86400000);
    return DAILY_QUESTIONS[dayNum % DAILY_QUESTIONS.length];
  },
  isDailyDone() {
    const today = new Date().toDateString();
    if (!this.state.dailyChallenges) return false;
    return this.state.dailyChallenges.some(k => k.startsWith(today));
  },
  updateStreak() {
    const today = new Date().toDateString();
    const yesterday = new Date(Date.now() - 86400000).toDateString();
    if (this.state.lastStudyDate === today) return;
    if (this.state.lastStudyDate === yesterday) {
      this.state.streak = (this.state.streak || 0) + 1;
    } else if (this.state.lastStudyDate !== today) {
      this.state.streak = 1;
    }
    this.state.lastStudyDate = today;
    this.save();
  },
  checkAchievements() {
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
    if (s.sectionsRead.length >= 1) earn('first_lesson');
    if (Object.keys(s.quizzesCompleted).length >= 1) earn('first_quiz');
    if (Object.values(s.quizzesCompleted).some(q => q.pct === 100)) earn('perfect_quiz');
    const chapDone = (ch) => {
      const m = MODULES.find(x => x.id === ch);
      if (!m) return false;
      return m.sections.every(sec => s.sectionsRead.includes(sec.id));
    };
    ['ch2','ch3','ch5','ch6','ch7','ch8','ch9','ch18'].forEach(ch => {
      if (chapDone(ch)) earn(ch + '_complete');
    });
    if (['ch2','ch3','ch5','ch6','ch7','ch8','ch9','ch18'].every(ch => chapDone(ch))) earn('all_tier1');
    if (s.streak >= 3) earn('streak_3');
    if (s.streak >= 7) earn('streak_7');
    if (s.casesCompleted.length >= 1) earn('first_case');
    if (s.casesCompleted.length >= 8) earn('all_cases');
    if (s.xp >= 500) earn('xp_500');
    if (s.xp >= 1000) earn('xp_1000');
    if (s.xp >= 2500) earn('xp_2500');
    const dailyCount = (s.dailyChallenges || []).length;
    if (dailyCount >= 7) earn('daily_7');
    if (s.practiceCount >= 10) earn('practice_10');
    const ch9q = s.quizzesCompleted['ch9'];
    if (ch9q && ch9q.pct >= 80) earn('quiz_all_ch9');
    const ch2sections = (MODULES.find(m => m.id==='ch2') || {sections:[]}).sections;
    if (ch2sections.every(sec => s.sectionsRead.includes(sec.id))) earn('preflight_master');
    const ch18sections = (MODULES.find(m => m.id==='ch18') || {sections:[]}).sections;
    if (ch18sections.every(sec => s.sectionsRead.includes(sec.id))) earn('emergency_trained');
    this.save();
  },
  showXPPopup(amount, label) {
    const el = document.createElement('div');
    el.className = 'xp-popup';
    el.textContent = label || ('+' + amount + ' XP');
    el.style.cssText = 'left:50%;top:60%;transform:translateX(-50%)';
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 1600);
  },
  showAchievementPopup(id) {
    const ach = ACHIEVEMENTS.find(a => a.id === id);
    if (!ach) return;
    const el = document.createElement('div');
    el.style.cssText = 'position:fixed;bottom:100px;left:50%;transform:translateX(-50%);z-index:1000;background:white;border:2px solid #F59E0B;border-radius:16px;padding:14px 20px;display:flex;align-items:center;gap:12px;box-shadow:0 8px 30px rgba(0,0,0,.15);font-family:Nunito,sans-serif;max-width:300px;animation:resultReveal .4s cubic-bezier(.34,1.56,.64,1)';
    el.innerHTML = '<span style="font-size:28px">' + ach.icon + '</span><div><div style="font-weight:800;color:#0C1B33;font-size:14px">Achievement Unlocked!</div><div style="font-weight:700;color:#F59E0B;font-size:13px">' + ach.title + '</div><div style="font-size:12px;color:#64748B">' + ach.desc + '</div></div>';
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 3000);
  },
  getModuleProgress(moduleId) {
    const m = MODULES.find(x => x.id === moduleId);
    if (!m) return {sectionsRead:0, totalSections:0, quizPct:null};
    const sr = m.sections.filter(s => this.state.sectionsRead.includes(s.id)).length;
    const qz = this.state.quizzesCompleted[moduleId];
    return {sectionsRead: sr, totalSections: m.sections.length, quizPct: qz ? qz.pct : null};
  }
};
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'a', encoding='utf-8') as f:
    f.write(part11)
print(f"Part 11 written: {len(part11)} chars")
