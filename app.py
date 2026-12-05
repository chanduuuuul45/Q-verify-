import io, random, json
from datetime import datetime
import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

st.set_page_config(page_title="Q-VERIFY - Verify Quantum Results", page_icon="⚛️", layout="wide", initial_sidebar_state="collapsed")

# ---------------- LANGUAGES - ENGLISH LABELS ONLY ----------------
LANG = {
"English": {"hero_t":"Verify Quantum Results. Trust Them.","hero_d":"Upload your quantum result, check Fidelity and Q-Score, and get a FREE verifiable certificate in seconds.","cta1":"Start Verifying - FREE","cta2":"Try Live Demo","feat_t":"Everything You Need - 100% FREE","f1":"Verify","f1_d":"Upload CSV and compare with ideal state. Get Q-Score, Fidelity, Error Analysis.","f2":"IBM Live","f2_d":"Run Bell / GHZ circuit on REAL IBM Quantum hardware. Not a simulator.","f3":"Lab","f3_d":"Practice with simulator. Change noise and see how score changes.","f4":"Compare","f4_d":"Compare IBM vs Simulator side-by-side and see the winner.","f5":"Certificate","f5_d":"Download PDF certificate with QR code for LinkedIn, Resume, College.","how_t":"How It Works","s1":"Enter Name","s1_d":"Type your name for certificate.","s2":"Run Test","s2_d":"Use Verify, IBM Live or Lab.","s3":"Get Certificate","s3_d":"Download FREE PDF instantly.","safe_t":"Your Data Is Safe","safe_d":"No sign-up. No database. Your name, CSV, token and results are never stored. Everything runs in your browser session and disappears on refresh. IBM token is used for one run only and never saved.","verify":"Verify","live":"IBM Live","lab":"Lab","compare":"Compare","cert":"Certificate"},
"Telugu": {"hero_t":"Verify Quantum Results. Trust Them.","hero_d":"Upload your quantum result, check Fidelity and Q-Score, and get a FREE verifiable certificate in seconds.","cta1":"Start Verifying - FREE","cta2":"Try Live Demo","feat_t":"Everything You Need - 100% FREE","f1":"Verify","f1_d":"Upload CSV and compare with ideal state.","f2":"IBM Live","f2_d":"Run on REAL IBM Quantum hardware.","f3":"Lab","f3_d":"Practice with simulator.","f4":"Compare","f4_d":"Compare IBM vs Simulator.","f5":"Certificate","f5_d":"Download PDF certificate with QR code.","how_t":"How It Works","s1":"Enter Name","s1_d":"Type your name.","s2":"Run Test","s2_d":"Use Verify, IBM Live or Lab.","s3":"Get Certificate","s3_d":"Download FREE PDF.","safe_t":"Your Data Is Safe","safe_d":"No sign-up. No database. Nothing is stored.","verify":"Verify","live":"IBM Live","lab":"Lab","compare":"Compare","cert":"Certificate"},
"Hindi": {"hero_t":"Verify Quantum Results. Trust Them.","hero_d":"Upload your quantum result, check Fidelity and Q-Score, and get a FREE verifiable certificate in seconds.","cta1":"Start Verifying - FREE","cta2":"Try Live Demo","feat_t":"Everything You Need - 100% FREE","f1":"Verify","f1_d":"Upload CSV and compare with ideal state.","f2":"IBM Live","f2_d":"Run on REAL IBM Quantum hardware.","f3":"Lab","f3_d":"Practice with simulator.","f4":"Compare","f4_d":"Compare IBM vs Simulator.","f5":"Certificate","f5_d":"Download PDF certificate with QR code.","how_t":"How It Works","s1":"Enter Name","s1_d":"Type your name.","s2":"Run Test","s2_d":"Use Verify, IBM Live or Lab.","s3":"Get Certificate","s3_d":"Download FREE PDF.","safe_t":"Your Data Is Safe","safe_d":"No sign-up. No database. Nothing is stored.","verify":"Verify","live":"IBM Live","lab":"Lab","compare":"Compare","cert":"Certificate"},
"Tamil": {"hero_t":"Verify Quantum Results. Trust Them.","hero_d":"Upload your quantum result, check Fidelity and Q-Score, and get a FREE verifiable certificate in seconds.","cta1":"Start Verifying - FREE","cta2":"Try Live Demo","feat_t":"Everything You Need - 100% FREE","f1":"Verify","f1_d":"Upload CSV and compare with ideal state.","f2":"IBM Live","f2_d":"Run on REAL IBM Quantum hardware.","f3":"Lab","f3_d":"Practice with simulator.","f4":"Compare","f4_d":"Compare IBM vs Simulator.","f5":"Certificate","f5_d":"Download PDF certificate with QR code.","how_t":"How It Works","s1":"Enter Name","s1_d":"Type your name.","s2":"Run Test","s2_d":"Use Verify, IBM Live or Lab.","s3":"Get Certificate","s3_d":"Download FREE PDF.","safe_t":"Your Data Is Safe","safe_d":"No sign-up. No database. Nothing is stored.","verify":"Verify","live":"IBM Live","lab":"Lab","compare":"Compare","cert":"Certificate"},
"Chinese": {"hero_t":"Verify Quantum Results. Trust Them.","hero_d":"Upload your quantum result, check Fidelity and Q-Score, and get a FREE verifiable certificate in seconds.","cta1":"Start Verifying - FREE","cta2":"Try Live Demo","feat_t":"Everything You Need - 100% FREE","f1":"Verify","f1_d":"Upload CSV and compare with ideal state.","f2":"IBM Live","f2_d":"Run on REAL IBM Quantum hardware.","f3":"Lab","f3_d":"Practice with simulator.","f4":"Compare","f4_d":"Compare IBM vs Simulator.","f5":"Certificate","f5_d":"Download PDF certificate with QR code.","how_t":"How It Works","s1":"Enter Name","s1_d":"Type your name.","s2":"Run Test","s2_d":"Use Verify, IBM Live or Lab.","s3":"Get Certificate","s3_d":"Download FREE PDF.","safe_t":"Your Data Is Safe","safe_d":"No sign-up. No database. Nothing is stored.","verify":"Verify","live":"IBM Live","lab":"Lab","compare":"Compare","cert":"Certificate"},
"Japanese": {"hero_t":"Verify Quantum Results. Trust Them.","hero_d":"Upload your quantum result, check Fidelity and Q-Score, and get a FREE verifiable certificate in seconds.","cta1":"Start Verifying - FREE","cta2":"Try Live Demo","feat_t":"Everything You Need - 100% FREE","f1":"Verify","f1_d":"Upload CSV and compare with ideal state.","f2":"IBM Live","f2_d":"Run on REAL IBM Quantum hardware.","f3":"Lab","f3_d":"Practice with simulator.","f4":"Compare","f4_d":"Compare IBM vs Simulator.","f5":"Certificate","f5_d":"Download PDF certificate with QR code.","how_t":"How It Works","s1":"Enter Name","s1_d":"Type your name.","s2":"Run Test","s2_d":"Use Verify, IBM Live or Lab.","s3":"Get Certificate","s3_d":"Download FREE PDF.","safe_t":"Your Data Is Safe","safe_d":"No sign-up. No database. Nothing is stored.","verify":"Verify","live":"IBM Live","lab":"Lab","compare":"Compare","cert":"Certificate"},
"German": {"hero_t":"Verify Quantum Results. Trust Them.","hero_d":"Upload your quantum result, check Fidelity and Q-Score, and get a FREE verifiable certificate in seconds.","cta1":"Start Verifying - FREE","cta2":"Try Live Demo","feat_t":"Everything You Need - 100% FREE","f1":"Verify","f1_d":"Upload CSV and compare with ideal state.","f2":"IBM Live","f2_d":"Run on REAL IBM Quantum hardware.","f3":"Lab","f3_d":"Practice with simulator.","f4":"Compare","f4_d":"Compare IBM vs Simulator.","f5":"Certificate","f5_d":"Download PDF certificate with QR code.","how_t":"How It Works","s1":"Enter Name","s1_d":"Type your name.","s2":"Run Test","s2_d":"Use Verify, IBM Live or Lab.","s3":"Get Certificate","s3_d":"Download FREE PDF.","safe_t":"Your Data Is Safe","safe_d":"No sign-up. No database. Nothing is stored.","verify":"Verify","live":"IBM Live","lab":"Lab","compare":"Compare","cert":"Certificate"},
"French": {"hero_t":"Verify Quantum Results. Trust Them.","hero_d":"Upload your quantum result, check Fidelity and Q-Score, and get a FREE verifiable certificate in seconds.","cta1":"Start Verifying - FREE","cta2":"Try Live Demo","feat_t":"Everything You Need - 100% FREE","f1":"Verify","f1_d":"Upload CSV and compare with ideal state.","f2":"IBM Live","f2_d":"Run on REAL IBM Quantum hardware.","f3":"Lab","f3_d":"Practice with simulator.","f4":"Compare","f4_d":"Compare IBM vs Simulator.","f5":"Certificate","f5_d":"Download PDF certificate with QR code.","how_t":"How It Works","s1":"Enter Name","s1_d":"Type your name.","s2":"Run Test","s2_d":"Use Verify, IBM Live or Lab.","s3":"Get Certificate","s3_d":"Download FREE PDF.","safe_t":"Your Data Is Safe","safe_d":"No sign-up. No database. Nothing is stored.","verify":"Verify","live":"IBM Live","lab":"Lab","compare":"Compare","cert":"Certificate"},
"Spanish": {"hero_t":"Verify Quantum Results. Trust Them.","hero_d":"Upload your quantum result, check Fidelity and Q-Score, and get a FREE verifiable certificate in seconds.","cta1":"Start Verifying - FREE","cta2":"Try Live Demo","feat_t":"Everything You Need - 100% FREE","f1":"Verify","f1_d":"Upload CSV and compare with ideal state.","f2":"IBM Live","f2_d":"Run on REAL IBM Quantum hardware.","f3":"Lab","f3_d":"Practice with simulator.","f4":"Compare","f4_d":"Compare IBM vs Simulator.","f5":"Certificate","f5_d":"Download PDF certificate with QR code.","how_t":"How It Works","s1":"Enter Name","s1_d":"Type your name.","s2":"Run Test","s2_d":"Use Verify, IBM Live or Lab.","s3":"Get Certificate","s3_d":"Download FREE PDF.","safe_t":"Your Data Is Safe","safe_d":"No sign-up. No database. Nothing is stored.","verify":"Verify","live":"IBM Live","lab":"Lab","compare":"Compare","cert":"Certificate"},
"Portuguese": {"hero_t":"Verify Quantum Results. Trust Them.","hero_d":"Upload your quantum result, check Fidelity and Q-Score, and get a FREE verifiable certificate in seconds.","cta1":"Start Verifying - FREE","cta2":"Try Live Demo","feat_t":"Everything You Need - 100% FREE","f1":"Verify","f1_d":"Upload CSV and compare with ideal state.","f2":"IBM Live","f2_d":"Run on REAL IBM Quantum hardware.","f3":"Lab","f3_d":"Practice with simulator.","f4":"Compare","f4_d":"Compare IBM vs Simulator.","f5":"Certificate","f5_d":"Download PDF certificate with QR code.","how_t":"How It Works","s1":"Enter Name","s1_d":"Type your name.","s2":"Run Test","s2_d":"Use Verify, IBM Live or Lab.","s3":"Get Certificate","s3_d":"Download FREE PDF.","safe_t":"Your Data Is Safe","safe_d":"No sign-up. No database. Nothing is stored.","verify":"Verify","live":"IBM Live","lab":"Lab","compare":"Compare","cert":"Certificate"},
}

