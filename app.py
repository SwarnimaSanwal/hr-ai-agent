import streamlit as st
from hr_agent import TalentScoutEngine

st.set_page_config(page_title="TalentScout AI Suite", page_icon="👔", layout="wide")

st.title("👔 TalentScout: Autonomous Technical HR Recruiter Suite")
st.caption("Enterprise Agentic Pipeline for Automated Resume Screening & Gap-Targeted Interview Generation")
st.write("---")

@st.cache_resource
def load_engine():
    return TalentScoutEngine()

try:
    engine = load_engine()
    
    # Setup Layout Split
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.subheader("🎯 Target Mandate (Job Specification)")
        jd_input = st.text_area(
            "Paste the complete Job Description (Requirements, Skills, Experience):",
            placeholder="e.g., Seeking a Python Backend Engineer with 2+ years experience in FastAPI, Docker, and PostgreSQL...",
            height=200
        )
        
        st.write("---")
        st.subheader("📄 Candidate Pipeline")
        uploaded_file = st.file_uploader("Upload Candidate Resume (PDF format strictly supported)", type=["pdf"])

    with col2:
        st.subheader("🤖 Agent Analytics Processing Node")
        
        if st.button("🚀 Execute Autonomous Screening Pipeline", type="primary"):
            if not jd_input.strip():
                st.warning("Action Required: Please provide a target Job Description to benchmark against.")
            elif not uploaded_file:
                st.warning("Action Required: Please upload a valid candidate resume PDF.")
            else:
                with st.spinner("🔄 Recruiter Agent parsing PDF, analyzing credentials, and generating core diagnostics..."):
                    # Step 1: Extract Text
                    resume_raw_text = engine.extract_text_from_pdf(uploaded_file)
                    
                    if "Error reading PDF" in resume_raw_text:
                        st.error(resume_raw_text)
                    else:
                        # Step 2: Run Agent Analysis
                        agent_diagnostic_report = engine.screen_resume_pipeline(jd_input, resume_raw_text)
                        
                        st.success("Analysis Complete! Outputting Executive HR Summary Dashboard:")
                        st.info(f"File Processed: {uploaded_file.name}")
                        st.markdown(agent_diagnostic_report)
                        
                        # Export Capability
                        st.write("---")
                        st.download_button(
                            label="📥 Export Evaluation Dossier",
                            data=agent_diagnostic_report,
                            file_name=f"TalentScout_Evaluation_{uploaded_file.name.split('.')[0]}.md",
                            mime="text/markdown"
                        )
except Exception as e:
    st.error(f"Critical System Failure during engine bootstrap: {e}")