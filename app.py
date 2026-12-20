import io
from datetime import datetime

import streamlit as st

# ----------------------------------------------------------------------------
# رفيق — Kuwait NCD Follow-Up Companion (Streamlit prototype)
# Bilingual (Arabic / English) + simple app-wide password gate
# ----------------------------------------------------------------------------

st.set_page_config(page_title="رفيق — Rafiq", page_icon="🩺", layout="centered")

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

PATIENT_NAME_AR = "أبو فهد"
PATIENT_NAME_EN = "Abu Fahad"

# ----------------------------------------------------------------------------
# Bilingual text tables
# ----------------------------------------------------------------------------
# S: short static UI strings (titles, buttons, messages)
S = {
    "brand": {"ar": "رفيق", "en": "Rafiq"},
    "tagline": {"ar": "متابعة يومية لسكر الدم وضغط الدم<br>بمساعدة ممرضتك",
                "en": "Daily follow-up for blood sugar and blood pressure<br>with your nurse's support"},
    "prototype_badge": {"ar": "KUWAIT NCD FOLLOW-UP COMPANION · PROTOTYPE",
                         "en": "KUWAIT NCD FOLLOW-UP COMPANION · PROTOTYPE"},
    "pw_subtitle": {"ar": "نسخة خاصة — الدخول بكلمة مرور فقط", "en": "Private preview — password required"},
    "pw_label": {"ar": "كلمة المرور", "en": "Password"},
    "pw_enter": {"ar": "دخول", "en": "Enter"},
    "pw_not_set": {"ar": "لم يتم ضبط كلمة مرور التطبيق بعد. أضفها من إعدادات Secrets في Streamlit Cloud.",
                   "en": "App password isn't configured yet. Add it under Streamlit Cloud → Settings → Secrets."},
    "pw_wrong": {"ar": "كلمة المرور غير صحيحة", "en": "Incorrect password"},
    "login_id_label": {"ar": "رقم الهاتف أو الرقم المدني", "en": "Phone number or Civil ID"},
    "login_pw_label": {"ar": "كلمة المرور", "en": "Password"},
    "login_btn": {"ar": "تسجيل الدخول", "en": "Log in"},
    "login_demo_note": {"ar": "نسخة تجريبية — بيانات العرض فقط، وليست بياناتك الحقيقية",
                         "en": "Demo version — sample data only, not your real records"},
    "basic_info_title": {"ar": "المعلومات الأساسية", "en": "Basic information"},
    "age": {"ar": "العمر", "en": "Age"},
    "sex": {"ar": "الجنس", "en": "Sex"},
    "allergies": {"ar": "حساسية من أدوية معينة", "en": "Allergies to specific medicines"},
    "allergies_ph": {"ar": "مثال: بنسلين", "en": "e.g. Penicillin"},
    "conditions": {"ar": "أمراض أو حالات خاصة", "en": "Conditions or special circumstances"},
    "notes": {"ar": "ملاحظات إضافية", "en": "Additional notes"},
    "notes_ph": {"ar": "أي شيء تحب تذكر فيه الممرضة", "en": "Anything you'd like your nurse to know"},
    "save_continue": {"ar": "حفظ ومتابعة", "en": "Save and continue"},
    "good_morning": {"ar": "صباح الخير", "en": "Good morning"},
    "good_afternoon": {"ar": "مساء الخير", "en": "Good afternoon"},
    "upcoming_reminder": {"ar": "⏰ تذكير قادم", "en": "⏰ Upcoming reminder"},
    "tile_meds": {"ar": "الأدوية والتذكيرات", "en": "Medications & reminders"},
    "tile_diabetes": {"ar": "سجل السكري", "en": "Diabetes log"},
    "tile_bp": {"ar": "سجل ضغط الدم", "en": "Blood pressure log"},
    "tile_edu": {"ar": "التوعية الصحية", "en": "Health education"},
    "edit_basic_info": {"ar": "تعديل المعلومات الأساسية", "en": "Edit basic information"},
    "nav_home": {"ar": "الرئيسية", "en": "Home"},
    "nav_meds": {"ar": "الأدوية", "en": "Medications"},
    "nav_diabetes": {"ar": "السكري", "en": "Diabetes"},
    "nav_bp": {"ar": "الضغط", "en": "Blood pressure"},
    "nav_edu": {"ar": "التوعية", "en": "Education"},
    "meds_title": {"ar": "الأدوية والتذكيرات", "en": "Medications & reminders"},
    "color_label": {"ar": "اللون", "en": "Color"},
    "time_label": {"ar": "الوقت", "en": "Time"},
    "play_voice_reminder": {"ar": "تشغيل التذكير الصوتي", "en": "Play voice reminder"},
    "preparing_voice": {"ar": "يجري تحضير الرسالة الصوتية…", "en": "Preparing the voice message…"},
    "voice_unreachable": {"ar": "تعذّر الوصول إلى خدمة تحويل النص إلى صوت من هنا، فهذا نص الرسالة فقط:",
                          "en": "Couldn't reach the text-to-speech service from here — here is the message text only:"},
    "voice_spoken_note": {"ar": "(تُنطق هذه الرسالة باللهجة الكويتية)", "en": "(This message is spoken in Kuwaiti dialect)"},
    "add_med_expander": {"ar": "+ إضافة دواء", "en": "+ Add medication"},
    "med_name": {"ar": "اسم الدواء", "en": "Medication name"},
    "med_dose": {"ar": "الجرعة (ملغ)", "en": "Dose (mg)"},
    "med_dose_ph": {"ar": "مثال: 10", "en": "e.g. 10"},
    "med_pill_color": {"ar": "لون الحبة", "en": "Pill color"},
    "med_time_ph": {"ar": "وقت التذكير (مثال 09:00)", "en": "Reminder time (e.g. 09:00)"},
    "save_med": {"ar": "حفظ الدواء", "en": "Save medication"},
    "med_warn_fill": {"ar": "اكتب اسم الدواء والجرعة أولاً", "en": "Enter the medication name and dose first"},
    "diabetes_title": {"ar": "سجل السكري", "en": "Diabetes log"},
    "diabetes_guide": {"ar": "متى نقيس؟ قياس السكر الصائم مرة وحدة باليوم (كل ٢٤ ساعة)، وزيادة القياسات إذا طبيبك طلب ذلك",
                        "en": "When to test: once a day fasting (every 24 hours), more often if your doctor asks for it"},
    "reading_type": {"ar": "نوع القياس", "en": "Reading type"},
    "glucose_value": {"ar": "القيمة (mg/dL)", "en": "Value (mg/dL)"},
    "save_reading": {"ar": "حفظ القياس", "en": "Save reading"},
    "recent_readings": {"ar": "آخر القياسات", "en": "Recent readings"},
    "bp_title": {"ar": "سجل ضغط الدم", "en": "Blood pressure log"},
    "bp_guide_main": {"ar": "القياس المثالي: مرتين باليوم (صباحاً ومساءً)، قياسين وراء بعض كل مرة، لمدة ٤ إلى ٧ أيام متتالية",
                       "en": "Ideal routine: twice a day (morning and evening), two readings back-to-back each time, for 4–7 consecutive days"},
    "bp_guide_cite": {"ar": "حسب مبدأ «722» لقياس الضغط في البيت — إرشادات الجمعية الأوروبية لضغط الدم (ESH)",
                       "en": "Based on the \"7-2-2\" home blood-pressure monitoring rule — ESH/AHA guidance"},
    "bp_time_of_day": {"ar": "وقت القياس", "en": "Time of day"},
    "systolic": {"ar": "الانقباضي", "en": "Systolic"},
    "diastolic": {"ar": "الانبساطي", "en": "Diastolic"},
    "pulse": {"ar": "النبض (اختياري)", "en": "Pulse (optional)"},
    "edu_title": {"ar": "التوعية الصحية", "en": "Health education"},
    "edu_badge": {"ar": "قريباً — هذا القسم لسه قيد الإعداد", "en": "Coming soon — this section is still in progress"},
    "edu_intro": {"ar": "بيصير فيه محتوى قصير ومبسط، بلهجتنا، يرد على الأفكار اللي سمعناها من المرضى والدراسات، بدون ما يحرج أو ينتقد حد",
                  "en": "Short, simple content, in our own dialect, that answers the concerns we've heard from patients and the evidence — without shaming or judging anyone"},
    "back_hint": {"ar": "الرجوع", "en": "Back"},
    "legend_normal": {"ar": "طبيعي", "en": "Normal"},
    "legend_border": {"ar": "حدّي", "en": "Borderline"},
    "legend_high": {"ar": "مرتفع", "en": "High"},
    "saved_toast": {"ar": "تم الحفظ", "en": "Saved"},
    "edu_available_badge": {"ar": "متوفر الآن", "en": "Available now"},
    "edu_listen": {"ar": "🔊 استمع لهذا الموضوع", "en": "🔊 Listen to this topic"},
}