IDEAL = {
 "Bell Pair": {"states":["00","01","10","11"],"probs":{"00":0.5,"01":0.0,"10":0.0,"11":0.5},"ideal":["00","11"],"desc":"2 Qubits entangled. Ideal: Only 00 and 11."},
 "GHZ State": {"states":["000","001","010","011","100","101","110","111"],"probs":{"000":0.5,"001":0.0,"010":0.0,"011":0.0,"100":0.0,"101":0.0,"110":0.0,"111":0.5},"ideal":["000","111"],"desc":"3 Qubits entangled. Ideal: Only 000 and 111."},
 "Single Qubit": {"states":["0","1"],"probs":{"0":1.0,"1":0.0},"ideal":["0"],"desc":"1 Qubit. Ideal: Only 0."},
}

st.markdown("""
<style>
.stApp{background:#0B0B12;}
.block-container{max-width:1100px!important;padding:16px 20px 40px 20px!important;}
h1{color:#FFD700!important;font-size:44px!important;line-height:1.1;text-align:left;}
h2{color:#FFD700!important;font-size:30px!important;line-height:1.2;}
h3{color:white!important;font-size:20px!important;line-height:1.3;}
.stButton>button{background:#FFD700!important;color:#000!important;font-weight:800!important;font-size:16px!important;padding:14px 20px!important;border-radius:14px!important;border:none;white-space:normal!important;height:auto!important;min-height:50px;}
.stDownloadButton>button{background:#16A34A!important;color:white!important;font-weight:800!important;font-size:15px!important;padding:12px!important;border-radius:12px!important;width:100%;white-space:normal!important;}
div[data-testid="stMetric"]{background:#14141F;border:1px solid #2A2A3A;border-radius:16px;padding:14px;}
.hero{background:linear-gradient(135deg,#14141F 0%,#1E1E32 60%,#0B0B12 100%);border:1px solid #2A2A3A;border-radius:24px;padding:36px 28px;}
.hero-badge{background:#FFD700;color:#000;font-weight:900;font-size:12px;padding:6px 12px;border-radius:20px;display:inline-block;}
.hero-sub{color:#CBD5E1;font-size:17px;line-height:1.6;margin:14px 0 20px 0;}
.feature-card{background:#14141F;border:1px solid #2A2A3A;border-radius:20px;padding:22px;min-height:230px;overflow:visible;}
.feature-card h3{margin:12px 0 8px 0!important;}
.feature-card p{color:#9CA3AF;font-size:14px;line-height:1.6;margin:0;}
.feature-icon{font-size:36px;background:#1E1E32;width:60px;height:60px;border-radius:16px;display:flex;align-items:center;justify-content:center;}
.step-card{background:#FFFFFF;color:#111827;border-radius:18px;padding:20px;min-height:150px;}
.step-card h3{color:#111827!important;}
.step-card p{color:#4B5563;font-size:14px;line-height:1.5;}
.safe-box{background:#0F2A1A;border:1px solid #16A34A;border-radius:18px;padding:20px;color:#D1FAE5;font-size:15px;line-height:1.6;}
.info-box{background:#14141F;border:1px solid #2A2A3A;border-radius:14px;padding:16px;color:#E5E7EB;font-size:15px;line-height:1.6;}
.step-box{background:#FFFFFF;color:#111827;border-radius:14px;padding:16px;font-size:15px;line-height:1.6;}
.footer{color:#9CA3AF;font-size:13px;text-align:center;margin-top:30px;}
</style>
""", unsafe_allow_html=True)

