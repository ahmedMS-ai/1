\
import streamlit as st
from pathlib import Path
import json, base64

st.set_page_config(page_title="Agent Thread Landing", page_icon="🧩", layout="wide")

ROOT = Path(__file__).parent

def load_json(p: Path, fallback: dict):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return fallback

TOKENS = load_json(ROOT / "tokens.json", {
    "css_vars": {
        "bg":"#0b0d12","panel":"#121420","card":"#15182a","muted":"#9aa1b2","text":"#e6e9ef",
        "brand":"#7c5cff","brand2":"#3bd4ff","border":"#23273a","radius":"18px","maxw":"1160px"
    }
})
CONTENT = load_json(ROOT / "content.json", {
  "brand":"Agent Thread",
  "nav":[{"label":"Features","href":"features"},{"label":"How it works","href":"how"},{"label":"FAQ","href":"faq"}],
  "hero":{"title":"Agent Thread Template","subtitle":"Replace this with your preview page copy.","badges":["Multilingual","Realtime","Composable"]},
  "features":{"title":"Powerful Features","items":[
      {"icon":"⚡","title":"Fast setup","desc":"Copy content via content.json and assets/."},
      {"icon":"🧩","title":"Modular","desc":"Sections can be toggled on/off."},
      {"icon":"🌐","title":"i18n-ready","desc":"RTL/LTR safe with minimal tweaks."}
  ]},
  "how":{"title":"How it Works","steps":[
      {"index":1,"title":"Paste content","desc":"Update titles, paragraphs, and CTAs."},
      {"index":2,"title":"Drop images","desc":"Place hero/screenshots under assets/."},
      {"index":3,"title":"Run","desc":"streamlit run app.py"}
  ]},
  "stats":{"title":"At a Glance","items":[{"num":"2 min","label":"to set up"},{"num":"1:1","label":"layout match ready"},{"num":"100%","label":"editable"}]},
  "quotes":{"title":"Loved by Makers","items":[
      {"text":"Pixel-matching starter!","author":"Designer","role":"Brand"},
      {"text":"Clean code and structure.","author":"Engineer","role":"Platform"},
      {"text":"Easy to maintain.","author":"PM","role":"Growth"}
  ]},
  "faq":{"title":"FAQ","items":[
      {"q":"How do I match 1:1?","a":"Replace text in content.json and images in assets/. Adjust tokens in tokens.json if needed."},
      {"q":"Fonts?","a":"This uses system fonts by default; you can embed webfonts via styles.css."}
  ]},
  "cta":{"primary_text":"Open Agent","primary_link":"https://felo.ai","secondary_text":"See Agents","secondary_link":"https://felo.ai/en/agents"},
  "footer":{"blurb":"A Streamlit landing template prepared to mirror your preview layout.","links":[
      {"label":"Agents","href":"https://felo.ai/en/agents"},
      {"label":"What's New","href":"https://felo.ai/version"}
  ],"year":2025}
})

def css_vars():
    items = TOKENS.get("css_vars", {})
    return ":root{" + ";".join([f"--{k}:{v}" for k,v in items.items()]) + "}"

def inject_css():
    css = (ROOT / "styles.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{css_vars()}\n{css}</style>", unsafe_allow_html=True)

def data_url(path: Path):
    if not path.exists():
        return ""
    ext = path.suffix.lower().strip(".")
    mime = "image/svg+xml" if ext=="svg" else f"image/{'jpeg' if ext in ['jpg','jpeg'] else ext}"
    b = path.read_bytes()
    return f"data:{mime};base64,{base64.b64encode(b).decode()}"

inject_css()

# Topbar
st.markdown(f"""
<header class="topbar">
  <div class="wrap">
    <div class="brand">
      <img src="{data_url(ROOT/'assets'/'logo.svg')}" class="logo" alt="logo"/>
      <span class="brand-text">{CONTENT.get('brand','')}</span>
    </div>
    <nav class="nav">
      {''.join([f"<a href='#{item.get('href','')}'>{item.get('label','')}</a>" for item in CONTENT.get('nav',[])])}
      <a class="btn-primary" href="{CONTENT['cta'].get('primary_link','')}" target="_blank" rel="noopener">{CONTENT['cta'].get('primary_text','')}</a>
    </nav>
  </div>
</header>
""", unsafe_allow_html=True)

st.markdown("<div class='space-xxl'></div>", unsafe_allow_html=True)

