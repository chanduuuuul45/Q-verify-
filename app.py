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

st.set_page_config(page_title="Q-VERIFY PRO", page_icon="⚛️", layout="wide")

# ---------- ALL COUNTRIES LANGUAGES ----------
LANG = {
"English - USA / UK / Canada / Australia": {"why_t":"Why Use Q-Verify?","why_d":"Q-Verify checks if your quantum result is real.","p1":"Real Hardware - Run on REAL IBM Quantum Computer.","p2":"Transparent Results - Full Graph + Error.","p3":"FREE Certificate - PDF + QR Code.","p4":"No Sign-Up - Start in 5 Seconds.","p5":"Trusted Worldwide - For LinkedIn, Resume, College."},
"Telugu (తెలుగు) - India": {"why_t":"Q-Verify Enduku Vadali?","why_d":"Q-Verify quantum result correct na kada ani check chestundi.","p1":"Real Hardware - Nijamaina IBM Computer lo run.","p2":"Transparent Results - Full Graph + Error.","p3":"FREE Certificate - PDF + QR Code.","p4":"No Sign-Up - 5 Sec lo start.","p5":"Trusted Worldwide - LinkedIn, Resume kosam."},
"Hindi (हिंदी) - India": {"why_t":"Q-Verify Kyun Use Karein?","why_d":"Q-Verify quantum result sahi hai ya nahi check karta hai.","p1":"Real Hardware - Asli IBM Computer par run.","p2":"Transparent Results - Pura Graph + Error.","p3":"FREE Certificate - PDF + QR Code.","p4":"No Sign-Up - 5 Sec me start.","p5":"Trusted Worldwide - LinkedIn, Resume ke liye."},
"Tamil (தமிழ்) - India": {"why_t":"Q-Verify Yen Payanpaduthanum?","why_d":"Q-Verify quantum result unmaiya check seiyum.","p1":"Real Hardware - Unmaiyana IBM Computeril run.","p2":"Transparent Results - Full Graph + Error.","p3":"FREE Certificate - PDF + QR Code.","p4":"No Sign-Up - 5 Secil start.","p5":"Trusted Worldwide - LinkedIn, Resume kaga."},
"Chinese (中文) - China": {"why_t":"为什么使用 Q-Verify？","why_d":"Q-Verify 帮助检查量子结果是否真实。","p1":"真实硬件 - 在真正的 IBM 上运行。","p2":"透明结果 - 完整图表和错误分析。","p3":"免费证书 - PDF + 二维码。","p4":"无需注册 - 5 秒开始。","p5":"全球信赖 - 适用于 LinkedIn、简历。"},
"Japanese (日本語) - Japan": {"why_t":"Q-Verify を使う理由は？","why_d":"Q-Verifyは量子結果が本物か確認できます。","p1":"リアルハードウェア - 実際のIBMで実行。","p2":"透明な結果 - グラフとエラー表示。","p3":"無料証明書 - PDF + QRコード。","p4":"登録不要 - 5秒で開始。","p5":"世界中で信頼 - LinkedIn、履歴書用。"},
"Korean (한국어) - South Korea": {"why_t":"Q-Verify를 왜 사용해야 하나요?","why_d":"Q-Verify는 양자 결과가 진짜인지 확인합니다.","p1":"실제 하드웨어 - 실제 IBM에서 실행.","p2":"투명한 결과 - 그래프 + 오류 분석.","p3":"무료 인증서 - PDF + QR 코드.","p4":"가입 불필요 - 5초 만에 시작.","p5":"전 세계 신뢰 - LinkedIn, 이력서용."},
"German (Deutsch) - Germany": {"why_t":"Warum Q-Verify Verwenden?","why_d":"Q-Verify prüft, ob ein Quantenergebnis echt ist.","p1":"Echte Hardware - Auf echtem IBM Computer.","p2":"Transparente Ergebnisse - Grafik + Fehler.","p3":"Kostenloses Zertifikat - PDF + QR-Code.","p4":"Keine Anmeldung - In 5 Sekunden starten.","p5":"Weltweit Vertraut - Für LinkedIn, Lebenslauf."},
"French (Français) - France": {"why_t":"Pourquoi Utiliser Q-Verify?","why_d":"Q-Verify vérifie si un résultat quantique est réel.","p1":"Matériel Réel - Sur vrai ordinateur IBM.","p2":"Résultats Transparents - Graphique + Erreurs.","p3":"Certificat Gratuit - PDF + QR Code.","p4":"Sans Inscription - En 5 secondes.","p5":"Approuvé Mondialement - Pour LinkedIn, CV."},
"Spanish (Español) - Spain / Mexico": {"why_t":"¿Por qué usar Q-Verify?","why_d":"Q-Verify comprueba si un resultado cuántico es real.","p1":"Hardware Real - En computadora IBM real.","p2":"Resultados Transparentes - Gráfico + Errores.","p3":"Certificado Gratis - PDF + QR.","p4":"Sin Registro - En 5 segundos.","p5":"Confiado en el Mundo - Para LinkedIn, CV."},
"Portuguese (Português) - Brazil": {"why_t":"Por Que Usar o Q-Verify?","why_d":"O Q-Verify verifica se um resultado quântico é real.","p1":"Hardware Real - Em computador IBM real.","p2":"Resultados Transparentes - Gráfico + Erros.","p3":"Certificado Grátis - PDF + QR Code.","p4":"Sem Cadastro - Em 5 segundos.","p5":"Confiável no Mundo - Para LinkedIn, Currículo."},
"Russian (Русский) - Russia": {"why_t":"Почему Использовать Q-Verify?","why_d":"Q-Verify проверяет, является ли квантовый результат реальным.","p1":"Реальное Оборудование - На настоящем IBM.","p2":"Прозрачные Результаты - График + Ошибки.","p3":"Бесплатный Сертификат - PDF + QR-код.","p4":"Без Регистрации - За 5 секунд.","p5":"Доверие Во Всем Мире - Для LinkedIn, резюме."},
"Arabic (العربية) - UAE / Saudi": {"why_t":"لماذا تستخدم Q-Verify؟","why_d":"يتحقق Q-Verify مما إذا كانت النتيجة الكمومية حقيقية.","p1":"أجهزة حقيقية - على كمبيوتر IBM الحقيقي.","p2":"نتائج شفافة - رسم بياني + أخطاء.","p3":"شهادة مجانية - PDF + رمز QR.","p4":"بدون تسجيل - في 5 ثوانٍ.","p5":"موثوق عالمياً - لـ LinkedIn والسيرة الذاتية."},
"Italian (Italiano) - Italy": {"why_t":"Perché Usare Q-Verify?","why_d":"Q-Verify verifica se un risultato quantistico è reale.","p1":"Hardware Reale - Su vero computer IBM.","p2":"Risultati Trasparenti - Grafico + Errori.","p3":"Certificato Gratuito - PDF + QR Code.","p4":"Nessuna Registrazione - In 5 secondi.","p5":"Fidato Nel Mondo - Per LinkedIn, CV."},
"Turkish (Türkçe) - Turkey": {"why_t":"Neden Q-Verify Kullanmalı?","why_d":"Q-Verify kuantum sonucunun gerçek olup olmadığını kontrol eder.","p1":"Gerçek Donanım - Gerçek IBM Bilgisayarda.","p2":"Şeffaf Sonuçlar - Grafik + Hata.","p3":"Ücretsiz Sertifika - PDF + QR Kod.","p4":"Kayıt Yok - 5 Saniyede Başla.","p5":"Dünya Çapında Güvenilir - LinkedIn, CV için."},
"Indonesian - Indonesia": {"why_t":"Kenapa Pakai Q-Verify?","why_d":"Q-Verify mengecek apakah hasil kuantum itu nyata.","p1":"Hardware Asli - Di Komputer IBM asli.","p2":"Hasil Transparan - Grafik + Error.","p3":"Sertifikat Gratis - PDF + QR Code.","p4":"Tanpa Daftar - Mulai dalam 5 Detik.","p5":"Dipercaya Dunia - Untuk LinkedIn, CV."},
"Vietnamese - Vietnam": {"why_t":"Tại Sao Dùng Q-Verify?","why_d":"Q-Verify kiểm tra kết quả lượng tử có thật không.","p1":"Phần Cứng Thật - Trên máy IBM thật.","p2":"Kết Quả Minh Bạch - Biểu đồ + Lỗi.","p3":"Chứng Chỉ Miễn Phí - PDF + QR.","p4":"Không Cần Đăng Ký - Bắt đầu trong 5 giây.","p5":"Tin Cậy Toàn Cầu - Cho LinkedIn, CV."},
"Thai - Thailand": {"why_t":"ทำไมต้องใช้ Q-Verify?","why_d":"Q-Verify ตรวจสอบว่าผลควอนตัมเป็นของจริงหรือไม่","p1":"ฮาร์ดแวร์จริง - บนคอมพิวเตอร์ IBM จริง","p2":"ผลลัพธ์โปร่งใส - กราฟ + ข้อผิดพลาด","p3":"ใบรับรองฟรี - PDF + QR Code","p4":"ไม่ต้องสมัคร - เริ่มใน 5 วินาที","p5":"เชื่อถือได้ทั่วโลก - สำหรับ LinkedIn, CV"},
"Polish - Poland": {"why_t":"Dlaczego Używać Q-Verify?","why_d":"Q-Verify sprawdza, czy wynik kwantowy jest prawdziwy.","p1":"Prawdziwy Sprzęt - Na prawdziwym IBM.","p2":"Przejrzyste Wyniki - Wykres + Błędy.","p3":"Darmowy Certyfikat - PDF + QR Code.","p4":"Bez Rejestracji - W 5 sekund.","p5":"Zaufany Na Świecie - Do LinkedIn, CV."},
"Dutch - Netherlands": {"why_t":"Waarom Q-Verify Gebruiken?","why_d":"Q-Verify controleert of een quantumresultaat echt is.","p1":"Echte Hardware - Op echte IBM Computer.","p2":"Transparante Resultaten - Grafiek + Fouten.","p3":"Gratis Certificaat - PDF + QR Code.","p4":"Geen Aanmelding - In 5 seconden.","p5":"Wereldwijd Vertrouwd - Voor LinkedIn, CV."},
}

