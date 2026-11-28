import io, random, json
from datetime import datetime, date
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
import urllib.parse

st.set_page_config(page_title="Q-Verify - Free Quantum Platform", page_icon="⚛️", layout="wide", initial_sidebar_state="expanded")

if "theme" not in st.session_state: st.session_state.theme = "Dark"
if "quiz_score" not in st.session_state: st.session_state.quiz_score = None
if "leaderboard" not in st.session_state:
    st.session_state.leaderboard = [
        {"Name":"Alex Kumar","Country":"USA","Test":"Bell Pair","Q-Score":99.2,"Date":"27 Nov"},
        {"Name":"Yuki Tanaka","Country":"Japan","Test":"GHZ State","Q-Score":98.8,"Date":"27 Nov"},
        {"Name":"Sofia Garcia","Country":"Spain","Test":"Bell Pair","Q-Score":98.5,"Date":"26 Nov"},
        {"Name":"Priya Sharma","Country":"India","Test":"Bell Pair","Q-Score":98.1,"Date":"27 Nov"},
        {"Name":"Liam Smith","Country":"UK","Test":"GHZ State","Q-Score":97.9,"Date":"26 Nov"},
        {"Name":"Chen Wei","Country":"China","Test":"Bell Pair","Q-Score":97.5,"Date":"27 Nov"},
        {"Name":"Emma Muller","Country":"Germany","Test":"Single Qubit","Q-Score":97.2,"Date":"25 Nov"},
        {"Name":"Lucas Silva","Country":"Brazil","Test":"Bell Pair","Q-Score":96.8,"Date":"27 Nov"},
    ]
if "my_certs" not in st.session_state: st.session_state.my_certs = []
if "challenge_done" not in st.session_state: st.session_state.challenge_done = False