def _get_app_password():
    try:
        pw = st.secrets.get("app_password")
        return pw if pw else None
    except Exception:
        return None


def tr(key):
    lang = st.session_state.get("lang", "ar")
    return S[key][lang]


# Domain label tables (canonical keys -> bilingual labels), so stored data
# stays language-independent and only the *display* changes with the toggle.
SEX_LABEL = {"male": {"ar": "ذكر", "en": "Male"}, "female": {"ar": "أنثى", "en": "Female"}}

CONDITION_LABEL = {
    "t2d": {"ar": "سكري نوع ٢", "en": "Type 2 diabetes"},
    "htn": {"ar": "ضغط دم", "en": "Hypertension"},
    "chol": {"ar": "كولسترول", "en": "High cholesterol"},
    "kidney": {"ar": "مشاكل كلى", "en": "Kidney problems"},
    "heart": {"ar": "أمراض قلب", "en": "Heart disease"},
}

GLUCOSE_TYPE_LABEL = {
    "fasting": {"ar": "صائم", "en": "Fasting"},
    "after_meal": {"ar": "بعد الأكل", "en": "After meal"},
    "random": {"ar": "عشوائي", "en": "Random"},
}

TIME_OF_DAY_LABEL = {"morning": {"ar": "صباحاً", "en": "Morning"}, "evening": {"ar": "مساءً", "en": "Evening"}}