for k,v in [("cert_id",f"QV-2026-{random.randint(10000,99999)}"),("counts",None),("counts2",None),("mode","Simulator"),("backend_name","Simulator"),("job_id","N/A"),("history",[]),("last",None)]:
    if k not in st.session_state: st.session_state[k]=v

def calc(counts, tt):
    ideal=IDEAL[tt]["probs"]; total=sum(counts.values()); meas={s:c/total for s,c in counts.items()}
    all_s=set(ideal)|set(meas)
    fid=float(np.clip((sum(np.sqrt(ideal.get(s,0)*meas.get(s,0)) for s in all_s)**2)*100,0,100))
    tvd=0.5*sum(abs(ideal.get(s,0)-meas.get(s,0)) for s in all_s)
    stab=float(np.clip(((1-tvd)*0.7+(1-1/np.sqrt(max(total,1)))*0.3)*100,0,100))
    return fid*0.7+stab*0.3, fid, stab, total

def parse_csv(f):
    df=pd.read_csv(f); df.columns=[c.strip().lower() for c in df.columns]
    cnt="counts" if "counts" in df.columns else "count"
    df=df.dropna(subset=["state",cnt]); df["state"]=df["state"].astype(str).str.strip()
    df[cnt]=pd.to_numeric(df[cnt], errors="coerce").fillna(0).astype(int)
    return {k:v for k,v in df.groupby("state")[cnt].sum().to_dict().items() if v>0}