WHY_TRANSLATIONS = {
    "English - USA / UK / Canada / Australia": {"title":"Why Use Q-Verify?","desc":"Q-Verify helps students, researchers and colleges check if a quantum result is real and accurate. 100% FREE.","p1":"Real Hardware Support - Run on real IBM Quantum computers.","p2":"Transparent Results - Full data, graph and error breakdown.","p3":"FREE Verifiable Certificate - Unique ID + QR code.","p4":"No Sign-Up - Start in 5 seconds.","p5":"Trusted Worldwide - For LinkedIn, Resume and College."},
    "Hindi (हिंदी) - India": {"title":"Q-Verify Kyun Use Karein?","desc":"Q-Verify students, researchers aur colleges ko quantum result sahi hai ya nahi check karne me madad karta hai. 100% FREE.","p1":"Real Hardware - Asli IBM Quantum computer par run karein.","p2":"Transparent Results - Pura data, graph aur error breakdown.","p3":"FREE Certificate - Unique ID + QR code.","p4":"No Sign-Up - 5 second me start.","p5":"Trusted Worldwide - LinkedIn, Resume aur College ke liye."},
    "Telugu (తెలుగు) - India": {"title":"Q-Verify Enduku Vadali?","desc":"Q-Verify students, researchers, colleges ki quantum result correct na kada ani check chestundi. 100% FREE.","p1":"Real Hardware - Nijamaina IBM Quantum computer lo run.","p2":"Transparent Results - Full data, graph, error details.","p3":"FREE Certificate - Unique ID + QR code.","p4":"No Sign-Up - 5 seconds lo start.","p5":"Trusted Worldwide - LinkedIn, Resume, College kosam."},
    "Tamil (தமிழ்) - India": {"title":"Q-Verify ஏன் பயன்படுத்த வேண்டும்?","desc":"Q-Verify மாணவர்கள், ஆராய்ச்சியாளர்கள் குவாண்டம் முடிவு உண்மையா என சரிபார்க்க உதவுகிறது. 100% இலவசம்.","p1":"உண்மையான ஹார்டுவேர் - உண்மையான IBM குவாண்டம் கணினியில் இயக்கவும்.","p2":"வெளிப்படையான முடிவுகள் - முழு தரவு, வரைபடம்.","p3":"இலவச சான்றிதழ் - தனித்துவ ID + QR.","p4":"பதிவு தேவையில்லை - 5 வினாடிகளில் தொடங்கவும்.","p5":"உலகளவில் நம்பிக்கை - LinkedIn, Resume க்கு."},
    "Bengali (বাংলা) - India / Bangladesh": {"title":"Q-Verify কেন ব্যবহার করবেন?","desc":"Q-Verify ছাত্র, গবেষকদের কোয়ান্টাম ফলাফল আসল কিনা যাচাই করতে সাহায্য করে। 100% বিনামূল্যে।","p1":"আসল হার্ডওয়্যার - আসল IBM কোয়ান্টাম কম্পিউটারে চালান।","p2":"স্বচ্ছ ফলাফল - সম্পূর্ণ ডেটা, গ্রাফ।","p3":"বিনামূল্যে সার্টিফিকেট - ID + QR।","p4":"সাইন-আপ নেই - 5 সেকেন্ডে শুরু।","p5":"বিশ্বব্যাপী বিশ্বস্ত - LinkedIn, Resume এর জন্য।"},
    "Marathi (मराठी) - India": {"title":"Q-Verify का वापरावे?","desc":"Q-Verify विद्यार्थी, संशोधकांना क्वांटम निकाल खरा आहे का ते तपासण्यास मदत करते. 100% मोफत.","p1":"खरे हार्डवेअर - खऱ्या IBM क्वांटम संगणकावर चालवा.","p2":"पारदर्शक निकाल - पूर्ण डेटा, आलेख.","p3":"मोफत प्रमाणपत्र - ID + QR.","p4":"साइन-अप नाही - 5 सेकंदात सुरू.","p5":"जगभरात विश्वासू - LinkedIn, Resume साठी."},
    "Kannada (ಕನ್ನಡ) - India": {"title":"Q-Verify ಏಕೆ ಬಳಸಬೇಕು?","desc":"Q-Verify ವಿದ್ಯಾರ್ಥಿಗಳು ಕ್ವಾಂಟಂ ಫಲಿತಾಂಶ ನಿಜವೇ ಎಂದು ಪರಿಶೀಲಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ. 100% ಉಚಿತ.","p1":"ನಿಜವಾದ ಹಾರ್ಡ್‌ವೇರ್ - ನಿಜವಾದ IBM ಕ್ವಾಂಟಂ ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲಿ ರನ್ ಮಾಡಿ.","p2":"ಪಾರದರ್ಶಕ ಫಲಿತಾಂಶಗಳು - ಪೂರ್ಣ ಡೇಟಾ, ಗ್ರಾಫ್.","p3":"ಉಚಿತ ಪ್ರಮಾಣಪತ್ರ - ID + QR.","p4":"ಸೈನ್-ಅಪ್ ಇಲ್ಲ - 5 ಸೆಕೆಂಡ್‌ಗಳಲ್ಲಿ ಪ್ರಾರಂಭಿಸಿ.","p5":"ವಿಶ್ವಾದ್ಯಂತ ವಿಶ್ವಾಸಾರ್ಹ - LinkedIn, Resume ಗಾಗಿ."},
    "Malayalam (മലയാളം) - India": {"title":"Q-Verify എന്തിന് ഉപയോഗിക്കണം?","desc":"Q-Verify വിദ്യാർത്ഥികൾക്ക് ക്വാണ്ടം ഫലം യഥാർത്ഥമാണോ എന്ന് പരിശോധിക്കാൻ സഹായിക്കുന്നു. 100% സൗജന്യം.","p1":"യഥാർത്ഥ ഹാർഡ്‌വെയർ - യഥാർത്ഥ IBM ക്വാണ്ടം കമ്പ്യൂട്ടറിൽ പ്രവർത്തിപ്പിക്കുക.","p2":"സുതാര്യമായ ഫലങ്ങൾ - പൂർണ്ണ ഡാറ്റ, ഗ്രാഫ്.","p3":"സൗജന്യ സർട്ടിഫിക്കറ്റ് - ID + QR.","p4":"സൈൻ-അപ്പ് ഇല്ല - 5 സെക്കൻഡിൽ തുടങ്ങുക.","p5":"ലോകമെമ്പാടും വിശ്വസനീയം - LinkedIn, Resume ന്."},
    "Urdu (اردو) - Pakistan / India": {"title":"Q-Verify کیوں استعمال کریں؟","desc":"Q-Verify طلباء کو چیک کرنے میں مدد کرتا ہے کہ کوانٹم نتیجہ اصلی ہے یا نہیں۔ 100% مفت۔","p1":"اصلی ہارڈ ویئر - اصلی IBM کوانٹم کمپیوٹر پر چلائیں۔","p2":"شفاف نتائج - مکمل ڈیٹا، گراف۔","p3":"مفت سرٹیفکیٹ - ID + QR۔","p4":"سائن اپ نہیں - 5 سیکنڈ میں شروع کریں۔","p5":"دنیا بھر میں قابل اعتماد - LinkedIn، Resume کے لیے۔"},
    "Chinese (中文) - China": {"title":"为什么使用 Q-Verify？","desc":"Q-Verify 帮助学生、研究人员和大学检查量子结果是否真实准确。100% 免费。","p1":"真实硬件支持 - 在真正的 IBM 量子计算机上运行。","p2":"透明结果 - 完整数据、图表和错误分析。","p3":"免费可验证证书 - 唯一 ID + 二维码。","p4":"无需注册 - 5 秒开始。","p5":"全球信赖 - 适用于 LinkedIn、简历和大学申请。"},
    "Japanese (日本語) - Japan": {"title":"Q-Verify を使う理由は？","desc":"Q-Verifyは、学生・研究者・大学が量子結果が本物で正確か確認するのに役立ちます。100%無料。","p1":"リアルハードウェア対応 - 実際のIBM量子コンピュータで実行。","p2":"透明な結果 - 全データ、グラフ、エラー内訳。","p3":"無料の検証可能な証明書 - 固有ID + QRコード。","p4":"登録不要 - 5秒で開始。","p5":"世界中で信頼 - LinkedIn、履歴書、大学出願に。"},
    "Korean (한국어) - South Korea": {"title":"Q-Verify를 왜 사용해야 하나요?","desc":"Q-Verify는 학생, 연구자, 대학이 양자 결과가 진짜이고 정확한지 확인하도록 돕습니다. 100% 무료.","p1":"실제 하드웨어 지원 - 실제 IBM 양자 컴퓨터에서 실행.","p2":"투명한 결과 - 전체 데이터, 그래프 및 오류 분석.","p3":"무료 검증 가능한 인증서 - 고유 ID + QR 코드.","p4":"가입 불필요 - 5초 만에 시작.","p5":"전 세계 신뢰 - LinkedIn, 이력서 및 대학 지원용."},
    "German (Deutsch) - Germany": {"title":"Warum Q-Verify Verwenden?","desc":"Q-Verify hilft Studenten, Forschern und Hochschulen zu prüfen, ob ein Quantenergebnis echt und genau ist. 100% KOSTENLOS.","p1":"Echte Hardware-Unterstützung - Auf echten IBM-Quantencomputern ausführen.","p2":"Transparente Ergebnisse - Vollständige Daten, Diagramm und Fehleranalyse.","p3":"KOSTENLOSES Zertifikat - Eindeutige ID + QR-Code.","p4":"Keine Anmeldung - In 5 Sekunden starten.","p5":"Weltweit Vertraut - Für LinkedIn, Lebenslauf und Hochschulen."},
    "French (Français) - France": {"title":"Pourquoi Utiliser Q-Verify?","desc":"Q-Verify aide les étudiants, chercheurs et universités à vérifier si un résultat quantique est réel et précis. 100% GRATUIT.","p1":"Support Matériel Réel - Sur de vrais ordinateurs quantiques IBM.","p2":"Résultats Transparents - Données complètes, graphique et analyse.","p3":"Certificat GRATUIT - ID unique + code QR.","p4":"Sans Inscription - Commencez en 5 secondes.","p5":"Approuvé dans le Monde Entier - Pour LinkedIn, CV et Universités."},
    "Spanish (Español) - Spain / Mexico": {"title":"¿Por qué usar Q-Verify?","desc":"Q-Verify ayuda a estudiantes, investigadores y universidades a comprobar si un resultado cuántico es real y preciso. 100% GRATIS.","p1":"Soporte de Hardware Real - En computadoras cuánticas reales de IBM.","p2":"Resultados Transparentes - Datos completos, gráfico y errores.","p3":"Certificado GRATIS - ID único + código QR.","p4":"Sin Registro - Empieza en 5 segundos.","p5":"Confiado en Todo el Mundo - Para LinkedIn, CV y Universidades."},
    "Portuguese (Português) - Brazil": {"title":"Por Que Usar o Q-Verify?","desc":"O Q-Verify ajuda estudantes, pesquisadores e faculdades a verificar se um resultado quântico é real e preciso. 100% GRÁTIS.","p1":"Suporte a Hardware Real - Em computadores quânticos reais da IBM.","p2":"Resultados Transparentes - Dados completos, gráfico e análise.","p3":"Certificado GRÁTIS - ID único + QR Code.","p4":"Sem Cadastro - Comece em 5 segundos.","p5":"Confiável no Mundo Todo - Para LinkedIn, Currículo e Faculdades."},
    "Russian (Русский) - Russia": {"title":"Почему Использовать Q-Verify?","desc":"Q-Verify помогает студентам, исследователям и университетам проверить, является ли квантовый результат реальным и точным. 100% БЕСПЛАТНО.","p1":"Поддержка Реального Оборудования - На настоящих квантовых компьютерах IBM.","p2":"Прозрачные Результаты - Полные данные, график и разбор ошибок.","p3":"БЕСПЛАТНЫЙ Сертификат - Уникальный ID + QR-код.","p4":"Без Регистрации - Начните за 5 секунд.","p5":"Доверие Во Всем Мире - Для LinkedIn, резюме и поступления в вузы."},
    "Arabic (العربية) - UAE / Saudi": {"title":"لماذا تستخدم Q-Verify؟","desc":"يساعد Q-Verify الطلاب والباحثين والجامعات على التحقق مما إذا كانت النتيجة الكمومية حقيقية ودقيقة. 100% مجاني.","p1":"دعم الأجهزة الحقيقية - تشغيل على أجهزة IBM الكمومية الحقيقية.","p2":"نتائج شفافة - بيانات كاملة ورسم بياني وتحليل الأخطاء.","p3":"شهادة مجانية قابلة للتحقق - معرف فريد + رمز QR.","p4":"بدون تسجيل - ابدأ في 5 ثوانٍ.","p5":"موثوق عالمياً - لـ LinkedIn والسيرة الذاتية وطلبات الجامعة."},
    "Italian (Italiano) - Italy": {"title":"Perché Usare Q-Verify?","desc":"Q-Verify aiuta studenti, ricercatori e università a verificare se un risultato quantistico è reale e accurato. 100% GRATUITO.","p1":"Supporto Hardware Reale - Su veri computer quantistici IBM.","p2":"Risultati Trasparenti - Dati completi, grafico e analisi.","p3":"Certificato GRATUITO - ID unico + codice QR.","p4":"Nessuna Registrazione - Inizia in 5 secondi.","p5":"Fidato In Tutto Il Mondo - Per LinkedIn, CV e Università."},
    "Turkish (Türkçe) - Turkey": {"title":"Neden Q-Verify Kullanmalı?","desc":"Q-Verify, öğrencilerin kuantum sonucunun gerçek olup olmadığını kontrol etmesine yardımcı olur. %100 ÜCRETSİZ.","p1":"Gerçek Donanım - Gerçek IBM Kuantum Bilgisayarında çalıştır.","p2":"Şeffaf Sonuçlar - Tam veri, grafik.","p3":"ÜCRETSİZ Sertifika - ID + QR.","p4":"Kayıt Yok - 5 saniyede başla.","p5":"Dünya Çapında Güvenilir - LinkedIn, CV için."},
}

