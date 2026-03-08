# 🧠 Technical Skills Demonstrated

---

## 🤖 AI / Machine Learning

### Prompt Engineering
- Designed structured output prompts that reliably produce valid JSON
- Used scoring rubrics within prompts for consistent, reproducible evaluations
- Engineered system prompts with clear constraints and output schemas

### LLM Integration
- Integrated Azure OpenAI via LangChain for production-grade API management
- Configured low temperature (0.1) for deterministic structured responses
- Built robust JSON parsing with multiple fallback strategies

### NLP / Text Analysis
- Resume text extraction from PDF and DOCX formats
- Keyword matching and gap analysis between resume and job description
- Section detection and completeness scoring

---

## 💻 Software Engineering

### Architecture
- Modular design: parser, analyzer, prompts, scoring, UI are fully decoupled
- Config-driven: all settings in one file, secrets via environment variables
- Separation of concerns: UI knows nothing about LLM logic

### Python Best Practices
- Type hints on all function signatures
- Docstrings on all public methods
- Defensive parsing with validation and fallback defaults

### Data Visualization
- Plotly gauge charts for score display
- Radar charts for multi-dimensional section analysis
- Color-coded progress bars for quick visual scanning

### Error Handling & Robustness
- JSON parsing with regex fallback for malformed LLM output
- Input validation: minimum text length, file format checks
- Score clamping to prevent out-of-range values

---

## ☕ Java Equivalents (Interview Reference)

Since this project uses Python (LangChain + Streamlit), here's how each
component maps to Java for interviews:

| Python (This Project) | Java Equivalent |
|-----------------------|-----------------|
| LangChain | LangChain4j |
| Streamlit | Spring Boot + Thymeleaf / Vaadin |
| PyPDF2 | Apache PDFBox |
| python-docx | Apache POI |
| Plotly | Chart.js (frontend) or JFreeChart |
| Azure OpenAI SDK | Azure SDK for Java (azure-ai-openai) |
| python-dotenv | Spring Boot application.properties |
| JSON parsing | Jackson / Gson |

### Sample Java Architecture

\`\`\`
src/
├── controller/
│   └── ResumeController.java     // REST endpoints
├── service/
│   ├── ResumeParserService.java  // PDFBox + POI
│   ├── AnalyzerService.java      // LangChain4j + Azure
│   └── ScoringService.java       // JSON parsing + validation
├── model/
│   ├── AnalysisResult.java       // DTOs
│   └── JobMatchResult.java
├── prompt/
│   └── PromptTemplates.java      // Prompt constants
└── config/
    └── AzureConfig.java          // @Configuration bean
\`\`\`

---

## 📊 Skills Matrix

| Skill Area | Technologies | Level |
|------------|-------------|-------|
| Prompt Engineering | Structured JSON, Rubric Design | ⭐⭐⭐⭐⭐ |
| LLM Integration | Azure OpenAI, LangChain | ⭐⭐⭐⭐⭐ |
| Python | 3.11, Type Hints, OOP | ⭐⭐⭐⭐⭐ |
| Data Visualization | Plotly, Streamlit | ⭐⭐⭐⭐ |
| Document Processing | PyPDF2, python-docx | ⭐⭐⭐⭐ |
| Java (equivalent) | Spring Boot, LangChain4j | ⭐⭐⭐⭐ |
| Error Handling | Defensive Parsing, Fallbacks | ⭐⭐⭐⭐⭐ |
| DevOps | Git, .env, Deployment | ⭐⭐⭐⭐ |

---

## 🎯 Relevant Job Roles

- **GenAI Developer** — prompt engineering, LLM integration
- **AI/ML Engineer** — NLP, text analysis pipelines
- **Full-Stack Developer** — UI + backend + AI
- **Java Developer** — architecture translates directly to Spring Boot
- **Data Scientist** — text analysis, scoring algorithms