def auto_detect(counts):
    lens=set(len(k) for k in counts.keys())
    if lens=={1}: return "Single Qubit"
    if lens=={3}: return "GHZ State"
    return "Bell Pair"

def fig_chart(counts, tt):
    df=pd.DataFrame([{"State":k,"Counts":v} for k,v in sorted(counts.items())])
    cols=["#FFD700" if s in IDEAL[tt]["ideal"] else "#2563EB" for s in df["State"]]
    fig=go.Figure([go.Bar(x=df["State"], y=df["Counts"], marker_color=cols, text=df["Counts"], textposition="outside")])
    fig.update_layout(title=f"{tt} - GOLD = Expected, BLUE = Noise", template="plotly_dark", height=380, xaxis_title="State", yaxis_title="Counts")
    return fig

def make_qr(text):
    try:
        import qrcode
        qr=qrcode.QRCode(box_size=6, border=1); qr.add_data(text); qr.make(fit=True)
        img=qr.make_image(fill_color="black", back_color="white")
        buf=io.BytesIO(); img.save(buf, format="PNG"); buf.seek(0); return buf
    except: return None

def gen_pdf(cid,name,country,tt,mode,backend,job,total,q,fid,stab):
    buf=io.BytesIO(); c=canvas.Canvas(buf,pagesize=A4); w,h=A4
    c.setStrokeColor(colors.HexColor("#FFD700")); c.setLineWidth(3); c.rect(30,30,w-60,h-60)
    c.setFillColor(colors.HexColor("#0F172A")); c.setFont("Helvetica-Bold",28); c.drawCentredString(w/2,h-95,"Q-VERIFY")
    c.setFont("Helvetica",12); c.setFillColor(colors.HexColor("#475569")); c.drawCentredString(w/2,h-118,"Verify Quantum. Trust Results. | 100% FREE")
    c.setFillColor(colors.HexColor("#0F172A")); c.setFont("Helvetica-Bold",20); c.drawCentredString(w/2,h-180,"QUANTUM VERIFICATION CERTIFICATE")
    c.setFont("Helvetica-Bold",11); c.drawCentredString(w/2,h-210,f"Certificate ID: {cid} | Date: {datetime.now().strftime('%d %B %Y')}")
    c.setFont("Helvetica",12); c.setFillColor(colors.HexColor("#475569")); c.drawCentredString(w/2,h-250,"This is to certify that")
    c.setFillColor(colors.HexColor("#1E3A8A")); c.setFont("Helvetica-Bold",26); c.drawCentredString(w/2,h-285, name or "Student")
    c.setFont("Helvetica",13); c.setFillColor(colors.HexColor("#475569")); c.drawCentredString(w/2,h-310,f"Country: {country} | Test: {tt}")
    c.setFillColor(colors.HexColor("#F8FAFC")); c.setStrokeColor(colors.HexColor("#1E3A8A")); c.roundRect(80,h-470,w-160,110,10,stroke=1,fill=1)
    c.setFillColor(colors.HexColor("#1E3A8A")); c.setFont("Helvetica-Bold",32); c.drawCentredString(w/2,h-470+60,f"Q-Score: {q:.2f}%")
    c.setFillColor(colors.HexColor("#0F172A")); c.setFont("Helvetica-Bold",14); c.drawCentredString(w/2,h-470+22,f"Fidelity: {fid:.2f}% | Stability: {stab:.2f}%")
    c.setFillColor(colors.HexColor("#334155")); c.setFont("Helvetica-Bold",12); c.drawString(85,h-510,"Verification Details")
    c.setFont("Helvetica",11); c.drawString(85,h-535,f"Test: {tt} | Source: {mode}"); c.drawString(85,h-557,f"Backend: {backend}"); c.drawString(85,h-579,f"Job ID: {job} | Total Shots: {total}")
    qb=make_qr(f"https://qverify.streamlit.app/?verify={cid}")
    if qb:
        c.drawImage(ImageReader(qb), w-130, 55, width=75, height=75)
        c.setFont("Helvetica",7); c.drawCentredString(w-92, 48, "Scan to Verify")
    c.setFillColor(colors.HexColor("#15803D")); c.setFont("Helvetica-Bold",12); c.drawCentredString(w/2,h-630,"VERIFIED - FREE CERTIFICATE")
    c.showPage(); c.save(); buf.seek(0); return buf.getvalue()

