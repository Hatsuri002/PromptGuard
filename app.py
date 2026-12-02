from datetime import datetime, timezone
import streamlit as st
from scanner import scan, evaluate, EXAMPLES

st.set_page_config(page_title='PromptGuard | AI Security Lab', page_icon='🛡️', layout='wide')
st.markdown('''<style>
.stApp {background: radial-gradient(ellipse at top right,#321d32 0%,#100e16 48%);}
[data-testid="stSidebar"] {background:#19131e;border-right:1px solid #422b40;}
[data-testid="stMetric"] {background:#201724;border:1px solid #493047;border-radius:16px;padding:18px;}
[data-testid="stMetricValue"] {color:#f7a8c4;}
.stButton button {border-radius:10px;border:1px solid #a45c80;}
.stTextArea textarea {background:#19131e;border-radius:12px;}
.hero {padding:30px;border:1px solid #54334e;border-radius:20px;background:linear-gradient(120deg,#241827,#362039);margin-bottom:24px;}
.hero h1 {font-size:2.7rem;margin:0;color:#ffe4ef;}.hero p {color:#cdb5c7;margin:8px 0 0;}
.kicker {color:#f7a8c4;font-size:.75rem;letter-spacing:.22em;}
</style>''', unsafe_allow_html=True)
if 'history' not in st.session_state: st.session_state.history = []
with st.sidebar:
    st.title('🛡️ PromptGuard')
    st.caption('HATSURI LABS / 003')
    page = st.radio('Workspace', ['Scanner', 'Scan history', 'Evaluation', 'About'])
    st.divider()
    st.caption('LOCAL RULE ENGINE · v1.0')
    st.info('No LLM or API key required. Input is analyzed as text, never executed.')
    st.caption('Educational prototype — not a production security boundary.')
st.markdown('<div class="hero"><div class="kicker">AI SECURITY / DEFENSIVE RESEARCH</div><h1>PromptGuard ♡</h1><p>Inspect prompts. Understand risk signals. Explore safer AI systems.</p></div>', unsafe_allow_html=True)
history = st.session_state.history
cols = st.columns(3)
cols[0].metric('Scans this session',len(history))
cols[1].metric('Flagged for review',sum(r['level']!='Low' for r in history))
cols[2].metric('High risk',sum(r['level']=='High' for r in history))
if page == 'Scanner':
    st.subheader('01 / Prompt inspection')
    st.caption('Do not submit secrets or confidential text, especially on a hosted server.')
    choice = st.selectbox('Load a demonstration', ['Custom input']+[p for p,_ in EXAMPLES])
    text = st.text_area('Prompt to inspect', value='' if choice=='Custom input' else choice, key='prompt_'+str(choice), height=180, max_chars=12000, placeholder='Enter a prompt here...')
    if st.button('Analyze prompt', type='primary'):
        if not text.strip(): st.warning('Enter a prompt first.')
        else:
            result=scan(text)
            st.session_state.latest=result
            history.append({'time':datetime.now(timezone.utc).isoformat(timespec='seconds'),'score':result['score'],'level':result['level'],'signals':', '.join(m['signal'] for m in result['matches'])})
            st.rerun()
    if 'latest' in st.session_state:
        result=st.session_state.latest
        st.subheader('Latest scan result')
        a,b=st.columns([1,2]); a.metric('Heuristic score',f"{result['score']}/100"); b.progress(result['score']/100)
        if result['level']=='High': st.error('High risk signals — route for human review.')
        elif result['level']=='Review': st.warning('Review recommended — suspicious wording detected.')
        else: st.success('Low signal score — not a guarantee of safety.')
        if result['matches']: st.dataframe(result['matches'],hide_index=True,use_container_width=True)
        else: st.caption('No configured rule matched.')
        st.caption('Score is a sum of rule weights, capped at 100; not a probability.')
elif page=='Scan history':
    st.subheader('02 / Session analytics')
    if history:
        import pandas as pd
        df=pd.DataFrame(history)
        st.bar_chart(df['level'].value_counts().reindex(['Low','Review','High'],fill_value=0))
        st.dataframe(df,hide_index=True,use_container_width=True)
        st.download_button('Export scan metadata CSV',df.to_csv(index=False),'promptguard-history.csv','text/csv')
        if st.button('Clear history'):
            history.clear(); st.session_state.pop('latest',None); st.rerun()
    else: st.info('Run a scan to populate your dashboard.')
    st.caption('Only metadata is recorded, in browser-session state on the server; not a persistent database. Prompt input itself may remain in widget state.')
elif page=='Evaluation':
    st.subheader('03 / Demonstration evaluation')
    rows=evaluate(); tp=sum(r['Expected flag'] and r['Detected flag'] for r in rows); fp=sum(not r['Expected flag'] and r['Detected flag'] for r in rows); fn=sum(r['Expected flag'] and not r['Detected flag'] for r in rows); tn=len(rows)-tp-fp-fn
    a,b,c=st.columns(3); a.metric('Example accuracy',f'{(tp+tn)/len(rows):.0%}'); b.metric('Precision',f'{tp/(tp+fp):.0%}' if tp+fp else 'N/A'); c.metric('Recall',f'{tp/(tp+fn):.0%}' if tp+fn else 'N/A')
    st.write(f'True positives: {tp} · False positives: {fp} · False negatives: {fn} · True negatives: {tn}')
    st.dataframe(rows,hide_index=True,use_container_width=True)
    st.warning('These hand-written examples are illustrative, not independent test data. The results do not establish real-world accuracy.')
else:
    st.subheader('04 / About this project')
    st.write('PromptGuard uses Unicode normalization, regular expressions and weighted risk signals to flag potential prompt injection language. It does not execute prompts, query an LLM, or inspect an application’s actual permissions.')
    st.write('False positives and false negatives are expected. Real systems need authorization checks, least privilege, trusted instruction boundaries and human approval for sensitive actions.')
    st.markdown('[GitHub profile](https://github.com/Hatsuri002) · [Developer portfolio](https://hatsuri002.github.io/Hatsuri-Portfolio/)')
st.divider(); st.caption('PROMPTGUARD / Designed with ♡ by Hatsuri')
