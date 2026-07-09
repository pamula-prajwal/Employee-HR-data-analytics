import os
# pyrefly: ignore [missing-import]
import streamlit as st
# pyrefly: ignore [missing-import]
import pandas as pd
# pyrefly: ignore [missing-import]
import numpy as np
# pyrefly: ignore [missing-import]
import plotly.express as px
# pyrefly: ignore [missing-import]
import plotly.graph_objects as go

# Set page configuration
st.set_page_config(
    page_title="Employee HR Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling (Glassmorphism design, custom KPI cards, load animations, micro-interactions)
st.markdown("""
<style>
    /* CSS Load Animation */
    @keyframes slideUp {
        0% {
            opacity: 0;
            transform: translateY(20px);
        }
        100% {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeIn {
        0% { opacity: 0; }
        100% { opacity: 1; }
    }

    /* Main container background */
    .main {
        background-color: #f8f9fa;
        animation: fadeIn 0.8s ease-in-out;
    }
    
    /* Title text styling */
    .main-title {
        font-family: 'Outfit', sans-serif;
        color: #1E293B;
        font-size: 2.6rem;
        font-weight: 700;
        margin-bottom: 0.1rem;
        text-align: left;
        animation: slideUp 0.5s ease-out;
    }
    
    .subtitle {
        color: #64748B;
        font-size: 1.1rem;
        margin-bottom: 1.5rem;
        animation: slideUp 0.6s ease-out;
    }
    
    /* KPI Card styling with slide-up animations */
    .kpi-container {
        display: flex;
        justify-content: space-between;
        gap: 15px;
        margin-bottom: 25px;
    }
    
    .kpi-card {
        flex: 1;
        background-color: #FFFFFF;
        border-radius: 12px;
        padding: 22px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
        border-left: 6px solid #4A6FA5;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
        animation: slideUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        opacity: 0;
    }
    
    /* Sequential animation delays for cards */
    .kpi-card:nth-child(1) { animation-delay: 0.05s; }
    .kpi-card:nth-child(2) { animation-delay: 0.1s; }
    .kpi-card:nth-child(3) { animation-delay: 0.15s; }
    .kpi-card:nth-child(4) { animation-delay: 0.2s; }
    .kpi-card:nth-child(5) { animation-delay: 0.25s; }
    
    .kpi-card:hover {
        transform: translateY(-6px) scale(1.02);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.08), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
        border-left-width: 9px;
    }
    
    .kpi-card.attrition {
        border-left-color: #D95D39;
    }
    
    .kpi-card.salary {
        border-left-color: #E09F3E;
    }
    
    .kpi-card.age {
        border-left-color: #335C67;
    }
    
    .kpi-card.tenure {
        border-left-color: #9E2A2B;
    }
    
    .kpi-label {
        font-size: 0.825rem;
        color: #64748B;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.75px;
        margin-bottom: 6px;
    }
    
    .kpi-value {
        font-size: 1.85rem;
        color: #0F172A;
        font-weight: 800;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #0F172A;
    }
    section[data-testid="stSidebar"] .stMarkdown h1, 
    section[data-testid="stSidebar"] .stMarkdown h2, 
    section[data-testid="stSidebar"] .stMarkdown h3, 
    section[data-testid="stSidebar"] label {
        color: #F8FAFC !important;
    }
    
    /* Tab formatting */
    .stTabs [data-baseweb="tab-list"] {
        gap: 28px;
        border-bottom: 2px solid #E2E8F0;
    }

    .stTabs [data-baseweb="tab"] {
        height: 52px;
        white-space: pre-wrap;
        background-color: transparent;
        border-radius: 6px 6px 0px 0px;
        padding-top: 12px;
        padding-bottom: 12px;
        color: #64748B;
        font-weight: 600;
        font-size: 0.95rem;
        transition: all 0.2s ease;
    }

    .stTabs [data-baseweb="tab"]:hover {
        color: #4A6FA5;
        background-color: #F1F5F9;
    }

    .stTabs [aria-selected="true"] {
        color: #4A6FA5 !important;
        border-bottom: 3px solid #4A6FA5 !important;
        font-weight: 700 !important;
    }
    
    /* Style Streamlit's native bordered container as a premium card */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border-radius: 12px !important;
        border: 1px solid #E2E8F0 !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.02), 0 2px 4px -1px rgba(0, 0, 0, 0.01) !important;
        padding: 22px !important;
        margin-bottom: 20px !important;
        animation: slideUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }
</style>
""", unsafe_allow_html=True)

# Load data function with caching (checks file modification time to invalidate cache if clean dataset changes)
@st.cache_data
def load_data(filepath, mtime):
    if not os.path.exists(filepath):
        return None
    return pd.read_csv(filepath)

csv_filepath = os.path.join("Dataset", "hr_employee_attrition_clean.csv")
file_mtime = os.path.getmtime(csv_filepath) if os.path.exists(csv_filepath) else 0
df_raw = load_data(csv_filepath, file_mtime)

if df_raw is None:
    st.error("Error: Cleaned dataset not found. Please verify that 'Dataset/hr_employee_attrition_clean.csv' is generated.")
    st.info("Run `python Python/data_cleaning.py` first to generate the dataset.")
else:
    # ------------------- SIDEBAR FILTERS (SLICERS) -------------------
    st.sidebar.markdown("""
    <div style="display: flex; align-items: center; margin-top: 10px; margin-bottom: 20px; gap: 12px;">
        <div style="background-color: #FFFFFF; padding: 8px; border-radius: 12px; display: flex; align-items: center; justify-content: center; width: 50px; height: 50px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.15);">
            <img src="https://cdn-icons-png.flaticon.com/512/912/912318.png" style="width: 32px; height: 32px; object-fit: contain;" />
        </div>
        <div style="color: #FFFFFF; font-family: 'Outfit', sans-serif; font-size: 1.45rem; font-weight: 700; line-height: 1.2;">HR Analytics</div>
    </div>
    """, unsafe_allow_html=True)
    st.sidebar.markdown("Filter all charts and metrics instantly.")
    
    # Department filter
    departments = sorted(df_raw['Department'].unique())
    selected_depts = st.sidebar.multiselect("Department", options=departments, default=departments)
    
    # Job Role filter
    roles = sorted(df_raw['JobRole'].unique())
    selected_roles = st.sidebar.multiselect("Job Role", options=roles, default=roles)
    
    # Gender filter
    genders = sorted(df_raw['Gender'].unique())
    selected_genders = st.sidebar.multiselect("Gender", options=genders, default=genders)
    
    # Education Level filter
    education_map = {1: "Below College", 2: "College", 3: "Bachelor", 4: "Master", 5: "Doctor"}
    education_levels = sorted(df_raw['Education'].unique())
    education_labels = [f"{lvl} - {education_map[lvl]}" for lvl in education_levels]
    
    selected_edu_labels = st.sidebar.multiselect(
        "Education Level", 
        options=education_labels, 
        default=education_labels
    )
    # Parse back selected integer levels
    selected_edu = [int(label.split(" - ")[0]) for label in selected_edu_labels]
    
    # Marital Status filter
    marital_statuses = sorted(df_raw['MaritalStatus'].unique())
    selected_marital = st.sidebar.multiselect("Marital Status", options=marital_statuses, default=marital_statuses)
    
    # Apply Filters
    df = df_raw[
        (df_raw['Department'].isin(selected_depts)) &
        (df_raw['JobRole'].isin(selected_roles)) &
        (df_raw['Gender'].isin(selected_genders)) &
        (df_raw['Education'].isin(selected_edu)) &
        (df_raw['MaritalStatus'].isin(selected_marital))
    ]
    
    # Reset filter helper
    if st.sidebar.button("Clear All Filters"):
        st.rerun()

    # ------------------- MAIN DASHBOARD -------------------
    st.markdown('<div class="main-title">Employee HR Analytics Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Interactive visualization of employee retention, satisfaction, and compensation patterns</div>', unsafe_allow_html=True)

    if df.empty:
        st.warning("⚠️ No data available matching the selected filters. Please adjust your selections in the sidebar.")
    else:
        # Calculate KPI values
        total_employees = len(df)
        
        attrition_yes = len(df[df['Attrition'] == 'Yes'])
        attrition_rate = (attrition_yes / total_employees) * 100 if total_employees > 0 else 0
        
        avg_salary = df['MonthlyIncome'].mean() if total_employees > 0 else 0
        avg_age = df['Age'].mean() if total_employees > 0 else 0
        avg_years = df['YearsAtCompany'].mean() if total_employees > 0 else 0
        
        # Render KPI Cards in HTML/CSS
        kpi_html = f"""
        <div class="kpi-container">
            <div class="kpi-card">
                <div class="kpi-label">Total Employees</div>
                <div class="kpi-value">{total_employees:,}</div>
            </div>
            <div class="kpi-card attrition">
                <div class="kpi-label">Attrition Rate</div>
                <div class="kpi-value">{attrition_rate:.1f}%</div>
            </div>
            <div class="kpi-card salary">
                <div class="kpi-label">Avg Monthly Salary</div>
                <div class="kpi-value">₹{avg_salary:,.0f}</div>
            </div>
            <div class="kpi-card age">
                <div class="kpi-label">Average Age</div>
                <div class="kpi-value">{avg_age:.1f} yrs</div>
            </div>
            <div class="kpi-card tenure">
                <div class="kpi-label">Avg Tenure</div>
                <div class="kpi-value">{avg_years:.1f} yrs</div>
            </div>
        </div>
        """
        st.markdown(kpi_html, unsafe_allow_html=True)
        
        # Plot colors matching standard theme
        colors_map = {"No": "#4A6FA5", "Yes": "#D95D39"}
        
        # Create Tabs for visual organization
        tab_attrition, tab_demographics, tab_satisfaction, tab_directory = st.tabs([
            "📁 Attrition Analysis", 
            "👥 Workforce & Demographics", 
            "📈 Compensation & Satisfaction",
            "🔍 Employee Directory & Risk Assessment"
        ])
        
        # Helper to apply layout animations and clean themes to Plotly figures
        def style_plotly_fig(fig):
            fig.update_layout(
                transition_duration=400,
                transition_easing="cubic-in-out",
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(family="Inter, sans-serif"),
                hoverlabel=dict(
                    bgcolor="white",
                    font=dict(color="#0F172A", size=12, family="Inter")
                )
            )
            fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='#E2E8F0')
            fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#E2E8F0')
            return fig
        
        # ------------------- TAB 1: ATTRITION ANALYSIS -------------------
        with tab_attrition:
            col1, col2 = st.columns(2)
            
            with col1:
                with st.container(border=True):
                    st.subheader("Department-wise Attrition")
                    dept_attr = df.groupby(['Department', 'Attrition']).size().reset_index(name='Count')
                    fig_dept = px.bar(
                        dept_attr, 
                        x="Department", 
                        y="Count", 
                        color="Attrition", 
                        color_discrete_map=colors_map,
                        barmode="group",
                        text_auto=True,
                        height=340
                    )
                    style_plotly_fig(fig_dept)
                    st.plotly_chart(fig_dept, use_container_width=True)
                
            with col2:
                with st.container(border=True):
                    st.subheader("Overtime Impact on Attrition")
                    ot_attr = df.groupby(['OverTime', 'Attrition']).size().reset_index(name='Count')
                    ot_total = ot_attr.groupby('OverTime')['Count'].transform('sum')
                    ot_attr['Percentage'] = (ot_attr['Count'] / ot_total) * 100
                    
                    fig_ot = px.bar(
                        ot_attr,
                        x="OverTime",
                        y="Percentage",
                        color="Attrition",
                        color_discrete_map=colors_map,
                        text=ot_attr['Percentage'].apply(lambda x: f"{x:.1f}%"),
                        height=340,
                        labels={"OverTime": "Works Overtime?"}
                    )
                    style_plotly_fig(fig_ot)
                    fig_ot.update_traces(textposition='inside')
                    st.plotly_chart(fig_ot, use_container_width=True)
                
            col3, col4 = st.columns(2)
            
            with col3:
                with st.container(border=True):
                    st.subheader("Attrition by Age Cohorts")
                    age_order = ["Under 25", "25-34", "35-44", "45-54", "55 & Over"]
                    age_attr = df.groupby(['AgeGroup', 'Attrition']).size().reset_index(name='Count')
                    
                    fig_age = px.bar(
                        age_attr,
                        x="AgeGroup",
                        y="Count",
                        color="Attrition",
                        color_discrete_map=colors_map,
                        category_orders={"AgeGroup": age_order},
                        barmode="group",
                        text_auto=True,
                        height=340,
                        labels={"AgeGroup": "Age Bracket"}
                    )
                    style_plotly_fig(fig_age)
                    st.plotly_chart(fig_age, use_container_width=True)
                
            with col4:
                with st.container(border=True):
                    st.subheader("Turnover Rates by Job Role")
                    role_stats = df.groupby('JobRole').agg(
                        Total=('Attrition', 'count'),
                        Left=('Attrition', lambda x: (x == 'Yes').sum())
                    ).reset_index()
                    role_stats['AttritionRate'] = (role_stats['Left'] / role_stats['Total']) * 100
                    role_stats = role_stats.sort_values(by='AttritionRate', ascending=False)
                    
                    fig_role = px.bar(
                        role_stats,
                        y="JobRole",
                        x="AttritionRate",
                        orientation="h",
                        text=role_stats['AttritionRate'].apply(lambda x: f"{x:.1f}%"),
                        color_discrete_sequence=["#D95D39"],
                        height=340,
                        labels={"JobRole": "", "AttritionRate": "Attrition Rate (%)"}
                    )
                    style_plotly_fig(fig_role)
                    st.plotly_chart(fig_role, use_container_width=True)

        # ------------------- TAB 2: WORKFORCE & DEMOGRAPHICS -------------------
        with tab_demographics:
            col1, col2 = st.columns(2)
            
            with col1:
                with st.container(border=True):
                    st.subheader("Department Workforce Size")
                    dept_size = df['Department'].value_counts().reset_index(name='Count')
                    fig_dept_size = px.pie(
                        dept_size,
                        names="Department",
                        values="Count",
                        hole=0.4,
                        color_discrete_sequence=["#335C67", "#E09F3E", "#9E2A2B"],
                        height=340
                    )
                    style_plotly_fig(fig_dept_size)
                    st.plotly_chart(fig_dept_size, use_container_width=True)
                
            with col2:
                with st.container(border=True):
                    st.subheader("Gender Breakdown")
                    gender_size = df['Gender'].value_counts().reset_index(name='Count')
                    fig_gen = px.pie(
                        gender_size,
                        names="Gender",
                        values="Count",
                        hole=0.4,
                        color_discrete_sequence=["#4A6FA5", "#E09F3E"],
                        height=340
                    )
                    style_plotly_fig(fig_gen)
                    st.plotly_chart(fig_gen, use_container_width=True)
                
            col3, col4 = st.columns(2)
            
            with col3:
                with st.container(border=True):
                    st.subheader("Years at Company Distribution")
                    fig_tenure = px.histogram(
                        df,
                        x="YearsAtCompany",
                        color="Attrition",
                        color_discrete_map=colors_map,
                        nbins=20,
                        marginal="box",
                        height=340,
                        labels={"YearsAtCompany": "Years of Service"}
                    )
                    style_plotly_fig(fig_tenure)
                    fig_tenure.update_layout(barmode="overlay")
                    fig_tenure.update_traces(opacity=0.75)
                    st.plotly_chart(fig_tenure, use_container_width=True)
                
            with col4:
                with st.container(border=True):
                    st.subheader("Marital Status Distribution")
                    marital_stats = df.groupby(['MaritalStatus', 'Attrition']).size().reset_index(name='Count')
                    fig_marital = px.bar(
                        marital_stats,
                        x="MaritalStatus",
                        y="Count",
                        color="Attrition",
                        color_discrete_map=colors_map,
                        barmode="group",
                        text_auto=True,
                        height=340
                    )
                    style_plotly_fig(fig_marital)
                    st.plotly_chart(fig_marital, use_container_width=True)

        # ------------------- TAB 3: COMPENSATION & SATISFACTION -------------------
        with tab_satisfaction:
            col1, col2 = st.columns(2)
            
            with col1:
                with st.container(border=True):
                    st.subheader("Salary Distribution by Attrition")
                    fig_sal_dist = px.box(
                        df,
                        x="Attrition",
                        y="MonthlyIncome",
                        color="Attrition",
                        color_discrete_map=colors_map,
                        points="outliers",
                        height=340,
                        labels={"MonthlyIncome": "Monthly Salary (₹)"}
                    )
                    style_plotly_fig(fig_sal_dist)
                    st.plotly_chart(fig_sal_dist, use_container_width=True)
                
            with col2:
                with st.container(border=True):
                    st.subheader("Education vs Monthly Income")
                    edu_df = df.copy()
                    edu_df['EducationLabel'] = edu_df['Education'].map(education_map)
                    edu_order = ["Below College", "College", "Bachelor", "Master", "Doctor"]
                    
                    fig_edu_sal = px.box(
                        edu_df,
                        x="EducationLabel",
                        y="MonthlyIncome",
                        category_orders={"EducationLabel": edu_order},
                        color_discrete_sequence=["#335C67"],
                        height=340,
                        labels={"EducationLabel": "Education Level", "MonthlyIncome": "Monthly Salary (₹)"}
                    )
                    style_plotly_fig(fig_edu_sal)
                    st.plotly_chart(fig_edu_sal, use_container_width=True)
                
            col3, col4 = st.columns(2)
            
            with col3:
                with st.container(border=True):
                    st.subheader("Job Satisfaction Rating vs Attrition")
                    satis_order = ["Low", "Medium", "High", "Very High"]
                    satis_df = df.groupby(['JobSatisfactionLabel', 'Attrition']).size().reset_index(name='Count')
                    satis_df['JobSatisfactionLabel'] = pd.Categorical(satis_df['JobSatisfactionLabel'], categories=satis_order, ordered=True)
                    satis_df = satis_df.sort_values('JobSatisfactionLabel')
                    
                    fig_satis = px.bar(
                        satis_df,
                        x="JobSatisfactionLabel",
                        y="Count",
                        color="Attrition",
                        color_discrete_map=colors_map,
                        barmode="group",
                        text_auto=True,
                        height=340,
                        labels={"JobSatisfactionLabel": "Job Satisfaction Rating"}
                    )
                    style_plotly_fig(fig_satis)
                    st.plotly_chart(fig_satis, use_container_width=True)
                
            with col4:
                with st.container(border=True):
                    st.subheader("Work-Life Balance vs Attrition")
                    wlb_map = {1: "Bad", 2: "Good", 3: "Better", 4: "Best"}
                    wlb_df = df.groupby(['WorkLifeBalance', 'Attrition']).size().reset_index(name='Count')
                    wlb_df['WorkLifeBalanceLabel'] = wlb_df['WorkLifeBalance'].map(wlb_map)
                    wlb_order = ["Bad", "Good", "Better", "Best"]
                    wlb_df['WorkLifeBalanceLabel'] = pd.Categorical(wlb_df['WorkLifeBalanceLabel'], categories=wlb_order, ordered=True)
                    wlb_df = wlb_df.sort_values('WorkLifeBalanceLabel')
                    
                    fig_wlb = px.bar(
                        wlb_df,
                        x="WorkLifeBalanceLabel",
                        y="Count",
                        color="Attrition",
                        color_discrete_map=colors_map,
                        barmode="group",
                        text_auto=True,
                        height=340,
                        labels={"WorkLifeBalanceLabel": "Work-Life Balance Rating"}
                    )
                    style_plotly_fig(fig_wlb)
                    st.plotly_chart(fig_wlb, use_container_width=True)

        # ------------------- TAB 4: DIRECTORY & RISK ASSESSMENT -------------------
        with tab_directory:
            with st.container(border=True):
                st.subheader("🔍 Employee Directory & Attrition Risk Screening")
                st.markdown("Use this panel to screen active personnel, monitor risk scores, and search for specific records. Risk scoring is modeled on key indicators: Overtime (Yes), Low Job Satisfaction (<=2), Low Environment Satisfaction (<=2), Bad Work-Life Balance (<=2), Tenure <= 2 years, and Age < 30.")
                
                # --- RISK SCORING ALGORITHM ---
                # Create a copy to prevent slicing warnings
                df_risk = df.copy()
                
                risk_score = np.zeros(len(df_risk))
                # Calculate points
                risk_score += np.where(df_risk['OverTime'] == 'Yes', 2, 0)
                risk_score += np.where(df_risk['JobSatisfaction'] <= 2, 2, 0)
                risk_score += np.where(df_risk['EnvironmentSatisfaction'] <= 2, 1, 0)
                risk_score += np.where(df_risk['WorkLifeBalance'] <= 2, 1, 0)
                risk_score += np.where(df_risk['YearsAtCompany'] <= 2, 1, 0)
                risk_score += np.where(df_risk['Age'] < 30, 1, 0)
                
                df_risk['RiskScore'] = risk_score.astype(int)
                
                def map_risk_label(score):
                    if score >= 5:
                        return "High Risk"
                    elif score >= 3:
                        return "Medium Risk"
                    else:
                        return "Low Risk"
                
                df_risk['AttritionRisk'] = df_risk['RiskScore'].apply(map_risk_label)
                
                # Summary Metrics for Risk
                col_risk_1, col_risk_2 = st.columns([1, 2])
                
                with col_risk_1:
                    st.markdown("#### Attrition Risk Distribution")
                    risk_counts = df_risk['AttritionRisk'].value_counts().reset_index(name='Count')
                    # Sort systematically
                    risk_counts['AttritionRisk'] = pd.Categorical(risk_counts['AttritionRisk'], categories=["Low Risk", "Medium Risk", "High Risk"], ordered=True)
                    risk_counts = risk_counts.sort_values('AttritionRisk')
                    
                    fig_risk = px.bar(
                        risk_counts,
                        x="AttritionRisk",
                        y="Count",
                        color="AttritionRisk",
                        color_discrete_map={
                            "Low Risk": "#10B981",    # Emerald green
                            "Medium Risk": "#F59E0B", # Amber orange
                            "High Risk": "#EF4444"    # Rose red
                        },
                        text_auto=True,
                        height=260
                    )
                    style_plotly_fig(fig_risk)
                    st.plotly_chart(fig_risk, use_container_width=True)
                    
                with col_risk_2:
                    st.markdown("#### Risk Threshold Metrics")
                    high_risk_df = df_risk[df_risk['AttritionRisk'] == "High Risk"]
                    med_risk_df = df_risk[df_risk['AttritionRisk'] == "Medium Risk"]
                    
                    # Render mini KPI widgets
                    st.markdown(f"""
                    <div style="display: flex; gap: 15px; margin-top: 15px;">
                        <div style="flex: 1; background: #FEF2F2; border: 1px solid #FCA5A5; border-radius: 8px; padding: 15px; text-align: center;">
                            <span style="font-size: 0.8rem; color: #991B1B; font-weight: 700; text-transform: uppercase;">High Risk Count</span>
                            <h2 style="margin: 5px 0; color: #EF4444; font-size: 1.8rem; font-weight: 800;">{len(high_risk_df)}</h2>
                            <span style="font-size: 0.75rem; color: #7F1D1D;">{(len(high_risk_df)/len(df_risk)*100):.1f}% of filtered workforce</span>
                        </div>
                        <div style="flex: 1; background: #FFFBEB; border: 1px solid #FCD34D; border-radius: 8px; padding: 15px; text-align: center;">
                            <span style="font-size: 0.8rem; color: #92400E; font-weight: 700; text-transform: uppercase;">Medium Risk Count</span>
                            <h2 style="margin: 5px 0; color: #D97706; font-size: 1.8rem; font-weight: 800;">{len(med_risk_df)}</h2>
                            <span style="font-size: 0.75rem; color: #78350F;">{(len(med_risk_df)/len(df_risk)*100):.1f}% of filtered workforce</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("---")
                
                # --- INTERACTIVE TABLE WITH SEARCH FILTERS ---
                st.markdown("#### 📋 Search & Filter Active Employee Directory")
                
                # Text search box
                search_query = st.text_input("🔍 Search by Employee Number or Job Role:")
                
                # Prep columns for clean presentation
                display_cols = [
                    'EmployeeNumber', 'Age', 'Gender', 'Department', 'JobRole', 
                    'MonthlyIncome', 'YearsAtCompany', 'OverTime', 
                    'JobSatisfactionLabel', 'Attrition', 'AttritionRisk'
                ]
                
                table_df = df_risk[display_cols].copy()
                
                # Apply text search if entered
                if search_query:
                    table_df = table_df[
                        table_df['JobRole'].str.contains(search_query, case=False, na=False) |
                        table_df['EmployeeNumber'].astype(str).str.contains(search_query, na=False)
                    ]
                
                # Formatting styles for Pandas dataframe styling
                def style_risk_cells(val):
                    if val == "High Risk":
                        return 'background-color: #FEE2E2; color: #991B1B; font-weight: bold;'
                    elif val == "Medium Risk":
                        return 'background-color: #FEF3C7; color: #92400E; font-weight: bold;'
                    elif val == "Low Risk":
                        return 'background-color: #D1FAE5; color: #065F46; font-weight: bold;'
                    return ''
                    
                def style_attrition_cells(val):
                    if val == "Yes":
                        return 'background-color: #FFECEB; color: #C53030; font-weight: bold; border: 1px solid #FEB2B2;'
                    return ''

                # Render Table using styled Pandas DataFrame with paging/sorting
                styled_table = table_df.style.map(
                    style_risk_cells, subset=['AttritionRisk']
                ).map(
                    style_attrition_cells, subset=['Attrition']
                ).format({
                    'MonthlyIncome': '₹{:,.0f}'
                })
                
                st.dataframe(
                    styled_table,
                    use_container_width=True,
                    height=400,
                    hide_index=True
                )
                st.markdown(f"Showing **{len(table_df)}** of **{len(df_risk)}** filtered records.")