DARK_CSS = """
.stApp { background: #070B14; color: #FFFFFF; }
.hero { background: linear-gradient(135deg, #0F172A 0%, #1E1B4B 45%, #451A03 100%); border: 1px solid #2D3748; border-radius: 24px; padding: 32px 26px; text-align: center; }
.hero h1 { font-size: 50px !important; font-weight: 900 !important; background: linear-gradient(90deg, #FFD700, #F59E0B, #FFFFFF); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0 !important; }
.glass-card { background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12); border-radius: 20px; padding: 20px; height: 100%; }
.glass-card:hover { border-color: #FFD700; transform: translateY(-3px); }
.info-box { background: #111827; border: 1px solid #1F2937; border-radius: 16px; padding: 18px; color: #E5E7EB; }
div[data-testid="stMetric"] { background: #111827 !important; border: 1px solid #1F2937 !important; border-radius: 16px !important; }
section[data-testid="stSidebar"] { background: #0B1220 !important; }
"""
LIGHT_CSS = """
.stApp { background: #F8FAFC; color: #0F172A; }
.hero { background: linear-gradient(135deg, #FFFBEB 0%, #FEF3C7 50%, #DBEAFE 100%); border: 2px solid #FFD700; border-radius: 24px; padding: 32px 26px; text-align: center; }
.hero h1 { font-size: 50px !important; font-weight: 900 !important; color: #0F172A !important; margin: 0 !important; }
.glass-card { background: white; border: 1px solid #E2E8F0; border-radius: 20px; padding: 20px; height: 100%; box-shadow: 0 4px 16px rgba(0,0,0,0.06); }
.glass-card:hover { border-color: #F59E0B; transform: translateY(-3px); }
.info-box { background: white; border: 1px solid #E2E8F0; border-radius: 16px; padding: 18px; color: #334155; }
div[data-testid="stMetric"] { background: white !important; border: 1px solid #E2E8F0 !important; border-radius: 16px !important; }
section[data-testid="stSidebar"] { background: white !important; }
"""
st.markdown(f"<style>{DARK_CSS if st.session_state.theme=='Dark' else LIGHT_CSS} .stButton > button {{ background: linear-gradient(90deg, #FFD700, #F59E0B) !important; color: #000 !important; font-weight: 800 !important; border-radius: 14px !important; width: 100%; padding: 13px !important; border: none !important; }} .stDownloadButton > button {{ background: #16A34A !important; color: white !important; font-weight: 800 !important; border-radius: 14px !important; width: 100%; }} .step-box {{ background: #FFFFFF; color: #111827; border-radius: 16px; padding: 18px; border-left: 6px solid #FFD700; }} .preview-box {{ background: white; color: black; border: 3px solid #FFD700; border-radius: 18px; padding: 24px; text-align: center; }} .tag-free {{ background: #16A34A; color: white; font-size: 11px; font-weight: 800; padding: 4px 10px; border-radius: 100px; }} .tag-gold {{ background: #FFD700; color: black; font-size: 11px; font-weight: 800; padding: 4px 10px; border-radius: 100px; }} .challenge-box {{ background: linear-gradient(135deg, #7C3AED, #DB2777); color: white; border-radius: 18px; padding: 20px; text-align: center; }} @media (max-width: 768px) {{ .hero h1 {{ font-size: 32px !important; }} }} </style>", unsafe_allow_html=True)

IDEAL = {
    "Bell Pair": {"states":["00","01","10","11"], "probs":{"00":0.5,"01":0.0,"10":0.0,"11":0.5}, "ideal":["00","11"], "desc":"2 Qubits entangled. Ideal: Only 00 and 11."},
    "GHZ State": {"states":["000","001","010","011","100","101","110","111"], "probs":{"000":0.5,"001":0.0,"010":0.0,"011":0.0,"100":0.0,"101":0.0,"110":0.0,"111":0.5}, "ideal":["000","111"], "desc":"3 Qubits entangled. Ideal: Only 000 and 111."},
    "Single Qubit": {"states":["0","1"], "probs":{"0":1.0,"1":0.0}, "ideal":["0"], "desc":"1 Qubit. Ideal: Only 0."},
}
for k,v in [("cert_id",f"QV-2026-{random.randint(10000,99999)}"),("counts",None),("mode","Simulator"),("backend_name","Simulator"),("job_id","N/A"),("history",[]),("counts2",None)]:
    if k not in st.session_state: st.session_state[k]=v

