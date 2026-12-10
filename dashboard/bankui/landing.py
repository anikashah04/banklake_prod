"""Landing page: logo, one tagline and a Dive in button. Tapping it plays a short dive through the lake layers, then Home opens."""
import streamlit as st

TAGLINE = "From source tables to trusted reports."
LAYERS = [("SOURCE", "#4B5563"), ("BRONZE", "#B07A3F"), ("SILVER", "#A9B1B7"), ("GOLD", "#D4A93A"), ("REPORTS", "#86BC25")]

_BASE = """
<style>
.stApp { background: radial-gradient(120% 90% at 50% 0%, #1B2420 0%, #0D0D0D 62%) !important; }
.block-container { max-width: 760px !important; padding-top: 14vh !important; text-align: center; }
[data-testid="stHeader"] { background: transparent !important; }
.bl-land { display:flex; flex-direction:column; align-items:center; gap:1.1rem; color:#fff; }
.bl-land svg.logo { width:84px; height:84px; filter: drop-shadow(0 0 22px rgba(134,188,37,.35)); animation: bl-float 5s ease-in-out infinite; }
.bl-land .wm { font-size:2.6rem; font-weight:650; letter-spacing:-.02em; line-height:1; }
.bl-land .wm b { color:#86BC25; font-weight:650; }
.bl-land .tag { font-size:1.2rem; color:#C9D0CD; max-width:30rem; line-height:1.45; }
.bl-land .flow { display:flex; gap:.45rem; flex-wrap:wrap; justify-content:center; margin-top:.4rem; }
.bl-land .flow span { font-size:.68rem; letter-spacing:.12em; padding:.28rem .6rem; border-radius:99px; border:1px solid #2F3532; color:#9BA3A0; }
.bl-land .flow i { font-style:normal; color:#4B5563; font-size:.7rem; align-self:center; }
.bl-waves { position:fixed; left:0; right:0; bottom:0; height:22vh; pointer-events:none; opacity:.5; z-index:0; }
.bl-waves svg { position:absolute; bottom:0; left:0; width:200%; height:100%; animation: bl-drift 14s linear infinite; }
.bl-waves svg.b { animation-duration:22s; opacity:.55; bottom:-6px; }
.st-key-bl_enter { width:100% !important; margin-top:1.2rem; position:relative; z-index:2; }
.st-key-bl_enter [data-testid="stButton"] { display:flex; justify-content:center; width:100%; }
.st-key-bl_enter button { width:auto !important; min-width:15rem; background:#86BC25; color:#0D0D0D; border:none; border-radius:99px; padding:.7rem 2.4rem; min-height:3rem; font-weight:650; font-size:1rem; box-shadow:0 0 0 0 rgba(134,188,37,.5); animation: bl-pulse 2.4s infinite; }
.st-key-bl_enter button:hover { background:#9AD32E; color:#0D0D0D; }
.st-key-bl_enter button p { font-size:1rem; font-weight:650; }
@keyframes bl-float { 0%,100% { transform:translateY(0) } 50% { transform:translateY(-6px) } }
@keyframes bl-drift { from { transform:translateX(0) } to { transform:translateX(-50%) } }
@keyframes bl-pulse { 0% { box-shadow:0 0 0 0 rgba(134,188,37,.45) } 70% { box-shadow:0 0 0 16px rgba(134,188,37,0) } 100% { box-shadow:0 0 0 0 rgba(134,188,37,0) } }
@media (prefers-reduced-motion: reduce) { .bl-land svg.logo, .bl-waves svg, .st-key-bl_enter button { animation:none !important } }
</style>
"""

_WAVE = ('<svg viewBox="0 0 1200 120" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">'
         '<path d="M0 60 Q75 20 150 60 T300 60 T450 60 T600 60 T750 60 T900 60 T1050 60 T1200 60 V120 H0Z" fill="{c}"/></svg>')


