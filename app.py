from pathlib import Path
import base64
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ============================================================
# APOLLO HOSPITALS | APPOINTMENT & PATIENT ANALYTICS
# Streamlit dashboard built as a separate app.
# The original analysis notebook is kept unchanged.
# ============================================================

ROOT = Path(__file__).parent
DATA_DIR = ROOT / "data"
ASSET_DIR = ROOT / "assets" / "dashboard_pictures"

st.set_page_config(
    page_title="Apollo Hospitals | Analytics",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------- THEME -----------------------------
NAVY = "#123047"
DEEP = "#0A2738"
TEAL = "#087F8C"
AQUA = "#45B8AC"
GOLD = "#E7B65A"
PALE = "#F3F8FA"
INK = "#19384B"
MUTED = "#647D8B"

def inject_theme():
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
        html, body, [class*="css"] {{ font-family: 'DM Sans', sans-serif; }}
        html, body, [data-testid="stAppViewContainer"], .stApp {{ background: linear-gradient(135deg,#f5f9fb 0%,#edf5f7 55%,#f8fafb 100%) !important; color:{INK} !important; }}
        [data-testid="stAppViewContainer"] *, [data-testid="stSidebar"] * {{ color:inherit; }}
        .stMarkdown, .stMarkdown p, .stMarkdown li, label, [data-testid="stCaptionContainer"] {{ color:{INK}; }}
        /* Hide Streamlit Cloud's top chrome (Fork / GitHub / menu bar). */
        header[data-testid="stHeader"], [data-testid="stToolbar"], #MainMenu,
        footer, [data-testid="stDecoration"], .stAppDeployButton {{ display:none !important; }}
        .block-container {{ padding-top:1.35rem; padding-bottom:2.5rem; max-width:1500px; }}
        /* Keep native controls readable in the fixed light theme. */
        [data-baseweb="select"] > div, [data-baseweb="input"] > div,
        [data-baseweb="textarea"] > div {{ background:#ffffff !important; color:{INK} !important; border-color:#d5e2e8 !important; }}
        [data-baseweb="select"] *, [data-baseweb="input"] *, [data-baseweb="textarea"] * {{ color:{INK} !important; }}
        [role="listbox"], [role="option"] {{ background:#ffffff !important; color:{INK} !important; }}
        [data-testid="stSidebar"] {{ background:linear-gradient(180deg,#eaf2f5,#f6fafb); border-right:1px solid #dce8ed; }}
        [data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3 {{ color:{NAVY}; }}
        .apollo-top {{ background:linear-gradient(110deg,{DEEP},{TEAL}); color:white; border-radius:18px;
            padding:16px 22px; display:flex; align-items:center; justify-content:space-between;
            box-shadow:0 10px 28px rgba(10,39,56,.13); margin-bottom:18px; }}
        .apollo-brand {{ font-size:1.05rem; font-weight:800; letter-spacing:2px; }}
        .apollo-brand span {{ color:{GOLD}; font-size:1.35rem; margin-right:9px; }}
        .apollo-sub {{ color:#d4e9ec; font-size:.82rem; }}
        .hero {{ border-radius:24px; min-height:430px; padding:52px 5%; display:flex; align-items:center;
            background-position:center; background-size:cover; overflow:hidden; margin-bottom:20px;
            box-shadow:0 16px 40px rgba(10,39,56,.16); }}
        .hero-copy {{ max-width:650px; color:white; }}
        .hero-kicker {{ color:#f3d18c; letter-spacing:3px; text-transform:uppercase; font-weight:800; font-size:.78rem; }}
        .hero-title {{ font-size:clamp(2.2rem,4.5vw,4.2rem); line-height:1.06; font-weight:800; margin:12px 0; }}
        .hero-desc {{ color:#e5f0f2; font-size:1.05rem; line-height:1.65; }}
        .section-heading {{ color:{NAVY}; font-weight:800; font-size:1.45rem; margin:.25rem 0 .2rem; }}
        .section-note {{ color:{MUTED}; margin:0 0 1rem; }}
        .kpi-card {{ background:linear-gradient(145deg,#ffffff,#f7fbfc); border:1px solid #e2edf0;
            border-radius:16px; padding:17px 18px; box-shadow:0 5px 17px rgba(18,48,71,.055); min-height:102px; }}
        .kpi-label {{ color:{MUTED}; font-size:.78rem; font-weight:700; }}
        .kpi-value {{ color:{NAVY}; font-size:1.55rem; font-weight:800; margin-top:6px; }}
        .kpi-foot {{ color:#8296a2; font-size:.72rem; margin-top:2px; }}
        .question-card {{ background:white; border:1px solid #e3edf0; border-radius:17px; padding:18px 20px; margin:12px 0;
            box-shadow:0 5px 18px rgba(18,48,71,.045); }}
        .question-title {{ color:{NAVY}; font-weight:800; font-size:1rem; }}
        .small-muted {{ color:{MUTED}; font-size:.83rem; }}
        .stButton>button {{ border-radius:999px; border:0; background:{TEAL}; color:white; font-weight:700; padding:.55rem 1.2rem; }}
        .stButton>button:hover {{ background:{NAVY}; color:white; }}
        div[data-testid="stMetric"] {{ background:white; border:1px solid #e2edf0; border-radius:14px; padding:12px 14px; }}
        </style>
        """,
        unsafe_allow_html=True,
    )

inject_theme()

# ----------------------------- CHART TYPOGRAPHY -----------------------------
def style_chart(fig):
    """Apply consistent dark, bold, readable typography to every Plotly chart."""
    fig.update_layout(
        template="plotly_white",
        font=dict(family="Arial", size=13, color="#183247"),
        title_font=dict(family="Arial Black", size=19, color="#102A43"),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        xaxis=dict(
            title_font=dict(family="Arial", size=14, color="#183247"),
            tickfont=dict(family="Arial", size=12, color="#183247"),
            title_standoff=10,
        ),
        yaxis=dict(
            title_font=dict(family="Arial", size=14, color="#183247"),
            tickfont=dict(family="Arial", size=12, color="#183247"),
            title_standoff=10,
        ),
        legend=dict(font=dict(family="Arial", size=12, color="#183247")),
    )
    return fig

# ----------------------------- DATA LOADING -----------------------------
def get_data():
    """Load the existing project CSVs from data/. No in-app upload controls."""
    ap_path = DATA_DIR / "apollo_appointments_fact.csv"
    doc_path = DATA_DIR / "apollo_doctors_dim.csv"
    appointments = pd.read_csv(ap_path) if ap_path.exists() else None
    doctors = pd.read_csv(doc_path) if doc_path.exists() else None
    return appointments, doctors


def normalize_data(data):
    data = data.copy()
    if "appointment_date" in data.columns:
        data["appointment_date"] = pd.to_datetime(data["appointment_date"], errors="coerce")
        if "appointment_year" not in data.columns:
            data["appointment_year"] = data["appointment_date"].dt.year
        if "appointment_month" not in data.columns:
            data["appointment_month"] = data["appointment_date"].dt.month
    for col in ["appointment_year", "appointment_month", "appointment_day_of_week",
                "booking_lead_days", "patient_age", "consultation_fee", "actual_fee_charged",
                "revenue_realized", "patient_out_of_pocket", "insurance_covered_amount",
                "wait_time_minutes", "consultation_duration_min", "patient_satisfaction_score",
                "doctor_utilization_pct", "no_show_flag", "experience_years"]:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")
    if "appointment_day_of_week" in data.columns:
        data["day_type"] = np.where(data["appointment_day_of_week"].isin([5, 6]), "Weekend", "Weekday")
    elif "appointment_day" in data.columns:
        data["day_type"] = np.where(data["appointment_day"].astype(str).str.lower().isin(["saturday", "sunday"]), "Weekend", "Weekday")
    if "apollo_member" in data.columns:
        data["member_status"] = data["apollo_member"].map({1: "Member", 0: "Non-member", "1": "Member", "0": "Non-member"}).fillna("Not specified")
    if "membership_type" in data.columns:
        data["membership_type_display"] = data["membership_type"].fillna("Not applicable")
    return data

def load_app_data():
    appointments, doctors = get_data()
    if appointments is None:
        return None, doctors
    return normalize_data(appointments), doctors

df, doctors_df = load_app_data()

# ----------------------------- WELCOME PAGE -----------------------------
def image_as_base64(path):
    try:
        return base64.b64encode(path.read_bytes()).decode("utf-8")
    except Exception:
        return ""

def render_welcome():
    bg = image_as_base64(ASSET_DIR / "hospital_care_background.png")
    if bg:
        background = f"linear-gradient(90deg,rgba(5,34,51,.94) 0%,rgba(5,50,65,.78) 48%,rgba(5,50,65,.15) 100%),url('data:image/png;base64,{bg}')"
    else:
        background = "linear-gradient(110deg,#0a2738,#087f8c)"
    st.markdown(
        f"""
        <div class="hero" style="background-image:{background}">
          <div class="hero-copy">
            <div class="hero-kicker">Care · Insight · Better outcomes</div>
            <div class="hero-title">Apollo Hospitals<br>Appointment Analytics</div>
            <div class="hero-desc">A data-driven view of appointment operations, patient engagement,
            no-show patterns, financial performance and service quality.</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('<div class="section-heading">Explore the six analysis segments</div>', unsafe_allow_html=True)
    st.markdown('<p class="section-note">Use the button below to enter the interactive dashboard.</p>', unsafe_allow_html=True)
    if st.button("Enter dashboard  →", type="primary", key="enter_dashboard"):
        st.session_state["entered"] = True
        st.rerun()
    st.markdown(
        """
        <div class="question-card">
        <b>Portfolio project</b><br>
        <span class="small-muted">Python · Pandas · Streamlit · Plotly · Healthcare Operations Analytics</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

def render_topbar():
    banner = image_as_base64(ASSET_DIR / "apollo_hospital_banner.png")
    photo_layer = f",url('data:image/png;base64,{banner}')" if banner else ""
    st.markdown(
        f"""
        <div class="apollo-top" style="background-image:linear-gradient(90deg,rgba(5,34,51,.96) 0%,rgba(5,60,76,.82) 52%,rgba(5,60,76,.32) 100%){photo_layer};background-size:cover;background-position:center 48%;min-height:112px;">
          <div class="apollo-brand"><span>✚</span>APOLLO HOSPITALS</div>
          <div class="apollo-sub">Appointment & Patient Analytics</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ----------------------------- FILTERS -----------------------------
SEGMENTS = [
    "Executive Overview",
    "1 · Business Overview",
    "2 · No-Show Analysis",
    "3 · Reminder & Patient Engagement",
    "4 · Patient & Demographic Segmentation",
    "5 · Financial Performance",
    "6 · Doctor Utilisation & Service Quality",
]

FILTERS_BY_SEGMENT = {
    "Executive Overview": ["appointment_year", "appointment_month", "city", "specialty", "appointment_type", "booking_channel", "appointment_status"],
    "1 · Business Overview": ["appointment_year", "appointment_month", "city", "specialty", "booking_channel", "appointment_type", "appointment_status"],
    "2 · No-Show Analysis": ["appointment_year", "appointment_month", "city", "specialty", "appointment_type", "booking_channel", "day_type", "time_of_day"],
    "3 · Reminder & Patient Engagement": ["appointment_year", "appointment_month", "city", "specialty", "reminder_type", "member_status", "membership_type_display", "repeat_visit", "is_first_visit"],
    "4 · Patient & Demographic Segmentation": ["appointment_year", "appointment_month", "city", "specialty", "age_group", "patient_gender", "patient_chronic_condition", "visit_reason", "day_type"],
    "5 · Financial Performance": ["appointment_year", "appointment_month", "city", "specialty", "appointment_type", "payment_mode", "insurance_coverage", "insurance_provider"],
    "6 · Doctor Utilisation & Service Quality": ["appointment_year", "appointment_month", "city", "specialty", "time_of_day", "appointment_type"],
}
FILTER_LABELS = {
    "appointment_year":"Year", "appointment_month":"Month", "city":"City", "specialty":"Doctor specialty",
    "appointment_type":"Appointment type", "booking_channel":"Booking channel", "appointment_status":"Appointment status",
    "day_type":"Day type", "time_of_day":"Time of day", "reminder_type":"Reminder type",
    "member_status":"Apollo membership", "membership_type_display":"Membership type",
    "repeat_visit":"Repeat visit", "is_first_visit":"First visit", "age_group":"Age group",
    "patient_gender":"Gender", "patient_chronic_condition":"Chronic condition", "visit_reason":"Visit reason",
    "payment_mode":"Payment mode", "insurance_coverage":"Insurance coverage", "insurance_provider":"Insurance provider",
}
MONTH_NAMES = {1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}

def apply_filters(data, segment):
    result = data.copy()
    fields = FILTERS_BY_SEGMENT.get(segment, [])
    st.sidebar.markdown("---")
    st.sidebar.markdown("## Segment slicers")
    for col in fields:
        if col not in result.columns:
            continue
        if col == "appointment_month":
            result["_month_label"] = result[col].map(lambda x: MONTH_NAMES.get(int(x), str(x)) if pd.notna(x) else "Unknown")
            actual_col = "_month_label"
            options = sorted(result[actual_col].dropna().astype(str).unique().tolist(),
                             key=lambda x: list(MONTH_NAMES.values()).index(x) if x in MONTH_NAMES.values() else 99)
        else:
            actual_col = col
            options = sorted(result[actual_col].dropna().astype(str).unique().tolist())
        selected = st.sidebar.multiselect(FILTER_LABELS.get(col, col), options, default=[], key=f"filter_{segment}_{col}")
        if selected:
            result = result[result[actual_col].astype(str).isin(selected)]
    return result

# ----------------------------- COMMON ANALYTICS HELPERS -----------------------------
def eligible_outcomes(data):
    """No-show denominator per project brief: Completed + No-Show + Cancelled; Scheduled excluded."""
    if "appointment_status" not in data.columns:
        return data.iloc[0:0].copy()
    return data[data["appointment_status"].isin(["Completed", "No-Show", "Cancelled"])].copy()

def completed_only(data):
    if "appointment_status" not in data.columns:
        return data.iloc[0:0].copy()
    return data[data["appointment_status"].eq("Completed")].copy()

def count_appointments(data):
    return data["appointment_id"].nunique() if "appointment_id" in data.columns else len(data)

def no_show_count(data):
    if "no_show_flag" not in data.columns:
        return 0
    return int(pd.to_numeric(data["no_show_flag"], errors="coerce").fillna(0).sum())

def no_show_pct(data):
    e = eligible_outcomes(data)
    return (no_show_count(e) / count_appointments(e) * 100) if count_appointments(e) else 0.0

def fmt_num(value):
    return f"{value:,.0f}"

def fmt_inr(value):
    return f"₹{value:,.0f}"

def show_kpis(data):
    e = eligible_outcomes(data)
    c = completed_only(data)
    revenue = pd.to_numeric(c.get("revenue_realized", pd.Series(dtype=float)), errors="coerce").fillna(0).sum()
    metrics = [
        ("Appointments", fmt_num(count_appointments(data)), "Current slicer selection"),
        ("Completed", fmt_num(count_appointments(c)), "Completed appointments"),
        ("No-show rate", f"{no_show_pct(data):.2f}%", "Scheduled excluded from denominator"),
        ("Realized revenue", fmt_inr(revenue), "Completed appointments only"),
    ]
    cols = st.columns(4)
    for col, (label, value, foot) in zip(cols, metrics):
        col.markdown(
            f'<div class="kpi-card"><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div><div class="kpi-foot">{foot}</div></div>',
            unsafe_allow_html=True,
        )

def question(title, explanation=None):
    st.markdown(f'<div class="question-card"><div class="question-title">{title}</div>' +
                (f'<div class="small-muted">{explanation}</div>' if explanation else '') +
                '</div>', unsafe_allow_html=True)

def plot_bar(data, x, y, title, y_title=None, horizontal=False, color=None):
    if data is None or data.empty or x not in data.columns or y not in data.columns:
        st.info(f"Not enough data to display: {title}")
        return
    if horizontal:
        fig = px.bar(data, x=y, y=x, orientation="h", title=title, text_auto=".2s", color=color,
                     color_continuous_scale="Teal")
    else:
        fig = px.bar(data, x=x, y=y, title=title, text_auto=".2s", color=color,
                     color_continuous_scale="Teal")
    if horizontal:
        fig.update_traces(texttemplate="%{x:,.2s}", textposition="outside", cliponaxis=False,
                          hovertemplate="%{y}<br>Value: %{x:,.2f}<extra></extra>")
    else:
        fig.update_traces(texttemplate="%{y:,.2s}", textposition="outside", cliponaxis=False,
                          hovertemplate="%{x}<br>Value: %{y:,.2f}<extra></extra>")
    fig.update_layout(template="plotly_white", height=410, margin=dict(l=25,r=35,t=65,b=60),
                      yaxis_title=y_title or y, xaxis_title=x, font=dict(color=INK),
                      paper_bgcolor="white", plot_bgcolor="white")
    st.plotly_chart(style_chart(fig), use_container_width=True)

def plot_line(data, x, y, title, y_title=None):
    if data is None or data.empty:
        st.info(f"Not enough data to display: {title}")
        return
    fig = px.line(data, x=x, y=y, markers=True, title=title, text=y)
    fig.update_traces(texttemplate="%{y:,.0f}", textposition="top center", marker=dict(size=8),
                      hovertemplate="%{x}<br>Appointments: %{y:,.0f}<extra></extra>")
    fig.update_layout(template="plotly_white", height=410, margin=dict(l=25,r=20,t=65,b=45),
                      yaxis_title=y_title or y, font=dict(color=INK), paper_bgcolor="white", plot_bgcolor="white")
    st.plotly_chart(style_chart(fig), use_container_width=True)

def rate_by(data, group_col):
    e = eligible_outcomes(data)
    if group_col not in e.columns or "no_show_flag" not in e.columns:
        return pd.DataFrame()
    z = e.groupby(group_col, dropna=False).agg(
        total_appointments=("appointment_id", "count"),
        no_shows=("no_show_flag", "sum"),
    ).reset_index()
    z["no_show_rate"] = 100 * z["no_shows"] / z["total_appointments"].replace(0, np.nan)
    return z.sort_values("no_show_rate", ascending=False)

def value_counts_frame(data, col, label="appointments"):
    if col not in data.columns:
        return pd.DataFrame()
    return data[col].fillna("Not specified").astype(str).value_counts().rename_axis(col).reset_index(name=label)

def monthly_volume(data):
    if "appointment_date" in data.columns:
        x = data.dropna(subset=["appointment_date"]).copy()
        x["month"] = x["appointment_date"].dt.to_period("M").astype(str)
        return x.groupby("month").size().reset_index(name="appointments")
    if {"appointment_year","appointment_month"}.issubset(data.columns):
        x = data.groupby(["appointment_year","appointment_month"]).size().reset_index(name="appointments")
        x["month"] = x["appointment_year"].astype(int).astype(str) + "-" + x["appointment_month"].astype(int).astype(str).str.zfill(2)
        return x.sort_values(["appointment_year","appointment_month"])
    return pd.DataFrame()

def average_metric_by(data, group_col, metric, out_name):
    if group_col not in data.columns or metric not in data.columns:
        return pd.DataFrame()
    x = data.copy()
    x[metric] = pd.to_numeric(x[metric], errors="coerce")
    return x.groupby(group_col, dropna=False).agg(
        appointments=("appointment_id", "count"),
        **{out_name:(metric,"mean")}
    ).reset_index().sort_values(out_name, ascending=False)

# ----------------------------- SEGMENT PAGES -----------------------------
def page_overview(data):
    st.markdown('<div class="section-heading">Executive Overview</div><p class="section-note">A high-level snapshot of appointment activity, attendance and realized revenue.</p>', unsafe_allow_html=True)
    show_kpis(data)
    left, right = st.columns(2)
    with left:
        trend = monthly_volume(data)
        plot_line(trend, "month", "appointments", "Monthly appointment volume")
    with right:
        outcomes = value_counts_frame(data, "appointment_status")
        plot_bar(outcomes, "appointment_status", "appointments", "Appointment outcomes")
    channel = value_counts_frame(data, "booking_channel")
    plot_bar(channel, "booking_channel", "appointments", "Booking channel mix", horizontal=True)

def page_business(data):
    st.markdown('<div class="section-heading">Segment 1 · Business Overview</div><p class="section-note">Appointment demand, outcome mix and channel contribution.</p>', unsafe_allow_html=True)
    show_kpis(data)
    question("Q1. How is appointment volume trending across months and quarters from 2022 to 2024?")
    monthly = monthly_volume(data)
    plot_line(monthly, "month", "appointments", "Monthly appointment volume")
    if "appointment_date" in data.columns:
        q = data.dropna(subset=["appointment_date"]).copy()
        q["quarter"] = q["appointment_date"].dt.to_period("Q").astype(str)
        quarterly = q.groupby("quarter").size().reset_index(name="appointments")
        plot_bar(quarterly, "quarter", "appointments", "Quarterly appointment volume")
    question("Q2. What is the split of completed, no-show, cancelled and scheduled appointments?")
    outcomes = value_counts_frame(data, "appointment_status")
    if not outcomes.empty:
        outcomes["share_pct"] = outcomes["appointments"] / outcomes["appointments"].sum() * 100
        col1, col2 = st.columns(2)
        with col1:
            plot_bar(outcomes, "appointment_status", "appointments", "Appointment outcome count")
        with col2:
            fig = px.pie(outcomes, names="appointment_status", values="appointments", hole=.48,
                         title="Appointment outcome share")
            fig.update_traces(textinfo="label+value+percent", textposition="outside")
            fig.update_layout(template="plotly_white", height=420, font=dict(color=INK), paper_bgcolor="white")
            st.plotly_chart(style_chart(fig), use_container_width=True)
        st.dataframe(outcomes, use_container_width=True, hide_index=True)
    question("Q3. Which booking channels drive the highest volume and how does the channel mix look?")
    channels = value_counts_frame(data, "booking_channel")
    plot_bar(channels, "booking_channel", "appointments", "Appointments by booking channel", horizontal=True)

def page_noshow(data):
    st.markdown('<div class="section-heading">Segment 2 · No-Show Analysis</div><p class="section-note">Understand where missed appointments are concentrated and which appointment characteristics are associated with higher no-show rates.</p>', unsafe_allow_html=True)
    show_kpis(data)
    question("Q1. Which specialties and cities have the highest and lowest no-show rates?")
    a, b = st.columns(2)
    with a:
        z = rate_by(data, "specialty")
        plot_bar(z, "specialty", "no_show_rate", "No-show rate by specialty", "No-show rate (%)", horizontal=True)
    with b:
        z = rate_by(data, "city")
        plot_bar(z, "city", "no_show_rate", "No-show rate by city", "No-show rate (%)", horizontal=True)
    question("Q2. How does booking lead time affect the probability of a no-show?")
    e = eligible_outcomes(data)
    if "booking_lead_days" in e.columns:
        e["lead_time_group"] = pd.cut(pd.to_numeric(e["booking_lead_days"], errors="coerce"),
            bins=[-1,0,3,7,14,30], labels=["Same Day","1–3 Days","4–7 Days","8–14 Days","15–30 Days"])
        z = rate_by(e, "lead_time_group")
        plot_bar(z, "lead_time_group", "no_show_rate", "No-show rate by booking lead time", "No-show rate (%)")
    question("Q3. Do evening slots, weekends and longer-lead bookings see higher dropout?")
    a, b = st.columns(2)
    with a:
        if "time_of_day" in e.columns:
            z = rate_by(e, "time_of_day")
            plot_bar(z, "time_of_day", "no_show_rate", "No-show rate by time of day", "No-show rate (%)")
    with b:
        if "day_type" in e.columns:
            z = rate_by(e, "day_type")
            plot_bar(z, "day_type", "no_show_rate", "Weekday vs weekend no-show rate", "No-show rate (%)")
    question("Q4. Which appointment types and booking channels carry the most no-show risk?")
    a, b = st.columns(2)
    with a:
        z = rate_by(data, "appointment_type")
        plot_bar(z, "appointment_type", "no_show_rate", "No-show rate by appointment type", "No-show rate (%)")
    with b:
        z = rate_by(data, "booking_channel")
        plot_bar(z, "booking_channel", "no_show_rate", "No-show rate by booking channel", "No-show rate (%)")
    st.caption("No-show-rate denominator: Completed + No-Show + Cancelled. Scheduled appointments are excluded, as specified in the project brief.")

def page_engagement(data):
    st.markdown('<div class="section-heading">Segment 3 · Reminder & Patient Engagement</div><p class="section-note">Explore reminder patterns, prior attendance behaviour and membership engagement.</p>', unsafe_allow_html=True)
    show_kpis(data)
    question("Q1. How much does reminder type reduce no-show rates compared with patients who received no reminders?")
    z = rate_by(data, "reminder_type")
    plot_bar(z, "reminder_type", "no_show_rate", "No-show rate by reminder type", "No-show rate (%)")
    if not z.empty and z["reminder_type"].astype(str).str.contains("No reminder|None", case=False, regex=True).any():
        st.caption("Compare each reminder category with the no-reminder baseline. This is descriptive association, not proof of causation.")
    question("Q2. Does prior no-show history predict future no-show behaviour?")
    z = rate_by(data, "patient_prior_no_shows")
    plot_line(z.sort_values("patient_prior_no_shows"), "patient_prior_no_shows", "no_show_rate", "No-show rate by prior no-show count", "No-show rate (%)")
    question("Q3. Do Apollo members and repeat patients show better attendance than non-members and first-time patients?")
    a, b = st.columns(2)
    with a:
        member_col = "member_status" if "member_status" in data.columns else "apollo_member"
        z = rate_by(data, member_col)
        plot_bar(z, member_col, "no_show_rate", "Member vs non-member no-show rate", "No-show rate (%)")
    with b:
        col = "repeat_visit" if "repeat_visit" in data.columns else "is_first_visit"
        z = rate_by(data, col)
        plot_bar(z, col, "no_show_rate", "Attendance by repeat / first visit", "No-show rate (%)")
    if "membership_type_display" in data.columns:
        z = rate_by(data, "membership_type_display")
        plot_bar(z, "membership_type_display", "no_show_rate", "No-show rate by membership type", "No-show rate (%)")

def page_demographics(data):
    st.markdown('<div class="section-heading">Segment 4 · Patient & Demographic Segmentation</div><p class="section-note">Explore how patient characteristics and visit reasons relate to appointment attendance.</p>', unsafe_allow_html=True)
    show_kpis(data)
    question("Q1. How do age group, gender and chronic-condition status influence no-show likelihood?")
    cols = ["age_group","patient_gender","patient_chronic_condition"]
    charts = st.columns(3)
    for col, chart_col in zip(cols, charts):
        if col in data.columns:
            z = rate_by(data, col)
            with chart_col:
                plot_bar(z, col, "no_show_rate", f"No-show rate by {col.replace('_',' ')}", "Rate (%)")
    question("Q2. Which visit reasons are most common and are some associated with higher dropout?")
    a, b = st.columns(2)
    with a:
        counts = value_counts_frame(data, "visit_reason")
        plot_bar(counts, "visit_reason", "appointments", "Most common visit reasons", horizontal=True)
    with b:
        z = rate_by(data, "visit_reason")
        plot_bar(z, "visit_reason", "no_show_rate", "No-show rate by visit reason", "Rate (%)", horizontal=True)
    question("Q3. What does the patient age distribution look like within Paediatrics, Gynaecology and Psychiatry?")
    if {"specialty","patient_age"}.issubset(data.columns):
        x = data[data["specialty"].isin(["Paediatrics","Gynaecology","Psychiatry"])].copy()
        if not x.empty:
            fig = px.box(x, x="specialty", y="patient_age", color="specialty",
                         title="Patient age distribution by selected specialty", points="outliers")
            fig.update_layout(template="plotly_white", height=430)
            st.plotly_chart(style_chart(fig), use_container_width=True)
            fig = px.histogram(x, x="patient_age", color="specialty", barmode="overlay",
                               opacity=.65, title="Age distribution across selected specialties")
            fig.update_layout(template="plotly_white", height=430)
            st.plotly_chart(style_chart(fig), use_container_width=True)

def page_financial(data):
    st.markdown('<div class="section-heading">Segment 5 · Financial Performance</div><p class="section-note">Review realized revenue, estimated no-show fee opportunity, revenue mix and patient payment responsibility.</p>', unsafe_allow_html=True)
    c = completed_only(data)
    show_kpis(data)
    question("Q1. How much revenue is being lost to no-shows?")
    realized = pd.to_numeric(c.get("revenue_realized", pd.Series(dtype=float)), errors="coerce").fillna(0).sum()
    ns = data[data["appointment_status"].eq("No-Show")] if "appointment_status" in data.columns else data.iloc[0:0]
    opportunity = pd.to_numeric(ns.get("consultation_fee", pd.Series(dtype=float)), errors="coerce").fillna(0).sum()
    avg_fee = pd.to_numeric(ns.get("consultation_fee", pd.Series(dtype=float)), errors="coerce").mean()
    a,b,d = st.columns(3)
    a.metric("Realized revenue", fmt_inr(realized))
    b.metric("Estimated no-show fee opportunity", fmt_inr(opportunity))
    d.metric("Average fee per no-show", fmt_inr(avg_fee) if pd.notna(avg_fee) else "—")
    st.caption("The no-show fee total is an estimated potential opportunity based on consultation fees, not confirmed lost revenue.")
    compare = pd.DataFrame({"Measure":["Realized revenue","Estimated no-show fee opportunity"],"Amount":[realized,opportunity]})
    plot_bar(compare, "Measure", "Amount", "Realized revenue vs estimated no-show fee opportunity", "Amount (₹)")
    question("Q2. How does average revenue vary across specialties and appointment types?")
    a,b = st.columns(2)
    for col, target in [("specialty",a),("appointment_type",b)]:
        if col in c.columns and "revenue_realized" in c.columns:
            z = average_metric_by(c, col, "revenue_realized", "average_revenue")
            with target:
                plot_bar(z, col, "average_revenue", f"Average realized revenue by {col.replace('_',' ')}", "Average revenue (₹)")
    question("Q3. Which cities generate the most revenue and what is the payment mode mix?")
    a,b = st.columns(2)
    if "city" in c.columns and "revenue_realized" in c.columns:
        z = c.groupby("city").agg(total_revenue=("revenue_realized","sum"),appointments=("appointment_id","count")).reset_index().sort_values("total_revenue",ascending=False)
        with a: plot_bar(z, "city", "total_revenue", "Total realized revenue by city", "Revenue (₹)", horizontal=True)
    if "payment_mode" in c.columns and "revenue_realized" in c.columns:
        z = c.groupby("payment_mode").agg(total_revenue=("revenue_realized","sum"),appointments=("appointment_id","count")).reset_index().sort_values("total_revenue",ascending=False)
        with b:
            fig = px.pie(z, names="payment_mode", values="total_revenue", hole=.45, title="Revenue mix by payment mode")
            fig.update_traces(textinfo="label+value+percent", textposition="outside")
            fig.update_layout(template="plotly_white", height=430, font=dict(color=INK), paper_bgcolor="white")
            st.plotly_chart(style_chart(fig), use_container_width=True)
    question("Q4. How does insurance coverage affect what patients pay out of pocket?")
    if {"insurance_coverage","patient_out_of_pocket"}.issubset(c.columns):
        z = c.groupby("insurance_coverage",dropna=False).agg(
            avg_out_of_pocket=("patient_out_of_pocket","mean"),
            total_appointments=("appointment_id","count")
        ).reset_index()
        plot_bar(z, "insurance_coverage", "avg_out_of_pocket", "Average out-of-pocket payment by insurance coverage", "Average payment (₹)")
    if {"insurance_provider","insurance_covered_amount","patient_out_of_pocket"}.issubset(c.columns):
        z = c.dropna(subset=["insurance_provider"]).groupby("insurance_provider").agg(
            avg_insurance_paid=("insurance_covered_amount","mean"),
            avg_out_of_pocket=("patient_out_of_pocket","mean")
        ).reset_index()
        if not z.empty:
            fig = go.Figure()
            fig.add_bar(name="Average insurance paid", x=z["insurance_provider"], y=z["avg_insurance_paid"])
            fig.add_bar(name="Average patient out-of-pocket", x=z["insurance_provider"], y=z["avg_out_of_pocket"])
            fig.update_layout(barmode="group", template="plotly_white", title="Average insurance and patient payment by provider", height=420,
                              font=dict(color=INK), paper_bgcolor="white", plot_bgcolor="white")
            fig.update_traces(hovertemplate="%{x}<br>₹%{y:,.0f}<extra>%{fullData.name}</extra>")
            st.plotly_chart(style_chart(fig), use_container_width=True)

def page_service(data, doctors):
    st.markdown('<div class="section-heading">Segment 6 · Doctor Utilisation & Service Quality</div><p class="section-note">Review doctor capacity, patient waiting time, consultation experience and doctor experience versus fees.</p>', unsafe_allow_html=True)
    c = completed_only(data)
    show_kpis(data)
    question("Q1. Which specialties have the highest and lowest doctor utilisation rates?")
    if {"specialty","doctor_id","doctor_utilization_pct"}.issubset(c.columns):
        by_doc = c.groupby(["specialty","doctor_id"]).agg(avg_utilization=("doctor_utilization_pct","mean")).reset_index()
        z = by_doc.groupby("specialty").agg(total_doctors=("doctor_id","nunique"),avg_utilization=("avg_utilization","mean")).reset_index().sort_values("avg_utilization",ascending=False)
        plot_bar(z, "specialty", "avg_utilization", "Average doctor utilisation by specialty", "Utilisation (%)", horizontal=True)
    question("Q2. How long are patients waiting, and does it vary by specialty or time of day?")
    a,b = st.columns(2)
    if {"specialty","wait_time_minutes"}.issubset(c.columns):
        z = average_metric_by(c,"specialty","wait_time_minutes","avg_wait_time")
        with a: plot_bar(z,"specialty","avg_wait_time","Average waiting time by specialty","Minutes",horizontal=True)
    if {"time_of_day","wait_time_minutes"}.issubset(c.columns):
        z = average_metric_by(c,"time_of_day","wait_time_minutes","avg_wait_time")
        order = ["Morning","Afternoon","Evening"]
        z["_order"] = z["time_of_day"].map({v:i for i,v in enumerate(order)})
        z = z.sort_values("_order")
        with b: plot_bar(z,"time_of_day","avg_wait_time","Average waiting time by time of day","Minutes")
    question("Q3. Is there a relationship between consultation duration and patient satisfaction?")
    if {"consultation_duration_min","patient_satisfaction_score"}.issubset(c.columns):
        x = c.dropna(subset=["consultation_duration_min","patient_satisfaction_score"]).copy()
        if not x.empty:
            corr = x[["consultation_duration_min","patient_satisfaction_score"]].corr(method="pearson").iloc[0,1]
            st.metric("Pearson correlation", f"{corr:.3f}")
            fig = px.scatter(x, x="consultation_duration_min", y="patient_satisfaction_score",
                             trendline="ols", opacity=.55, title="Consultation duration vs patient satisfaction")
            fig.update_layout(template="plotly_white", height=430, font=dict(color=INK), paper_bgcolor="white", plot_bgcolor="white")
            fig.update_traces(hovertemplate="Consultation duration: %{x:.1f} min<br>Satisfaction: %{y:.2f}<extra></extra>")
            st.plotly_chart(style_chart(fig),use_container_width=True)
    question("Q4. How does doctor experience relate to the fee charged?")
    if doctors is None:
        st.info("Add apollo_doctors_dim.csv to the data folder or upload it in the sidebar to show doctor experience analysis.")
    elif {"doctor_id","experience_years","consultation_fee"}.issubset(doctors.columns):
        # Use the doctor dimension's consultation_fee and experience_years, joined by doctor_id.
        doctor_info = doctors[["doctor_id","experience_years","consultation_fee"]].drop_duplicates("doctor_id")
        joined = c[["appointment_id","doctor_id"]].merge(doctor_info,on="doctor_id",how="left").dropna(subset=["experience_years","consultation_fee"])
        if not joined.empty:
            joined["experience_group"] = pd.cut(joined["experience_years"], bins=[-1,5,10,15,20,np.inf],
                labels=["0–5 Years","6–10 Years","11–15 Years","16–20 Years","Above 20 Years"])
            z = joined.groupby("experience_group",observed=False).agg(
                average_fee=("consultation_fee","mean"),appointments=("appointment_id","count")
            ).reset_index()
            a,b = st.columns(2)
            with a: plot_bar(z,"experience_group","average_fee","Average doctor consultation fee by experience","Average fee (₹)")
            with b:
                fig = px.scatter(joined,x="experience_years",y="consultation_fee",opacity=.55,
                                 trendline="ols",title="Doctor experience vs consultation fee")
                fig.update_layout(template="plotly_white",height=390, font=dict(color=INK), paper_bgcolor="white", plot_bgcolor="white")
                fig.update_traces(hovertemplate="Experience: %{x:.1f} years<br>Consultation fee: ₹%{y:,.0f}<extra></extra>")
                st.plotly_chart(style_chart(fig),use_container_width=True)
            corr = joined[["experience_years","consultation_fee"]].corr(method="pearson").iloc[0,1]
            st.metric("Experience vs fee Pearson correlation", f"{corr:.3f}")
    else:
        st.warning("Doctors CSV must contain doctor_id, experience_years and consultation_fee.")

# ----------------------------- MAIN APP -----------------------------
if "entered" not in st.session_state:
    st.session_state["entered"] = False

if not st.session_state["entered"]:
    render_welcome()
    st.stop()

render_topbar()

if df is None:
    st.warning("The appointments CSV was not found. Place the existing file at data/apollo_appointments_fact.csv and restart the app.")
    st.markdown("### Expected project data files")
    st.code("data/apollo_appointments_fact.csv\ndata/apollo_doctors_dim.csv")
    st.info("The doctors CSV is needed only for the final doctor-experience question. Place it at data/apollo_doctors_dim.csv.")
    st.stop()

st.sidebar.markdown("## Dashboard navigation")
segment = st.sidebar.radio("Choose a page", SEGMENTS, index=0)
filtered_df = apply_filters(df, segment)

st.caption(f"Records after slicers: {len(filtered_df):,} of {len(df):,}")
if segment == "Executive Overview":
    page_overview(filtered_df)
elif segment == "1 · Business Overview":
    page_business(filtered_df)
elif segment == "2 · No-Show Analysis":
    page_noshow(filtered_df)
elif segment == "3 · Reminder & Patient Engagement":
    page_engagement(filtered_df)
elif segment == "4 · Patient & Demographic Segmentation":
    page_demographics(filtered_df)
elif segment == "5 · Financial Performance":
    page_financial(filtered_df)
elif segment == "6 · Doctor Utilisation & Service Quality":
    page_service(filtered_df, doctors_df)

st.markdown("---")
st.caption("Apollo Hospitals analytics portfolio project · No-show rates exclude Scheduled appointments. Revenue and service-quality analyses use Completed appointments.")