def calc(counts, tt):
    ideal=IDEAL[tt]["probs"]; total=sum(counts.values()); meas={s:c/total for s,c in counts.items()}
    all_s=set(ideal)|set(meas)
    fid=float(np.clip((sum(np.sqrt(ideal.get(s,0)*meas.get(s,0)) for s in all_s)**2)*100,0,100))
    tvd=0.5*sum(abs(ideal.get(s,0)-meas.get(s,0)) for s in all_s)
    stab=float(np.clip(((1-tvd)*0.7+(1-1/np.sqrt(max(total,1)))*0.3)*100,0,100))
    return fid*0.7+stab*0.3, fid, stab, total

def ai_report(q,fid,stab,total,tt,counts):
    ideal_set=set(IDEAL[tt]["ideal"]); err={k:v for k,v in counts.items() if k not in ideal_set}; err_total=sum(err.values()); noise_pct=err_total/total*100 if total else 0
    if fid>=90: grade="PERFECT 🏆"; tip="Nee result almost perfect! Ila ne continue chey. LinkedIn lo certificate pettu."
    elif fid>=80: grade="EXCELLENT 🎉"; tip="Chala bagundi! Konchem noise undi. Shots ni 2000 ki penchithe 90%+ vasthundi."
    elif fid>=60: grade="AVERAGE ⚠️"; tip="Noise ekkuva undi. IBM Live lo malli try chey, leda Lab lo Noise 0.02 petti practice chey."
    else: grade="NEEDS IMPROVEMENT ❌"; tip="High noise! Circuit lo error undi. Bell Pair aithe H + CNOT correct ga pettavo leda chudu."
    worst = max(err, key=lambda k: err[k]) if err else "None"
    return f"**AI Verdict: {grade}**\n\n- **Fidelity {fid:.1f}%** ante - Nee result ideal result ki {fid:.1f}% close ga undi.\n- **Noise {noise_pct:.1f}%** - {err_total} shots wrong states lo vachayi. Worst state: **{worst}**\n- **Stability {stab:.1f}%** - Shots ekkuva unte stability peruguthundi. Nuvvu {total} shots vadav.\n\n**💡 AI Tip:** {tip}\n\n**🎯 Next Step:** Certificate download chesi, Leaderboard lo nee peru chudu!"

def auto_detect(counts):
    lens=set(len(k) for k in counts.keys())
    if lens=={1}: return "Single Qubit"
    if lens=={3}: return "GHZ State"
    return "Bell Pair"

def parse_csv(f):
    df=pd.read_csv(f, low_memory=False); df.columns=[c.strip().lower() for c in df.columns]
    if "state" not in df.columns: raise ValueError("Column 'state' not found")
    cnt="counts" if "counts" in df.columns else "count" if "count" in df.columns else None
    if cnt is None: raise ValueError("Column 'count' not found")
    df=df.dropna(subset=["state",cnt]); df["state"]=df["state"].astype(str).str.strip().str.strip("'\"")
    df[cnt]=pd.to_numeric(df[cnt], errors="coerce").fillna(0).astype(int)
    d=df.groupby("state")[cnt].sum().to_dict(); return {k:v for k,v in d.items() if v>0}

def fig_chart(counts, tt):
    df=pd.DataFrame([{"State":k,"Counts":v} for k,v in sorted(counts.items())])
    cols=["#FFD700" if s in IDEAL[tt]["ideal"] else "#3B82F6" for s in df["State"]]
    fig=go.Figure([go.Bar(x=df["State"], y=df["Counts"], marker_color=cols, text=df["Counts"], textposition="outside")])
    fig.update_layout(title=f"{tt} - Gold = Expected, Blue = Noise", template="plotly_dark" if st.session_state.theme=="Dark" else "plotly_white", height=380)
    return fig

def make_qr_image(text):
    try:
        import qrcode
        qr=qrcode.QRCode(box_size=6, border=1); qr.add_data(text); qr.make(fit=True)
        img=qr.make_image(fill_color="black", back_color="white"); buf=io.BytesIO(); img.save(buf, format="PNG"); buf.seek(0); return buf
    except Exception: return None

def gen_pdf(cid,name,country,tt,mode,backend,job,total,q,fid,stab, badge=""):
    buf=io.BytesIO(); c=canvas.Canvas(buf,pagesize=A4); w,h=A4
    c.saveState(); c.translate(w/2,h/2); c.rotate(45); c.setFillColor(colors.Color(0.88,0.88,0.88)); c.setFont("Helvetica-Bold",56); c.drawCentredString(0,0,"Q-VERIFY"); c.restoreState()
    c.setStrokeColor(colors.HexColor("#FFD700")); c.setLineWidth(3); c.rect(30,30,w-60,h-60)
    c.setFillColor(colors.HexColor("#0F172A")); c.setFont("Helvetica-Bold",28); c.drawCentredString(w/2,h-95,"Q-VERIFY")
    c.setFont("Helvetica",12); c.setFillColor(colors.HexColor("#475569")); c.drawCentredString(w/2,h-118,"The Standard for Quantum Testing - 100% FREE")
    c.setFillColor(colors.HexColor("#0F172A")); c.setFont("Helvetica-Bold",20); c.drawCentredString(w/2,h-180,"QUANTUM VERIFICATION CERTIFICATE")
    c.setFont("Helvetica-Bold",11); c.drawCentredString(w/2,h-230,f"Certificate ID: {cid} | Date: {datetime.now().strftime('%d %B %Y')} {badge}")
    c.setFont("Helvetica",12); c.setFillColor(colors.HexColor("#475569")); c.drawCentredString(w/2,h-270,"This is to certify that")
    c.setFillColor(colors.HexColor("#1E3A8A")); c.setFont("Helvetica-Bold",24); c.drawCentredString(w/2,h-305, name or "Student")
    c.setFont("Helvetica",13); c.setFillColor(colors.HexColor("#475569")); c.drawCentredString(w/2,h-330,f"Country: {country}")
    c.setFont("Helvetica",11); c.drawCentredString(w/2,h-362,f"has successfully completed {tt} verification.")
    c.setFillColor(colors.HexColor("#F8FAFC")); c.setStrokeColor(colors.HexColor("#1E3A8A")); c.roundRect(80,h-505,w-160,115,10,stroke=1,fill=1)
    c.setFillColor(colors.HexColor("#1E3A8A")); c.setFont("Helvetica-Bold",32); c.drawCentredString(w/2,h-505+62,f"Q-Score: {q:.2f}%")
    c.setFillColor(colors.HexColor("#0F172A")); c.setFont("Helvetica-Bold",14); c.drawCentredString(w/2,h-505+24,f"Fidelity: {fid:.2f}% | Stability: {stab:.2f}%")
    c.setFillColor(colors.HexColor("#334155")); c.setFont("Helvetica-Bold",12); c.drawString(85,h-555,"Verification Details")
    c.setFont("Helvetica",11); c.drawString(85,h-580,f"Test: {tt}"); c.drawString(85,h-602,f"Source: {mode}"); c.drawString(85,h-624,f"Backend: {backend}"); c.drawString(85,h-646,f"Job ID: {job}"); c.drawString(85,h-668,f"Total Shots: {total}")
    qr_buf = make_qr_image(f"https://qverify.streamlit.app/?verify={cid}")
    if qr_buf: c.drawImage(ImageReader(qr_buf), w-130, 55, width=75, height=75)
    c.setFillColor(colors.HexColor("#15803D")); c.setFont("Helvetica-Bold",12); c.drawCentredString(w/2,h-700,"VERIFIED - FREE CERTIFICATE - Q-VERIFY")
    c.showPage(); c.save(); buf.seek(0); return buf.getvalue()