COLOR_LABEL = {
    "white": {"ar": "أبيض", "en": "White"},
    "yellow": {"ar": "أصفر", "en": "Yellow"},
    "pink": {"ar": "زهري", "en": "Pink"},
    "blue": {"ar": "أزرق", "en": "Blue"},
    "orange": {"ar": "برتقالي", "en": "Orange"},
}
COLOR_HEX = {"white": "#F4F3EF", "yellow": "#F2D77E", "pink": "#F2B6C6", "blue": "#AFC9E8", "orange": "#F3C089"}

NAME_LABEL = {
    "metformin": {"ar": "ميتفورمين", "en": "Metformin"},
    "amlodipine": {"ar": "أملوديبين", "en": "Amlodipine"},
    "atorvastatin": {"ar": "أتورفاستاتين", "en": "Atorvastatin"},
}

# Kuwaiti-dialect reminder scripts (always spoken/shown in Arabic — that is
# the point of the feature), with a short English gloss so an English-reading
# user still knows what is being said.
KUWAITI_SCRIPT = {
    "metformin": f"يبه {PATIENT_NAME_AR}، هذا وقت دوا السكر. الحبة البيضة، حبة وحدة بعد الفطور.",
    "amlodipine": f"يبه {PATIENT_NAME_AR}، الحين وقت دوا الضغط. الحبة الزهري، حبة وحدة بعد الغدا.",
    "atorvastatin": f"يبه {PATIENT_NAME_AR}، قبل لا تنام خذ دوا الكولسترول. الحبة الصفرا، حبة وحدة.",
}
ENGLISH_GLOSS = {
    "metformin": "\u201cTime for your blood sugar medicine — one white pill after breakfast.\u201d",
    "amlodipine": "\u201cTime for your blood pressure medicine — one pink pill after lunch.\u201d",
    "atorvastatin": "\u201cBefore you sleep, take your cholesterol medicine — one yellow pill.\u201d",
}