def _dive_html() -> str:
    """Full-screen overlay: ripples, then the layers rush upward as if sinking through them, then it fades out. Pure CSS, ignores the pointer."""
    bands = "".join(
        f'<div class="band" style="--c:{c};animation-delay:{0.55 + i * 0.38:.2f}s"><span>{n}</span></div>' for i, (n, c) in enumerate(LAYERS))
    return f"""
<style>
.bl-dive {{ position:fixed; inset:0; z-index:100000; pointer-events:none; overflow:hidden; background:#0A0F0D; animation: bl-dive-out 3.3s ease-in forwards; }}
.bl-dive .ring {{ position:absolute; left:50%; top:46%; width:40px; height:40px; margin:-20px 0 0 -20px; border:2px solid #86BC25; border-radius:50%; opacity:0; animation: bl-ring 1.3s ease-out forwards; }}
.bl-dive .ring:nth-child(2) {{ animation-delay:.18s }} .bl-dive .ring:nth-child(3) {{ animation-delay:.36s }}
.bl-dive .stack {{ position:absolute; inset:0; animation: bl-zoom 3.3s ease-in forwards; }}
.bl-dive .band {{ position:absolute; left:0; right:0; height:22vh; top:100vh; background:linear-gradient(180deg, color-mix(in srgb, var(--c) 85%, #000) 0%, #0A0F0D 100%); display:flex; align-items:center; justify-content:center; opacity:.95; animation: bl-rise 1.9s cubic-bezier(.55,.1,.6,1) forwards; }}
.bl-dive .band span {{ font-size:clamp(1.4rem,5vw,2.6rem); font-weight:700; letter-spacing:.3em; color:#fff; text-shadow:0 2px 18px rgba(0,0,0,.6); }}
@keyframes bl-ring {{ 0% {{ opacity:.9; transform:scale(.2) }} 100% {{ opacity:0; transform:scale(14) }} }}
@keyframes bl-rise {{ 0% {{ top:100vh }} 100% {{ top:-30vh }} }}
@keyframes bl-zoom {{ 0% {{ transform:scale(1) }} 100% {{ transform:scale(1.35) }} }}
@keyframes bl-dive-out {{ 0%,72% {{ opacity:1 }} 100% {{ opacity:0; visibility:hidden }} }}
@media (prefers-reduced-motion: reduce) {{ .bl-dive {{ animation: bl-dive-out .5s forwards }} .bl-dive .stack, .bl-dive .ring {{ display:none }} }}
</style>
<div class="bl-dive"><div class="ring"></div><div class="ring"></div><div class="ring"></div><div class="stack">{bands}</div></div>
"""


def entered() -> bool:
    return bool(st.session_state.get("bl_entered"))


def show(logo_svg: str) -> None:
    """Draw the landing page. Pressing the button marks the session as entered and reruns, and Home then plays the dive."""
    st.markdown(_BASE, unsafe_allow_html=True)
    flow = '<i>›</i>'.join(f"<span>{n}</span>" for n, _ in LAYERS)
    st.markdown(
        f'<div class="bl-land">{logo_svg}<div class="wm">Bank<b>Lake</b></div><div class="tag">{TAGLINE}</div><div class="flow">{flow}</div></div>',
        unsafe_allow_html=True)
    if st.button("Dive in", key="bl_enter", icon=":material/arrow_downward:"):
        st.session_state["bl_entered"] = True
        st.session_state["bl_dive"] = True
        st.rerun()
    back = _WAVE.format(c="#1F2A24").replace("<svg ", "<svg class='b' ")
    st.markdown(f'<div class="bl-waves">{_WAVE.format(c="#86BC25")}{back}</div>', unsafe_allow_html=True)


def play_dive_once() -> None:
    """Call after the page has been chosen. Plays the dive overlay the first time Home renders after the button press."""
    if st.session_state.pop("bl_dive", False):
        st.markdown(_dive_html(), unsafe_allow_html=True)
