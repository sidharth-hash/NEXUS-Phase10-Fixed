from pathlib import Path
import sys

target = Path(sys.argv[1] if len(sys.argv) > 1 else "app/src/main/assets/index.html")
html = target.read_text(encoding="utf-8")

css = r"""
/* NEXUS Premium Slate: visual-only refresh */
:root{
 --bg:#0b0f14;--panel:#141b24;--panel2:#1b2531;--line:#2b3948;
 --text:#edf3f8;--muted:#91a1b1;--accent:#a78bfa;--accent2:#38bdf8;
 --green:#34d399;--yellow:#f59e0b;--red:#fb7185;--radius:18px;
 --shadow:0 10px 28px rgba(0,0,0,.22)
}
body{
 background:radial-gradient(ellipse at 82% -12%,rgba(56,189,248,.09),transparent 38%),
 radial-gradient(ellipse at 5% 0%,rgba(167,139,250,.08),transparent 32%),var(--bg)
}
.sidebar{background:rgba(15,21,29,.96);border-right-color:#263442}
.logo{background:linear-gradient(135deg,#a78bfa,#38bdf8);color:#0b0f14;box-shadow:0 4px 16px rgba(56,189,248,.18)}
.navbtn{color:#a9b7c5}
.navbtn:hover,.navbtn.active{background:#202d3a;color:#f7fbff}
.navbtn.active{box-shadow:inset 2px 0 var(--accent)}
.navbtn .ico{color:#a78bfa}
.storage{background:#151f29;border-color:#2b3948}
.card{background:linear-gradient(145deg,#17212b,#121a23);border-color:#2b3948;box-shadow:var(--shadow)}
.task{background:#17222d;border-color:#2b3948}
.task input[type=checkbox]{accent-color:var(--green)}
.btn.primary{background:linear-gradient(115deg,#a78bfa,#7c9cff);border-color:transparent;color:#10131b}
.pill{background:#263544;color:#d5e5f2}
.pill.high{background:#422832;color:#ffb3c0}
.pill.medium{background:#423621;color:#f6d28e}
.pill.low{background:#1d3c35;color:#9be9ca}
.progress{background:#263442}
.progress span{background:linear-gradient(90deg,#a78bfa,#38bdf8 58%,#34d399)}
.quick input,.field input,.field select,.field textarea,.search{background:#0f1720;border-color:#2b3948}
.quick input:focus,.field input:focus,.field select:focus,.field textarea:focus,.search:focus{border-color:#a78bfa;box-shadow:0 0 0 3px rgba(167,139,250,.10)}
.tab{background:#17222d;border-color:#2b3948}
.tab.active{background:#263748;color:#f5f9fc;border-color:#52718b}
.chart{border-bottom-color:#334454}
.chartbar{background:linear-gradient(180deg,#38bdf8,#4777a8);border-radius:8px 8px 3px 3px}
.chartbar.green{background:linear-gradient(180deg,#34d399,#277c68)}
.day{background:#151f29;border-color:#2b3948}
.day.today{border-color:#a78bfa;background:#202b3a}
.dot,.labeldot{background:#a78bfa}
.labelchip{background:#151f29;border-color:#2b3948}
.focuscircle{border-color:#2d3b4a;border-top-color:#a78bfa}
.notice{border-color:#725b32;background:#2c261c;color:#f0d69e}
.modal{background:#17212b;border-color:#354656}
.toast{background:#e8f1f7;color:#111923}
.iconbtn,.btn{background:#151f29;border-color:#2b3948}
.btn.ghost{background:transparent}
.footer{color:#718294}
@media(prefers-reduced-motion:no-preference){
 .card,.navbtn,.btn,.iconbtn,.tab{transition:background-color .18s ease,border-color .18s ease,transform .18s ease,box-shadow .18s ease}
 .card:hover{border-color:#3a5062}
 .btn.primary:hover{transform:translateY(-1px);box-shadow:0 7px 18px rgba(167,139,250,.16)}
}
"""
marker = "NEXUS Premium Slate: visual-only refresh"
if marker not in html:
    html = html.replace("</style>", css + "\\n</style>", 1)
html = html.replace('<meta name="theme-color" content="#10131b">',
                    '<meta name="theme-color" content="#0b0f14">')
target.write_text(html, encoding="utf-8")
print(f"Applied Premium Slate styling to {target}")
