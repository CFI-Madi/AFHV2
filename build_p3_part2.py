import os

FILE = 'C:/claude code/Airplane Flying Handbook/phase3_buffer.js'

content = """
// ============================================================
// PHASE 3 PART 2 — Knowledge Test Simulator + Maneuver Cards
// ============================================================

// ============================================================
// SECTION 1: Inject new screen divs into the DOM
// ============================================================
['testsim', 'maneuvers'].forEach(function(id) {
  var div = document.createElement('div');
  div.id = 'screen-' + id;
  div.className = 'screen px-4 pt-4';
  div.innerHTML = '<div id="' + id + '-content"></div>';
  document.getElementById('app').appendChild(div);
});

// ============================================================
// SECTION 2: Knowledge Test Simulator
// ============================================================

Screens._testState = {
  mode: null,
  questions: [],
  answers: [],
  current: 0,
  timerSeconds: 9000,
  timerInterval: null,
  started: false,
  submitted: false
};

Screens._buildQuestionPool = function(mode) {
  var pool = [];
  // Weights by module id
  var weights = {
    'ch9': 2,
    'm_ch5': 1.5,
    'm_ch6': 1.5,
    'ch18': 1.5
  };
  var presoloModules = ['m_ch2', 'ch2', 'm_ch3', 'ch3', 'm_ch5', 'ch5', 'm_ch6', 'ch6', 'm_ch8', 'ch8'];

  MODULES.forEach(function(mod) {
    if (!mod.quiz || !mod.quiz.length) return;
    if (mode === 'presolo') {
      var mid = mod.id ? mod.id.toLowerCase() : '';
      var match = presoloModules.some(function(pm) { return mid === pm || mid.indexOf(pm) !== -1 || pm.indexOf(mid) !== -1; });
      // More flexible: include if module id contains ch2,ch3,ch5,ch6,ch8
      var chMatch = ['ch2','ch3','ch5','ch6','ch8'].some(function(ch) { return mid.indexOf(ch) !== -1; });
      if (!chMatch) return;
    }
    var w = weights[mod.id] || 1;
    var shuffled = mod.quiz.slice().sort(function() { return Math.random() - 0.5; });
    shuffled.forEach(function(q) {
      for (var i = 0; i < (w >= 2 ? 2 : w >= 1.5 ? 1.5 : 1); i++) {
        if (i < 1 || (w >= 1.5 && Math.random() < (w - 1))) {
          pool.push({
            q: q.q,
            options: q.options,
            correct: q.correct,
            explanation: q.explanation || '',
            moduleId: mod.id,
            moduleTitle: mod.title || mod.id
          });
        }
      }
    });
  });

  pool.sort(function() { return Math.random() - 0.5; });

  var limit = mode === 'presolo' ? 25 : 60;
  return pool.slice(0, limit);
};

Screens._startTest = function(mode) {
  var st = Screens._testState;
  st.mode = mode;
  st.questions = Screens._buildQuestionPool(mode);
  st.answers = st.questions.map(function() { return -1; });
  st.current = 0;
  st.timerSeconds = 9000;
  st.timerInterval = null;
  st.started = true;
  st.submitted = false;

  if (mode === 'full') {
    if (st.timerInterval) clearInterval(st.timerInterval);
    st.timerInterval = setInterval(function() {
      Screens._testTimer();
    }, 1000);
  }

  Screens._renderTestQuestion();
};

Screens._testTimer = function() {
  var st = Screens._testState;
  if (st.submitted) {
    clearInterval(st.timerInterval);
    return;
  }
  st.timerSeconds--;
  var el = document.getElementById('testsim-timer');
  if (el) {
    var s = st.timerSeconds;
    var hh = Math.floor(s / 3600);
    var mm = Math.floor((s % 3600) / 60);
    var ss = s % 60;
    var txt = (hh > 0 ? String(hh).padStart(2,'0') + ':' : '') + String(mm).padStart(2,'0') + ':' + String(ss).padStart(2,'0');
    el.textContent = txt;
    el.style.color = s < 600 ? '#DC2626' : '#374151';
    el.style.fontWeight = s < 600 ? '900' : '700';
  }
  if (st.timerSeconds <= 0) {
    clearInterval(st.timerInterval);
    Screens._submitTest();
  }
};

Screens._renderTestQuestion = function() {
  var st = Screens._testState;
  var c = document.getElementById('testsim-content');
  if (!c) return;

  var q = st.questions[st.current];
  if (!q) return;

  var timerHtml = '';
  if (st.mode === 'full') {
    var s = st.timerSeconds;
    var hh = Math.floor(s / 3600);
    var mm = Math.floor((s % 3600) / 60);
    var ss = s % 60;
    var timerTxt = (hh > 0 ? String(hh).padStart(2,'0') + ':' : '') + String(mm).padStart(2,'0') + ':' + String(ss).padStart(2,'0');
    timerHtml = `<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px">
      <div style="font-size:13px;color:#6B7280">Question ${st.current + 1} of ${st.questions.length}</div>
      <div id="testsim-timer" style="font-size:15px;font-weight:700;color:#374151;font-family:monospace">${timerTxt}</div>
    </div>`;
  } else {
    timerHtml = `<div style="font-size:13px;color:#6B7280;margin-bottom:16px">Question ${st.current + 1} of ${st.questions.length}</div>`;
  }

  var optHtml = '';
  var letters = ['A', 'B', 'C', 'D'];
  q.options.forEach(function(opt, i) {
    var sel = st.answers[st.current] === i;
    var bg = sel ? '#DBEAFE' : '#F9FAFB';
    var border = sel ? '2px solid #1D4ED8' : '2px solid #E5E7EB';
    var fw = sel ? '700' : '400';
    optHtml += `<div onclick="Screens._testAnswer(${i})" style="cursor:pointer;background:${bg};border:${border};border-radius:10px;padding:14px 16px;margin-bottom:10px;font-family:Nunito,sans-serif;font-size:14px;font-weight:${fw};color:#1F2937;display:flex;align-items:flex-start;gap:12px">
      <span style="font-weight:900;color:#1D4ED8;min-width:20px">${letters[i]}.</span>
      <span>${opt}</span>
    </div>`;
  });

  var feedbackHtml = '';
  if (st.mode === 'presolo' && st.answers[st.current] !== -1) {
    var ans = st.answers[st.current];
    var correct = q.correct;
    if (ans === correct) {
      feedbackHtml = `<div style="background:#D1FAE5;border:2px solid #10B981;border-radius:10px;padding:14px 16px;margin-top:4px;margin-bottom:12px">
        <div style="font-weight:900;color:#065F46;font-family:Nunito,sans-serif;font-size:14px;margin-bottom:4px">✅ Correct!</div>
        <div style="font-size:13px;color:#064E3B">${q.explanation}</div>
      </div>`;
    } else {
      feedbackHtml = `<div style="background:#FEF2F2;border:2px solid #EF4444;border-radius:10px;padding:14px 16px;margin-top:4px;margin-bottom:12px">
        <div style="font-weight:900;color:#991B1B;font-family:Nunito,sans-serif;font-size:14px;margin-bottom:4px">❌ Incorrect — correct answer: ${letters[correct]}</div>
        <div style="font-size:13px;color:#7F1D1D">${q.explanation}</div>
      </div>`;
    }
  }

  var isLast = st.current === st.questions.length - 1;
  var nextDisabled = st.answers[st.current] === -1 ? 'opacity:0.4;pointer-events:none' : '';
  var nextBtn = isLast
    ? `<button onclick="Screens._submitTest()" style="${nextDisabled};background:linear-gradient(135deg,#DC2626,#B91C1C);color:white;border:none;border-radius:10px;padding:14px 28px;font-family:Nunito,sans-serif;font-weight:900;font-size:15px;width:100%;cursor:pointer;margin-top:8px">Submit Test 🏁</button>`
    : `<button onclick="Screens._testNext()" style="${nextDisabled};background:linear-gradient(135deg,#1D4ED8,#1E40AF);color:white;border:none;border-radius:10px;padding:14px 28px;font-family:Nunito,sans-serif;font-weight:900;font-size:15px;width:100%;cursor:pointer;margin-top:8px">Next →</button>`;

  c.innerHTML = `<div style="padding-bottom:100px">
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:20px">
      <button onclick="Screens.testsim()" style="background:#F3F4F6;border:none;border-radius:8px;padding:8px 14px;font-family:Nunito,sans-serif;font-weight:700;font-size:13px;cursor:pointer;color:#374151">← Back</button>
      <h2 style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin:0">${st.mode === 'presolo' ? 'Pre-Solo Quiz' : 'Knowledge Test'}</h2>
    </div>
    ${timerHtml}
    <div style="background:white;border-radius:14px;padding:20px;box-shadow:0 2px 8px rgba(0,0,0,0.08);margin-bottom:16px">
      <div style="font-size:11px;font-weight:700;color:#6B7280;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:10px">${q.moduleTitle}</div>
      <div style="font-size:15px;font-weight:700;color:#0C1B33;font-family:Nunito,sans-serif;line-height:1.5">${q.q}</div>
    </div>
    ${optHtml}
    ${feedbackHtml}
    ${nextBtn}
  </div>`;
};

Screens._testAnswer = function(i) {
  var st = Screens._testState;
  if (st.submitted) return;
  st.answers[st.current] = i;
  Screens._renderTestQuestion();
};

Screens._testNext = function() {
  var st = Screens._testState;
  if (st.current < st.questions.length - 1) {
    st.current++;
    Screens._renderTestQuestion();
  }
};

Screens._submitTest = function() {
  var st = Screens._testState;
  if (st.timerInterval) clearInterval(st.timerInterval);
  st.submitted = true;

  var total = st.questions.length;
  var correct = 0;
  var missed = [];
  var chapterMap = {};

  st.questions.forEach(function(q, idx) {
    var ans = st.answers[idx];
    var isCorrect = ans === q.correct;
    if (isCorrect) correct++;

    var mid = q.moduleId;
    if (!chapterMap[mid]) {
      chapterMap[mid] = { title: q.moduleTitle, total: 0, correct: 0 };
    }
    chapterMap[mid].total++;
    if (isCorrect) chapterMap[mid].correct++;

    if (!isCorrect) {
      missed.push({
        q: q.q,
        yourAnswer: ans === -1 ? 'No answer' : (q.options[ans] || 'Unknown'),
        correctAnswer: q.options[q.correct] || 'Unknown',
        explanation: q.explanation || '',
        moduleTitle: q.moduleTitle
      });
    }
  });

  var pct = Math.round((correct / total) * 100);
  var passed = pct >= 70;
  var xp = passed ? 300 : 100;

  if (typeof State !== 'undefined' && State.addXP) {
    State.addXP(xp);
  } else if (typeof addXP === 'function') {
    addXP(xp);
  }

  Screens._renderTestDebrief({ correct, total, pct, passed, xp, chapterMap, missed, mode: st.mode });
};

Screens._renderTestDebrief = function(r) {
  var c = document.getElementById('testsim-content');
  if (!c) return;

  var bannerBg = r.passed ? 'linear-gradient(135deg,#16A34A,#15803D)' : 'linear-gradient(135deg,#DC2626,#B91C1C)';
  var bannerTxt = r.passed ? `✅ PASS — ${r.pct}%` : `❌ FAIL — ${r.pct}%`;
  var bannerSub = r.passed ? `You scored ${r.correct}/${r.total} — FAA passing threshold met (70%)` : `You scored ${r.correct}/${r.total} — Need 70% to pass. Keep studying!`;

  var chHtml = '<div style="margin-bottom:20px"><div style="font-size:13px;font-weight:900;color:#374151;font-family:Nunito,sans-serif;margin-bottom:10px;text-transform:uppercase;letter-spacing:0.05em">Chapter Breakdown</div>';
  Object.keys(r.chapterMap).forEach(function(mid) {
    var ch = r.chapterMap[mid];
    var chPct = Math.round((ch.correct / ch.total) * 100);
    var icon = chPct >= 70 ? '✓' : '✗';
    var iconColor = chPct >= 70 ? '#16A34A' : '#DC2626';
    chHtml += `<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 14px;background:#F9FAFB;border-radius:8px;margin-bottom:6px;font-family:Nunito,sans-serif;font-size:13px">
      <span style="color:#374151">${ch.title}</span>
      <span style="font-weight:900;color:${iconColor}">${ch.correct}/${ch.total} ${icon}</span>
    </div>`;
  });
  chHtml += '</div>';

  var missedHtml = '';
  if (r.missed.length > 0) {
    missedHtml = `<div style="margin-bottom:20px"><div style="font-size:13px;font-weight:900;color:#374151;font-family:Nunito,sans-serif;margin-bottom:10px;text-transform:uppercase;letter-spacing:0.05em">Missed Questions (${r.missed.length})</div>`;
    r.missed.forEach(function(m, i) {
      missedHtml += `<div style="background:white;border-radius:12px;padding:16px;margin-bottom:12px;box-shadow:0 2px 6px rgba(0,0,0,0.07);border-left:4px solid #EF4444">
        <div style="font-size:11px;font-weight:700;color:#9CA3AF;text-transform:uppercase;margin-bottom:6px">${m.moduleTitle}</div>
        <div style="font-size:14px;font-weight:700;color:#0C1B33;font-family:Nunito,sans-serif;margin-bottom:10px;line-height:1.5">${m.q}</div>
        <div style="font-size:13px;color:#DC2626;margin-bottom:4px">❌ Your answer: ${m.yourAnswer}</div>
        <div style="font-size:13px;color:#16A34A;margin-bottom:8px">✅ Correct: ${m.correctAnswer}</div>
        ${m.explanation ? `<div style="font-size:12px;color:#6B7280;background:#F9FAFB;border-radius:8px;padding:10px;line-height:1.5">${m.explanation}</div>` : ''}
      </div>`;
    });
    missedHtml += '</div>';
  }

  c.innerHTML = `<div style="padding-bottom:100px">
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:20px">
      <button onclick="Router.navigate('dashboard')" style="background:#F3F4F6;border:none;border-radius:8px;padding:8px 14px;font-family:Nunito,sans-serif;font-weight:700;font-size:13px;cursor:pointer;color:#374151">← Dashboard</button>
      <h2 style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin:0">Test Results</h2>
    </div>
    <div style="background:${bannerBg};border-radius:16px;padding:24px;margin-bottom:20px;text-align:center">
      <div style="font-size:28px;font-weight:900;color:white;font-family:Nunito,sans-serif;margin-bottom:6px">${bannerTxt}</div>
      <div style="font-size:13px;color:rgba(255,255,255,0.85)">${bannerSub}</div>
      <div style="margin-top:14px;background:rgba(255,255,255,0.2);border-radius:10px;padding:10px 18px;display:inline-block">
        <div style="font-size:15px;font-weight:900;color:white;font-family:Nunito,sans-serif">+${r.xp} XP ${r.passed ? '🏆' : '📚'}</div>
        <div style="font-size:11px;color:rgba(255,255,255,0.8);margin-top:2px">${r.passed ? 'Pass bonus awarded!' : 'Completion XP awarded'}</div>
      </div>
    </div>
    ${chHtml}
    ${missedHtml}
    <button onclick="Screens._testState.started=false;Screens._testState.submitted=false;Screens._testState.mode=null;Router.navigate('testsim')" style="background:linear-gradient(135deg,#1D4ED8,#1E40AF);color:white;border:none;border-radius:10px;padding:14px 28px;font-family:Nunito,sans-serif;font-weight:900;font-size:15px;width:100%;cursor:pointer;margin-top:8px">Try Again 🔄</button>
  </div>`;
};

Screens.testsim = function() {
  Router._setActive('testsim');
  var st = Screens._testState;

  if (st.started && !st.submitted) {
    Screens._renderTestQuestion();
    return;
  }

  var c = document.getElementById('testsim-content');
  if (!c) return;

  c.innerHTML = `<div style="padding-bottom:100px">
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:20px">
      <button onclick="Router.navigate('dashboard')" style="background:#F3F4F6;border:none;border-radius:8px;padding:8px 14px;font-family:Nunito,sans-serif;font-weight:700;font-size:13px;cursor:pointer;color:#374151">← Back</button>
      <h2 style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin:0">Knowledge Test Simulator</h2>
    </div>

    <div style="background:linear-gradient(135deg,#1E3A5F,#0C1B33);border-radius:16px;padding:24px;margin-bottom:24px;text-align:center">
      <div style="font-size:36px;margin-bottom:10px">📋</div>
      <div style="font-size:18px;font-weight:900;color:white;font-family:Nunito,sans-serif;margin-bottom:6px">FAA Knowledge Test Prep</div>
      <div style="font-size:13px;color:rgba(255,255,255,0.7)">Select a mode to begin your practice session</div>
    </div>

    <div style="margin-bottom:16px">
      <div class="card card-hover" onclick="Screens._startTest('full')" style="padding:22px;margin-bottom:12px;cursor:pointer;border:2px solid #E5E7EB;border-radius:14px">
        <div style="display:flex;align-items:flex-start;gap:16px">
          <div style="font-size:36px;min-width:48px;text-align:center">📝</div>
          <div style="flex:1">
            <div style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin-bottom:4px">Full Written Test</div>
            <div style="font-size:13px;color:#6B7280;margin-bottom:10px">60 questions · 2h 30m timer · Timed exam conditions</div>
            <div style="display:flex;gap:8px;flex-wrap:wrap">
              <span style="background:#DBEAFE;color:#1D4ED8;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">60 Questions</span>
              <span style="background:#FEF3C7;color:#92400E;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">⏱ 2h30m</span>
              <span style="background:#FCE7F3;color:#9D174D;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">70% to Pass</span>
            </div>
          </div>
        </div>
      </div>

      <div class="card card-hover" onclick="Screens._startTest('presolo')" style="padding:22px;cursor:pointer;border:2px solid #E5E7EB;border-radius:14px">
        <div style="display:flex;align-items:flex-start;gap:16px">
          <div style="font-size:36px;min-width:48px;text-align:center">✏️</div>
          <div style="flex:1">
            <div style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin-bottom:4px">Pre-Solo Quiz</div>
            <div style="font-size:13px;color:#6B7280;margin-bottom:10px">25 questions · No timer · Instant feedback on each answer</div>
            <div style="display:flex;gap:8px;flex-wrap:wrap">
              <span style="background:#D1FAE5;color:#065F46;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">25 Questions</span>
              <span style="background:#D1FAE5;color:#065F46;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">No Timer</span>
              <span style="background:#D1FAE5;color:#065F46;border-radius:20px;padding:4px 12px;font-size:12px;font-weight:700;font-family:Nunito,sans-serif">Chs. 2,3,5,6,8</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div style="background:#F0F9FF;border:1px solid #BAE6FD;border-radius:12px;padding:16px;margin-top:4px">
      <div style="font-size:13px;font-weight:700;color:#0369A1;font-family:Nunito,sans-serif;margin-bottom:6px">ℹ️ About This Simulator</div>
      <div style="font-size:12px;color:#0C4A6E;line-height:1.6">Questions are drawn from all study modules with weighted emphasis on high-frequency FAA exam topics. Ch 9 (Approaches) carries 2× weight; Chs 5, 6, 18 carry 1.5× weight.</div>
    </div>
  </div>`;
};

// ============================================================
// SECTION 3: Maneuver Reference Cards
// ============================================================

Screens.maneuvers = function() {
  Router._setActive('maneuvers');
  var c = document.getElementById('maneuvers-content');
  if (!c) return;

  var maneuvers = [
    {
      name: `Slow Flight`,
      icon: `🐢`,
      setup: `1,500 ft AGL · Carb heat ON · Reduce to Vs+10 (~54 KIAS) · Gear/flaps as assigned`,
      acs: `±10 kt airspeed · ±10° heading · ±100 ft altitude`,
      errors: [
        `Descending during configuration`,
        `Over-banking in turns`,
        `Not adding enough back pressure`
      ],
      tip: `In the PA-28, you need more right rudder than you expect in slow flight — torque effect is strong at high power, low speed.`
    },
    {
      name: `Power-Off Stall`,
      icon: `📉`,
      setup: `1,500 ft AGL · Approach speed · Full flaps · Idle power · Recovery: buffet/break → pitch to horizon → full power → retract flaps incrementally → climb`,
      acs: `Recover within 50 ft of entry altitude · Coordinated flight throughout`,
      errors: [
        `Secondary stall on recovery`,
        `Using ailerons to pick up low wing`,
        `Delaying power application`
      ],
      tip: `The PA-28-140 stall is gentle — it nods forward. Recover immediately, don't wait for a full break.`
    },
    {
      name: `Power-On Stall`,
      icon: `📈`,
      setup: `1,500 ft AGL · Reduce to Vy · Full power at Vr (55 KIAS) · Climb attitude · Recovery: break/buffet → reduce AOA → power as needed → accelerate → climb`,
      acs: `Coordinated · Recover within 50 ft`,
      errors: [
        `Insufficient right rudder at full power (torque/P-factor yaw)`,
        `Using ailerons on wing drop`,
        `Excessive pitch on entry`
      ],
      tip: `KJQF density altitude on a summer afternoon can push your stall speed up 3-4 knots — fly the number.`
    },
    {
      name: `Steep Turns`,
      icon: `🔄`,
      setup: `90–95 KIAS entry · 45° bank · Maintain altitude with back pressure · 360° turn each direction`,
      acs: `±5° bank · ±100 ft altitude · ±10 kt airspeed · Roll out within 10° of entry heading`,
      errors: [
        `Letting nose drop through 45°`,
        `Fixating inside — look outside at horizon`,
        `Not rolling out early enough`
      ],
      tip: `Add just a touch of power at 45° — the PA-28 needs it to hold altitude. Feel the G increase and use it as feedback.`
    },
    {
      name: `Chandelle`,
      icon: `🌀`,
      setup: `90 KIAS entry · 30° bank · Simultaneous pull to max pitch · Hold bank to 90° · Roll wings level while maintaining back pressure until Vs+5`,
      acs: `Constant bank through 90° · Maximum performance pitch · Finish at Vs+5 coordinated`,
      errors: [
        `Rolling too early`,
        `Not sustaining pitch through 180°`,
        `Stalling at completion`
      ],
      tip: `The chandelle is a coordination exercise. If you're using ailerons to correct heading, your feet aren't working.`
    },
    {
      name: `Lazy Eight`,
      icon: `∞`,
      setup: `90 KIAS · Clear area · Point at prominent reference · At 45°: 15° bank climbing · At 90°: 30° bank, nose on horizon, min airspeed · At 135°: 15° bank descending · At 180°: wings level, entry airspeed`,
      acs: `±10 kt entry/exit · ±10° bank at 90° · Coordinated`,
      errors: [
        `Rushing the turn`,
        `Not using outside reference`,
        `Sloppy footwork`
      ],
      tip: `Think of it as two chandelles glued together. It should look like a lazy figure-8 on its side.`
    },
    {
      name: `Rectangular Course`,
      icon: `⬜`,
      setup: `600–1,000 ft AGL · Parallel to road/field · Wind correction applied · Constant bank angle (≤45°) on turns`,
      acs: `±100 ft altitude · Constant radius · Wings level on straight legs`,
      errors: [
        `Bank too shallow downwind, too steep upwind`,
        `Drifting on straight legs`,
        `Improper crab correction`
      ],
      tip: `Pretend the road is a fence you must fly exactly parallel to. Your 'fence distance' never changes.`
    },
    {
      name: `Turns Around a Point`,
      icon: `🎯`,
      setup: `600–1,000 ft AGL · Select prominent reference · Establish wind-corrected entry`,
      acs: `±100 ft altitude · Constant radius · Steepest bank downwind (~45°) · Shallowest bank upwind`,
      errors: [
        `Too close or too far from point`,
        `Constant bank instead of varying`,
        `Fixating on point instead of scanning`
      ],
      tip: `Pick your bank angle going downwind and don't touch it until you need to — the varying radius is the POINT of the maneuver.`
    },
    {
      name: `S-Turns Across a Road`,
      icon: `〜`,
      setup: `600–1,000 ft AGL · Perpendicular crossing of road on downwind entry`,
      acs: `±100 ft altitude · Equal radius each side · Wings level over road`,
      errors: [
        `Unequal radii`,
        `Not rolling out wings-level over road`,
        `Starting with wrong bank direction`
      ],
      tip: `You should cross the road wings-level each time. If you're banked at the road, you started the rollout too late.`
    },
    {
      name: `Emergency Descent`,
      icon: `⬇️`,
      setup: `Throttle idle · Mixture rich · Prop full forward · Flaps per POH · Best glide 73 KIAS (PA-28-140) · Steep slip or flap extension`,
      acs: `Within 500 ft of desired altitude at level-off · Positive recovery`,
      errors: [
        `Forgetting carb heat`,
        `Exceeding Vfe with flaps extended`,
        `Not clearing the engine periodically`
      ],
      tip: `Know the difference between an emergency descent (get down fast) and a forced landing (no power). Different techniques, different urgency.`
    },
    {
      name: `Short-Field Takeoff`,
      icon: `🛫`,
      setup: `Full stop on runway · Hold brakes · Full power · Flaps 25° · Vr at 55 KIAS · Climb Vx 63 KIAS until obstacle clear · Then Vy 79 KIAS`,
      acs: `Rotate within ±5 kt of Vr · Maintain Vx within +10/−5 kt until obstacle`,
      errors: [
        `Rotating too early`,
        `Climbing past Vx angle (nose too high)`,
        `Retracting flaps before obstacle clear`
      ],
      tip: `KJQF has trees off Runway 20. Know the obstacle height (~50 ft) and hold Vx until you're clear. Don't rush the flap retraction.`
    },
    {
      name: `Short-Field Landing`,
      icon: `🛬`,
      setup: `1.3 Vso (~57 KIAS) on final · Full flaps · Precise aiming point · Cross threshold at Vso (44 KIAS) · Firm touchdown · Brakes immediately · Elevator full aft`,
      acs: `Touch down within 200 ft beyond specified point · ±5 kt of target speed`,
      errors: [
        `Too fast over threshold (floating)`,
        `Touching down past the aiming point`,
        `Not applying brakes immediately after touchdown`
      ],
      tip: `Speed control on final is everything. In a PA-28-140 even 5 knots fast adds 200+ feet to your landing roll. Fly the number.`
    }
  ];

  var gridHtml = '';
  maneuvers.forEach(function(m, i) {
    gridHtml += `<div class="card card-hover" onclick="Screens._openManeuverModal(${i})" style="padding:18px;text-align:center;cursor:pointer;border-radius:14px;border:2px solid #E5E7EB">
      <div style="font-size:30px;margin-bottom:8px">${m.icon}</div>
      <div style="font-family:Nunito,sans-serif;font-weight:900;font-size:13px;color:#0C1B33;line-height:1.3">${m.name}</div>
    </div>`;
  });

  c.innerHTML = `<div style="padding-bottom:100px">
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:6px">
      <button onclick="Router.navigate('dashboard')" style="background:#F3F4F6;border:none;border-radius:8px;padding:8px 14px;font-family:Nunito,sans-serif;font-weight:700;font-size:13px;cursor:pointer;color:#374151">← Back</button>
      <div>
        <h2 style="font-size:16px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;margin:0">PA-28-140 Maneuver Cards</h2>
        <div style="font-size:11px;color:#6B7280;margin-top:1px">ACS Standards · KJQF</div>
      </div>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-top:16px;margin-bottom:20px">
      ${gridHtml}
    </div>
    <div id="maneuver-modal" style="display:none;position:fixed;top:0;left:0;right:0;bottom:0;background:rgba(0,0,0,0.6);z-index:9999;overflow-y:auto;padding:20px 0">
      <div id="maneuver-modal-inner" style="background:white;border-radius:20px;max-width:520px;margin:0 auto;padding:24px;position:relative"></div>
    </div>
  </div>`;

  // Store maneuvers data for modal
  window._maneuversData = maneuvers;
};

Screens._openManeuverModal = function(idx) {
  var m = window._maneuversData[idx];
  if (!m) return;
  var modal = document.getElementById('maneuver-modal');
  var inner = document.getElementById('maneuver-modal-inner');
  if (!modal || !inner) return;

  var errHtml = '';
  m.errors.forEach(function(e, i) {
    errHtml += `<div style="display:flex;gap:10px;align-items:flex-start;margin-bottom:8px">
      <span style="background:#FEE2E2;color:#DC2626;border-radius:50%;width:22px;height:22px;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:12px;flex-shrink:0;margin-top:1px">${i+1}</span>
      <span style="font-size:13px;color:#374151;line-height:1.5">${e}</span>
    </div>`;
  });

  inner.innerHTML = `<button onclick="document.getElementById('maneuver-modal').style.display='none'" style="position:absolute;top:16px;right:16px;background:#F3F4F6;border:none;border-radius:50%;width:32px;height:32px;font-size:18px;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#374151">×</button>
    <div style="font-size:36px;text-align:center;margin-bottom:8px">${m.icon}</div>
    <h3 style="font-size:20px;font-weight:900;color:#0C1B33;font-family:Nunito,sans-serif;text-align:center;margin:0 0 20px 0">${m.name}</h3>

    <div style="background:#F0F9FF;border:1px solid #BAE6FD;border-radius:12px;padding:14px 16px;margin-bottom:16px">
      <div style="font-size:11px;font-weight:900;color:#0369A1;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:6px">Entry & Setup</div>
      <div style="font-size:13px;color:#0C4A6E;line-height:1.6">${m.setup}</div>
    </div>

    <div style="background:#FFFBEB;border:2px solid #F59E0B;border-radius:12px;padding:14px 16px;margin-bottom:16px">
      <div style="font-size:11px;font-weight:900;color:#92400E;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:6px">⚖️ ACS Tolerances</div>
      <div style="font-size:13px;color:#78350F;line-height:1.6;font-weight:700">${m.acs}</div>
    </div>

    <div style="margin-bottom:16px">
      <div style="font-size:11px;font-weight:900;color:#374151;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:10px">Common Errors</div>
      ${errHtml}
    </div>

    <div style="background:#EFF6FF;border:1px solid #BFDBFE;border-left:4px solid #1D4ED8;border-radius:12px;padding:14px 16px;margin-bottom:16px">
      <div style="font-size:11px;font-weight:900;color:#1E40AF;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:6px">💬 CFI Tip</div>
      <div style="font-size:13px;color:#1E3A8A;line-height:1.6;font-style:italic">"${m.tip}"</div>
    </div>

    <button onclick="document.getElementById('maneuver-modal').style.display='none'" style="background:linear-gradient(135deg,#1D4ED8,#1E40AF);color:white;border:none;border-radius:10px;padding:12px 24px;font-family:Nunito,sans-serif;font-weight:900;font-size:14px;width:100%;cursor:pointer">Close</button>`;

  modal.style.display = 'block';
};

// ============================================================
// SECTION 4: Patch Screens.dashboard + Router.navigate
// ============================================================

const _p3OrigDash = Screens.dashboard.bind(Screens);
Screens.dashboard = function() {
  _p3OrigDash();
  const content = document.getElementById('dashboard-content');
  if (!content) return;
  const row = document.createElement('div');
  row.innerHTML = `
<h2 style="font-size:16px;font-weight:900;color:#0C1B33;margin-bottom:12px;margin-top:20px;font-family:Nunito,sans-serif">Tools</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:20px">
  <div class="card card-hover" style="padding:18px;text-align:center;background:linear-gradient(135deg,#1D4ED8,#1E40AF)" onclick="Router.navigate('testsim')">
    <div style="font-size:32px;margin-bottom:8px">📝</div>
    <div style="font-family:Nunito,sans-serif;font-weight:900;font-size:14px;color:white">Knowledge Test</div>
    <div style="font-size:11px;color:#BFDBFE;margin-top:4px">60 Q · 2h30m</div>
  </div>
  <div class="card card-hover" style="padding:18px;text-align:center;background:linear-gradient(135deg,#16A34A,#15803D)" onclick="Router.navigate('maneuvers')">
    <div style="font-size:32px;margin-bottom:8px">🛩️</div>
    <div style="font-family:Nunito,sans-serif;font-weight:900;font-size:14px;color:white">Maneuver Cards</div>
    <div style="font-size:11px;color:#BBF7D0;margin-top:4px">PA-28-140 · ACS</div>
  </div>
</div>`;
  content.appendChild(row);
};

const _p3OrigNav = Router.navigate.bind(Router);
Router.navigate = function(screen, params) {
  _p3OrigNav(screen, params);
  if (screen === 'testsim' || screen === 'maneuvers') {
    const nb = document.getElementById('nav-dashboard');
    if (nb) nb.classList.add('active');
  }
};
"""

with open(FILE, 'a', encoding='utf-8') as f:
    f.write(content)

size = os.path.getsize(FILE)
print(f"phase3_buffer.js size: {size:,} bytes ({size/1024:.1f} KB)")
