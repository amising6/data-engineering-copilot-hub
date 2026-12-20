import json
from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent

def load(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))

def render():
    st.title('Data & AI Engineering Academy')
    st.write('Learn, build, document and share practical enterprise AI engineering. Start with the Forward Deployed Engineering track.')
    st.caption('Open learning roadmap • New lessons will be published as they are completed.')
    roadmap, journal = load('curriculum.json'), load('weekly_learning.json')
    a,b,c = st.columns(3)
    a.metric('Roadmap weeks', len(roadmap))
    b.metric('Published learning entries', sum(x['status'].startswith('Published') for x in journal))
    c.metric('Linked hands-on labs', 2)
    overview, curriculum, labs, learning, interview = st.tabs(['Start here','Curriculum','Hands-on labs','Weekly learning','Interview practice'])
    with overview:
        st.subheader('Forward Deployed Engineer — 90-day roadmap')
        st.video('https://youtu.be/ugipJ9FNKgI')
        st.caption('Published technical explainer created using Google NotebookLM.')
        st.write('Follow the curriculum, complete the exercises, and use the interview questions to explain your engineering decisions.')
    with curriculum:
        for item in roadmap:
            with st.expander(f"Week {item['week']:02d} — {item['topic']}"):
                st.write(item['goal'])
                st.markdown('**Practice:** ' + item['exercise'])
                st.caption('Suggested learning activity; not a completed lesson.')
    with labs:
        for title, desc, url, repo in [
            ('Supply Chain Intelligence Copilot','Explore governed decisions, tool integration and human approval.','https://de-copilot-supply-chain.streamlit.app/','https://github.com/amising6/fde-supply-chain-intelligence'),
            ('Governed AI Data Quality Studio','Explore structured planning, deterministic checks and quarantine analytics.','https://de-copilot-ai-quality-studio.streamlit.app/','https://github.com/amising6/databricks-ai-engineering-labs')]:
            with st.container(border=True):
                st.subheader(title)
                st.write(desc)
                st.link_button('Launch lab',url)
                st.link_button('Source code',repo)
        st.caption('Existing demos; full native execution may require the documented environment.')
    with learning:
        for entry in journal:
            with st.container(border=True):
                st.subheader(entry['title'])
                st.caption(entry['status'])
                st.write(entry['summary'])
                for key,label in [('video','Watch video'),('article','Read article'),('github','Explore code')]:
                    if entry.get(key): st.link_button(label,entry[key])
    with interview:
        st.write('Practice explaining your design choices, failure modes and trade-offs.')
        for item in roadmap:
            with st.expander(f"Week {item['week']:02d} — {item['topic']}"):
                st.write(item['question'])
                st.text_area('Your practice answer (session only)',key=f"fde_answer_{item['week']}")
