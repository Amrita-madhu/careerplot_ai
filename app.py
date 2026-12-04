import streamlit as st
from tools import JOB_SKILLS,extract_resume_text
from agent import run_agent
st.set_page_config(page_title='CareerPilot AI',page_icon='🚀',layout='wide')
st.markdown("""
<style>
.stApp {background: radial-gradient(ellipse at top right,#262052 0%,#11182d 45%,#0b1220 100%);}
[data-testid="stHeader"] {background: #0b1220;}
[data-testid="stSidebar"] {background: #111b30;}
[data-testid="stMetric"] {background:#182640; border:1px solid #34446a; border-radius:18px; padding:20px;}
[data-testid="stMetricValue"] {color:#67e8f9;}
.stButton button[kind="primary"] {background:linear-gradient(100deg,#6940d8,#9a43df); color:white; border:0; border-radius:12px;}
.stTabs [data-baseweb="tab-list"] {gap:12px;}
.stTabs [data-baseweb="tab"] {padding:10px 14px;}
.cp-hero {background:linear-gradient(110deg,#29205a,#16354d); border:1px solid #57558b; border-radius:22px; padding:30px; margin-bottom:24px;}
.cp-hero h1 {font-size:2.5rem; margin:0; color:#f5f3ff;}
.cp-hero p {color:#c9d8f2; margin:10px 0;}
.cp-kicker {color:#67e8f9; font-size:0.8rem; letter-spacing:2px; font-weight:700;}
</style>
<div class="cp-hero"><div class="cp-kicker">YOUR PERSONAL CAREER NAVIGATOR</div><h1>🚀 CareerPilot AI</h1><p>Discover your strengths. Close your skill gaps. Build your future.</p><p>Private by design · Adaptive learning · Offline-ready</p></div>
""", unsafe_allow_html=True)
st.subheader('01 · Build your career profile')
with st.sidebar:
    st.header('🎯 Your preferences'); role=st.selectbox('Target career',list(JOB_SKILLS)); days=st.slider('Remaining study days',7,90,30); hours=st.slider('Hours per day',1,8,2)
    ai=st.checkbox('Enable local Qwen3 AI planning',value=False,help='Optional: may heat the laptop. Keep disabled for a lightweight demo.')
    st.caption('Core features work offline. AI mode sends only role and missing skills to local Ollama.')
method=st.radio('Profile input',['Manual skills','PDF resume'],horizontal=True); text=''
if method=='Manual skills':text=st.text_area('Skills and projects',placeholder='Python, SQL, Data Structures')
else:
    f=st.file_uploader('Resume PDF',type='pdf')
    if f:
        try:
            text=extract_resume_text(f)
            if not text.strip():st.warning('No readable text. Enter skills manually.')
        except Exception:st.error('Unable to read PDF.')
if st.button('Generate career roadmap',type='primary'):
    if not text.strip():st.warning('Enter a profile first.')
    else:
        with st.spinner('Planning your career…'):
            st.session_state.result=run_agent(text,role,days,hours,ai); st.session_state.profile=(text,role); st.session_state.completed=[]; st.session_state.pop('progress',None)
if 'result' in st.session_state:
    r=st.session_state.result; profile,target=st.session_state.profile
    st.divider(); st.header('02 · '+target+' roadmap'); st.caption(r['mode'])
    a,b,c=st.columns(3); a.metric('Initial skill match',f"{r['score']}%"); b.metric('Matched skills',len(r['matched'])); c.metric('Missing skills',len(r['missing']))
    st.progress(r['score']/100); st.caption('Keyword-based estimate, not a hiring probability or verified competency.')
    t1,t2,t3,t4=st.tabs(['📊 Skill analysis','🗺️ Roadmap','📈 Progress & adaptation','🤖 Agent activity'])
    with t1:
        a,b=st.columns(2)
        with a:
            st.subheader('Your strengths')
            for skill in r['matched']: st.success('✓ '+skill)
            if not r['matched']: st.caption('No matching skills yet.')
        with b:
            st.subheader('Your next skills')
            for skill in r['missing']: st.warning(skill)
            if not r['missing']: st.caption('All reference skills matched.')
    with t2:
        if r['advice']:st.info(r['advice'])
        if not r['plan']:st.success('No remaining reference skills.')
        for i,p in enumerate(r['plan'],1):
            with st.container(border=True):
                st.markdown(f"**{i:02d} · {p['skill']} — {p['hours']} hours**")
                st.write(p['task']); st.link_button('Explore learning resources',r['links'][p['skill']])
        st.download_button('Download report',f"CareerPilot AI\n{target}\nMode: {r['mode']}\nInitial match: {r['score']}%\n"+'\n'.join(f"{p['skill']}: {p['hours']} hours — {p['task']}" for p in r['plan']),file_name='CareerPilot_Report.txt')
    with t3:
        completed=st.multiselect('Self-reported completed skills',r['missing'],default=st.session_state.completed,key='progress'); st.metric('Learning progress',f'{len(completed)}/{len(r["missing"])}')
        st.caption('Adjust remaining days and hours in the sidebar before replanning.')
        if st.button('Adapt remaining roadmap'):
            with st.spinner('Replanning…'):
                st.session_state.completed=completed; st.session_state.result=run_agent(profile,target,days,hours,ai,completed)
            st.rerun()
    with t4:
        for step in r['steps']:st.write(step)
        st.caption('These are actual execution stages, not simulated model tool calls.')