EDU_TOPICS = [
    {"title": {"ar": "الدوا ما يضعف الجسم", "en": "Medicine doesn't weaken your body"},
     "hint": {"ar": "عن الخوف من الاعتماد على الدوا على طول", "en": "About the fear of depending on medicine forever"}},
    {"title": {"ar": "الإنسولين مو معناته الحالة ساءت", "en": "Needing insulin doesn't mean you got worse"},
     "hint": {"ar": "عن الخوف والحرج من الانتقال للإبرة", "en": "About the fear and embarrassment of starting injections"}},
    {"title": {"ar": "الصيام والدوا مع بعض", "en": "Fasting and your medicines together"},
     "hint": {"ar": "كيف نظبط المواعيد وقت الصيام بأمان", "en": "How to safely adjust timing during fasting"}},
]

# Full working sample for the first education topic: real text + a spoken
# version in Kuwaiti dialect, so the education section isn't only a mock-up.
EDU_CONTENT = {
    0: {
        "ar": (
            "يا بو فهد، وايد ناس يقولون «الدوا يضعف الجسم» أو «إذا بديت فيه ما تقدر توقفه». "
            "هذا مو صحيح. دوا الضغط والسكر يحافظ على قلبك وكليتك وعيونك على المدى الطويل. "
            "الجسم ما يصير «معتمد» على الدوا مثل الإدمان — الدوا بس يسوي شغلة الجسم "
            "ما يقدر يسويها لحاله هالفترة. اللي فعلاً يضر هو قطع الدوا فجأة، "
            "لأن السكر والضغط يرتفعون بسرعة. فخل الدوا صديقك، مو عدوك."
        ),
        "en": (
            "Many people believe medicine \u201cweakens the body\u201d or that \u201conce you start, "
            "you can't stop.\u201d That isn't true. Blood pressure and sugar medicine protects your "
            "heart, kidneys and eyes over the long run. Your body doesn't become \u201cdependent\u201d "
            "on it like an addiction — the medicine is simply doing a job your body can't do on its "
            "own right now. What actually causes harm is stopping suddenly, because sugar and pressure "
            "can spike fast. So think of your medicine as a friend, not an enemy."
        ),
    },
}

# ----------------------------------------------------------------------------
# State
# ----------------------------------------------------------------------------