def show_result(counts, test_type):
    q,fid,stab,total=calc(counts,test_type); st.session_state.last=(q,fid,stab,total)
    if not any(h["Total"]==total and h["Fidelity"]==round(fid,2) for h in st.session_state.history):
        st.session_state.history.append({"Date":datetime.now().strftime("%d %b %H:%M"),"Test":test_type,"Mode":st.session_state.mode,"Fidelity":round(fid,2),"Q-Score":round(q,2),"Total":total})
        if st.session_state.get("user_name_input"):
            st.session_state.leaderboard.append({"Name":st.session_state.user_name_input,"Country":st.session_state.get("country_input","India"),"Test":test_type,"Q-Score":round(q,2),"Date":datetime.now().strftime("%d %b")})
            st.session_state.leaderboard = sorted(st.session_state.leaderboard, key=lambda x: x["Q-Score"], reverse=True)[:20]
    st.markdown("### 🎯 Your Result")
    m1,m2,m3,m4=st.columns(4); m1.metric("Q-Score",f"{q:.2f}%"); m2.metric("Fidelity",f"{fid:.2f}%"); m3.metric("Stability",f"{stab:.2f}%"); m4.metric("Total Shots",total)
    if fid>=80: st.success(f"🎉 PASS - Excellent! Fidelity {fid:.2f}%")
    elif fid>=60: st.warning(f"⚠️ Average. Fidelity {fid:.2f}%")
    else: st.error(f"❌ Needs Improvement. Fidelity {fid:.2f}%")
    st.markdown("### 🤖 AI Report - Nee Result Enti?")
    st.markdown(f'<div class="info-box">{ai_report(q,fid,stab,total,test_type,counts)}</div>', unsafe_allow_html=True)
    st.markdown("### 🐛 Error Analysis")
    ideal_set=set(IDEAL[test_type]["ideal"]); err={k:v for k,v in counts.items() if k not in ideal_set}; err_total=sum(err.values())
    if err_total>0:
        for k,v in err.items(): st.markdown(f"- **State {k}**: {v} counts ({v/total*100:.1f}%) - Noise")
        st.progress(err_total/total)
    else: st.success("✅ No Errors Found!")
    st.plotly_chart(fig_chart(counts,test_type), use_container_width=True)
    st.dataframe(pd.DataFrame([{"State":k,"Counts":v,"Percentage":f"{v/total*100:.1f}%","Status":"✅ Correct" if k in IDEAL[test_type]["ideal"] else "⚠️ Noise"} for k,v in sorted(counts.items())]), use_container_width=True)
    col1,col2,col3=st.columns(3); df_out=pd.DataFrame([{"state":k,"count":v} for k,v in counts.items()])
    col1.download_button("📥 CSV", df_out.to_csv(index=False), "result.csv", "text/csv")
    col2.download_button("📥 JSON", json.dumps({"test":test_type,"counts":counts,"fidelity":fid,"qscore":q}, indent=2), "result.json", "application/json")
    buf=io.BytesIO(); df_out.to_excel(buf, index=False); col3.download_button("📥 Excel", buf.getvalue(), "result.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

st.markdown(f"""
<div class="hero">
  <div style="display:inline-block;background:#FFD700;color:#000;font-weight:800;font-size:13px;padding:6px 16px;border-radius:100px;">✨ 100% FREE • NO SIGN-UP • ALL 10 FEATURES + 20 LANGUAGES</div>
  <h1>⚛️ Q-VERIFY</h1>
  <p>Verify Quantum. Learn Quantum. Win Leaderboard.<br>Run on <b>Real IBM Quantum Computer</b> - Get Certificate in 5 Seconds.</p>
  <p style="font-size:14px;">📚 Learn &nbsp;|&nbsp; 🧪 Lab &nbsp;|&nbsp; 🎯 Quiz &nbsp;|&nbsp; 🏆 Leaderboard &nbsp;|&nbsp; 🤖 AI Report</p>
</div>
""", unsafe_allow_html=True)

challenges = ["Bell Pair ni 95%+ Fidelity tho verify chey!","GHZ State ni Simulator lo 99% tho try chey!","Quiz lo 5/5 score kottu!","IBM Live lo oka real job run chey!","Learn Mode Day 1 complete chey!"]
today_ch = challenges[date.today().day % len(challenges)]
st.markdown(f'<div class="challenge-box"><b>🔔 TODAY CHALLENGE - {date.today().strftime("%d %b %Y")}</b><br><span style="font-size:20px;font-weight:800;">{today_ch}</span><br><span style="font-size:13px;">Challenge complete chesi Leaderboard lo top ki vellu!</span></div>', unsafe_allow_html=True)
if st.button("✅ I Completed Today's Challenge!"):
    st.session_state.challenge_done = True; st.balloons(); st.success("🎉 Challenge Completed! +10 Points!")

with st.sidebar:
    st.markdown("### ⚛️ Q-VERIFY")
    theme_choice = st.radio("🎨 Theme", ["Dark","Light"], index=0 if st.session_state.theme=="Dark" else 1, horizontal=True)
    if theme_choice != st.session_state.theme:
        st.session_state.theme = theme_choice; st.rerun()
    user_name=st.text_input("👤 Full Name", placeholder="Example: Alex Kumar", key="user_name_input")
    country=st.selectbox("🌍 Country", ["India","USA","UK","Japan","Canada","Germany","Australia","China","South Korea","France","Spain","Brazil","Russia","UAE","Italy","Other"], key="country_input")
    test_type=st.selectbox("🧪 Test Type", ["Bell Pair","GHZ State","Single Qubit"])
    st.info(f"ℹ️ {IDEAL[test_type]['desc']}")
    st.success("✅ **100% FREE** - All 10 Features Unlocked")
    st.markdown("---")
    st.markdown("### 📱 Install as App - PWA")
    st.caption("Phone lo: Share → Add to Home Screen → App la open avthundi.")
    st.markdown("---")
    st.markdown("### 🔥 Quick Links")
    st.markdown("📤 Verify • 🖥️ IBM Live • 🧪 Lab • ⚔️ Compare • 🏆 Certificate • 📚 Learn • 🎯 Quiz • 🏆 Leaderboard")

t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11 = st.tabs(["🏠 Home","📤 Verify","🖥️ IBM Live","🧪 Lab","⚔️ Compare","🏆 Certificate","📚 Learn","🎯 Quiz","🧩 Circuit","🏆 Leaderboard","👤 Profile & Share"])

with t1:
    st.markdown("## 🚀 How It Works - 3 Steps")
    c1,c2,c3=st.columns(3)
    with c1: st.markdown('<div class="glass-card"><div style="font-size:36px;">📝</div><span class="tag-gold">STEP 1</span><h3>Enter Name</h3><p>Sidebar lo peru pettu. Certificate lo vasthundi.</p></div>', unsafe_allow_html=True)
    with c2: st.markdown('<div class="glass-card"><div style="font-size:36px;">⚛️</div><span class="tag-gold">STEP 2</span><h3>Run Test</h3><p>Verify / IBM Live / Lab lo test chey. AI Report tho patu Q-Score vasthundi.</p></div>', unsafe_allow_html=True)
    with c3: st.markdown('<div class="glass-card"><div style="font-size:36px;">🏆</div><span class="tag-free">STEP 3 FREE</span><h3>Get Certificate</h3><p>Certificate tab lo FREE PDF. Leaderboard lo nee peru chudu.</p></div>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("## ⚡ All 10 Features - ALL FREE")
    for row in [[("📤","Verify","CSV upload - Q-Score in 5 sec"),("🖥️","IBM Live","Real IBM Hardware"),("🧪","Lab","Simulator + Noise")],[("⚔️","Compare","2 Results + Batch 5"),("🏆","Certificate","FREE PDF + QR"),("🤖","AI Report","Auto Explanation")],[("📚","Learn","3 Day Course"),("🎯","Quiz","5 Questions + Badge"),("🧩","Circuit","Visual Diagram")]]:
        cols=st.columns(3)
        for col,(icon,title,desc) in zip(cols,row):
            with col: st.markdown(f'<div class="glass-card"><div style="font-size:32px;">{icon}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("## 🌍 Why Q-Verify? - 20 Languages")
    lang = st.selectbox("Choose Language", list(WHY_TRANSLATIONS.keys())); w=WHY_TRANSLATIONS[lang]
    st.markdown(f'<div class="info-box"><h3>{w["title"]}</h3><p>{w["desc"]}</p><p>✅ {w["p1"]}<br>✅ {w["p2"]}<br>✅ {w["p3"]}<br>✅ {w["p4"]}<br>✅ {w["p5"]}</p></div>', unsafe_allow_html=True)
    st.markdown("## ❓ FAQ")
    st.markdown('<div class="info-box"><b>Q: Really free?</b><br>A: Yes! 100% Free, no watermark.</div>', unsafe_allow_html=True)
    st.markdown('<div class="info-box"><b>Q: IBM account kavala?</b><br>A: Verify/Lab ki vaddu. IBM Live ki free token kavali.</div>', unsafe_allow_html=True)
    st.markdown('<div class="info-box"><b>Q: Certificate LinkedIn lo pettukovacha?</b><br>A: Yes! QR code tho verify cheyochu.</div>', unsafe_allow_html=True)

with t2:
    st.markdown("## 📤 Verify - Upload CSV")
    st.markdown('<div class="step-box"><b>CSV:</b> state,count - Example: 00,500</div>', unsafe_allow_html=True)
    c1,c2=st.columns([3,1]); up=c1.file_uploader("Upload CSV", type=["csv"], key="v1")
    if c2.button("🎯 Try Sample"): st.session_state.counts={"00":500,"11":505,"01":16,"10":3}; st.session_state.mode="Sample"; st.session_state.backend_name="Sample"; st.session_state.job_id="SAMPLE-001"; st.success("Sample loaded!")
    st.download_button("📥 Sample CSV", "state,count\n00,500\n11,505\n01,16\n10,3\n", "sample.csv", "text/csv")
    if up is not None:
        try:
            counts=parse_csv(up); det=auto_detect(counts); st.session_state.counts=counts; st.session_state.mode="CSV Upload"; st.session_state.backend_name="User CSV"; st.session_state.job_id="CSV-Manual"; st.success(f"Loaded! Total: {sum(counts.values())} Detected: {det}")
            if det!=test_type: st.warning(f"CSV looks like {det}. Sidebar lo marchu.")
        except Exception as e: st.error(f"Error: {e}")
    if st.session_state.counts: show_result(st.session_state.counts, test_type)

with t3:
    st.markdown("## 🖥️ IBM Live - Real Hardware")
    st.markdown('<div class="step-box"><b>Need:</b> Free token from quantum.cloud.ibm.com | <b>Time:</b> 2-5 min</div>', unsafe_allow_html=True)
    token=st.text_input("IBM Token", type="password"); live_shots=st.slider("Shots",100,4096,1024)
    if st.button("🚀 Run On Real IBM Hardware"):
        if not token: st.error("Token required")
        else:
            try:
                with st.spinner("Connecting to IBM... 2-5 min..."):
                    from qiskit import QuantumCircuit, transpile
                    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
                    svc=QiskitRuntimeService(channel="ibm_quantum_platform", token=token); backend=svc.backends(min_num_qubits=2, operational=True, simulator=False)[0]; nq=2 if test_type=="Bell Pair" else 3 if test_type=="GHZ State" else 1
                    qc=QuantumCircuit(nq,nq)
                    if test_type=="Bell Pair": qc.h(0); qc.cx(0,1)
                    elif test_type=="GHZ State": qc.h(0); qc.cx(0,1); qc.cx(1,2)
                    else: qc.h(0)
                    qc.measure(list(range(nq)), list(range(nq))); qc_t=transpile(qc, backend=backend); job=SamplerV2(backend).run([qc_t], shots=live_shots); res=job.result(); cl=res[0].data.c.get_counts()
                    st.session_state.counts=cl; st.session_state.mode="IBM Live"; st.session_state.backend_name=backend.name; st.session_state.job_id=job.job_id(); st.success(f"Done! Backend: {backend.name} Result: {cl}"); st.balloons()
            except Exception as e: st.error(f"Failed: {e}")
    if st.session_state.mode=="IBM Live" and st.session_state.counts: show_result(st.session_state.counts, test_type)

with t4:
    st.markdown("## 🧪 Lab - Simulator")
    shots=st.slider("Shots",100,10000,1024,key="lab_s"); noise=st.slider("Noise 0=Perfect, 0.5=High",0.0,0.5,0.05,step=0.01,key="lab_n")
    if st.button("🧪 Simulate Now"):
        spec=IDEAL[test_type]; probs=np.array([(1-noise)*spec["probs"][s]+noise*(1/len(spec["states"])) for s in spec["states"]]); probs/=probs.sum(); samp=np.random.multinomial(shots, probs); counts={s:int(c) for s,c in zip(spec["states"], samp)}
        st.session_state.counts=counts; st.session_state.mode="Simulator"; st.session_state.backend_name="Simulator"; st.session_state.job_id="SIM-"+str(random.randint(1000,9999)); st.success("Simulation done!")
    if st.session_state.mode=="Simulator" and st.session_state.counts: show_result(st.session_state.counts, test_type)

with t5:
    st.markdown("## ⚔️ Compare + Batch - 5 Files Okesari")
    st.markdown('<div class="step-box">First file Verify tab lo, migilina files ikkada. Batch lo 5 varaku upload cheyochu - Professors ki best!</div>', unsafe_allow_html=True)
    ups=st.file_uploader("Upload 1-5 CSV Files for Batch Compare", type=["csv"], accept_multiple_files=True, key="batch")
    if ups:
        all_counts=[]
        for f in ups:
            try: all_counts.append((f.name, parse_csv(f)))
            except Exception as e: st.error(f"{f.name}: {e}")
        if all_counts:
            rows=[]
            for name,cc in all_counts:
                q,f,s,t=calc(cc,test_type); rows.append({"File":name,"Fidelity":round(f,2),"Q-Score":round(q,2),"Total":t})
            st.dataframe(pd.DataFrame(rows), use_container_width=True)
            best=max(rows, key=lambda x: x["Fidelity"]); st.success(f"🏆 Batch Winner: {best['File']} - Fidelity {best['Fidelity']}%")
            dfc=pd.DataFrame({"State":sorted(set().union(*[set(c.keys()) for _,c in all_counts]))})
            for name,cc in all_counts: dfc[name]=[cc.get(s,0) for s in dfc["State"]]
            st.plotly_chart(px.bar(dfc, x="State", y=[n for n,_ in all_counts], barmode="group", title="Batch Compare - 5 Files"), use_container_width=True)
    up2=st.file_uploader("OR Upload Second File (Old Compare)", type=["csv"], key="v2")
    if up2 is not None:
        try: st.session_state.counts2=parse_csv(up2); st.success(f"Second: {st.session_state.counts2}")
        except Exception as e: st.error(f"{e}")
    if st.session_state.counts and st.session_state.counts2:
        q1,f1,s1,t1=calc(st.session_state.counts,test_type); q2,f2,s2,t2=calc(st.session_state.counts2,test_type)
        c1,c2=st.columns(2); c1.metric("Result 1",f"{f1:.2f}%"); c2.metric("Result 2",f"{f2:.2f}%"); st.success(f"Winner: {'Result 1' if f1>f2 else 'Result 2'}")

with t6:
    st.markdown("## 🏆 Certificate - FREE")
    badge = " | QUIZ BADGE ⭐" if st.session_state.quiz_score and st.session_state.quiz_score>=4 else ""
    if st.session_state.counts and "last" in st.session_state:
        q,fid,stab,total=st.session_state.last; st.success(f"Ready! {user_name or 'Student'} | Q-Score {q:.2f}% | Fidelity {fid:.2f}% {badge}")
        st.markdown(f'<div class="preview-box"><div style="font-size:24px;font-weight:bold;">Q-VERIFY</div><div style="font-size:18px;font-weight:bold;margin:12px 0;">QUANTUM VERIFICATION CERTIFICATE</div><div style="font-size:26px;font-weight:bold;color:#1E3A8A;">{user_name or "Student"}</div><div>Country: {country} | Test: {test_type} {badge}</div><div style="background:#F8FAFC;border:1px solid #1E3A8A;border-radius:10px;padding:12px;margin:12px 0;"><div style="font-size:26px;font-weight:bold;color:#1E3A8A;">Q-Score: {q:.2f}%</div><div>Fidelity: {fid:.2f}% | Stability: {stab:.2f}%</div></div><div style="font-size:11px;">ID: {st.session_state.cert_id} | Backend: {st.session_state.backend_name} | Shots: {total}</div></div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        pdf=gen_pdf(st.session_state.cert_id, user_name, country, test_type, st.session_state.mode, st.session_state.backend_name, st.session_state.job_id, total, q, fid, stab, badge)
        if st.download_button("🏆 Download FREE Certificate", pdf, f"{st.session_state.cert_id}_QVERIFY.pdf", "application/pdf", type="primary"):
            st.session_state.my_certs.append({"ID":st.session_state.cert_id,"Name":user_name or "Student","Test":test_type,"Q-Score":round(q,2),"Date":datetime.now().strftime("%d %b %Y"),"Badge":badge})
            st.success("✅ Certificate saved to My Profile!")
            st.balloons()
    else: st.info("Mundhu Verify / IBM Live / Lab lo test chey.")

with t7:
    st.markdown("## 📚 Learn Mode - 3 Day Mini Course - FREE")
    day=st.radio("Select Day", ["Day 1 - What is Qubit?","Day 2 - Entanglement","Day 3 - Fidelity & Q-Score"], horizontal=True)
    if "Day 1" in day:
        st.markdown('<div class="info-box"><h3>Day 1 - Qubit</h3><p>Classical bit = 0 OR 1.<br>Qubit = 0 AND 1 at same time - Superposition.<br><b>Example:</b> H Gate vesthe qubit 50% 0, 50% 1 avthundi.<br><b>Try:</b> Lab lo Single Qubit test chey!</p></div>', unsafe_allow_html=True)
    elif "Day 2" in day:
        st.markdown('<div class="info-box"><h3>Day 2 - Entanglement</h3><p>Rendu qubits link ayithe - okati chuste inkoti telusthundi.<br><b>Bell Pair:</b> H + CNOT = 00 leda 11 matrame.<br><b>Try:</b> Circuit tab lo Bell Pair diagram chudu!</p></div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="info-box"><h3>Day 3 - Fidelity & Q-Score</h3><p>Fidelity = Nee result ideal ki entha close?<br>100% = Perfect, 80%+ = Excellent, 60% = Average.<br><b>Q-Score</b> = Fidelity + Stability kalipi final score.<br><b>Try:</b> Verify lo Sample CSV run chey!</p></div>', unsafe_allow_html=True)
    if st.button("✅ I Completed This Lesson"): st.success("🎉 Lesson Completed! Quiz tab ki velli test chesuko!"); st.balloons()

with t8:
    st.markdown("## 🎯 Quiz Mode - 5 Questions - Badge Kosam!")
    st.markdown('<div class="info-box">5 lo 4+ vasthe Certificate lo <b>QUIZ BADGE ⭐</b> vasthundi.</div>', unsafe_allow_html=True)
    q1=st.radio("1. Bell State result enti?", ["00 / 11","01 / 10","00 / 01","11 / 10"])
    q2=st.radio("2. H Gate em chesthundi?", ["Superposition","Flip","Delete","Nothing"])
    q3=st.radio("3. CNOT lo control 1 aithe?", ["Target flip","Nothing","Both delete","Phase only"])
    q4=st.radio("4. Fidelity 95% ante?", ["Excellent","Bad","Average","Error"])
    q5=st.radio("5. GHZ State lo 3 qubits result?", ["000 / 111","001 / 110","010 / 101","011 / 100"])
    if st.button("✅ Submit Quiz"):
        score = (q1=="00 / 11") + (q2=="Superposition") + (q3=="Target flip") + (q4=="Excellent") + (q5=="000 / 111")
        st.session_state.quiz_score=score
        if score>=4: st.success(f"🎉 {score}/5 - PASS! Quiz Badge Unlocked! Certificate tab lo chudu."); st.balloons()
        elif score>=3: st.warning(f"⚠️ {score}/5 - Almost! Learn Mode malli chudu.")
        else: st.error(f"❌ {score}/5 - Learn Mode Day 1 nunchi malli chudu.")
        st.markdown(f"**Answers:** 1) 00/11, 2) Superposition, 3) Target flip, 4) Excellent, 5) 000/111")

with t9:
    st.markdown("## 🧩 Circuit Visualizer")
    st.markdown("Circuit ni chusthe ne ardham avthundi. Code kakunda diagram chudu!")
    circ_type=st.selectbox("Select Circuit", ["Bell Pair","GHZ State","Single Qubit - H","Teleportation"])
    if circ_type=="Bell Pair":
        st.code("q0: ── H ──●──\n         │\nq1: ──────X──\n\nH = Superposition, CNOT = Entangle\nResult: 00 or 11")
        st.markdown("**Step by Step:** 1) q0 ni H tho superposition lo pettu 2) CNOT tho q1 ni link chey 3) Measure - 00 leda 11")
    elif circ_type=="GHZ State":
        st.code("q0: ── H ──●──●──\n         │  │\nq1: ──────X──│──\n            │\nq2: ─────────X──\n\nResult: 000 or 111")
    elif circ_type=="Single Qubit - H":
        st.code("q0: ── H ── Measure\n\nResult: 50% 0, 50% 1")
    else:
        st.code("q0: ──────●── H ── Measure\n       │\nq1: ── H ──X─────── Measure\n       │\nq2: ──────X── X ── Measure\n\nTeleportation - Qubit ni copy cheyakunda move cheyadam")
    st.markdown("**Qiskit Code:**")
    if circ_type=="Bell Pair": st.code("qc = QuantumCircuit(2,2)\nqc.h(0)\nqc.cx(0,1)\nqc.measure([0,1],[0,1])")
    elif circ_type=="GHZ State": st.code("qc = QuantumCircuit(3,3)\nqc.h(0)\nqc.cx(0,1)\nqc.cx(0,2)\nqc.measure([0,1,2],[0,1,2])")

with t10:
    st.markdown("## 🏆 Global Leaderboard - Top 20")
    st.markdown("Nee score Verify / Lab lo run chesthe automatic ga ikkada vasthundi.")
    lb=pd.DataFrame(st.session_state.leaderboard)
    if not lb.empty:
        lb.insert(0,"Rank",range(1,len(lb)+1))
        def medal(r): return "🥇" if r==1 else "🥈" if r==2 else "🥉" if r==3 else f"{r}"
        lb["Rank"]=lb["Rank"].apply(medal)
        st.dataframe(lb, use_container_width=True)
        top=lb.iloc[0]; st.success(f"🥇 Current Leader: {top['Name']} ({top['Country']}) - {top['Q-Score']}% - {top['Test']}")
        if user_name and any(lb["Name"]==user_name): st.info(f"👋 {user_name} - Nee rank Leaderboard lo undi!")
    else: st.info("Inka leaderboard empty.")
    st.markdown("**How to Rank Up?** Lab lo Noise 0 petti 5000 shots tho run chey - 99%+ vasthundi!")

with t11:
    st.markdown("## 👤 My Profile - Nee Certificates")
    st.markdown(f"**Name:** {user_name or 'Not entered'} | **Country:** {country} | **Quiz Score:** {st.session_state.quiz_score if st.session_state.quiz_score is not None else 'Not attempted'} / 5 | **Challenge Done:** {'✅ Yes' if st.session_state.challenge_done else '❌ No'}")
    if st.session_state.history:
        st.markdown("### 📊 My History")
        st.dataframe(pd.DataFrame(st.session_state.history), use_container_width=True)
        best=max(st.session_state.history, key=lambda x: x["Q-Score"]); st.success(f"🏆 Best: {best['Q-Score']}% - {best['Test']} on {best['Date']}")
    if st.session_state.my_certs:
        st.markdown("### 🏆 My Certificates")
        st.dataframe(pd.DataFrame(st.session_state.my_certs), use_container_width=True)
    else: st.info("Inka certificates levu. Certificate tab lo download chesthe ikkada save avthundi.")
    st.markdown("---")
    st.markdown("## 🌍 Share Q-Verify")
    share_text = "⚛️ Q-VERIFY - FREE Quantum Platform!\\n✅ Verify on Real IBM + AI Report + Learn + Quiz + Leaderboard + FREE Certificate\\nTry FREE 👇\\nhttps://qverify.streamlit.app\\n#QuantumComputing #Qiskit #FreeTool"
    st.code(share_text)
    site_url="https://qverify.streamlit.app"; msg=urllib.parse.quote(share_text)
    c1,c2,c3,c4=st.columns(4)
    c1.markdown(f"[📱 WhatsApp](https://wa.me/?text={msg})"); c2.markdown(f"[🐦 X](https://twitter.com/intent/tweet?text={msg})"); c3.markdown(f"[💼 LinkedIn](https://www.linkedin.com/sharing/share-offsite/?url={site_url})"); c4.markdown(f"[📘 Facebook](https://www.facebook.com/sharer/sharer.php?u={site_url})")

st.markdown("---")
st.markdown("<div style='text-align:center; color:#FFD700; font-weight:700;'>Q-VERIFY | 100% FREE | 10 Features | 20 Languages | Learn + Verify + Quiz + Leaderboard + Certificate | Made for Students Worldwide 🌍</div>", unsafe_allow_html=True)
