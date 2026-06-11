# app.py
"""
Main Streamlit application for the Human-AI Programming Collaboration Auto-Marking System.
Provides a premium web UI for uploading survey XLSX files, reviewing responses, 
executing grading, inspecting student submissions, and exporting reports.
"""
import streamlit as st
import pandas as pd
import numpy as np
import os
from excel_reader import read_survey_results
from marker import mark_all_students
from report_generator import generate_excel_report

# Page config
st.set_page_config(
    page_title="Human-AI Programming Auto-Marking System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject custom styling for a premium look (Outfit Google font, glassmorphism cards, gradients, custom buttons)
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

/* Apply modern font to app text without overriding Streamlit icon fonts. */
html, body, .stApp, [data-testid="stMarkdownContainer"], button, input, textarea, select, label {
    font-family: 'Outfit', sans-serif;
}

/* Background gradient */
.stApp {
    background: radial-gradient(circle at 50% 20%, #1e293b 0%, #0f172a 100%);
    color: #f1f5f9;
}

/* Beautiful custom headers */
.main-header {
    background: linear-gradient(135deg, #60a5fa 0%, #a78bfa 50%, #f472b6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
    font-size: 2.6rem;
    padding: 0.5rem 0;
    margin-bottom: 0.2rem;
    text-align: center;
}

.sub-header {
    font-size: 1.1rem;
    color: #94a3b8;
    text-align: center;
    margin-bottom: 2rem;
    font-weight: 400;
    letter-spacing: 0.5px;
}

/* Metric Cards style */
.metric-container {
    background: rgba(30, 41, 59, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 1.5rem;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    transition: all 0.3s ease;
    text-align: center;
}

.metric-container:hover {
    transform: translateY(-2px);
    border-color: rgba(139, 92, 246, 0.4);
    box-shadow: 0 12px 40px 0 rgba(139, 92, 246, 0.15);
}

.metric-label {
    font-size: 0.95rem;
    font-weight: 600;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 0.5rem;
}

.metric-value {
    font-size: 2.2rem;
    font-weight: 800;
    color: #f8fafc;
    background: linear-gradient(135deg, #38bdf8 0%, #818cf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Custom styled badge for Collaboration Levels */
.badge-high {
    background-color: rgba(34, 197, 94, 0.15);
    color: #4ade80;
    border: 1px solid rgba(34, 197, 94, 0.3);
    padding: 0.2rem 0.6rem;
    border-radius: 9999px;
    font-weight: 600;
    font-size: 0.9rem;
}

.badge-med {
    background-color: rgba(234, 179, 8, 0.15);
    color: #facc15;
    border: 1px solid rgba(234, 179, 8, 0.3);
    padding: 0.2rem 0.6rem;
    border-radius: 9999px;
    font-weight: 600;
    font-size: 0.9rem;
}

.badge-low {
    background-color: rgba(239, 68, 68, 0.15);
    color: #f87171;
    border: 1px solid rgba(239, 68, 68, 0.3);
    padding: 0.2rem 0.6rem;
    border-radius: 9999px;
    font-weight: 600;
    font-size: 0.9rem;
}

/* Sidebar customization */
section[data-testid="stSidebar"] {
    background-color: #0f172a !important;
    border-right: 1px solid rgba(255, 255, 255, 0.05);
}

section[data-testid="stSidebar"] .sidebar-title {
    color: #f8fafc;
    font-size: 1.15rem;
    font-weight: 700;
    margin: 0.25rem 0 0.2rem;
}

section[data-testid="stSidebar"] .sidebar-helper {
    color: #cbd5e1;
    font-size: 0.92rem;
    line-height: 1.45;
    margin-bottom: 0.8rem;
}

section[data-testid="stSidebar"] .sidebar-panel {
    background: rgba(15, 23, 42, 0.72);
    border: 1px solid rgba(148, 163, 184, 0.28);
    border-radius: 10px;
    margin-bottom: 0.85rem;
    padding: 0.95rem;
    overflow: hidden;
}

section[data-testid="stSidebar"] .sidebar-panel-title {
    color: #f8fafc;
    font-size: 1rem;
    font-weight: 700;
    margin-bottom: 0.75rem;
}

section[data-testid="stSidebar"] .sidebar-panel table {
    width: 100%;
    border-collapse: collapse;
    color: #e2e8f0;
    font-size: 0.86rem;
}

section[data-testid="stSidebar"] .sidebar-panel th,
section[data-testid="stSidebar"] .sidebar-panel td {
    border-bottom: 1px solid rgba(148, 163, 184, 0.18);
    padding: 0.38rem 0;
    text-align: left;
}

section[data-testid="stSidebar"] .sidebar-panel td:last-child,
section[data-testid="stSidebar"] .sidebar-panel th:last-child {
    text-align: right;
    color: #f8fafc;
}

section[data-testid="stSidebar"] .small-muted {
    color: #94a3b8;
    font-size: 0.85rem;
    line-height: 1.35;
    margin-top: 0.65rem;
}

/* General spacing adjustments */
div[data-testid="stBlock"] {
    margin-bottom: 1rem;
}
</style>
""", unsafe_allow_html=True)

# Application Headers
st.markdown("<div class='main-header'>Human-AI Programming Collaboration Auto-Marking System</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-header'>Behaviour-Based Auto-Marking System for AI-Assisted Programming Tasks</div>", unsafe_allow_html=True)

# Initialize Session States
if "survey_df" not in st.session_state:
    st.session_state.survey_df = None
if "results_df" not in st.session_state:
    st.session_state.results_df = None
if "column_mapping" not in st.session_state:
    st.session_state.column_mapping = None

# Sidebar Configuration panel
with st.sidebar:
    st.image("https://img.icons8.com/isometric/512/bot.png", width=70)
    st.markdown("<div class='sidebar-title'>Marking setup</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='sidebar-helper'>Final marks are calculated from code quality only.</div>",
        unsafe_allow_html=True
    )
    
    st.markdown("""
    <div class="sidebar-panel">
        <div class="sidebar-panel-title">Scoring rubric</div>
        <table>
            <tr><th>Section</th><th>Marks</th></tr>
            <tr><td>Task 1</td><td>50</td></tr>
            <tr><td>Task 2</td><td>50</td></tr>
        </table>
        <div class="small-muted">Each task is marked using code quality only.</div>
        <table>
            <tr><th>Code quality item</th><th>Marks</th></tr>
            <tr><td>Correctness</td><td>30</td></tr>
            <tr><td>Readability</td><td>10</td></tr>
            <tr><td>Maintainability</td><td>10</td></tr>
        </table>
    </div>
    <div class="sidebar-panel">
        <div class="sidebar-panel-title">Execution settings</div>
        <table>
            <tr><td>Language</td><td>Python 3.x</td></tr>
            <tr><td>Timeout</td><td>2 seconds</td></tr>
            <tr><td>Execution</td><td>Local subprocess</td></tr>
            <tr><td>Test input</td><td>Standard input</td></tr>
        </table>
    </div>
    """, unsafe_allow_html=True)

    # Helper button to generate sample responses
    st.markdown("---")
    st.markdown("### Test data")
    st.caption("Create a sample spreadsheet if you want to try the workflow before uploading real responses.")
    if st.button("Generate Sample Excel File"):
        try:
            from generate_sample_data import generate_responses_file
            generate_responses_file("sample_student_responses.xlsx")
            st.success("Generated 'sample_student_responses.xlsx' in workspace root!")
        except Exception as e:
            st.error(f"Error generating sample: {str(e)}")

# Tabs Layout
tab_upload, tab_marking, tab_inspector, tab_export = st.tabs([
    "📥 Upload & Preview",
    "📊 Marking & Analytics",
    "🕵️ Student Inspector",
    "💾 Export Reports"
])

# TAB 1: UPLOAD & PREVIEW
with tab_upload:
    st.subheader("Upload Survey Spreadsheet")
    st.markdown(
        "Upload the Google Forms response Excel spreadsheet (`.xlsx`). "
        "The system will automatically recognize the columns using keyword mapping patterns."
    )
    
    uploaded_file = st.file_uploader(
        "Choose Google Form XLSX Results", 
        type=["xlsx"],
        key="survey_uploader"
    )
    
    if uploaded_file:
        try:
            df, mapping = read_survey_results(uploaded_file)
            st.session_state.survey_df = df
            st.session_state.column_mapping = mapping
            
            st.success("File uploaded successfully and column mapping generated!")
            
            # Show Column Mapping summary
            with st.expander("🔍 Column Mapping Details (Fuzzy Matches)"):
                map_df = pd.DataFrame([
                    {"Internal Parameter": key, "Mapped Excel Header": val}
                    for val, key in mapping.items()
                ])
                st.dataframe(map_df, use_container_width=True)
                
            # Preview raw data
            st.subheader("Raw Survey Responses Preview")
            st.dataframe(st.session_state.survey_df, use_container_width=True)
            
            st.markdown("---")
            col_btn, _ = st.columns([1, 4])
            with col_btn:
                if st.button("Execute Auto-Marking System", type="primary"):
                    progress_bar = st.progress(0.0)
                    progress_text = st.empty()
                    
                    def update_progress(current, total, msg):
                        progress_bar.progress(float(current + 1) / total)
                        progress_text.text(f"{msg} ({current + 1}/{total})")
                        
                    with st.spinner("Resolving Google Drive code submissions..."):
                        try:
                            from excel_reader import resolve_gdrive_links
                            resolved_df = resolve_gdrive_links(st.session_state.survey_df, progress_callback=update_progress)
                            progress_bar.empty()
                            progress_text.empty()
                        except Exception as e:
                            st.warning(f"Warning during Drive download: {e}. Some files may not have downloaded.")
                            resolved_df = st.session_state.survey_df
                            
                    with st.spinner("Processing submissions... Running automated test cases and analyzing code structure."):
                        try:
                            results = mark_all_students(resolved_df)
                            st.session_state.results_df = results
                            st.success("Marking complete! View results in the next tabs.")
                        except Exception as e:
                            st.error(f"Execution Error: {str(e)}")
                            
        except Exception as e:
            st.error(f"Error reading file: {str(e)}")
    else:
        st.info("Please upload an Excel file to begin.")

# TAB 2: MARKING & ANALYTICS
with tab_marking:
    if st.session_state.results_df is not None:
        rdf = st.session_state.results_df
        
        # Class Analytics KPI summary
        num_students = len(rdf)
        class_avg = rdf["Final Mark"].mean()
        high_pct = (rdf["Collaboration Level"] == "High").sum() / num_students * 100
        
        kpi_col1, kpi_col2, kpi_col3 = st.columns(3)
        with kpi_col1:
            st.markdown(f"""
            <div class='metric-container'>
                <div class='metric-label'>Total Graded Students</div>
                <div class='metric-value'>{num_students}</div>
            </div>
            """, unsafe_allow_html=True)
        with kpi_col2:
            st.markdown(f"""
            <div class='metric-container'>
                <div class='metric-label'>Class Average Mark</div>
                <div class='metric-value'>{class_avg:.2f} / 100</div>
            </div>
            """, unsafe_allow_html=True)
        with kpi_col3:
            st.markdown(f"""
            <div class='metric-container'>
                <div class='metric-label'>High Collaboration Rate</div>
                <div class='metric-value'>{high_pct:.1f}%</div>
            </div>
            """, unsafe_allow_html=True)
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Results Table
        st.subheader("Graded Results Table")
        
        # Filter details from table presentation
        display_cols = [
            "Student Name", "Student ID", 
            "T1 Total Mark (50)", "T2 Total Mark (50)", 
            "Final Mark", 
            "Collaboration Level"
        ]
        st.dataframe(rdf[display_cols], use_container_width=True)
        
        # Class distribution charts
        st.subheader("Analytics & Distributions")
        chart_col1, chart_col2 = st.columns(2)
        
        with chart_col1:
            st.write("**Collaboration Level Distribution**")
            collab_counts = rdf["Collaboration Level"].value_counts().reindex(["High", "Medium", "Low"], fill_value=0)
            st.bar_chart(collab_counts)
            
        with chart_col2:
            st.write("**Final Marks Range Chart**")
            marks_series = pd.cut(
                rdf["Final Mark"], 
                bins=[0, 50, 80, 100], 
                labels=["Fail (<50)", "Medium (50-79)", "High (80-100)"]
            ).value_counts().reindex(["High (80-100)", "Medium (50-79)", "Fail (<50)"], fill_value=0)
            st.bar_chart(marks_series)
            
    else:
        st.info("Run the marking engine from the 'Upload & Preview' tab first.")

# TAB 3: STUDENT SUBMISSION INSPECTOR
with tab_inspector:
    if st.session_state.results_df is not None:
        rdf = st.session_state.results_df
        
        st.subheader("Select Student for Detailed Inspector")
        student_list = [f"{row['Student Name']} ({row['Student ID']})" for _, row in rdf.iterrows()]
        selected_student_str = st.selectbox("Choose student:", student_list)
        
        if selected_student_str:
            student_idx = student_list.index(selected_student_str)
            student_data = rdf.iloc[student_idx]
            
            # Show Student Header Info
            badge_html = ""
            lvl = student_data["Collaboration Level"]
            if lvl == "High":
                badge_html = f"<span class='badge-high'>{lvl} Collaboration</span>"
            elif lvl == "Medium":
                badge_html = f"<span class='badge-med'>{lvl} Collaboration</span>"
            else:
                badge_html = f"<span class='badge-low'>{lvl} Collaboration</span>"
                
            st.markdown(f"""
            ### {student_data['Student Name']} ({student_data['Student ID']}) &nbsp;&nbsp; {badge_html}
            **Role:** `{student_data['Role']}` | **Experience:** `{student_data['Experience']}` | **AI Tool:** `{student_data['AI Assistant Used']}` (AI before: `{student_data['AI Used Before']}`)
            
            **Final Grade:** `{student_data['Final Mark']} / 100` | 
            **Task 1 Score:** `{student_data['T1 Total Mark (50)']} / 50` | 
            **Task 2 Score:** `{student_data['T2 Total Mark (50)']} / 50`
            """, unsafe_allow_html=True)
            st.markdown("---")
            
            # Display detailed side-by-side tasks
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📘 Task 1: Debug Pygame Tic Tac Toe")
                st.write("**T1 Code Quality Scores:**")
                st.write(f"- **Correctness (Automated tests):** {student_data['T1 Correctness Mark (30)']} / 30")
                st.write(f"- **Readability (Style review):** {student_data['T1 Readability Mark (10)']} / 10")
                st.write(f"- **Maintainability (Structure review):** {student_data['T1 Maintainability Mark (10)']} / 10")
                st.write(f"- **Total Code Quality Mark:** **{student_data['T1 Code Quality Mark (50)']} / 50**")
                
                st.markdown("**Submitted Python Code:**")
                if student_data["T1 Code"]:
                    st.code(student_data["T1 Code"], language="python")
                else:
                    st.warning("No code submitted for Task 1.")
                    
                st.markdown("**Test Case Logs:**")
                # Format T1 test details into a neat table
                t1_tests = student_data["T1 Test Details"]
                t1_tests_df = pd.DataFrame(t1_tests)
                if not t1_tests_df.empty:
                    # Rename columns for student view
                    t1_tests_df = t1_tests_df.rename(columns={
                        "name": "Test Name",
                        "status": "Status",
                        "input": "Input (stdin)",
                        "expected": "Expected",
                        "output": "Actual Output",
                        "error": "Stderr/Error"
                    })
                    st.dataframe(t1_tests_df, use_container_width=True)
                else:
                    st.info("No test logs available.")
                    
            with col2:
                st.markdown("### 📙 Task 2: Custom Sequence Generator")
                st.write("**T2 Code Quality Scores:**")
                st.write(f"- **Correctness (Automated tests):** {student_data['T2 Correctness Mark (30)']} / 30")
                st.write(f"- **Readability (Style review):** {student_data['T2 Readability Mark (10)']} / 10")
                st.write(f"- **Maintainability (Structure review):** {student_data['T2 Maintainability Mark (10)']} / 10")
                st.write(f"- **Total Code Quality Mark:** **{student_data['T2 Code Quality Mark (50)']} / 50**")
                
                st.markdown("**Submitted Python Code:**")
                if student_data["T2 Code"]:
                    st.code(student_data["T2 Code"], language="python")
                else:
                    st.warning("No code submitted for Task 2.")
                    
                st.markdown("**Test Case Logs:**")
                # Format T2 test details into a neat table
                t2_tests = student_data["T2 Test Details"]
                t2_tests_df = pd.DataFrame(t2_tests)
                if not t2_tests_df.empty:
                    t2_tests_df = t2_tests_df.rename(columns={
                        "name": "Test Name",
                        "status": "Status",
                        "input": "Input (stdin)",
                        "expected": "Expected",
                        "output": "Actual Output",
                        "error": "Stderr/Error"
                    })
                    st.dataframe(t2_tests_df, use_container_width=True)
                else:
                    st.info("No test logs available.")
                    
    else:
        st.info("Run the marking engine from the 'Upload & Preview' tab first.")

# TAB 4: EXPORT REPORTS
with tab_export:
    if st.session_state.results_df is not None:
        st.subheader("Export Student Grading Report")
        st.markdown(
            "Compile and download the final grades spreadsheet. "
            "The generated Excel file includes styling, auto-adjusted columns, "
            "a KPI summary dashboard sheet, and a student marks record sheet."
        )
        
        try:
            output_file = generate_excel_report(st.session_state.results_df)
            
            with open(output_file, "rb") as f:
                st.download_button(
                    label="📥 Download Marked Results Spreadsheet",
                    data=f,
                    file_name="human_ai_collaboration_marked_results.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    type="primary"
                )
                
            st.success(f"Grading report generated successfully at `{output_file}`!")
            
        except Exception as e:
            st.error(f"Error compiling Excel report: {str(e)}")
    else:
        st.info("Run the marking engine from the 'Upload & Preview' tab first.")