IDEAL = {
 "Bell Pair": {"states":["00","01","10","11"],"probs":{"00":0.5,"01":0.0,"10":0.0,"11":0.5},"ideal":["00","11"],"desc":"2 Qubits entangled. Ideal: Only 00 and 11."},
 "GHZ State": {"states":["000","001","010","011","100","101","110","111"],"probs":{"000":0.5,"001":0.0,"010":0.0,"011":0.0,"100":0.0,"101":0.0,"110":0.0,"111":0.5},"ideal":["000","111"],"desc":"3 Qubits entangled. Ideal: Only 000 and 111."},
 "Single Qubit": {"states":["0","1"],"probs":{"0":1.0,"1":0.0},"ideal":["0"],"desc":"1 Qubit. Ideal: Only 0."},
}

st.markdown("""
<style>
.stApp{background:#0A0A0F;}
h1{color:#FFD700!important;font-size:36px!important;text-align:center;line-height:1.1;}
h2,h3{color:#FFD700!important;}
.stButton>button{background:#FFD700!important;color:#000!important;font-weight:800!important;font-size:17px!important;padding:14px!important;border-radius:14px!important;width:100%;border:none;}
.stDownloadButton>button{background:#16A34A!important;color:white!important;font-weight:800!important;font-size:16px!important;padding:12px!important;border-radius:14px!important;width:100%;}
div[data-testid="stMetric"]{background:#14141F;border:1px solid #2A2A3A;border-radius:16px;padding:14px;}
div[data-testid="stMetric"] label{color:#9CA3AF!important;}
div[data-testid="stMetric"] div{color:white!important;font-size:24px!important;font-weight:800;}
.info-box{background:#14141F;border:1px solid #2A2A3A;border-radius:14px;padding:16px;color:#E5E7EB;font-size:16px;line-height:1.7;}
.step-box{background:#FFFFFF;color:#111827;border-radius:14px;padding:16px;border-left:7px solid #FFD700;font-size:16px;line-height:1.7;}
.big-card{background:linear-gradient(135deg,#14141F,#1E1E32);border:2px solid #2A2A3A;border-radius:22px;padding:22px 16px;text-align:center;}
.big-card h2{color:white!important;font-size:24px!important;margin:8px 0!important;}
.big-card p{color:#CBD5E1!important;font-size:15px!important;line-height:1.6;}
.num{background:#FFD700;color:#000;font-weight:900;font-size:13px;padding:6px 14px;border-radius:20px;display:inline-block;}
.tag{color:#22C55E!important;font-weight:800;font-size:15px;margin-top:10px;}
.small-grey{color:#9CA3AF;font-size:13px;text-align:center;margin-top:6px;}
.clarity{background:#FFD700;color:#000;border-radius:10px;padding:10px;font-weight:700;font-size:15px;text-align:center;margin-top:12px;}
.who{background:#1E1E32;color:#FFD700;border-radius:10px;padding:8px;font-size:13px;font-weight:700;margin-top:8px;}
.preview-box{background:white;color:black;border:3px solid #FFD700;border-radius:16px;padding:22px;text-align:center;}
@media(max-width:768px){h1{font-size:28px!important;}}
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
    c.setFillColor(colors.HexColor("#0F172A")); c.setFont("Helvetica-Bold",28); c.drawCentredString(w/2,h-95,"Q-VERIFY PRO")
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
    st.markdown("### ✅ Your Result - Idhi Chudu")
    m1,m2,m3,m4=st.columns(4); m1.metric("Q-Score",f"{q:.2f}%"); m2.metric("Fidelity",f"{fid:.2f}%"); m3.metric("Stability",f"{stab:.2f}%"); m4.metric("Total Shots",total)
    st.markdown('<div class="small-grey">Q-Score = Final Score Out Of 100% | Fidelity = How Correct Is Your Result?</div>', unsafe_allow_html=True)
    if fid>=80: st.success(f"🎉 PASS - Excellent! Fidelity {fid:.2f}%")
    elif fid>=60: st.warning(f"⚠️ AVERAGE - Fidelity {fid:.2f}%. Some noise.")
    else: st.error(f"❌ NEEDS IMPROVEMENT - Fidelity {fid:.2f}%. High noise.")
    st.markdown(f'<div class="info-box"><b>Scores Ante Enti?</b><br>• <b>90-100%:</b> Perfect - Almost no noise.<br>• <b>80-89%:</b> Excellent - College & LinkedIn ki best.<br>• <b>60-79%:</b> Average - Usable.<br>• <b>Below 60%:</b> High noise - Malli run cheyi.</div>', unsafe_allow_html=True)
    st.markdown("### 🔍 Error Analysis - Noise Ekada Undho Chudu")
    ideal_set=set(IDEAL[test_type]["ideal"]); err={k:v for k,v in counts.items() if k not in ideal_set}; err_total=sum(err.values())
    if err_total>0:
        for k,v in err.items(): st.markdown(f"- **State {k}**: {v} counts ({v/total*100:.1f}%) - Noise. Ideal lo 0 undali.")
        st.markdown(f"**Total Noise:** {err_total} ({err_total/total*100:.1f}%)"); st.progress(err_total/total)
    else: st.success("No Errors Found - Perfect!")
    st.plotly_chart(fig_chart(counts,test_type), use_container_width=True)
    st.dataframe(pd.DataFrame([{"State":k,"Counts":v,"Percentage":f"{v/total*100:.1f}%","Status":"✅ Correct" if k in IDEAL[test_type]["ideal"] else "⚠️ Noise"} for k,v in sorted(counts.items())]), use_container_width=True)
    c1,c2,c3=st.columns(3)
    df_out=pd.DataFrame([{"state":k,"count":v} for k,v in counts.items()])
    c1.download_button("⬇️ Download CSV", df_out.to_csv(index=False), "result.csv", "text/csv")
    c2.download_button("⬇️ Download JSON", json.dumps({"test":test_type,"counts":counts,"fidelity":fid,"qscore":q}, indent=2), "result.json", "application/json")
    buf=io.BytesIO(); df_out.to_excel(buf, index=False); c3.download_button("⬇️ Download Excel", buf.getvalue(), "result.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

# ---------- HEADER - FIRST THING USER SEES ----------
st.title("⚛️ Q-VERIFY PRO")
st.markdown("<div style='text-align:center;color:white;font-size:17px;'><b>Main Use:</b> Quantum Result Nijamena? Check Cheyi + FREE Certificate Theesko</div>", unsafe_allow_html=True)
st.markdown("<div style='text-align:center;color:#22C55E;font-weight:800;font-size:16px;'>✅ 100% FREE &nbsp;|&nbsp; ✅ No Sign-Up &nbsp;|&nbsp; ✅ 5 Seconds Lo Result</div>", unsafe_allow_html=True)
st.markdown("---")

with st.sidebar:
    st.markdown("### 📝 Step 1 - Your Details")
    user_name=st.text_input("Full Name", placeholder="Example: Chandu")
    st.markdown(f"<div class='small-grey'>Certificate lo idi vasthundi: <b>{user_name or 'Student'}</b></div>", unsafe_allow_html=True)
    country=st.selectbox("Country", ["India","USA","UK","Japan","China","South Korea","Germany","France","Spain","Brazil","Russia","UAE","Saudi Arabia","Italy","Netherlands","Turkey","Poland","Indonesia","Vietnam","Thailand","Ukraine","Iran","Pakistan","Bangladesh","Canada","Australia","Mexico","Portugal","Other"])
    test_type=st.selectbox("Test Type", ["Bell Pair","GHZ State","Single Qubit"])
    st.info(IDEAL[test_type]['desc'])

t1,t2,t3,t4,t5,t6=st.tabs(["🏠 Home","📤 1. Verify","🖥️ 2. IBM Live","🧪 3. Lab","⚔️ 4. Compare","🏆 5. Certificate"])

with t1:
    # ===== FEATURES FIRST - SUPER CLARITY =====
    st.markdown("## ⚡ FIRST - Features Chudu - Anni FREE - No Confusion!")
    st.markdown("<p style='text-align:center;color:#9CA3AF;'>Prathi Card lo - Emi Chesthundo + Click Chesthe Emi Avthundo + Evariki - Anni Undhi!</p>", unsafe_allow_html=True)
    f1c1,f1c2,f1c3=st.columns(3)
    with f1c1:
        st.markdown('<div class="big-card"><div class="num">FEATURE 01</div><div style="font-size:56px;">📤</div><h2>1. VERIFY</h2><p><b>Emi Chesthundi?</b><br>CSV upload chesthe Ideal tho compare chesi Q-Score isthundi.</p><div class="clarity">👉 CLICK CHESTHE: Upload → Graph + Q-Score + Certificate Ready</div><div class="who">👤 Evariki: CSV unna vallaki</div><div class="tag">✅ 100% FREE</div></div>', unsafe_allow_html=True)
    with f1c2:
        st.markdown('<div class="big-card"><div class="num">FEATURE 02</div><div style="font-size:56px;">🖥️</div><h2>2. IBM LIVE</h2><p><b>Emi Chesthundi?</b><br>REAL IBM Quantum Computer lo run chesthundi. Simulator kadu.</p><div class="clarity">👉 CLICK CHESTHE: Token Paste → Run → 2-5 Mins → Real Result</div><div class="who">👤 Evariki: Real Hardware kavali anukune vallaki</div><div class="tag">✅ 100% FREE</div></div>', unsafe_allow_html=True)
    with f1c3:
        st.markdown('<div class="big-card"><div class="num">FEATURE 03</div><div style="font-size:56px;">🧪</div><h2>3. LAB</h2><p><b>Emi Chesthundi?</b><br>Simulator tho practice. Noise marchi score ela maruthundo chudochu.</p><div class="clarity">👉 CLICK CHESTHE: Slider Move → Simulate → Graph Instant</div><div class="who">👤 Evariki: Beginners / Practice kavali anukune vallaki</div><div class="tag">✅ 100% FREE</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    f2c1,f2c2=st.columns(2)
    with f2c1:
        st.markdown('<div class="big-card"><div class="num">FEATURE 04</div><div style="font-size:56px;">⚔️</div><h2>4. COMPARE</h2><p><b>Emi Chesthundi?</b><br>2 Results ni pakka pakkana compare chesi Winner ni chupisthundi.</p><div class="clarity">👉 CLICK CHESTHE: File 1 + File 2 → Winner + Difference Shows</div><div class="who">👤 Evariki: IBM vs Simulator compare cheyali anukune vallaki</div><div class="tag">✅ 100% FREE</div></div>', unsafe_allow_html=True)
    with f2c2:
        st.markdown('<div class="big-card"><div class="num">FEATURE 05</div><div style="font-size:56px;">🏆</div><h2>5. CERTIFICATE</h2><p><b>Emi Chesthundi?</b><br>PDF Certificate + QR Code isthundi. LinkedIn, Resume kosam.</p><div class="clarity">👉 CLICK CHESTHE: Test Ayyaka → Download FREE PDF</div><div class="who">👤 Evariki: Certificate kavali anukune andhariki</div><div class="tag">✅ 100% FREE</div></div>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("## 👉 How It Works - Only 3 Steps")
    c1,c2,c3=st.columns(3)
    with c1: st.markdown('<div class="info-box" style="text-align:center;"><div style="font-size:36px;">📝</div><h3 style="color:white;">Step 1 - Name</h3><p>Sidebar lo name type cheyi.</p></div>', unsafe_allow_html=True)
    with c2: st.markdown('<div class="info-box" style="text-align:center;"><div style="font-size:36px;">⚛️</div><h3 style="color:white;">Step 2 - Test</h3><p>Verify / IBM / Lab lo okati select cheyi.</p></div>', unsafe_allow_html=True)
    with c3: st.markdown('<div class="info-box" style="text-align:center;"><div style="font-size:36px;">🏆</div><h3 style="color:white;">Step 3 - Certificate</h3><p>Certificate tab lo FREE PDF download chesko.</p></div>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("## 🌍 Why Use Q-Verify?")
    lang=st.selectbox("Choose Your Language - Nee Language Select Cheyi", list(LANG.keys()))
    w=LANG[lang]
    st.markdown(f'<div class="info-box"><h3 style="color:#FFD700;">{w["why_t"]}</h3><p>{w["why_d"]}</p><p>✅ {w["p1"]}<br>✅ {w["p2"]}<br>✅ {w["p3"]}<br>✅ {w["p4"]}<br>✅ {w["p5"]}</p></div>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### 🧪 Example Result")
    st.success("Input: 00:500, 11:505, 01:16, 10:3 → Fidelity: 98.10% → Status: PASS")
    if st.session_state.history:
        st.markdown("### 📜 Your History"); st.dataframe(pd.DataFrame(st.session_state.history), use_container_width=True)

with t2:
    st.header("📤 1. VERIFY - Upload CSV - FREE")
    st.markdown('<div class="step-box"><b>What is this?</b> Nee CSV ni Ideal tho compare chestham.<br><b>What to do?</b> CSV upload cheyi.<br><b>What you get?</b> Q-Score + Graph + Certificate Ready.<br><b>Evariki?</b> CSV unna vallaki.</div>', unsafe_allow_html=True)
    st.markdown('<div class="small-grey">CSV Format: state,count | Example: 00,500</div>', unsafe_allow_html=True)
    up=st.file_uploader("Upload Your CSV File", type=["csv"], key="v1")
    if st.button("Try Sample CSV - Click Here"):
        st.session_state.counts={"00":500,"11":505,"01":16,"10":3}; st.session_state.mode="Sample Data"; st.session_state.backend_name="Sample CSV"; st.session_state.job_id="SAMPLE-001"; st.success("Sample loaded! Kindha result chudu.")
    st.download_button("Download Sample CSV", "state,count\n00,500\n11,505\n01,16\n10,3\n", "sample.csv", "text/csv")
    if up is not None:
        try:
            counts=parse_csv(up); det=auto_detect(counts)
            st.session_state.counts=counts; st.session_state.mode="CSV Upload"; st.session_state.backend_name="User CSV"; st.session_state.job_id="CSV-Manual"
            st.success(f"Loaded! Total Shots: {sum(counts.values())} | Detected: {det}")
            if det!=test_type: st.warning(f"Nee CSV {det} la undhi. Sidebar lo Test Type ni {det} ga marchu.")
        except Exception as e: st.error(f"Error: {e}")
    if st.session_state.counts and st.session_state.mode in ["CSV Upload","Sample Data"]: show_result(st.session_state.counts, test_type)

with t3:
    st.header("🖥️ 2. IBM LIVE - Real Hardware - FREE")
    st.markdown('<div class="step-box"><b>What is this?</b> REAL IBM computer lo run.<br><b>What to do?</b> Free token paste cheyi, Run kottu.<br><b>What you get?</b> Real Backend + Real Result + Certificate.<br><b>Evariki?</b> Real Hardware kavali anukune vallaki.</div>', unsafe_allow_html=True)
    token=st.text_input("Paste Your IBM Token Here", type="password", placeholder="quantum.cloud.ibm.com nunchi free token...")
    live_shots=st.slider("Number of Shots",100,4096,1024)
    if st.button("🚀 Run On Real IBM Hardware", type="primary"):
        if not token: st.error("IBM Token kavali ra!")
        else:
            try:
                with st.spinner("Connecting to IBM Quantum... 2-5 mins wait cheyi..."):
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
                    st.success(f"Done! Backend: {backend.name} | Result: {cl}"); st.balloons()
            except Exception as e: st.error(f"IBM Failed: {e}")
    if st.session_state.mode=="IBM Live" and st.session_state.counts: show_result(st.session_state.counts, test_type)

with t4:
    st.header("🧪 3. LAB - Practice - FREE")
    st.markdown('<div class="step-box"><b>What is this?</b> Token lekunda practice.<br><b>What to do?</b> Slider marchi Simulate kottu.<br><b>What you get?</b> Instant Graph + Q-Score.<br><b>Evariki?</b> Beginners ki.</div>', unsafe_allow_html=True)
    shots=st.slider("Number of Shots",100,10000,1024,key="lab_s")
    noise=st.slider("Noise Level - 0 = Perfect, 0.5 = High Noise",0.0,0.5,0.05,step=0.01,key="lab_n")
    if st.button("Simulate Now"):
        spec=IDEAL[test_type]; probs=np.array([(1-noise)*spec["probs"][s]+noise*(1/len(spec["states"])) for s in spec["states"]]); probs/=probs.sum()
        samp=np.random.multinomial(shots, probs); counts={s:int(c) for s,c in zip(spec["states"], samp)}
        st.session_state.counts=counts; st.session_state.mode="Simulator"; st.session_state.backend_name="Simulator"; st.session_state.job_id="SIM-"+str(random.randint(1000,9999)); st.success("Simulation Done!")
    if st.session_state.mode=="Simulator" and st.session_state.counts: show_result(st.session_state.counts, test_type)

with t5:
    st.header("⚔️ 4. COMPARE - Which Is Better? - FREE")
    st.markdown('<div class="step-box"><b>What is this?</b> 2 results ni compare.<br><b>What to do?</b> Verify lo File 1, ikkada File 2 upload cheyi.<br><b>What you get?</b> Winner + Difference + Graph.<br><b>Evariki?</b> IBM vs Simulator compare cheyali anukune vallaki.</div>', unsafe_allow_html=True)
    up2=st.file_uploader("Upload Second CSV File", type=["csv"], key="v2")
    if up2 is not None:
        try: st.session_state.counts2=parse_csv(up2); st.success(f"Second file loaded: {st.session_state.counts2}")
        except Exception as e: st.error(f"Error: {e}")
    if st.session_state.counts and st.session_state.counts2:
        q1,f1,s1,t1=calc(st.session_state.counts,test_type); q2,f2,s2,t2=calc(st.session_state.counts2,test_type)
        c1,c2=st.columns(2); c1.metric("Result 1 - Fidelity", f"{f1:.2f}%"); c2.metric("Result 2 - Fidelity", f"{f2:.2f}%")
        winner="Result 1" if f1>f2 else "Result 2" if f2>f1 else "Draw"
        st.success(f"🏆 Winner: {winner} | Difference: {abs(f1-f2):.2f}% - Higher Fidelity = Better")
        dfc=pd.DataFrame({"State":sorted(set(st.session_state.counts)|set(st.session_state.counts2))})
        dfc["Result 1"]=[st.session_state.counts.get(s,0) for s in dfc["State"]]; dfc["Result 2"]=[st.session_state.counts2.get(s,0) for s in dfc["State"]]
        st.bar_chart(dfc.set_index("State"), use_container_width=True)
    else: st.info("Verify lo File 1, ikkada File 2 upload cheyi.")

with t6:
    st.header("🏆 5. CERTIFICATE - FREE")
    st.markdown('<div class="step-box"><b>What is this?</b> PDF Certificate + QR Code.<br><b>What to do?</b> Test ayyaka ikkada download kottu.<br><b>What you get?</b> FREE PDF for LinkedIn / Resume.</div>', unsafe_allow_html=True)
    if st.session_state.last:
        q,fid,stab,total=st.session_state.last
        st.success(f"Ready! Name: {user_name or 'Student'} | Q-Score: {q:.2f}% | Fidelity: {fid:.2f}%")
        if not user_name: st.warning("Sidebar lo name pettu. Lekapothe 'Student' ani vasthundi.")
        st.markdown(f'<div class="preview-box"><div style="font-size:24px;font-weight:900;color:#0F172A;">Q-VERIFY PRO</div><div style="color:#475569;font-size:12px;">Verify Quantum. Trust Results. | 100% FREE</div><div style="font-size:18px;font-weight:800;margin:14px 0;">QUANTUM VERIFICATION CERTIFICATE</div><div style="font-size:12px;color:#475569;">This is to certify that</div><div style="font-size:26px;font-weight:900;color:#1E3A8A;">{user_name or "Student"}</div><div style="font-size:13px;color:#475569;">Country: {country} | Test: {test_type}</div><div style="background:#F8FAFC;border:1px solid #1E3A8A;border-radius:10px;padding:14px;margin:14px 0;"><div style="font-size:28px;font-weight:900;color:#1E3A8A;">Q-Score: {q:.2f}%</div><div style="font-size:14px;">Fidelity: {fid:.2f}% | Stability: {stab:.2f}%</div></div><div style="font-size:11px;color:#334155;">ID: {st.session_state.cert_id} | Backend: {st.session_state.backend_name} | Job: {st.session_state.job_id} | Shots: {total}</div></div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        pdf=gen_pdf(st.session_state.cert_id, user_name, country, test_type, st.session_state.mode, st.session_state.backend_name, st.session_state.job_id, total, q, fid, stab)
        st.download_button("⬇️ Download FREE Certificate PDF", pdf, f"{st.session_state.cert_id}.pdf", "application/pdf", type="primary")
    else:
        st.info("Mundhu Verify / IBM Live / Lab lo test cheyi. Tarvata ikkada certificate vasthundi.")

st.markdown("---")
st.markdown("<div style='text-align:center;color:#FFD700;font-weight:800;'>Q-VERIFY PRO | 100% FREE Verification | Trusted Worldwide 🌍</div>", unsafe_allow_html=True)
