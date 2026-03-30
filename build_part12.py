part12 = """
// ============================================================
// ROUTER
// ============================================================
const Router = {
  current: 'dashboard',
  params: {},
  navigate(screen, params) {
    document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    const el = document.getElementById('screen-' + screen);
    if (el) el.classList.add('active');
    const nb = document.getElementById('nav-' + screen);
    if (nb) nb.classList.add('active');
    // For nested screens, highlight parent nav
    if (screen === 'lesson' || screen === 'quiz') {
      const nb2 = document.getElementById('nav-learn');
      if (nb2) nb2.classList.add('active');
    }
    if (screen === 'case_detail') {
      const nb2 = document.getElementById('nav-cases');
      if (nb2) nb2.classList.add('active');
    }
    this.current = screen;
    this.params = params || {};
    Screens.render(screen, this.params);
    window.scrollTo(0, 0);
  }
};

// ============================================================
// SCREENS
// ============================================================
const Screens = {
  render(screen, params) {
    const fn = this[screen];
    if (fn) fn.call(this, params);
  },

  // ── DASHBOARD ─────────────────────────────────────────────
  dashboard() {
    const s = GameEngine.state;
    const rank = GameEngine.getRank();
    const nextRank = GameEngine.getNextRank();
    const xpForNext = nextRank ? nextRank.minXP - rank.minXP : 1;
    const xpInTier = s.xp - rank.minXP;
    const xpPct = nextRank ? Math.min(100, Math.round((xpInTier / (nextRank.minXP - rank.minXP)) * 100)) : 100;
    const dq = GameEngine.getDailyQuestion();
    const dailyDone = GameEngine.isDailyDone();
    const totalSections = MODULES.reduce((a, m) => a + m.sections.length, 0);
    const totalQuizzes = MODULES.length;
    const readPct = Math.round((s.sectionsRead.length / totalSections) * 100);
    const quizDone = Object.keys(s.quizzesCompleted).length;

    document.getElementById('dashboard-content').innerHTML = `
<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:24px">
  <div>
    <div style="font-size:13px;color:#64748B;font-family:Nunito,sans-serif;font-weight:700">CHARLOTTE FLIGHT ACADEMY</div>
    <h1 style="font-size:26px;font-weight:900;color:#0C1B33;margin:2px 0">Good ${new Date().getHours() < 12 ? 'morning' : new Date().getHours() < 17 ? 'afternoon' : 'evening'}, Pilot</h1>
    <div style="display:flex;align-items:center;gap:8px;margin-top:4px">
      <span style="font-size:20px">${rank.icon}</span>
      <span style="font-family:Nunito,sans-serif;font-weight:800;color:${rank.color};font-size:14px">${rank.name}</span>
      ${s.streak > 0 ? `<span style="background:#FEF3C7;color:#92400E;font-family:Nunito,sans-serif;font-weight:800;font-size:12px;padding:2px 8px;border-radius:20px">&#128293; ${s.streak}-day streak</span>` : ''}
    </div>
  </div>
  <div style="text-align:right">
    <div style="font-size:28px;font-weight:900;font-family:Space Mono,monospace;color:#F59E0B">${s.xp}</div>
    <div style="font-size:11px;color:#94A3B8;font-family:Nunito,sans-serif;font-weight:700">TOTAL XP</div>
  </div>
</div>

${nextRank ? `<div class="card" style="padding:16px;margin-bottom:20px">
  <div style="display:flex;justify-content:space-between;margin-bottom:8px">
    <span style="font-family:Nunito,sans-serif;font-weight:700;font-size:13px;color:#64748B">Progress to ${nextRank.name}</span>
    <span style="font-family:Space Mono,monospace;font-size:12px;color:#F59E0B;font-weight:700">${xpPct}%</span>
  </div>
  <div class="xp-bar-track" style="height:10px"><div class="xp-bar-fill" style="width:${xpPct}%;height:10px"></div></div>
  <div style="font-size:12px;color:#94A3B8;margin-top:6px;font-family:Nunito,sans-serif">${nextRank.minXP - s.xp} XP to ${nextRank.name}</div>
</div>` : `<div class="card" style="padding:16px;margin-bottom:20px;background:linear-gradient(135deg,#DC2626,#B91C1C)"><div style="color:white;font-family:Nunito,sans-serif;font-weight:900;font-size:16px">&#127873; ATP Captain — Maximum Rank!</div></div>`}

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:20px">
  <div class="card" style="padding:16px;text-align:center">
    <div style="font-size:28px;font-weight:900;font-family:Space Mono,monospace;color:#1D4ED8">${readPct}%</div>
    <div style="font-size:12px;color:#64748B;font-family:Nunito,sans-serif;font-weight:700">Lessons Read</div>
    <div style="font-size:11px;color:#94A3B8;font-family:Nunito,sans-serif">${s.sectionsRead.length}/${totalSections} sections</div>
  </div>
  <div class="card" style="padding:16px;text-align:center">
    <div style="font-size:28px;font-weight:900;font-family:Space Mono,monospace;color:#16A34A">${quizDone}</div>
    <div style="font-size:12px;color:#64748B;font-family:Nunito,sans-serif;font-weight:700">Quizzes Done</div>
    <div style="font-size:11px;color:#94A3B8;font-family:Nunito,sans-serif">${totalQuizzes} total chapters</div>
  </div>
</div>

<div class="card card-hover" style="padding:18px;margin-bottom:20px;background:${dailyDone ? '#F0FDF4' : 'linear-gradient(135deg,#1D4ED8,#1E40AF)'}" onclick="${dailyDone ? '' : 'Screens.showDailyChallenge()'}">
  ${dailyDone ? `
    <div style="display:flex;align-items:center;gap:12px">
      <span style="font-size:32px">&#9989;</span>
      <div>
        <div style="font-family:Nunito,sans-serif;font-weight:800;color:#065F46;font-size:15px">Daily Challenge Complete!</div>
        <div style="font-size:13px;color:#16A34A">Come back tomorrow for a new question</div>
      </div>
    </div>
  ` : `
    <div style="display:flex;align-items:center;gap:12px">
      <span style="font-size:32px">&#9997;&#65039;</span>
      <div>
        <div style="font-family:Nunito,sans-serif;font-weight:800;color:white;font-size:15px">Daily Challenge</div>
        <div style="font-size:13px;color:#BFDBFE">Tap to answer today's question — earn 50 XP</div>
      </div>
    </div>
  `}
</div>

<h2 style="font-size:16px;font-weight:900;color:#0C1B33;margin-bottom:12px;font-family:Nunito,sans-serif">Continue Learning</h2>
<div style="display:flex;flex-direction:column;gap:10px">
  ${MODULES.slice(0,4).map(m => {
    const prog = GameEngine.getModuleProgress(m.id);
    const pct = prog.totalSections > 0 ? Math.round((prog.sectionsRead / prog.totalSections) * 100) : 0;
    return `<div class="card card-hover" style="padding:14px 16px;display:flex;align-items:center;gap:14px" onclick="Router.navigate('lesson',{moduleId:'${m.id}',sectionIndex:0})">
      <div style="width:44px;height:44px;border-radius:14px;background:${m.bgColor};display:flex;align-items:center;justify-content:center;font-size:22px;flex-shrink:0">${m.icon}</div>
      <div style="flex:1;min-width:0">
        <div style="font-family:Nunito,sans-serif;font-weight:800;font-size:14px;color:#0C1B33">${m.title}</div>
        <div style="font-size:12px;color:#64748B">${m.faaRef} · ${m.estimatedMin} min</div>
        <div class="xp-bar-track" style="height:5px;margin-top:6px"><div class="xp-bar-fill" style="width:${pct}%;height:5px"></div></div>
      </div>
      <div style="font-family:Space Mono,monospace;font-size:12px;color:#94A3B8">${pct}%</div>
    </div>`;
  }).join('')}
</div>`;
  },

  showDailyChallenge() {
    const dq = GameEngine.getDailyQuestion();
    const dayIndex = Math.floor(Date.now() / 86400000) % DAILY_QUESTIONS.length;
    let answered = false;
    const overlay = document.createElement('div');
    overlay.style.cssText = 'position:fixed;inset:0;background:rgba(0,0,0,.5);z-index:200;display:flex;align-items:center;justify-content:center;padding:20px';
    overlay.innerHTML = `<div style="background:white;border-radius:24px;padding:24px;max-width:400px;width:100%">
      <div style="font-family:Nunito,sans-serif;font-weight:900;font-size:18px;color:#0C1B33;margin-bottom:6px">Daily Challenge</div>
      <div style="font-size:15px;color:#334155;margin-bottom:20px;line-height:1.5">${dq.q}</div>
      <div id="dc-options">${dq.o.map((opt,i) => `<button class="quiz-option" onclick="Screens.answerDaily(${i},${dq.c},${dayIndex},this.closest('[style*=fixed]'))" style="font-size:14px"><span class="quiz-option-letter">${'ABCD'[i]}</span>${opt}</button>`).join('')}</div>
      <button onclick="this.closest('[style*=fixed]').remove()" style="width:100%;padding:12px;border:none;border-radius:12px;background:#F1F5F9;color:#64748B;font-family:Nunito,sans-serif;font-weight:800;font-size:14px;cursor:pointer;margin-top:8px">Close</button>
    </div>`;
    document.body.appendChild(overlay);
  },

  answerDaily(selected, correct, dayIndex, overlay) {
    const btns = overlay.querySelectorAll('.quiz-option');
    btns.forEach((b, i) => {
      b.classList.add('disabled');
      if (i === correct) b.classList.add('correct');
      else if (i === selected) b.classList.add('wrong');
    });
    if (selected === correct) GameEngine.completeDailyChallenge(dayIndex);
    setTimeout(() => { overlay.remove(); Screens.render('dashboard'); }, 1800);
  },

  // ── LEARN ──────────────────────────────────────────────────
  learn() {
    const acts = {};
    MODULES.forEach(m => { if (!acts[m.act]) acts[m.act] = []; acts[m.act].push(m); });
    const actLabels = {1:'Tier 1 — Private Pilot Core', 2:'Tier 2 — Extended Syllabus', 3:'Tier 3 — Advanced / Transition'};
    let html = '<h1 style="font-size:24px;font-weight:900;color:#0C1B33;margin-bottom:4px;font-family:Nunito,sans-serif">Lessons</h1><p style="color:#64748B;font-size:14px;margin-bottom:20px">FAA-H-8083-3C · PA-28-140 · Part 61</p>';
    Object.keys(acts).sort().forEach(act => {
      html += `<div style="font-family:Nunito,sans-serif;font-weight:900;font-size:11px;color:#94A3B8;letter-spacing:1px;margin-bottom:12px;text-transform:uppercase">${actLabels[act] || 'Act '+act}</div>`;
      html += '<div style="display:flex;flex-direction:column;gap:10px;margin-bottom:24px">';
      acts[act].forEach(m => {
        const prog = GameEngine.getModuleProgress(m.id);
        const pct = prog.totalSections > 0 ? Math.round((prog.sectionsRead / prog.totalSections) * 100) : 0;
        const qz = GameEngine.state.quizzesCompleted[m.id];
        html += `<div class="card card-hover" style="padding:16px;display:flex;align-items:center;gap:14px" onclick="Router.navigate('lesson',{moduleId:'${m.id}',sectionIndex:0})">
          <div style="width:52px;height:52px;border-radius:16px;background:${m.bgColor};display:flex;align-items:center;justify-content:center;font-size:26px;flex-shrink:0">${m.icon}</div>
          <div style="flex:1;min-width:0">
            <div style="font-family:Nunito,sans-serif;font-weight:800;font-size:15px;color:#0C1B33">${m.title}</div>
            <div style="font-size:12px;color:#64748B;margin-bottom:6px">${m.subtitle}</div>
            <div style="display:flex;align-items:center;gap:8px">
              <div class="xp-bar-track" style="flex:1;height:6px"><div class="xp-bar-fill" style="width:${pct}%;height:6px"></div></div>
              <span style="font-size:11px;font-family:Space Mono,monospace;color:#94A3B8">${pct}%</span>
              ${qz ? `<span style="background:#D1FAE5;color:#065F46;font-family:Nunito,sans-serif;font-weight:800;font-size:11px;padding:2px 7px;border-radius:20px">${qz.pct}%</span>` : ''}
            </div>
          </div>
          <div style="font-size:11px;color:#94A3B8;font-family:Nunito,sans-serif;text-align:right;flex-shrink:0">${m.estimatedMin}min<br><span style="color:#F59E0B;font-weight:700">+${m.xpReward}XP</span></div>
        </div>`;
      });
      html += '</div>';
    });
    document.getElementById('learn-content').innerHTML = html;
  },

  // ── LESSON ─────────────────────────────────────────────────
  lesson(params) {
    const m = MODULES.find(x => x.id === params.moduleId);
    if (!m) { Router.navigate('learn'); return; }
    const sIdx = params.sectionIndex || 0;
    const sec = m.sections[sIdx];
    if (!sec) { Router.navigate('learn'); return; }
    const isRead = GameEngine.isSectionRead(sec.id);
    if (!isRead) GameEngine.markSectionRead(sec.id);
    const isLast = sIdx === m.sections.length - 1;
    document.getElementById('lesson-content').innerHTML = `
<div style="display:flex;align-items:center;gap:10px;margin-bottom:16px">
  <button onclick="Router.navigate('learn')" style="background:#F1F5F9;border:none;border-radius:12px;padding:8px 14px;font-family:Nunito,sans-serif;font-weight:800;font-size:13px;color:#64748B;cursor:pointer">&#8592; Back</button>
  <div style="flex:1">
    <div style="font-size:11px;color:#94A3B8;font-family:Nunito,sans-serif;font-weight:700">${m.title.toUpperCase()}</div>
    <div style="font-size:14px;font-weight:800;color:#0C1B33;font-family:Nunito,sans-serif">${sec.title}</div>
  </div>
  <div style="width:32px;height:32px;border-radius:50%;background:${m.bgColor};display:flex;align-items:center;justify-content:center;font-size:16px">${m.icon}</div>
</div>
<div style="display:flex;gap:6px;margin-bottom:20px;overflow-x:auto;padding-bottom:4px">
  ${m.sections.map((s,i) => `<button onclick="Router.navigate('lesson',{moduleId:'${m.id}',sectionIndex:${i}})" style="flex-shrink:0;padding:6px 14px;border-radius:20px;border:2px solid ${i===sIdx ? m.color : '#E2E8F0'};background:${i===sIdx ? m.bgColor : 'white'};color:${i===sIdx ? m.color : '#94A3B8'};font-family:Nunito,sans-serif;font-weight:700;font-size:13px;cursor:pointer">${i+1}${GameEngine.isSectionRead(s.id) ? ' ✓' : ''}</button>`).join('')}
</div>
${sec.content}
<div style="display:flex;gap:10px;margin-top:24px">
  ${sIdx > 0 ? `<button onclick="Router.navigate('lesson',{moduleId:'${m.id}',sectionIndex:${sIdx-1}})" style="flex:1;padding:14px;border:2px solid #E2E8F0;border-radius:16px;font-family:Nunito,sans-serif;font-weight:800;font-size:14px;color:#64748B;background:white;cursor:pointer">&#8592; Previous</button>` : '<div style="flex:1"></div>'}
  ${isLast ? `<button onclick="Router.navigate('quiz',{moduleId:'${m.id}'})" style="flex:2;padding:14px;border:none;border-radius:16px;background:${m.color};color:white;font-family:Nunito,sans-serif;font-weight:800;font-size:14px;cursor:pointer">Take Quiz &#128221;</button>` : `<button onclick="Router.navigate('lesson',{moduleId:'${m.id}',sectionIndex:${sIdx+1}})" style="flex:2;padding:14px;border:none;border-radius:16px;background:${m.color};color:white;font-family:Nunito,sans-serif;font-weight:800;font-size:14px;cursor:pointer">Next Section &#8594;</button>`}
</div>`;
  },

  // ── QUIZ ───────────────────────────────────────────────────
  quiz(params) {
    const m = MODULES.find(x => x.id === params.moduleId);
    if (!m) { Router.navigate('learn'); return; }
    // Shuffle quiz questions for each session
    const questions = [...m.quiz].sort(() => Math.random() - 0.5);
    let qi = 0, score = 0, answered = false;
    const renderQ = () => {
      answered = false;
      const q = questions[qi];
      document.getElementById('quiz-content').innerHTML = `
<div style="display:flex;align-items:center;gap:10px;margin-bottom:16px">
  <button onclick="Router.navigate('lesson',{moduleId:'${m.id}',sectionIndex:0})" style="background:#F1F5F9;border:none;border-radius:12px;padding:8px 14px;font-family:Nunito,sans-serif;font-weight:800;font-size:13px;color:#64748B;cursor:pointer">&#8592; Back</button>
  <div style="flex:1;text-align:center;font-family:Nunito,sans-serif;font-weight:800;font-size:13px;color:#64748B">${m.title} Quiz</div>
  <div style="font-family:Space Mono,monospace;font-size:12px;color:#94A3B8">${qi+1}/${questions.length}</div>
</div>
<div style="background:#F1F5F9;border-radius:8px;height:6px;margin-bottom:20px"><div style="background:${m.color};border-radius:8px;height:6px;width:${Math.round((qi/questions.length)*100)}%;transition:width .3s"></div></div>
<div style="font-family:Nunito,sans-serif;font-size:17px;font-weight:800;color:#0C1B33;line-height:1.4;margin-bottom:20px">${q.question}</div>
<div id="options-wrap">${q.options.map((opt,i) => `<button class="quiz-option" id="opt${i}" onclick="Screens._answerQuiz(${i},${q.correct},'${m.id}',${qi},'${q.explanation.replace(/'/g,"\\'")}',${questions.length})"><span class="quiz-option-letter">${'ABCD'[i]}</span>${opt}</button>`).join('')}</div>
<div id="quiz-feedback" style="min-height:60px"></div>`;
    };
    this._answerQuiz = (sel, correct, mid, qiNow, explanation, total) => {
      if (answered) return;
      answered = true;
      if (sel === correct) score++;
      const btns = document.querySelectorAll('.quiz-option');
      btns.forEach((b, i) => {
        b.classList.add('disabled');
        if (i === correct) b.classList.add('correct');
        else if (i === sel) b.classList.add('wrong');
      });
      document.getElementById('quiz-feedback').innerHTML = `<div style="background:${sel===correct?'#D1FAE5':'#FFE4E6'};border-radius:12px;padding:14px;margin-top:12px"><div style="font-family:Nunito,sans-serif;font-weight:800;color:${sel===correct?'#065F46':'#9F1239'};margin-bottom:4px">${sel===correct?'Correct! ✓':'Incorrect ✗'}</div><div style="font-size:13px;color:#334155;line-height:1.5">${explanation}</div><button onclick="Screens._nextQuiz(${mid ? "'"+mid+"'" : 'null'},${qiNow+1},${total})" style="margin-top:10px;padding:10px 20px;border:none;border-radius:12px;background:#0C1B33;color:white;font-family:Nunito,sans-serif;font-weight:800;font-size:14px;cursor:pointer">${qiNow+1>=total?'See Results':'Next Question &#8594;'}</button></div>`;
    };
    this._nextQuiz = (mid, nextQi, total) => {
      if (nextQi >= total) {
        const pct = GameEngine.completeQuiz(mid, score, total);
        document.getElementById('quiz-content').innerHTML = `
<div style="text-align:center;padding:20px">
  <div class="result-icon" style="font-size:72px;margin-bottom:16px">${score/total>=0.8?'🏆':score/total>=0.6?'👍':'📚'}</div>
  <div style="font-family:Nunito,sans-serif;font-size:32px;font-weight:900;color:#0C1B33">${pct}%</div>
  <div style="font-family:Nunito,sans-serif;font-size:18px;font-weight:700;color:#64748B;margin-bottom:8px">${score}/${total} correct</div>
  <div style="color:#64748B;font-size:14px;margin-bottom:24px">${pct>=80?'Excellent work — you know this material!':pct>=60?'Good effort — review missed questions and try again.':'Keep studying — re-read the lessons and retry.'}</div>
  <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap">
    <button onclick="Router.navigate('learn')" style="padding:14px 24px;border:2px solid #E2E8F0;border-radius:16px;font-family:Nunito,sans-serif;font-weight:800;font-size:14px;color:#64748B;background:white;cursor:pointer">Back to Lessons</button>
    <button onclick="Router.navigate('quiz',{moduleId:'${mid}'})" style="padding:14px 24px;border:none;border-radius:16px;background:#1D4ED8;color:white;font-family:Nunito,sans-serif;font-weight:800;font-size:14px;cursor:pointer">Retry Quiz ↺</button>
  </div>
</div>`;
        return;
      }
      qi = nextQi;
      renderQ();
    };
    renderQ();
  },

  // ── PRACTICE ───────────────────────────────────────────────
  practice() {
    const allQ = MODULES.flatMap(m => m.quiz.map(q => ({...q, moduleTitle: m.title, moduleColor: m.color})));
    const shuffled = [...allQ].sort(() => Math.random() - 0.5).slice(0, 20);
    let qi = 0, score = 0, answered = false;
    const renderP = () => {
      answered = false;
      const q = shuffled[qi];
      document.getElementById('practice-content').innerHTML = `
<h1 style="font-size:22px;font-weight:900;color:#0C1B33;margin-bottom:4px;font-family:Nunito,sans-serif">&#9992;&#65039; Practice Mode</h1>
<p style="color:#64748B;font-size:13px;margin-bottom:16px">Random questions from all chapters</p>
<div style="background:#F1F5F9;border-radius:8px;height:6px;margin-bottom:16px"><div style="background:#1D4ED8;border-radius:8px;height:6px;width:${Math.round((qi/shuffled.length)*100)}%"></div></div>
<div style="display:flex;justify-content:space-between;margin-bottom:12px">
  <span style="font-size:12px;color:#94A3B8;background:${q.moduleColor}20;padding:3px 10px;border-radius:20px;font-family:Nunito,sans-serif;font-weight:700">${q.moduleTitle}</span>
  <span style="font-size:12px;color:#94A3B8;font-family:Space Mono,monospace">${qi+1}/${shuffled.length}</span>
</div>
<div style="font-family:Nunito,sans-serif;font-size:17px;font-weight:800;color:#0C1B33;line-height:1.4;margin-bottom:20px">${q.question}</div>
<div>${q.options.map((opt,i) => `<button class="quiz-option" onclick="Screens._answerPractice(${i},${q.correct},'${q.explanation.replace(/'/g,"\\'")}',${shuffled.length})" style="font-size:14px"><span class="quiz-option-letter">${'ABCD'[i]}</span>${opt}</button>`).join('')}</div>
<div id="prac-feedback" style="min-height:40px"></div>`;
    };
    this._answerPractice = (sel, correct, explanation, total) => {
      if (answered) return;
      answered = true;
      if (sel === correct) score++;
      document.querySelectorAll('.quiz-option').forEach((b,i) => {
        b.classList.add('disabled');
        if (i === correct) b.classList.add('correct');
        else if (i === sel) b.classList.add('wrong');
      });
      document.getElementById('prac-feedback').innerHTML = `<div style="background:${sel===correct?'#D1FAE5':'#FFE4E6'};border-radius:12px;padding:12px;margin-top:10px"><div style="font-size:13px;color:#334155;line-height:1.5">${explanation}</div><button onclick="Screens._nextPractice(${qi+1},${total})" style="margin-top:8px;padding:10px 20px;border:none;border-radius:12px;background:#0C1B33;color:white;font-family:Nunito,sans-serif;font-weight:800;font-size:14px;cursor:pointer">${qi+1>=total?'Finish':'Next &#8594;'}</button></div>`;
    };
    this._nextPractice = (next, total) => {
      if (next >= total) {
        const pct = Math.round((score/total)*100);
        document.getElementById('practice-content').innerHTML = `<div style="text-align:center;padding:30px"><div style="font-size:64px;margin-bottom:16px">${pct>=80?'🏆':pct>=60?'👍':'📚'}</div><div style="font-family:Nunito,sans-serif;font-size:30px;font-weight:900;color:#0C1B33">${pct}%</div><div style="font-family:Nunito,sans-serif;font-size:16px;color:#64748B;margin-bottom:24px">${score}/${total} correct</div><button onclick="Screens.practice()" style="padding:14px 28px;border:none;border-radius:16px;background:#1D4ED8;color:white;font-family:Nunito,sans-serif;font-weight:800;font-size:15px;cursor:pointer">Practice Again &#8635;</button></div>`;
        GameEngine.state.practiceCount = (GameEngine.state.practiceCount || 0) + 1;
        GameEngine.checkAchievements();
        GameEngine.save();
        return;
      }
      qi = next;
      renderP();
    };
    renderP();
  },

  // ── CASES ──────────────────────────────────────────────────
  cases() {
    document.getElementById('cases-content').innerHTML = `
<h1 style="font-size:24px;font-weight:900;color:#0C1B33;margin-bottom:4px;font-family:Nunito,sans-serif">&#128214; NTSB Case Studies</h1>
<p style="color:#64748B;font-size:14px;margin-bottom:20px">Learn from real accident scenarios</p>
<div style="display:flex;flex-direction:column;gap:12px">
${CASES.map(c => {
  const done = GameEngine.state.casesCompleted.includes(c.id);
  return `<div class="card card-hover" style="padding:16px;display:flex;align-items:center;gap:14px;border-left:4px solid ${c.color}" onclick="Router.navigate('case_detail',{caseId:'${c.id}'})">
    <div style="font-size:32px;flex-shrink:0">${c.icon}</div>
    <div style="flex:1;min-width:0">
      <div style="display:flex;align-items:center;gap:8px;margin-bottom:2px">
        <span style="font-family:Nunito,sans-serif;font-weight:800;font-size:15px;color:#0C1B33">${c.title}</span>
        ${done ? '<span style="background:#D1FAE5;color:#065F46;font-size:11px;font-family:Nunito,sans-serif;font-weight:800;padding:2px 7px;border-radius:20px">Done ✓</span>' : ''}
      </div>
      <div style="font-size:12px;color:#64748B">${c.subtitle}</div>
      <div style="display:flex;gap:6px;margin-top:6px">
        <span style="background:${c.color}20;color:${c.color};font-family:Nunito,sans-serif;font-weight:700;font-size:11px;padding:2px 8px;border-radius:20px">${c.category}</span>
        <span style="background:${c.severity==='fatal'?'#FEF2F2':'#FFF7ED'};color:${c.severity==='fatal'?'#DC2626':'#EA580C'};font-family:Nunito,sans-serif;font-weight:700;font-size:11px;padding:2px 8px;border-radius:20px">${c.severity}</span>
      </div>
    </div>
    <span style="color:#94A3B8;font-size:18px">&#8250;</span>
  </div>`;
}).join('')}
</div>`;
  },

  // ── CASE DETAIL ────────────────────────────────────────────
  case_detail(params) {
    const c = CASES.find(x => x.id === params.caseId);
    if (!c) { Router.navigate('cases'); return; }
    let qi = 0, score = 0, answered = false;
    const renderCaseQuiz = () => {
      answered = false;
      const q = c.quiz[qi];
      if (!q) { return; }
      document.getElementById('cq-wrap').innerHTML = `<div style="font-family:Nunito,sans-serif;font-size:16px;font-weight:800;color:#0C1B33;margin-bottom:16px">${q.question}</div>
${q.options.map((opt,i) => `<button class="quiz-option" onclick="Screens._answerCaseQ(${i},${q.correct},'${q.explanation.replace(/'/g,"\\'")}','${c.id}')" style="font-size:14px"><span class="quiz-option-letter">${'ABCD'[i]}</span>${opt}</button>`).join('')}
<div id="cq-feedback" style="min-height:40px"></div>`;
    };
    this._answerCaseQ = (sel, correct, explanation, cid) => {
      if (answered) return;
      answered = true;
      if (sel === correct) score++;
      document.querySelectorAll('#cq-wrap .quiz-option').forEach((b,i) => {
        b.classList.add('disabled');
        if (i === correct) b.classList.add('correct');
        else if (i === sel) b.classList.add('wrong');
      });
      document.getElementById('cq-feedback').innerHTML = `<div style="background:${sel===correct?'#D1FAE5':'#FFE4E6'};border-radius:12px;padding:12px;margin-top:8px"><div style="font-size:13px;color:#334155;line-height:1.5">${explanation}</div>
${qi+1 < c.quiz.length ? `<button onclick="Screens._nextCaseQ('${cid}')" style="margin-top:8px;padding:10px 20px;border:none;border-radius:12px;background:#0C1B33;color:white;font-family:Nunito,sans-serif;font-weight:800;font-size:14px;cursor:pointer">Next &#8594;</button>` : `<button onclick="Screens._finishCase('${cid}',${score},${c.quiz.length})" style="margin-top:8px;padding:10px 20px;border:none;border-radius:12px;background:#16A34A;color:white;font-family:Nunito,sans-serif;font-weight:800;font-size:14px;cursor:pointer">Finish Case &#9989;</button>`}
</div>`;
    };
    this._nextCaseQ = (cid) => { qi++; renderCaseQuiz(); };
    this._finishCase = (cid, s, total) => {
      GameEngine.completeCase(cid, s, total);
      document.getElementById('cq-wrap').innerHTML = `<div style="text-align:center;padding:20px"><div style="font-size:48px;margin-bottom:12px">✅</div><div style="font-family:Nunito,sans-serif;font-size:20px;font-weight:900;color:#0C1B33">Case Complete!</div><div style="color:#64748B;font-size:14px;margin-bottom:16px">${s}/${total} correct · +60 XP</div><button onclick="Router.navigate('cases')" style="padding:12px 24px;border:none;border-radius:16px;background:#1D4ED8;color:white;font-family:Nunito,sans-serif;font-weight:800;font-size:14px;cursor:pointer">Back to Cases</button></div>`;
    };
    document.getElementById('case_detail-content').innerHTML = `
<div style="display:flex;align-items:center;gap:10px;margin-bottom:16px">
  <button onclick="Router.navigate('cases')" style="background:#F1F5F9;border:none;border-radius:12px;padding:8px 14px;font-family:Nunito,sans-serif;font-weight:800;font-size:13px;color:#64748B;cursor:pointer">&#8592; Cases</button>
</div>
<div style="background:linear-gradient(135deg,${c.color},${c.color}CC);border-radius:20px;padding:20px;margin-bottom:20px;color:white">
  <div style="font-size:36px;margin-bottom:8px">${c.icon}</div>
  <h1 style="font-size:20px;font-weight:900;font-family:Nunito,sans-serif;margin-bottom:4px">${c.title}</h1>
  <p style="font-size:13px;opacity:.85">${c.subtitle}</p>
  <div style="display:flex;gap:8px;margin-top:10px;flex-wrap:wrap">
    <span style="background:rgba(255,255,255,.2);font-family:Nunito,sans-serif;font-weight:700;font-size:11px;padding:3px 10px;border-radius:20px">${c.category}</span>
    <span style="background:rgba(255,255,255,.2);font-family:Nunito,sans-serif;font-weight:700;font-size:11px;padding:3px 10px;border-radius:20px">${c.severity.toUpperCase()}</span>
  </div>
</div>
<div class="card" style="padding:16px;margin-bottom:16px">
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;font-size:13px">
    <div><div style="font-weight:700;color:#64748B;font-family:Nunito,sans-serif;font-size:11px">AIRCRAFT</div><div style="color:#0C1B33;font-weight:600">${c.aircraft}</div></div>
    <div><div style="font-weight:700;color:#64748B;font-family:Nunito,sans-serif;font-size:11px">PILOT</div><div style="color:#0C1B33;font-weight:600">${c.pilot}</div></div>
    <div style="grid-column:1/-1"><div style="font-weight:700;color:#64748B;font-family:Nunito,sans-serif;font-size:11px">WEATHER</div><div style="color:#0C1B33;font-weight:600">${c.weather}</div></div>
  </div>
</div>
<div class="card" style="padding:16px;margin-bottom:16px">
  <h3 style="font-family:Nunito,sans-serif;font-weight:900;font-size:15px;color:#0C1B33;margin-bottom:8px">What Happened</h3>
  <p style="font-size:14px;color:#334155;line-height:1.7">${c.narrative}</p>
</div>
<div class="card" style="padding:16px;margin-bottom:16px;background:#FEF2F2;border:1px solid #FCA5A5">
  <h3 style="font-family:Nunito,sans-serif;font-weight:900;font-size:14px;color:#9F1239;margin-bottom:8px">&#9888;&#65039; Probable Cause</h3>
  <p style="font-size:13px;color:#7F1D1D;line-height:1.6">${c.probableCause}</p>
</div>
<div class="card" style="padding:16px;margin-bottom:20px;background:#F0FDF4;border:1px solid #86EFAC">
  <h3 style="font-family:Nunito,sans-serif;font-weight:900;font-size:14px;color:#065F46;margin-bottom:10px">&#128218; Lessons Learned</h3>
  ${c.lessons.map(l => `<div style="display:flex;gap:10px;margin-bottom:8px"><span style="color:#16A34A;flex-shrink:0;font-size:16px">&#9679;</span><div style="font-size:13px;color:#065F46;line-height:1.5">${l}</div></div>`).join('')}
</div>
<div class="card" style="padding:16px;margin-bottom:20px">
  <h3 style="font-family:Nunito,sans-serif;font-weight:900;font-size:15px;color:#0C1B33;margin-bottom:16px">&#127891; Knowledge Check</h3>
  <div id="cq-wrap"></div>
</div>`;
    renderCaseQuiz();
  },

  // ── PROGRESS ───────────────────────────────────────────────
  progress() {
    const s = GameEngine.state;
    const rank = GameEngine.getRank();
    const nextRank = GameEngine.getNextRank();
    document.getElementById('progress-content').innerHTML = `
<h1 style="font-size:24px;font-weight:900;color:#0C1B33;margin-bottom:20px;font-family:Nunito,sans-serif">&#127942; Progress</h1>

<div class="card" style="padding:20px;margin-bottom:20px;text-align:center;background:linear-gradient(135deg,#0C1B33,#1E3A5F)">
  <div style="font-size:48px;margin-bottom:8px">${rank.icon}</div>
  <div style="font-family:Nunito,sans-serif;font-weight:900;font-size:22px;color:white">${rank.name}</div>
  <div style="font-family:Space Mono,monospace;font-size:28px;color:#F59E0B;font-weight:700;margin-top:4px">${s.xp} XP</div>
  ${nextRank ? `<div style="color:#93C5FD;font-size:13px;margin-top:4px">${nextRank.minXP - s.xp} XP to ${nextRank.name}</div>` : '<div style="color:#F59E0B;font-size:13px;margin-top:4px">Maximum rank achieved!</div>'}
</div>

<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:20px">
  <div class="card" style="padding:14px;text-align:center"><div style="font-size:22px;font-weight:900;font-family:Space Mono,monospace;color:#1D4ED8">${s.sectionsRead.length}</div><div style="font-size:11px;color:#64748B;font-family:Nunito,sans-serif;font-weight:700">Sections</div></div>
  <div class="card" style="padding:14px;text-align:center"><div style="font-size:22px;font-weight:900;font-family:Space Mono,monospace;color:#16A34A">${Object.keys(s.quizzesCompleted).length}</div><div style="font-size:11px;color:#64748B;font-family:Nunito,sans-serif;font-weight:700">Quizzes</div></div>
  <div class="card" style="padding:14px;text-align:center"><div style="font-size:22px;font-weight:900;font-family:Space Mono,monospace;color:#F59E0B">${s.streak || 0}&#128293;</div><div style="font-size:11px;color:#64748B;font-family:Nunito,sans-serif;font-weight:700">Day Streak</div></div>
</div>

<h2 style="font-family:Nunito,sans-serif;font-weight:900;font-size:16px;color:#0C1B33;margin-bottom:12px">Achievements (${s.achievements.length}/${ACHIEVEMENTS.length})</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:20px">
${ACHIEVEMENTS.map(ach => {
  const earned = s.achievements.includes(ach.id);
  return `<div class="card" style="padding:14px;display:flex;align-items:center;gap:10px;${earned ? '' : 'opacity:.5'}">
    <div class="badge" style="width:48px;height:48px;font-size:22px;background:${earned ? '#FEF3C7' : '#F1F5F9'}">${ach.icon}</div>
    <div><div style="font-family:Nunito,sans-serif;font-weight:800;font-size:13px;color:#0C1B33">${ach.title}</div><div style="font-size:11px;color:#64748B;line-height:1.3">${ach.desc}</div>${ach.xp > 0 ? '<div style="font-family:Space Mono,monospace;font-size:10px;color:#F59E0B;font-weight:700">+'+ach.xp+' XP</div>' : ''}</div>
  </div>`;
}).join('')}
</div>

<h2 style="font-family:Nunito,sans-serif;font-weight:900;font-size:16px;color:#0C1B33;margin-bottom:12px">Chapter Progress</h2>
<div style="display:flex;flex-direction:column;gap:8px;margin-bottom:20px">
${MODULES.map(m => {
  const prog = GameEngine.getModuleProgress(m.id);
  const pct = prog.totalSections > 0 ? Math.round((prog.sectionsRead / prog.totalSections) * 100) : 0;
  const qz = s.quizzesCompleted[m.id];
  return `<div class="card" style="padding:14px">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
      <div style="display:flex;align-items:center;gap:8px"><span style="font-size:18px">${m.icon}</span><span style="font-family:Nunito,sans-serif;font-weight:800;font-size:13px;color:#0C1B33">${m.title}</span></div>
      ${qz ? `<span style="background:#D1FAE5;color:#065F46;font-family:Nunito,sans-serif;font-weight:800;font-size:11px;padding:2px 7px;border-radius:20px">${qz.pct}% Quiz</span>` : ''}
    </div>
    <div class="xp-bar-track" style="height:6px"><div class="xp-bar-fill" style="width:${pct}%;height:6px"></div></div>
    <div style="font-size:11px;color:#94A3B8;margin-top:4px;font-family:Nunito,sans-serif">${prog.sectionsRead}/${prog.totalSections} sections read</div>
  </div>`;
}).join('')}
</div>`;
  }
};

// ============================================================
// BOOT
// ============================================================
GameEngine.init();
Router.navigate('dashboard');
</script>
</body>
</html>
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'a', encoding='utf-8') as f:
    f.write(part12)
print(f"Part 12 written: {len(part12)} chars")
