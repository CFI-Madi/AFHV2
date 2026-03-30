part1 = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0">
<meta name="apple-mobile-web-app-capable" content="yes">
<title>Charlotte Flight Academy</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&family=Space+Mono:wght@400;700&family=DM+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
.px-4{padding-left:1rem;padding-right:1rem}.pt-4{padding-top:1rem}.pt-6{padding-top:1.5rem}
.flex{display:flex}.items-center{align-items:center}.justify-center{justify-content:center}
.gap-2{gap:.5rem}.gap-4{gap:1rem}.grid{display:grid}.hidden{display:none}.w-full{width:100%}
.text-center{text-align:center}.font-bold{font-weight:700}.rounded{border-radius:.25rem}
.overflow-hidden{overflow:hidden}.relative{position:relative}.absolute{position:absolute}.inset-0{inset:0}
</style>
<style>
:root{
  --sky:#60A5FA;--sky-light:#DBEAFE;--sky-dark:#1D4ED8;
  --amber:#F59E0B;--amber-light:#FEF3C7;
  --emerald:#10B981;--emerald-light:#D1FAE5;
  --rose:#F43F5E;--rose-light:#FFE4E6;
  --navy:#0C1B33;--navy-mid:#1E3A5F;
  --cloud:#F8FAFF;--hazard:#DC2626;--hazard-light:#FEF2F2;
  --orange:#EA580C;--orange-light:#FFF7ED;
  --grass:#16A34A;--grass-light:#DCFCE7;
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{font-family:'DM Sans',sans-serif;background:#F8FAFF;min-height:100vh;overflow-x:hidden}
h1,h2,h3{font-family:'Nunito',sans-serif}
.screen{display:none;min-height:calc(100vh - 80px);padding-bottom:90px}
.screen.active{display:block}
#bottom-nav{position:fixed;bottom:0;left:0;right:0;z-index:100;background:white;border-top:2px solid #E2E8F0;display:flex;height:80px;box-shadow:0 -4px 20px rgba(0,0,0,.08)}
.nav-btn{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;cursor:pointer;color:#94A3B8;font-family:'Nunito',sans-serif;font-size:11px;font-weight:700;border:none;background:none;padding:8px 4px;transition:all .2s}
.nav-btn.active{color:var(--sky-dark)}
.nav-btn .nav-icon{font-size:22px;transition:transform .2s}
.nav-btn.active .nav-icon{transform:scale(1.15)}
.nav-dot{width:4px;height:4px;background:var(--sky-dark);border-radius:50%;margin-top:2px;display:none}
.nav-btn.active .nav-dot{display:block}
.card{background:white;border-radius:20px;box-shadow:0 2px 12px rgba(0,0,0,.06)}
.card-hover{transition:transform .15s,box-shadow .15s;cursor:pointer}
.card-hover:active{transform:scale(.98)}
.xp-bar-track{background:#E2E8F0;border-radius:99px;overflow:hidden}
.xp-bar-fill{background:linear-gradient(90deg,var(--amber),#FBBF24);border-radius:99px;transition:width .8s cubic-bezier(.34,1.56,.64,1)}
.quiz-option{width:100%;text-align:left;padding:16px 20px;border:2.5px solid #E2E8F0;border-radius:16px;background:white;cursor:pointer;font-family:'Nunito',sans-serif;font-size:16px;font-weight:600;color:var(--navy);transition:all .15s;margin-bottom:10px;display:flex;align-items:center;gap:14px}
.quiz-option:hover{border-color:var(--sky-dark);background:var(--sky-light)}
.quiz-option.correct{border-color:var(--emerald);background:var(--emerald-light);color:#065F46}
.quiz-option.wrong{border-color:var(--rose);background:var(--rose-light);color:#9F1239}
.quiz-option.disabled{pointer-events:none}
.quiz-option-letter{width:32px;height:32px;border-radius:10px;background:#F1F5F9;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:800;flex-shrink:0;font-family:'Nunito',sans-serif;color:#64748B}
.quiz-option.correct .quiz-option-letter{background:var(--emerald);color:white}
.quiz-option.wrong .quiz-option-letter{background:var(--rose);color:white}
.lesson-content{line-height:1.75;color:#334155;font-size:15px}
.lesson-content strong{color:var(--navy);font-weight:700}
.lesson-content .callout{background:var(--sky-light);border-left:4px solid var(--sky-dark);border-radius:0 12px 12px 0;padding:14px 18px;margin:16px 0;font-size:14px;color:var(--navy-mid);font-weight:600}
.lesson-content .danger-callout{background:var(--hazard-light);border-left:4px solid var(--hazard);border-radius:0 12px 12px 0;padding:14px 18px;margin:16px 0;font-size:14px;color:#9F1239;font-weight:600}
.lesson-content .warn-callout{background:var(--orange-light);border-left:4px solid var(--orange);border-radius:0 12px 12px 0;padding:14px 18px;margin:16px 0;font-size:14px;color:#9A3412;font-weight:600}
.lesson-content .fact-box{background:var(--amber-light);border-radius:16px;padding:16px 18px;margin:16px 0;display:flex;gap:12px;align-items:flex-start}
.data-tag{display:inline-block;background:var(--navy);color:white;font-family:'Space Mono',monospace;font-size:12px;padding:2px 8px;border-radius:6px;font-weight:700}
.diagram-container{background:white;border-radius:20px;overflow:hidden;box-shadow:0 4px 20px rgba(0,0,0,.08);margin:20px 0}
.diagram-header{background:linear-gradient(135deg,var(--navy) 0%,var(--navy-mid) 100%);padding:14px 20px;display:flex;align-items:center;gap:10px;color:white;font-family:'Nunito',sans-serif;font-weight:800;font-size:15px}
.section-tab{padding:8px 18px;border-radius:20px;font-family:'Nunito',sans-serif;font-size:14px;font-weight:700;cursor:pointer;border:2px solid transparent;transition:all .2s;white-space:nowrap;color:#64748B;background:white}
.section-tab.active{color:var(--sky-dark);border-color:var(--sky-dark);background:var(--sky-light)}
.badge{width:80px;height:80px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:32px}
.badge-locked{filter:grayscale(1) opacity(.4)}
@keyframes xpPop{0%{transform:translateY(0) scale(.5);opacity:1}100%{transform:translateY(-80px) scale(1);opacity:0}}
.xp-popup{position:fixed;pointer-events:none;z-index:999;font-family:'Nunito',sans-serif;font-weight:900;font-size:24px;color:var(--amber);text-shadow:0 2px 8px rgba(0,0,0,.15);animation:xpPop 1.5s forwards}
@keyframes resultReveal{0%{transform:scale(.5) rotate(-10deg);opacity:0}100%{transform:scale(1) rotate(0deg);opacity:1}}
.result-icon{animation:resultReveal .5s cubic-bezier(.34,1.56,.64,1) forwards}
.act-tab{padding:8px 16px;border-radius:20px;font-family:'Nunito',sans-serif;font-size:13px;font-weight:800;cursor:pointer;border:2px solid #E2E8F0;background:white;color:#94A3B8;transition:all .2s;white-space:nowrap}
.act-tab.active{border-color:var(--sky-dark);background:var(--sky-light);color:var(--sky-dark)}
.cw-input{width:80px;padding:8px 10px;border:2px solid #E2E8F0;border-radius:10px;font-family:'Space Mono',monospace;font-size:14px;font-weight:700;color:var(--navy);text-align:center;outline:none}
.cw-input:focus{border-color:var(--sky-dark)}
@media(min-width:768px){.max-app{max-width:768px;margin:0 auto}}
::-webkit-scrollbar{width:6px}
::-webkit-scrollbar-thumb{background:#CBD5E1;border-radius:3px}
</style>
</head>
<body>
<div id="app" class="max-app">
  <div id="screen-dashboard" class="screen active px-4 pt-6"><div id="dashboard-content"></div></div>
  <div id="screen-learn" class="screen px-4 pt-6"><div id="learn-content"></div></div>
  <div id="screen-lesson" class="screen px-4 pt-4"><div id="lesson-content"></div></div>
  <div id="screen-quiz" class="screen px-4 pt-4"><div id="quiz-content"></div></div>
  <div id="screen-practice" class="screen px-4 pt-6"><div id="practice-content"></div></div>
  <div id="screen-cases" class="screen px-4 pt-6"><div id="cases-content"></div></div>
  <div id="screen-case_detail" class="screen px-4 pt-4"><div id="case_detail-content"></div></div>
  <div id="screen-progress" class="screen px-4 pt-6"><div id="progress-content"></div></div>
</div>
<nav id="bottom-nav">
  <button class="nav-btn active" onclick="Router.navigate('dashboard')" id="nav-dashboard"><span class="nav-icon">\U0001f6e9\ufe0f</span><span>Home</span><div class="nav-dot"></div></button>
  <button class="nav-btn" onclick="Router.navigate('learn')" id="nav-learn"><span class="nav-icon">\U0001f4da</span><span>Learn</span><div class="nav-dot"></div></button>
  <button class="nav-btn" onclick="Router.navigate('practice')" id="nav-practice"><span class="nav-icon">\u2708\ufe0f</span><span>Practice</span><div class="nav-dot"></div></button>
  <button class="nav-btn" onclick="Router.navigate('cases')" id="nav-cases"><span class="nav-icon">\U0001f4d6</span><span>Cases</span><div class="nav-dot"></div></button>
  <button class="nav-btn" onclick="Router.navigate('progress')" id="nav-progress"><span class="nav-icon">\U0001f3c6</span><span>Progress</span><div class="nav-dot"></div></button>
</nav>
<script>
// ============================================================
// CHARLOTTE FLIGHT ACADEMY
// FAA-H-8083-3C Airplane Flying Handbook
// Tier 1: Chapters 2, 3, 5, 6, 7, 8, 9, 18
// PA-28-140 | Part 61 | KJQF
// ============================================================
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'w', encoding='utf-8') as f:
    f.write(part1)
print(f"Part 1 written: {len(part1)} chars")