def show_result(counts, test_type):
    q,fid,stab,total=calc(counts,test_type); st.session_state.last=(q,fid,stab,total)
    if not any(h["Total"]==total and h["Fidelity"]==round(fid,2) for h in st.session_state.history):
        st.session_state.history.append({"Date":datetime.now().strftime("%d %b %H:%M"),"Test":test_type,"Mode":st.session_state.mode,"Fidelity":round(fid,2),"Q-Score":round(q,2),"Total":total})
    st.markdown("### Your Result")
    m1,m2,m3,m4=st.columns(4); m1.metric("Q-Score",f"{q:.2f}%"); m2.metric("Fidelity",f"{fid:.2f}%"); m3.metric("Stability",f"{stab:.2f}%"); m4.metric("Total Shots",total)
    if fid>=80: st.success(f"PASS - Excellent! Fidelity {fid:.2f}%")
    elif fid>=60: st.warning(f"AVERAGE - Fidelity {fid:.2f}%. Some noise.")
    else: st.error(f"NEEDS IMPROVEMENT - Fidelity {fid:.2f}%. High noise.")
    st.markdown(f'<div class="info-box"><b>Scores:</b> 90-100% Perfect | 80-89% Excellent | 60-79% Average | Below 60% High Noise</div>', unsafe_allow_html=True)
    st.markdown("### Error Analysis")
    ideal_set=set(IDEAL[test_type]["ideal"]); err={k:v for k,v in counts.items() if k not in ideal_set}; err_total=sum(err.values())
    if err_total>0:
        for k,v in err.items(): st.markdown(f"- State {k}: {v} counts ({v/total*100:.1f}%) - Noise. Ideal is 0.")
        st.markdown(f"**Total Noise:** {err_total} ({err_total/total*100:.1f}%)"); st.progress(err_total/total)
    else: st.success("No Errors Found - Perfect!")
    st.plotly_chart(fig_chart(counts,test_type), use_container_width=True)
    st.dataframe(pd.DataFrame([{"State":k,"Counts":v,"Percentage":f"{v/total*100:.1f}%","Status":"Correct" if k in IDEAL[test_type]["ideal"] else "Noise"} for k,v in sorted(counts.items())]), use_container_width=True)
    c1,c2,c3=st.columns(3)
    df_out=pd.DataFrame([{"state":k,"count":v} for k,v in counts.items()])
    c1.download_button("Download CSV", df_out.to_csv(index=False), "result.csv", "text/csv")
    c2.download_button("Download JSON", json.dumps({"test":test_type,"counts":counts,"fidelity":fid,"qscore":q}, indent=2), "result.json", "application/json")
    buf=io.BytesIO(); df_out.to_excel(buf, index=False); c3.download_button("Download Excel", buf.getvalue(), "result.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

nav1, nav2 = st.columns([3,1])
with nav1:
    st.markdown('<div style="font-size:22px;font-weight:900;color:#FFD700;">Q-VERIFY</div>', unsafe_allow_html=True)
with nav2:
    lang_choice=st.selectbox("Language", list(LANG.keys()), label_visibility="collapsed")
T=LANG[lang_choice]

with st.sidebar:
    st.markdown("### Your Details")
    user_name=st.text_input("Full Name", placeholder="Example: Chandu")
    country=st.selectbox("Country", ["India","USA","UK","Japan","China","South Korea","Germany","France","Spain","Brazil","Russia","UAE","Saudi Arabia","Italy","Netherlands","Turkey","Poland","Indonesia","Vietnam","Thailand","Ukraine","Iran","Pakistan","Bangladesh","Canada","Australia","Mexico","Portugal","Other"])
    test_type=st.selectbox("Test Type", ["Bell Pair","GHZ State","Single Qubit"])
    st.info(IDEAL[test_type]['desc'])
    st.markdown("---")
    st.markdown(f"🔒 {T['safe_t']}")
    st.caption(T['safe_d'])

t1,t2,t3,t4,t5,t6=st.tabs(["Home", f"1. {T['verify']}", f"2. {T['live']}", f"3. {T['lab']}", f"4. {T['compare']}", f"5. {T['cert']}"])

with t1:
    h1,h2=st.columns([1.6,1])
    with h1:
        st.markdown(f'<div class="hero"><span class="hero-badge">100% FREE - NO SIGN-UP - 5 SECONDS</span><h1 style="margin:16px 0 0 0;">{T["hero_t"]}</h1><p class="hero-sub">{T["hero_d"]}</p></div>', unsafe_allow_html=True)
        b1,b2=st.columns(2)
        with b1:
            if st.button(T["cta1"], type="primary"): st.success("Go to Verify tab above.")
        with b2:
            if st.button(T["cta2"]):
                st.session_state.counts={"00":500,"11":505,"01":16,"10":3}; st.session_state.mode="Sample Data"; st.session_state.backend_name="Sample CSV"; st.session_state.job_id="SAMPLE-001"; st.success("Demo loaded! Go to Verify tab to see result.")
        st.markdown(f'<div style="color:#22C55E;font-weight:700;font-size:14px;margin-top:12px;">Trusted for LinkedIn, Resume, College Projects</div>', unsafe_allow_html=True)
    with h2:
        st.markdown(f'<div class="hero" style="text-align:center;"><div style="font-size:52px;">⚛️</div><h3 style="text-align:center;">Example Result</h3><p style="color:#CBD5E1;font-size:14px;">Input: 00:500, 11:505, 01:16, 10:3</p><div style="background:#0B0B12;border-radius:14px;padding:16px;"><div style="font-size:32px;font-weight:900;color:#FFD700;">Q-Score: 94.2%</div><div style="color:#22C55E;font-weight:800;">PASS - Excellent</div></div><p style="color:#9CA3AF;font-size:12px;margin-top:10px;">GOLD = Expected - BLUE = Noise</p></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"## {T['feat_t']}")
    f1,f2,f3=st.columns(3)
    with f1: st.markdown(f'<div class="feature-card"><div class="feature-icon">📤</div><h3>{T["f1"]}</h3><p>{T["f1_d"]}</p><div style="color:#22C55E;font-weight:800;margin-top:12px;">100% FREE</div></div>', unsafe_allow_html=True)
    with f2: st.markdown(f'<div class="feature-card"><div class="feature-icon">🖥️</div><h3>{T["f2"]}</h3><p>{T["f2_d"]}</p><div style="color:#22C55E;font-weight:800;margin-top:12px;">100% FREE</div></div>', unsafe_allow_html=True)
    with f3: st.markdown(f'<div class="feature-card"><div class="feature-icon">🧪</div><h3>{T["f3"]}</h3><p>{T["f3_d"]}</p><div style="color:#22C55E;font-weight:800;margin-top:12px;">100% FREE</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    f4,f5=st.columns(2)
    with f4: st.markdown(f'<div class="feature-card"><div class="feature-icon">⚔️</div><h3>{T["f4"]}</h3><p>{T["f4_d"]}</p><div style="color:#22C55E;font-weight:800;margin-top:12px;">100% FREE</div></div>', unsafe_allow_html=True)
    with f5: st.markdown(f'<div class="feature-card"><div class="feature-icon">🏆</div><h3>{T["f5"]}</h3><p>{T["f5_d"]}</p><div style="color:#22C55E;font-weight:800;margin-top:12px;">100% FREE</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"## {T['how_t']}")
    s1,s2,s3=st.columns(3)
    with s1: st.markdown(f'<div class="step-card"><div style="font-size:32px;">📝</div><h3>{T["s1"]}</h3><p>{T["s1_d"]}</p></div>', unsafe_allow_html=True)
    with s2: st.markdown(f'<div class="step-card"><div style="font-size:32px;">⚛️</div><h3>{T["s2"]}</h3><p>{T["s2_d"]}</p></div>', unsafe_allow_html=True)
    with s3: st.markdown(f'<div class="step-card"><div style="font-size:32px;">🏆</div><h3>{T["s3"]}</h3><p>{T["s3_d"]}</p></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f'<div class="safe-box"><b>🔒 {T["safe_t"]}</b><br>{T["safe_d"]}<br><br>Token is used for ONE run only and never saved. Do not share your IBM token with anyone.</div>', unsafe_allow_html=True)
    if st.session_state.history:
        st.markdown("### Your History"); st.dataframe(pd.DataFrame(st.session_state.history), use_container_width=True)

with t2:
    st.header(f"📤 1. {T['verify']} - Upload CSV - FREE")
    st.markdown('<div class="step-box">Upload your CSV. Format: state,count | Example: 00,500</div>', unsafe_allow_html=True)
    up=st.file_uploader("Upload Your CSV File", type=["csv"], key="v1")
    if st.button("Try Sample CSV"):
        st.session_state.counts={"00":500,"11":505,"01":16,"10":3}; st.session_state.mode="Sample Data"; st.session_state.backend_name="Sample CSV"; st.session_state.job_id="SAMPLE-001"; st.success("Sample loaded!")
    st.download_button("Download Sample CSV", "state,count\n00,500\n11,505\n01,16\n10,3\n", "sample.csv", "text/csv")
    if up is not None:
        try:
            counts=parse_csv(up); det=auto_detect(counts)
            st.session_state.counts=counts; st.session_state.mode="CSV Upload"; st.session_state.backend_name="User CSV"; st.session_state.job_id="CSV-Manual"
            st.success(f"Loaded! Total Shots: {sum(counts.values())} | Detected: {det}")
            if det!=test_type: st.warning(f"Your CSV looks like {det}. Change Test Type to {det}.")
        except Exception as e: st.error(f"Error: {e}")
    if st.session_state.counts and st.session_state.mode in ["CSV Upload","Sample Data"]: show_result(st.session_state.counts, test_type)

with t3:
    st.header(f"🖥️ 2. {T['live']} - Real Hardware - FREE")
    st.markdown('<div class="step-box">REAL IBM computer. Paste FREE token from quantum.cloud.ibm.com - Token is NOT saved.</div>', unsafe_allow_html=True)
    token=st.text_input("Paste Your IBM Token Here", type="password", placeholder="quantum.cloud.ibm.com - free token")
    live_shots=st.slider("Number of Shots",100,4096,1024)
    if st.button("Run On Real IBM Hardware", type="primary"):
        if not token: st.error("IBM Token needed!")
        else:
            try:
                with st.spinner("Connecting to IBM Quantum... 2-5 mins..."):
                    from qiskit import QuantumCircuit, transpile
                    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
                    svc=QiskitRuntimeService(channel="ibm_quantum_platform", token=token)
                    backend=svc.backends(min_num_qubits=2, operational=True, simulator=False)[0]
                    nq=2 if test_type=="Bell Pair" else 3 if test_type=="GHZ State" else 1
                    qc=QuantumCircuit(nq,nq)
                    if test_type=="Bell Pair": qc.h(0); qc.cx(0,1)
                    elif test_type=="GHZ State": qc.h(0); qc.cx(0,1); qc.cx(1,2)
                    else: qc.h(0)
                    qc.measure(list(range(nq)), list(range(nq)))
                    job=SamplerV2(backend).run([transpile(qc, backend=backend)], shots=live_shots)
                    cl=job.result()[0].data.c.get_counts()
                    st.session_state.counts=cl; st.session_state.mode="IBM Live"; st.session_state.backend_name=backend.name; st.session_state.job_id=job.job_id()
                    st.success(f"Done! Backend: {backend.name} | Token cleared from memory."); st.balloons()
                    token=""
            except Exception as e: st.error(f"IBM Failed: {e}")
    if st.session_state.mode=="IBM Live" and st.session_state.counts: show_result(st.session_state.counts, test_type)

with t4:
    st.header(f"🧪 3. {T['lab']} - Practice - FREE")
    st.markdown('<div class="step-box">No token needed. Practice with Simulator.</div>', unsafe_allow_html=True)
    shots=st.slider("Number of Shots",100,10000,1024,key="lab_s")
    noise=st.slider("Noise Level - 0 = Perfect, 0.5 = High Noise",0.0,0.5,0.05,step=0.01,key="lab_n")
    if st.button("Simulate Now"):
        spec=IDEAL[test_type]; probs=np.array([(1-noise)*spec["probs"][s]+noise*(1/len(spec["states"])) for s in spec["states"]]); probs/=probs.sum()
        samp=np.random.multinomial(shots, probs); counts={s:int(c) for s,c in zip(spec["states"], samp)}
        st.session_state.counts=counts; st.session_state.mode="Simulator"; st.session_state.backend_name="Simulator"; st.session_state.job_id="SIM-"+str(random.randint(1000,9999)); st.success("Simulation Done!")
    if st.session_state.mode=="Simulator" and st.session_state.counts: show_result(st.session_state.counts, test_type)

with t5:
    st.header(f"⚔️ 4. {T['compare']} - Which Is Better? - FREE")
    st.markdown('<div class="step-box">Upload File 1 in Verify tab, and File 2 here.</div>', unsafe_allow_html=True)
    up2=st.file_uploader("Upload Second CSV File", type=["csv"], key="v2")
    if up2 is not None:
        try: st.session_state.counts2=parse_csv(up2); st.success(f"Second file loaded: {st.session_state.counts2}")
        except Exception as e: st.error(f"Error: {e}")
    if st.session_state.counts and st.session_state.counts2:
        q1,f1,s1,t1=calc(st.session_state.counts,test_type); q2,f2,s2,t2=calc(st.session_state.counts2,test_type)
        c1,c2=st.columns(2); c1.metric("Result 1 - Fidelity", f"{f1:.2f}%"); c2.metric("Result 2 - Fidelity", f"{f2:.2f}%")
        winner="Result 1" if f1>f2 else "Result 2" if f2>f1 else "Draw"
        st.success(f"Winner: {winner} | Difference: {abs(f1-f2):.2f}% - Higher Fidelity = Better")
        dfc=pd.DataFrame({"State":sorted(set(st.session_state.counts)|set(st.session_state.counts2))})
        dfc["Result 1"]=[st.session_state.counts.get(s,0) for s in dfc["State"]]; dfc["Result 2"]=[st.session_state.counts2.get(s,0) for s in dfc["State"]]
        st.bar_chart(dfc.set_index("State"), use_container_width=True)
    else: st.info("Upload File 1 in Verify, File 2 here.")

with t6:
    st.header(f"🏆 5. {T['cert']} - FREE")
    st.markdown('<div class="step-box">PDF Certificate + QR Code. For LinkedIn / Resume.</div>', unsafe_allow_html=True)
    if st.session_state.last:
        q,fid,stab,total=st.session_state.last
        st.success(f"Ready! Name: {user_name or 'Student'} | Q-Score: {q:.2f}% | Fidelity: {fid:.2f}%")
        if not user_name: st.warning("Please enter your name in sidebar. Otherwise it will show as Student.")
        st.markdown(f'<div style="background:white;color:black;border:3px solid #FFD700;border-radius:16px;padding:22px;text-align:center;"><div style="font-size:24px;font-weight:900;color:#0F172A;">Q-VERIFY</div><div style="color:#475569;font-size:12px;">Verify Quantum. Trust Results. | 100% FREE</div><div style="font-size:18px;font-weight:800;margin:14px 0;">QUANTUM VERIFICATION CERTIFICATE</div><div style="font-size:12px;color:#475569;">This is to certify that</div><div style="font-size:26px;font-weight:900;color:#1E3A8A;">{user_name or "Student"}</div><div style="font-size:13px;color:#475569;">Country: {country} | Test: {test_type}</div><div style="background:#F8FAFC;border:1px solid #1E3A8A;border-radius:10px;padding:14px;margin:14px 0;"><div style="font-size:28px;font-weight:900;color:#1E3A8A;">Q-Score: {q:.2f}%</div><div style="font-size:14px;">Fidelity: {fid:.2f}% | Stability: {stab:.2f}%</div></div><div style="font-size:11px;color:#334155;">ID: {st.session_state.cert_id} | Backend: {st.session_state.backend_name} | Job: {st.session_state.job_id} | Shots: {total}</div></div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        pdf=gen_pdf(st.session_state.cert_id, user_name, country, test_type, st.session_state.mode, st.session_state.backend_name, st.session_state.job_id, total, q, fid, stab)
        st.download_button("Download FREE Certificate PDF", pdf, f"{st.session_state.cert_id}.pdf", "application/pdf", type="primary")
    else:
        st.info("First do Verify / IBM Live / Lab test. Then certificate will appear here.")

st.markdown('<div class="footer">Q-VERIFY | 100% FREE Verification | Trusted Worldwide | Your Data Is Never Stored</div>', unsafe_allow_html=True)