def init_state():
    defaults = {
        "lang": "ar",
        "app_unlocked": False,
        "logged_in": False,
        "onboarded": False,
        "screen": "login",
        "basic_info": {"age": None, "sex": None, "allergies": "", "conditions": [], "notes": ""},
        "meds": [
            {"id": 1, "name_key": "metformin", "dose_mg": 500, "color_key": "white", "time": "08:00"},
            {"id": 2, "name_key": "amlodipine", "dose_mg": 5, "color_key": "pink", "time": "12:00"},
            {"id": 3, "name_key": "atorvastatin", "dose_mg": 20, "color_key": "yellow", "time": "21:00"},
        ],
        "glucose_log": [
            {"type": "fasting", "value": 110, "when_ar": "اليوم — ٧:٠٠ ص", "when_en": "Today — 7:00 AM"},
            {"type": "after_meal", "value": 168, "when_ar": "أمس — ٢:٠٠ م", "when_en": "Yesterday — 2:00 PM"},
            {"type": "fasting", "value": 145, "when_ar": "أمس — ٧:٠٠ ص", "when_en": "Yesterday — 7:00 AM"},
        ],
        "bp_log": [
            {"sys": 128, "dia": 82, "pulse": 74, "when_ar": "اليوم — صباحاً", "when_en": "Today — Morning"},
            {"sys": 145, "dia": 92, "pulse": 80, "when_ar": "أمس — مساءً", "when_en": "Yesterday — Evening"},
            {"sys": 132, "dia": 85, "pulse": 76, "when_ar": "أمس — صباحاً", "when_en": "Yesterday — Morning"},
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
    if reading_type == "fasting":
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


def render_style():
    lang = st.session_state.get("lang", "ar")
    direction = "rtl" if lang == "ar" else "ltr"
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
            direction: {direction};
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
        .rf-dot {{ width:10px; height:10px; border-radius:999px; display:inline-block; margin-left:8px; margin-right:8px; }}
        div[data-testid="stButton"] button {{
            border-radius: 12px;
            font-weight: 700;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_lang_toggle():
    cols = st.columns([5, 1])
    with cols[1]:
        lang = st.session_state.lang
        other = "en" if lang == "ar" else "ar"
        label = "English" if other == "en" else "العربية"
        if st.button(label, key="lang_toggle", use_container_width=True):
            st.session_state.lang = other
            st.rerun()


def top_bar(title, back_to=None):
    lang = st.session_state.lang
    back_arrow = "→" if lang == "ar" else "←"
    cols = st.columns([1, 5])
    with cols[0]:
        if back_to:
            if st.button(back_arrow, key=f"back_{title}", help=tr("back_hint")):
                goto(back_to)
    with cols[1]:
        st.markdown(f"<div class='rf-title'>{title}</div>", unsafe_allow_html=True)


def render_legend():
    st.markdown(
        f"<div style='display:flex;gap:16px;margin:2px 0 12px 0;font-size:11px;color:{MUTED}'>"
        f"<span><span style='display:inline-block;width:9px;height:9px;border-radius:999px;"
        f"background:{GREEN};margin-{'left' if st.session_state.lang=='ar' else 'right'}:5px'></span>{tr('legend_normal')}</span>"
        f"<span><span style='display:inline-block;width:9px;height:9px;border-radius:999px;"
        f"background:{AMBER};margin-{'left' if st.session_state.lang=='ar' else 'right'}:5px'></span>{tr('legend_border')}</span>"
        f"<span><span style='display:inline-block;width:9px;height:9px;border-radius:999px;"
        f"background:{RED};margin-{'left' if st.session_state.lang=='ar' else 'right'}:5px'></span>{tr('legend_high')}</span>"
        f"</div>",
        unsafe_allow_html=True,
    )


def bottom_nav(active):
    st.write("")
    st.markdown("<hr style='margin:18px 0 10px 0;border-color:%s'>" % BORDER, unsafe_allow_html=True)
    items = [
        ("home", tr("nav_home")),
        ("medications", tr("nav_meds")),
        ("diabetes", tr("nav_diabetes")),
        ("bp", tr("nav_bp")),
        ("education", tr("nav_edu")),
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

def screen_app_password():
    lang = st.session_state.lang
    st.markdown(
        f"""
        <div style='text-align:center;margin-top:60px;margin-bottom:30px'>
            <div style='width:64px;height:64px;border-radius:18px;background:{TEAL};
                        display:flex;align-items:center;justify-content:center;margin:0 auto 14px auto'>
                <span style='color:white;font-size:26px;font-weight:800'>🔒</span>
            </div>
            <div style='font-size:24px;font-weight:800;color:{TEAL_DARK}'>{tr("brand")}</div>
            <div style='color:{MUTED};font-size:13px;margin-top:6px'>{tr("pw_subtitle")}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    with st.container():
        st.markdown("<div class='rf-card'>", unsafe_allow_html=True)
        pw = st.text_input(tr("pw_label"), type="password", key="app_pw_input")
        if st.button(tr("pw_enter"), use_container_width=True, type="primary"):
            correct = _get_app_password()
            if correct is None:
                st.error(tr("pw_not_set"))
            elif pw == correct:
                st.session_state.app_unlocked = True
                st.rerun()
            else:
                st.error(tr("pw_wrong"))
        st.markdown("</div>", unsafe_allow_html=True)


def screen_login():
    lang = st.session_state.lang
    st.markdown(
        f"""
        <div style='text-align:center;margin-top:40px;margin-bottom:30px'>
            <div style='width:64px;height:64px;border-radius:18px;background:{TEAL};
                        display:flex;align-items:center;justify-content:center;margin:0 auto 14px auto'>
                <span style='color:white;font-size:28px;font-weight:800'>♡</span>
            </div>
            <div style='font-size:26px;font-weight:800;color:{TEAL_DARK}'>{tr("brand")}</div>
            <div style='color:{MUTED};font-size:13px;margin-top:4px'>{tr("tagline")}</div>
            <div style='color:#C6CAC8;font-size:10px;letter-spacing:1px;margin-top:10px'>{tr("prototype_badge")}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    with st.container():
        st.markdown("<div class='rf-card'>", unsafe_allow_html=True)
        st.text_input(tr("login_id_label"), key="login_id", placeholder="965 0000 0000")
        st.text_input(tr("login_pw_label"), key="login_pw", type="password", placeholder="••••••••")
        if st.button(tr("login_btn"), use_container_width=True, type="primary"):
            st.session_state.logged_in = True
            goto("basic_info" if not st.session_state.onboarded else "home")
        st.markdown(
            f"<div class='rf-sub' style='text-align:center'>{tr('login_demo_note')}</div>",
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)


def screen_basic_info():
    lang = st.session_state.lang
    top_bar(tr("basic_info_title"), back_to="home" if st.session_state.onboarded else None)
    bi = st.session_state.basic_info
    with st.container():
        st.markdown("<div class='rf-card'>", unsafe_allow_html=True)
        age = st.number_input(tr("age"), min_value=0, max_value=120, value=bi["age"] or 55, step=1)
        sex_keys = ["male", "female"]
        sex_index = 0 if bi["sex"] != "female" else 1
        sex = st.radio(tr("sex"), sex_keys, index=sex_index, horizontal=True,
                        format_func=lambda k: SEX_LABEL[k][lang])
        allergies = st.text_input(tr("allergies"), value=bi["allergies"], placeholder=tr("allergies_ph"))
        condition_keys = list(CONDITION_LABEL.keys())
        conditions = st.multiselect(
            tr("conditions"), condition_keys, default=bi["conditions"],
            format_func=lambda k: CONDITION_LABEL[k][lang],
        )
        notes = st.text_area(tr("notes"), value=bi["notes"], placeholder=tr("notes_ph"))
        if st.button(tr("save_continue"), use_container_width=True, type="primary"):
            st.session_state.basic_info = {
                "age": age, "sex": sex, "allergies": allergies,
                "conditions": conditions, "notes": notes,
            }
            st.session_state.onboarded = True
            goto("home")
        st.markdown("</div>", unsafe_allow_html=True)


def screen_home():
    lang = st.session_state.lang
    patient_name = PATIENT_NAME_AR if lang == "ar" else PATIENT_NAME_EN
    hello = tr("good_afternoon") if datetime.now().hour >= 12 else tr("good_morning")
    st.markdown(f"<div class='rf-title'>{hello}، {patient_name}</div>" if lang == "ar"
                else f"<div class='rf-title'>{hello}, {patient_name}</div>", unsafe_allow_html=True)
    st.write("")
    next_med = min(st.session_state.meds, key=lambda m: m["time"])
    med_name = NAME_LABEL[next_med["name_key"]][lang]
    unit = "ملغ" if lang == "ar" else "mg"
    st.markdown(
        f"""
        <div class='rf-banner'>
            <b style='color:{CORAL}'>{tr("upcoming_reminder")} — {next_med['time']}</b><br>
            <span style='color:{INK}'>{med_name} — {next_med['dose_mg']} {unit}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tiles = [
        ("medications", tr("tile_meds")),
        ("diabetes", tr("tile_diabetes")),
        ("bp", tr("tile_bp")),
        ("education", tr("tile_edu")),
    ]
    c1, c2 = st.columns(2)
    for col, (key, label) in zip([c1, c2, c1, c2], tiles):
        with col:
            if st.button(label, key=f"tile_{key}", use_container_width=True):
                goto(key)

    st.write("")
    if st.button(tr("edit_basic_info"), use_container_width=True):
        goto("basic_info")
    bottom_nav("home")


def screen_medications():
    lang = st.session_state.lang
    unit = "ملغ" if lang == "ar" else "mg"
    top_bar(tr("meds_title"), back_to="home")
    for med in sorted(st.session_state.meds, key=lambda m: m["time"]):
        with st.container():
            name_key = med.get("name_key")
            name = NAME_LABEL[name_key][lang] if name_key in NAME_LABEL else med.get("name", "")
            color_key = med.get("color_key")
            color_hex = COLOR_HEX[color_key] if color_key in COLOR_HEX else med.get("color_hex", "#EEE")
            color_name = COLOR_LABEL[color_key][lang] if color_key in COLOR_LABEL else med.get("color_name", "")
            st.markdown(
                f"<div class='rf-card' style='display:flex;align-items:center;gap:12px'>"
                f"<div class='rf-swatch' style='background:{color_hex};flex-shrink:0'></div>"
                f"<div><b>{name}</b> — {med['dose_mg']} {unit}<br>"
                f"<span class='rf-sub'>{tr('color_label')}: {color_name} · {tr('time_label')}: {med['time']}</span></div>"
                f"</div>",
                unsafe_allow_html=True,
            )
            if st.button(tr("play_voice_reminder"), key=f"play_{med['id']}", use_container_width=True):
                script = KUWAITI_SCRIPT.get(name_key) or med.get("kuwaiti") or f"{name} — {med['dose_mg']} {unit}"
                with st.spinner(tr("preparing_voice")):
                    audio = synth_voice(script)
                if audio:
                    st.audio(audio, format="audio/mp3")
                    if lang == "en":
                        gloss = ENGLISH_GLOSS.get(name_key)
                        if gloss:
                            st.caption(f"{tr('voice_spoken_note')}: {gloss}")
                else:
                    note = tr("voice_unreachable")
                    st.info(f"{note}\n\n«{script}»")
                    if lang == "en":
                        gloss = ENGLISH_GLOSS.get(name_key)
                        if gloss:
                            st.caption(gloss)

    with st.expander(tr("add_med_expander")):
        name = st.text_input(tr("med_name"), key="new_med_name")
        dose = st.number_input(tr("med_dose"), key="new_med_dose", min_value=0, step=1, placeholder=tr("med_dose_ph"))
        color_keys = list(COLOR_LABEL.keys())
        color_key = st.selectbox(tr("med_pill_color"), color_keys, key="new_med_color",
                                  format_func=lambda k: COLOR_LABEL[k][lang])
        t = st.text_input(tr("med_time_ph"), key="new_med_time", value="09:00")
        if st.button(tr("save_med"), key="save_new_med"):
            if name and dose:
                st.session_state.meds.append({
                    "id": st.session_state.next_med_id,
                    "name": name, "name_key": None,
                    "dose_mg": dose,
                    "color_key": color_key,
                    "time": t,
                    "kuwaiti": f"يبه {PATIENT_NAME_AR}، وقت دوا {name}. الحبة {COLOR_LABEL[color_key]['ar']}، {dose} {unit}.",
                })
                st.session_state.next_med_id += 1
                st.toast(tr("saved_toast"), icon="✅")
                st.rerun()
            else:
                st.warning(tr("med_warn_fill"))
    bottom_nav("medications")


def screen_diabetes():
    lang = st.session_state.lang
    top_bar(tr("diabetes_title"), back_to="home")
    st.markdown(f"<div class='rf-guide'>{tr('diabetes_guide')}</div>", unsafe_allow_html=True)
    with st.container():
        st.markdown("<div class='rf-card'>", unsafe_allow_html=True)
        type_keys = list(GLUCOSE_TYPE_LABEL.keys())
        reading_type = st.radio(tr("reading_type"), type_keys, horizontal=True,
                                 format_func=lambda k: GLUCOSE_TYPE_LABEL[k][lang])
        value = st.number_input(tr("glucose_value"), min_value=0, max_value=600, value=110, step=1)
        if st.button(tr("save_reading"), use_container_width=True, type="primary"):
            st.session_state.glucose_log.insert(0, {
                "type": reading_type, "value": value,
                "when_ar": "الآن", "when_en": "Now",
            })
            st.toast(tr("saved_toast"), icon="✅")
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(f"**{tr('recent_readings')}**")
    render_legend()
    for h in st.session_state.glucose_log:
        dot = glucose_dot(h["type"], h["value"])
        type_label = GLUCOSE_TYPE_LABEL[h["type"]][lang]
        when = h["when_ar"] if lang == "ar" else h["when_en"]
        st.markdown(
            f"<div class='rf-card' style='display:flex;align-items:center;padding:12px 14px'>"
            f"<span class='rf-dot' style='background:{dot}'></span>"
            f"<div><b>{h['value']} mg/dL</b> — {type_label}<br><span class='rf-sub'>{when}</span></div>"
            f"</div>",
            unsafe_allow_html=True,
        )
    bottom_nav("diabetes")


def screen_bp():
    lang = st.session_state.lang
    top_bar(tr("bp_title"), back_to="home")
    st.markdown(
        f"<div class='rf-guide-bp'>{tr('bp_guide_main')}<br>"
        f"<span style='font-size:10.5px;color:#9A6A54;font-weight:400'>{tr('bp_guide_cite')}</span></div>",
        unsafe_allow_html=True,
    )
    with st.container():
        st.markdown("<div class='rf-card'>", unsafe_allow_html=True)
        time_keys = list(TIME_OF_DAY_LABEL.keys())
        time_of_day = st.radio(tr("bp_time_of_day"), time_keys, horizontal=True,
                                format_func=lambda k: TIME_OF_DAY_LABEL[k][lang])
        c1, c2 = st.columns(2)
        with c1:
            sys_v = st.number_input(tr("systolic"), min_value=0, max_value=300, value=130, step=1)
        with c2:
            dia_v = st.number_input(tr("diastolic"), min_value=0, max_value=200, value=85, step=1)
        pulse = st.number_input(tr("pulse"), min_value=0, max_value=220, value=78, step=1)
        if st.button(tr("save_reading"), use_container_width=True, type="primary"):
            st.session_state.bp_log.insert(0, {
                "sys": sys_v, "dia": dia_v, "pulse": pulse,
                "when_ar": f"الآن — {TIME_OF_DAY_LABEL[time_of_day]['ar']}",
                "when_en": f"Now — {TIME_OF_DAY_LABEL[time_of_day]['en']}",
            })
            st.toast(tr("saved_toast"), icon="✅")
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(f"**{tr('recent_readings')}**")
    render_legend()
    for h in st.session_state.bp_log:
        dot = bp_dot(h["sys"], h["dia"])
        when = h["when_ar"] if lang == "ar" else h["when_en"]
        st.markdown(
            f"<div class='rf-card' style='display:flex;align-items:center;padding:12px 14px'>"
            f"<span class='rf-dot' style='background:{dot}'></span>"
            f"<div><b>{h['sys']} / {h['dia']} mmHg</b><br><span class='rf-sub'>{when}</span></div>"
            f"</div>",
            unsafe_allow_html=True,
        )
    bottom_nav("bp")


def screen_education():
    lang = st.session_state.lang
    top_bar(tr("edu_title"), back_to="home")
    st.markdown(
        f"<p class='rf-sub' style='margin-top:4px'>{tr('edu_intro')}</p>",
        unsafe_allow_html=True,
    )

    # First topic: a fully working sample — real text plus a spoken version
    # in Kuwaiti dialect, the same voice mechanism the medications screen uses.
    topic0 = EDU_TOPICS[0]
    content0 = EDU_CONTENT[0]
    st.markdown(
        f"<div class='rf-card'>"
        f"<span class='rf-badge' style='background:#DCEFE4;color:{GREEN}'>{tr('edu_available_badge')}</span>"
        f"<div style='margin-top:10px;font-weight:800;color:{INK};font-size:15px'>{topic0['title'][lang]}</div>"
        f"<p style='margin-top:8px;line-height:1.9;font-size:13.5px;color:{INK}'>{content0[lang]}</p>"
        f"</div>",
        unsafe_allow_html=True,
    )
    if st.button(tr("edu_listen"), key="edu_play_0", use_container_width=True):
        with st.spinner(tr("preparing_voice")):
            audio = synth_voice(content0["ar"])
        if audio:
            st.audio(audio, format="audio/mp3")
            if lang == "en":
                st.caption(f"{tr('voice_spoken_note')}")
        else:
            st.info(f"{tr('voice_unreachable')}\n\n«{content0['ar']}»")

    st.write("")
    st.markdown(f"<span class='rf-badge'>{tr('edu_badge')}</span>", unsafe_allow_html=True)
    for topic in EDU_TOPICS[1:]:
        st.markdown(
            f"<div class='rf-card' style='opacity:.65'>"
            f"<b>{topic['title'][lang]}</b><br><span class='rf-sub'>{topic['hint'][lang]}</span>"
            f"</div>",
            unsafe_allow_html=True,
        )
    bottom_nav("education")


# ----------------------------------------------------------------------------
# Router
# ----------------------------------------------------------------------------

def main():
    init_state()
    render_style()
    render_lang_toggle()

    if not st.session_state.get("app_unlocked"):
        screen_app_password()
        return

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
