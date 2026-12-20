import io
import random
from datetime import datetime

import streamlit as st

# ----------------------------------------------------------------------------
# رفيق — Kuwait NCD Follow-Up Companion (Streamlit prototype)
# ----------------------------------------------------------------------------

st.set_page_config(page_title="رفيق — متابعة السكري والضغط", page_icon="🩺", layout="centered")

TEAL = "#0F6B64"
TEAL_DARK = "#0B4F4A"
CREAM = "#FAF8F5"
CORAL = "#F4733F"
INK = "#1C2B2A"
MUTED = "#8A9391"
BORDER = "#E3E0DA"
GREEN = "#2E9E6B"
AMBER = "#E0A32A"
RED = "#C0392B"
BLUE = "#1D4ED8"

PATIENT_NAME = "أبو فهد"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Tajawal', sans-serif;
    }}
    .stApp {{
        background-color: {CREAM};
    }}
    .block-container {{
        direction: rtl;
        max-width: 460px;
        padding-top: 1.2rem;
        padding-bottom: 5rem;
    }}
    .main p, .main label, .main li, [data-testid="stMarkdownContainer"] {{
        font-family: 'Tajawal', sans-serif;
    }}
    .rf-card {{
        background: #FFFFFF;
        border: 1px solid {BORDER};
        border-radius: 16px;
        padding: 16px;
        margin-bottom: 14px;
    }}
    .rf-banner {{
        background: #FDEEE7;
        border: 1px solid #F6C9AE;
        border-radius: 14px;
        padding: 12px 14px;
        margin-bottom: 14px;
    }}
    .rf-guide {{
        background: #EAF2FB;
        border: 1px solid #C9DCF5;
        border-radius: 14px;
        padding: 12px 14px;
        margin-bottom: 14px;
        color: {BLUE};
        font-weight: 700;
        font-size: 13px;
        line-height: 1.8;
    }}
    .rf-guide-bp {{
        background: #FBEAEA;
        border: 1px solid #F3C9C5;
        border-radius: 14px;
        padding: 12px 14px;
        margin-bottom: 14px;
        color: {RED};
        font-weight: 700;
        font-size: 13px;
        line-height: 1.8;
    }}
    .rf-sub {{
        color: {MUTED};
        font-size: 11.5px;
        margin-top: 2px;
    }}
    .rf-title {{
        color: {INK};
        font-weight: 800;
        font-size: 19px;
        margin-bottom: 2px;
    }}
    .rf-swatch {{
        width: 34px; height: 34px; border-radius: 10px; display:inline-block;
        border: 1px solid rgba(0,0,0,.08);
    }}
    .rf-badge {{
        display:inline-block; background:#F1EEE8; color:#6B6459; font-size:11px;
        font-weight:700; border-radius:999px; padding:3px 10px;
    }}
    .rf-dot {{ width:10px; height:10px; border-radius:999px; display:inline-block; margin-left:8px; }}
    div[data-testid="stButton"] button {{
        border-radius: 12px;
        font-weight: 700;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# State
# ----------------------------------------------------------------------------

def init_state():
    defaults = {
        "logged_in": False,
        "onboarded": False,
        "screen": "login",
        "basic_info": {"age": None, "sex": None, "allergies": "", "conditions": [], "notes": ""},
        "meds": [
            {"id": 1, "name": "ميتفورمين", "dose": "500 ملغ", "color_name": "أبيض", "color_hex": "#F4F3EF",
             "time": "08:00", "kuwaiti": f"يبه {PATIENT_NAME}، هذا وقت دوا السكر. الحبة البيضة، حبة وحدة بعد الفطور."},
            {"id": 2, "name": "أملوديبين", "dose": "5 ملغ", "color_name": "زهري", "color_hex": "#F2B6C6",
             "time": "12:00", "kuwaiti": f"يبه {PATIENT_NAME}، الحين وقت دوا الضغط. الحبة الزهري، حبة وحدة بعد الغدا."},
            {"id": 3, "name": "أتورفاستاتين", "dose": "20 ملغ", "color_name": "أصفر", "color_hex": "#F2D77E",
             "time": "21:00", "kuwaiti": f"يبه {PATIENT_NAME}، قبل لا تنام خذ دوا الكولسترول. الحبة الصفرا، حبة وحدة."},
        ],
        "glucose_log": [
            {"type": "صائم", "value": 110, "when": "اليوم — ٧:٠٠ ص"},
            {"type": "بعد الأكل", "value": 168, "when": "أمس — ٢:٠٠ م"},
            {"type": "صائم", "value": 145, "when": "أمس — ٧:٠٠ ص"},
        ],
        "bp_log": [
            {"sys": 128, "dia": 82, "pulse": 74, "when": "اليوم — صباحاً"},
            {"sys": 145, "dia": 92, "pulse": 80, "when": "أمس — مساءً"},
            {"sys": 132, "dia": 85, "pulse": 76, "when": "أمس — صباحاً"},
        ],
        "next_med_id": 4,
        "tts_cache": {},
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def goto(screen):
    st.session_state.screen = screen
    st.rerun()


def glucose_dot(reading_type, value):
    if reading_type == "صائم":
        if value < 100:
            return GREEN
        if value < 126:
            return AMBER
        return RED
    else:
        if value < 140:
            return GREEN
        if value < 200:
            return AMBER
        return RED


def bp_dot(sys_v, dia_v):
    if sys_v < 120 and dia_v < 80:
        return GREEN
    if sys_v < 140 and dia_v < 90:
        return AMBER
    return RED


def synth_voice(text):
    """Try to generate real Arabic speech audio for the reminder text.
    Falls back to showing the text only if TTS is unreachable (e.g. no
    outbound internet in this sandbox)."""
    cache = st.session_state.tts_cache
    if text in cache:
        return cache[text]
    try:
        from gtts import gTTS
        buf = io.BytesIO()
        gTTS(text=text, lang="ar").write_to_fp(buf)
        buf.seek(0)
        audio_bytes = buf.read()
        cache[text] = audio_bytes
        return audio_bytes
    except Exception:
        cache[text] = None
        return None


def top_bar(title, back_to=None):
    cols = st.columns([1, 5])
    with cols[0]:
        if back_to:
            if st.button("→", key=f"back_{title}", help="الرجوع"):
                goto(back_to)
    with cols[1]:
        st.markdown(f"<div class='rf-title'>{title}</div>", unsafe_allow_html=True)


def bottom_nav(active):
    st.write("")
    st.markdown("<hr style='margin:18px 0 10px 0;border-color:%s'>" % BORDER, unsafe_allow_html=True)
    items = [
        ("home", "الرئيسية"),
        ("medications", "الأدوية"),
        ("diabetes", "السكري"),
        ("bp", "الضغط"),
        ("education", "التوعية"),
    ]
    cols = st.columns(len(items))
    for col, (key, label) in zip(cols, items):
        with col:
            prefix = "● " if key == active else ""
            if st.button(prefix + label, key=f"nav_{key}"):
                if key != active:
                    goto(key)


# ----------------------------------------------------------------------------
# Screens
# ----------------------------------------------------------------------------

def screen_login():
    st.markdown(
        f"""
        <div style='text-align:center;margin-top:40px;margin-bottom:30px'>
            <div style='width:64px;height:64px;border-radius:18px;background:{TEAL};
                        display:flex;align-items:center;justify-content:center;margin:0 auto 14px auto'>
                <span style='color:white;font-size:28px;font-weight:800'>♡</span>
            </div>
            <div style='font-size:26px;font-weight:800;color:{TEAL_DARK}'>رفيق</div>
            <div style='color:{MUTED};font-size:13px;margin-top:4px'>متابعة يومية لسكر الدم وضغط الدم<br>بمساعدة ممرضتك</div>
            <div style='color:#C6CAC8;font-size:10px;letter-spacing:1px;margin-top:10px'>KUWAIT NCD FOLLOW-UP COMPANION · PROTOTYPE</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    with st.container():
        st.markdown("<div class='rf-card'>", unsafe_allow_html=True)
        st.text_input("رقم الهاتف أو الرقم المدني", key="login_id", placeholder="965 0000 0000")
        st.text_input("كلمة المرور", key="login_pw", type="password", placeholder="••••••••")
        if st.button("تسجيل الدخول", use_container_width=True, type="primary"):
            st.session_state.logged_in = True
            goto("basic_info" if not st.session_state.onboarded else "home")
        st.markdown(
            "<div class='rf-sub' style='text-align:center'>نسخة تجريبية — بيانات العرض فقط، وليست بياناتك الحقيقية</div>",
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)


def screen_basic_info():
    top_bar("المعلومات الأساسية", back_to="home" if st.session_state.onboarded else None)
    bi = st.session_state.basic_info
    with st.container():
        st.markdown("<div class='rf-card'>", unsafe_allow_html=True)
        age = st.number_input("العمر", min_value=0, max_value=120, value=bi["age"] or 55, step=1)
        sex = st.radio("الجنس", ["ذكر", "أنثى"], index=0 if bi["sex"] != "أنثى" else 1, horizontal=True)
        allergies = st.text_input("حساسية من أدوية معينة", value=bi["allergies"], placeholder="مثال: بنسلين")
        conditions = st.multiselect(
            "أمراض أو حالات خاصة",
            ["سكري نوع ٢", "ضغط دم", "كولسترول", "مشاكل كلى", "أمراض قلب"],
            default=bi["conditions"],
        )
        notes = st.text_area("ملاحظات إضافية", value=bi["notes"], placeholder="أي شيء تحب تذكر فيه الممرضة")
        if st.button("حفظ ومتابعة", use_container_width=True, type="primary"):
            st.session_state.basic_info = {
                "age": age, "sex": sex, "allergies": allergies,
                "conditions": conditions, "notes": notes,
            }
            st.session_state.onboarded = True
            goto("home")
        st.markdown("</div>", unsafe_allow_html=True)


def screen_home():
    bi = st.session_state.basic_info
    hello = "مساء الخير" if datetime.now().hour >= 12 else "صباح الخير"
    st.markdown(f"<div class='rf-title'>{hello}، {PATIENT_NAME}</div>", unsafe_allow_html=True)
    st.write("")
    next_med = min(st.session_state.meds, key=lambda m: m["time"])
    st.markdown(
        f"""
        <div class='rf-banner'>
            <b style='color:{CORAL}'>⏰ تذكير قادم — {next_med['time']}</b><br>
            <span style='color:{INK}'>{next_med['name']} — {next_med['dose']}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tiles = [
        ("medications", "الأدوية والتذكيرات"),
        ("diabetes", "سجل السكري"),
        ("bp", "سجل ضغط الدم"),
        ("education", "التوعية الصحية"),
    ]
    c1, c2 = st.columns(2)
    for col, (key, label) in zip([c1, c2, c1, c2], tiles):
        with col:
            if st.button(label, key=f"tile_{key}", use_container_width=True):
                goto(key)

    st.write("")
    if st.button("تعديل المعلومات الأساسية", use_container_width=True):
        goto("basic_info")
    bottom_nav("home")


def screen_medications():
    top_bar("الأدوية والتذكيرات", back_to="home")
    for med in sorted(st.session_state.meds, key=lambda m: m["time"]):
        with st.container():
            st.markdown(
                f"<div class='rf-card' style='display:flex;align-items:center;gap:12px'>"
                f"<div class='rf-swatch' style='background:{med['color_hex']};flex-shrink:0'></div>"
                f"<div><b>{med['name']}</b> — {med['dose']}<br>"
                f"<span class='rf-sub'>اللون: {med['color_name']} · الوقت: {med['time']}</span></div>"
                f"</div>",
                unsafe_allow_html=True,
            )
            if st.button("تشغيل التذكير الصوتي", key=f"play_{med['id']}", use_container_width=True):
                with st.spinner("يجري تحضير الرسالة الصوتية…"):
                    audio = synth_voice(med["kuwaiti"])
                if audio:
                    st.audio(audio, format="audio/mp3")
                else:
                    st.info(
                        "تعذّر الوصول إلى خدمة تحويل النص إلى صوت من هنا، فهذا نص الرسالة فقط:\n\n"
                        f"«{med['kuwaiti']}»"
                    )

    with st.expander("+ إضافة دواء"):
        name = st.text_input("اسم الدواء", key="new_med_name")
        dose = st.text_input("الجرعة", key="new_med_dose", placeholder="مثال: 10 ملغ")
        color_name = st.selectbox("لون الحبة", ["أبيض", "أصفر", "زهري", "أزرق", "برتقالي"], key="new_med_color")
        color_map = {"أبيض": "#F4F3EF", "أصفر": "#F2D77E", "زهري": "#F2B6C6", "أزرق": "#AFC9E8", "برتقالي": "#F3C089"}
        t = st.text_input("وقت التذكير (مثال 09:00)", key="new_med_time", value="09:00")
        if st.button("حفظ الدواء", key="save_new_med"):
            if name and dose:
                st.session_state.meds.append({
                    "id": st.session_state.next_med_id,
                    "name": name, "dose": dose,
                    "color_name": color_name, "color_hex": color_map[color_name],
                    "time": t,
                    "kuwaiti": f"يبه {PATIENT_NAME}، وقت دوا {name}. الحبة {color_name}، {dose}.",
                })
                st.session_state.next_med_id += 1
                st.rerun()
            else:
                st.warning("اكتب اسم الدواء والجرعة أولاً")
    bottom_nav("medications")


def screen_diabetes():
    top_bar("سجل السكري", back_to="home")
    st.markdown(
        "<div class='rf-guide'>متى نقيس؟ قياس السكر الصائم مرة وحدة باليوم (كل ٢٤ ساعة)، وزيادة القياسات إذا طبيبك طلب ذلك</div>",
        unsafe_allow_html=True,
    )
    with st.container():
        st.markdown("<div class='rf-card'>", unsafe_allow_html=True)
        reading_type = st.radio("نوع القياس", ["صائم", "بعد الأكل", "عشوائي"], horizontal=True)
        value = st.number_input("القيمة (mg/dL)", min_value=0, max_value=600, value=110, step=1)
        if st.button("حفظ القياس", use_container_width=True, type="primary"):
            st.session_state.glucose_log.insert(0, {
                "type": reading_type, "value": value, "when": "الآن"
            })
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("**آخر القياسات**")
    for h in st.session_state.glucose_log:
        dot = glucose_dot(h["type"], h["value"])
        st.markdown(
            f"<div class='rf-card' style='display:flex;align-items:center;padding:12px 14px'>"
            f"<span class='rf-dot' style='background:{dot}'></span>"
            f"<div><b>{h['value']} mg/dL</b> — {h['type']}<br><span class='rf-sub'>{h['when']}</span></div>"
            f"</div>",
            unsafe_allow_html=True,
        )
    bottom_nav("diabetes")


def screen_bp():
    top_bar("سجل ضغط الدم", back_to="home")
    st.markdown(
        "<div class='rf-guide-bp'>القياس المثالي: مرتين باليوم (صباحاً ومساءً)، قياسين وراء بعض كل مرة، "
        "لمدة ٤ إلى ٧ أيام متتالية<br><span style='font-size:10.5px;color:#9A6A54;font-weight:400'>"
        "حسب مبدأ «722» لقياس الضغط في البيت — إرشادات الجمعية الأوروبية لضغط الدم (ESH)</span></div>",
        unsafe_allow_html=True,
    )
    with st.container():
        st.markdown("<div class='rf-card'>", unsafe_allow_html=True)
        time_of_day = st.radio("وقت القياس", ["صباحاً", "مساءً"], horizontal=True)
        c1, c2 = st.columns(2)
        with c1:
            sys_v = st.number_input("الانقباضي", min_value=0, max_value=300, value=130, step=1)
        with c2:
            dia_v = st.number_input("الانبساطي", min_value=0, max_value=200, value=85, step=1)
        pulse = st.number_input("النبض (اختياري)", min_value=0, max_value=220, value=78, step=1)
        if st.button("حفظ القياس", use_container_width=True, type="primary"):
            st.session_state.bp_log.insert(0, {
                "sys": sys_v, "dia": dia_v, "pulse": pulse, "when": f"الآن — {time_of_day}"
            })
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("**آخر القياسات**")
    for h in st.session_state.bp_log:
        dot = bp_dot(h["sys"], h["dia"])
        st.markdown(
            f"<div class='rf-card' style='display:flex;align-items:center;padding:12px 14px'>"
            f"<span class='rf-dot' style='background:{dot}'></span>"
            f"<div><b>{h['sys']} / {h['dia']} mmHg</b><br><span class='rf-sub'>{h['when']}</span></div>"
            f"</div>",
            unsafe_allow_html=True,
        )
    bottom_nav("bp")


def screen_education():
    top_bar("التوعية الصحية", back_to="home")
    st.markdown("<span class='rf-badge'>قريباً — هذا القسم لسه قيد الإعداد</span>", unsafe_allow_html=True)
    st.markdown(
        "<p class='rf-sub' style='margin-top:10px'>بيصير فيه محتوى قصير ومبسط، بلهجتنا، "
        "يرد على الأفكار اللي سمعناها من المرضى والدراسات، بدون ما يحرج أو ينتقد حد</p>",
        unsafe_allow_html=True,
    )
    topics = [
        ("الدوا ما يضعف الجسم", "عن الخوف من الاعتماد على الدوا على طول"),
        ("الإنسولين مو معناته الحالة ساءت", "عن الخوف والحرج من الانتقال للإبرة"),
        ("الصيام والدوا مع بعض", "كيف نظبط المواعيد وقت الصيام بأمان"),
    ]
    for title, hint in topics:
        st.markdown(
            f"<div class='rf-card' style='opacity:.65'>"
            f"<b>{title}</b><br><span class='rf-sub'>{hint}</span>"
            f"</div>",
            unsafe_allow_html=True,
        )
    bottom_nav("education")


# ----------------------------------------------------------------------------
# Router
# ----------------------------------------------------------------------------

def main():
    init_state()
    if not st.session_state.logged_in:
        screen_login()
        return
    screen = st.session_state.screen
    {
        "basic_info": screen_basic_info,
        "home": screen_home,
        "medications": screen_medications,
        "diabetes": screen_diabetes,
        "bp": screen_bp,
        "education": screen_education,
    }.get(screen, screen_home)()


if __name__ == "__main__":
    main()