# Hero
hero = CONTENT.get("hero", {})
st.markdown(f"""
<section class="hero">
  <div class="wrap grid-2">
    <div class="hero-copy">
      <h1>{hero.get('title','')}</h1>
      <p class="lead">{hero.get('subtitle','')}</p>
      <div class="actions">
        <a class="btn-primary" href="{CONTENT['cta'].get('primary_link','')}" target="_blank" rel="noopener">{CONTENT['cta'].get('primary_text','')}</a>
        <a class="btn-secondary" href="{CONTENT['cta'].get('secondary_link','')}" target="_blank" rel="noopener">{CONTENT['cta'].get('secondary_text','')}</a>
      </div>
      <div class="badges">
        {''.join([f"<span class='badge'>{b}</span>" for b in hero.get('badges',[])])}
      </div>
    </div>
    <div class="hero-media">
      <img src="{data_url(ROOT/'assets'/'hero.png')}" alt="hero" class="hero-img"/>
    </div>
  </div>
</section>
""", unsafe_allow_html=True)

# Features
st.markdown("<div class='space-xl' id='features'></div>", unsafe_allow_html=True)
features = CONTENT.get("features")
if features:
    st.markdown(f"<h2 class='section-title'>{features.get('title','')}</h2>", unsafe_allow_html=True)
    cols = st.columns(3)
    for i, item in enumerate(features.get("items", [])):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="card feature">
              <div class="icon">{item.get('icon','')}</div>
              <h3>{item.get('title','')}</h3>
              <p>{item.get('desc','')}</p>
            </div>
            """, unsafe_allow_html=True)

# How
st.markdown("<div class='space-xl' id='how'></div>", unsafe_allow_html=True)
how = CONTENT.get("how")
if how:
    st.markdown(f"<h2 class='section-title'>{how.get('title','')}</h2>", unsafe_allow_html=True)
    for step in how.get("steps", []):
        st.markdown(f"""
        <div class="step">
          <span class="step-index">{step.get('index','')}</span>
          <div class="step-body">
            <h4>{step.get('title','')}</h4>
            <p>{step.get('desc','')}</p>
          </div>
        </div>
        """, unsafe_allow_html=True)

# Stats (optional)
stats = CONTENT.get("stats")
if stats and stats.get("items"):
    st.markdown("<div class='space-xl'></div>", unsafe_allow_html=True)
    st.markdown(f"<h2 class='section-title'>{stats.get('title','')}</h2>", unsafe_allow_html=True)
    cols = st.columns(len(stats.get("items", [])))
    for i, stat in enumerate(stats.get("items", [])):
        with cols[i]:
            st.markdown(f"<div class='stat'><div class='stat-num'>{stat.get('num','')}</div><div class='stat-label'>{stat.get('label','')}</div></div>", unsafe_allow_html=True)

# Quotes
quotes = CONTENT.get("quotes")
if quotes:
    st.markdown("<div class='space-xl'></div>", unsafe_allow_html=True)
    st.markdown(f"<h2 class='section-title'>{quotes.get('title','')}</h2>", unsafe_allow_html=True)
    cols = st.columns(3)
    for i, q in enumerate(quotes.get("items", [])):
        with cols[i % 3]:
            st.markdown(f"""
            <blockquote class="quote">
              <p>“{q.get('text','')}”</p>
              <div class="author">
                <span>{q.get('author','')}{' — '+q.get('role','') if q.get('role') else ''}</span>
              </div>
            </blockquote>
            """, unsafe_allow_html=True)

# FAQ
st.markdown("<div class='space-xl' id='faq'></div>", unsafe_allow_html=True)
faq = CONTENT.get("faq")
if faq:
    st.markdown(f"<h2 class='section-title'>{faq.get('title','')}</h2>", unsafe_allow_html=True)
    for qa in faq.get("items", []):
        st.markdown(f"""
        <details class="faq">
          <summary>{qa.get('q','')}</summary>
          <div class="answer">{qa.get('a','')}</div>
        </details>
        """, unsafe_allow_html=True)

# Footer
st.markdown("<div class='space-xl'></div>", unsafe_allow_html=True)
st.markdown(f"""
<footer class="footer">
  <div class="wrap grid-3">
    <div>
      <div class="brand">
        <img src="{data_url(ROOT/'assets'/'logo.svg')}" class="logo-sm"/>
        <span class="brand-text">{CONTENT.get('brand','')}</span>
      </div>
      <p class="muted">{CONTENT['footer'].get('blurb','')}</p>
    </div>
    <div>
      <h5>Resources</h5>
      <ul>
        {''.join([f"<li><a href='{l.get('href','')}' target='_blank' rel='noopener'>{l.get('label','')}</a></li>" for l in CONTENT['footer'].get('links',[])])}
      </ul>
    </div>
    <div>
      <h5>Get Started</h5>
      <a class="btn-primary" href="{CONTENT['cta'].get('primary_link','')}" target="_blank" rel="noopener">{CONTENT['cta'].get('primary_text','')}</a>
      <div class="mini-note">No sign-up required</div>
    </div>
  </div>
  <div class="footnote">© {CONTENT['footer'].get('year','')} {CONTENT.get('brand','')}. All rights reserved.</div>
</footer>
""", unsafe_allow_html=True)
