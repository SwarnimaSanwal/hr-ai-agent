import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pypdf import PdfReader

load_dotenv()

class TalentScoutEngine:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("CRITICAL: GEMINI_API_KEY missing in environment configs.")
        self.client = genai.Client(api_key=api_key)
        self.model_name = "gemini-2.5-flash"

    def extract_text_from_pdf(self, pdf_file) -> str:
        """Helper tool to parse uploaded candidate PDF resumes."""
        try:
            reader = PdfReader(pdf_file)
            extracted_text = ""
            for page in reader.pages:
                extracted_text += page.extract_text() + "\n"
            return extracted_text
        except Exception as e:
            return f"Error reading PDF artifact: {str(e)}"

    def screen_resume_pipeline(self, job_description: str, resume_text: str) -> str:
        """Executes autonomous multi-criteria analysis and scoring on the candidate profile."""
        config = types.GenerateContentConfig(
            temperature=0.2, # Strict deterministic evaluation
            system_instruction=(
                "You are an Elite Technical HR Recruitment Agent. Your function is to critically evaluate "
                "the candidate resume text against the provided Job Description (JD). Create a comprehensive review containing:\n"
                "1. MATCH PERCENTAGE (0-100% Score)\n"
                "2. CORE STRENGTHS (Skills matching the JD)\n"
                "3. EXPERIENCE CRITIQUE & SKILL GAPS (Crucial missing technologies or experience mismatches)\n"
                "4. 5 CUSTOM INTERVIEW QUESTIONS (Strictly targeted at validating the identified skill gaps or architectural claims)."
            )
        )
        
        prompt = f"""
        Execute full screening evaluation for the profile below:
        
        [JOB DESCRIPTION REQUIREMENT]
        {job_description}
        
        [CANDIDATE RESUME PROFILE]
        {resume_text}
        """
        
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=config
            )
            return response.text
        except Exception as e:
            return f"Agent Execution Framework Failed: {str(e)}"