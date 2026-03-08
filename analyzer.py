"""
Core Resume Analyzer — orchestrates LLM calls for ATS scoring,
improvement suggestions, and job match analysis.
"""

import json
from langchain_openai import AzureChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from scoring import parse_json_response, validate_analysis, validate_job_match
from prompts import ATS_ANALYSIS_PROMPT, JOB_MATCH_PROMPT
from config import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_DEPLOYMENT_NAME,
    AZURE_API_VERSION,
    LLM_TEMPERATURE,
)


class ResumeAnalyzer:
    """AI-powered resume analysis engine."""

    def __init__(self):
        self.llm = AzureChatOpenAI(
            azure_endpoint=AZURE_OPENAI_ENDPOINT,
            azure_deployment=AZURE_DEPLOYMENT_NAME,
            api_key=AZURE_OPENAI_API_KEY,
            api_version=AZURE_API_VERSION,
            temperature=LLM_TEMPERATURE,
        )

    def _call_llm(self, system_prompt: str, user_content: str) -> str:
        """Send a message to Azure OpenAI and return the response text."""
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_content),
        ]
        response = self.llm.invoke(messages)
        return response.content

    def analyze_resume(self, resume_text: str) -> dict:
        """
        Run ATS analysis on resume text.

        Returns:
            {
                "ats_score": int,
                "quality_score": int,
                "sections": {"Contact Info": int, ...},
                "improvements": [{"title": str, "description": str,
                                   "priority": str, "example": str}]
            }
        """
        raw = self._call_llm(ATS_ANALYSIS_PROMPT, resume_text)
        parsed = parse_json_response(raw)
        return validate_analysis(parsed)

    def match_job(self, resume_text: str, job_description: str) -> dict:
        """
        Compare resume against a job description.

        Returns:
            {
                "score": int,
                "matching_skills": [str],
                "missing_keywords": [str],
                "suggestions": [str]
            }
        """
        combined = (
            f"=== RESUME ===\n{resume_text}\n\n"
            f"=== JOB DESCRIPTION ===\n{job_description}"
        )
        raw = self._call_llm(JOB_MATCH_PROMPT, combined)
        parsed = parse_json_response(raw)
        return validate_job_match(parsed)

    def full_analysis(self, resume_text: str, job_description: str = None) -> dict:
        """Run full analysis: ATS + optional job match."""
        result = self.analyze_resume(resume_text)

        if job_description:
            job_match = self.match_job(resume_text, job_description)
            result["job_match"] = job_match

        return result
