import shlex, subprocess, sys
from pathlib import Path
import streamlit as st

root = Path(__file__).parent
scripts = {}
for folder, name in (("strategies", "strategy.py"), ("strategies", "run.py"), ("bots", "bot.py")):
    for p in (root / folder).glob(f"*/{name}"):
        scripts[f"{folder}: {p.parent.name}"] = p

st.title("My Quant App")
if not scripts:
    st.error("No scripts found. Put app.py in the top folder of your fork.")
    st.stop()

choice = st.selectbox("Pick a strategy or bot", sorted(scripts))
guide = scripts[choice].parent / "SKILL.md"
if guide.exists():
    with st.expander("What it does"):
        st.markdown(guide.read_text(encoding="utf-8"))
options = st.text_input("Extra options (optional, e.g. --help)")

if st.button("Run"):
    with st.spinner("Running..."):
        try:
            r = subprocess.run(
                [sys.executable, str(scripts[choice]), *shlex.split(options)],
                cwd=root, capture_output=True, text=True, timeout=600)
            st.code(r.stdout or "No output")
            if r.returncode:
                st.error("The script failed")
                st.code(r.stderr)
        except subprocess.TimeoutExpired:
            st.error("Took longer than 10 minutes")
