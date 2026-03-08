# 📄 AI Resume Analyzer

An AI-powered resume analysis tool that provides **ATS scoring**, **improvement
suggestions**, and **job match analysis** using Azure OpenAI.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![LangChain](https://img.shields.io/badge/LangChain-0.3+-green)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red)

---

## 🎯 Features

| Feature | Description |
|---------|-------------|
| **ATS Score (0-100)** | Evaluates keyword density, formatting, section completeness |
| **Content Quality Score** | Assesses writing clarity, impact, and professionalism |
| **Section Breakdown** | Scores each resume section with radar chart visualization |
| **Improvement Suggestions** | Prioritized, actionable tips with before/after examples |
| **Job Match Score** | Compares resume against a pasted job description |
| **Missing Keywords** | Highlights skills the JD requires but resume lacks |
| **Visual Dashboard** | Plotly gauges, radar charts, and progress bars |
| **Export Report** | Download full analysis as Markdown |

---

## 🏗️ Architecture

\`\`\`
┌──────────────┐
│ Resume (PDF/ │
│ DOCX Upload) │
└──────┬───────┘
       │
       ▼
┌──────────────┐     ┌──────────────────┐
│ ResumeParser │────▶│    Analyzer       │
│ (PyPDF2/docx)│     │                  │
└──────────────┘     │ 1. ATS Analysis  │──▶ Azure OpenAI
                     │ 2. Job Match     │    (GPT-4o-mini)
┌──────────────┐     │                  │
│ Job Desc     │────▶│                  │
│ (text input) │     └────────┬─────────┘
└──────────────┘              │
                              ▼
                     ┌──────────────────┐
                     │  Streamlit UI    │
                     │ • Gauge charts   │
                     │ • Radar chart    │
                     │ • Suggestions    │
                     │ • Export report  │
                     └──────────────────┘
\`\`\`

---

## 🚀 Quick Start

### 1. Clone & install

\`\`\`bash
cd ai-resume-analyzer
python -m venv venv
source venv/bin/activate   # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
\`\`\`

### 2. Configure Azure OpenAI

\`\`\`bash
cp .env.example .env
# Edit .env with your Azure details
\`\`\`

### 3. Run

\`\`\`bash
streamlit run app.py
\`\`\`

Open **http://localhost:8501** in your browser.

---

## 📖 Usage

1. **Upload** your resume (PDF or DOCX) in the sidebar
2. **Optionally** paste a job description for match analysis
3. Click **Analyze Resume**
4. View scores, charts, and improvement suggestions
5. **Download** the full report as Markdown

---

## 📄 License

MIT — use freely for your portfolio, interviews, and projects.
