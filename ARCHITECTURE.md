# 🏗️ Architecture Deep-Dive

---

## System Flow

\`\`\`
User uploads resume (PDF/DOCX)
         │
         ▼
┌─────────────────────┐
│   ResumeParser      │
│   • PDF → PyPDF2    │
│   • DOCX → python-  │
│     docx            │
│   Output: raw text  │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────────────────────────┐
│              Analyzer                    │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │ Step 1: ATS Analysis            │    │
│  │ • Send resume + ATS_PROMPT      │───▶│ Azure OpenAI
│  │ • Parse JSON response           │    │ (GPT-4o-mini)
│  │ • Validate & normalize scores   │    │
│  └─────────────────────────────────┘    │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │ Step 2: Job Match (optional)    │    │
│  │ • Send resume + JD + MATCH_     │───▶│ Azure OpenAI
│  │   PROMPT                        │    │
│  │ • Parse JSON response           │    │
│  │ • Extract skills & gaps         │    │
│  └─────────────────────────────────┘    │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│           Streamlit UI                   │
│  • Plotly gauge charts (ATS, Quality)   │
│  • Radar chart (section breakdown)      │
│  • Expandable improvement cards         │
│  • Matching/missing skills columns      │
│  • Markdown report export               │
└─────────────────────────────────────────┘
\`\`\`

---

## Key Design Decisions

### 1. Structured JSON Output from LLM

**Decision:** Prompt the LLM to return raw JSON, then parse with fallbacks.

**Why not LangChain output parsers?** They add complexity and can fail silently.
Our approach is simpler: clear prompt instructions + regex extraction + validation.
Three-layer parsing: direct JSON.loads → regex extraction → empty fallback.

### 2. Separate ATS and Job Match Calls

**Decision:** Two separate LLM calls instead of one combined call.

**Why:** Each task has a focused prompt producing cleaner output.
Combined prompts tend to produce inconsistent JSON when the output is large.
This also lets us run ATS analysis without a job description.

### 3. Score Validation & Clamping

**Decision:** All scores are clamped to 0-100 with type checking.

**Why:** LLMs occasionally return scores like 105, -3, or "85/100".
The clamp function handles all edge cases silently so the UI never breaks.

### 4. Prompt Engineering Strategy

**Decision:** Detailed scoring rubrics embedded in prompts.

**Why:** Without rubrics, the LLM gives inconsistent scores across runs.
By specifying exact weightings (e.g., "Keyword optimization 25%"),
we get reproducible, explainable scores that we can defend in interviews.

### 5. Plotly Over Streamlit Native Charts

**Decision:** Plotly for all visualizations.

**Why:** Streamlit's built-in charts can't do gauges or radar charts.
Plotly gives us professional-grade, interactive visualizations with
dark theme support and responsive sizing.

---

## Error Handling Matrix

| Scenario | Handling |
|----------|---------|
| Empty PDF | Check text length > 50 chars, show error |
| Corrupt DOCX | python-docx raises exception, caught in UI |
| Malformed JSON from LLM | Regex fallback extracts JSON object |
| Scores out of range | clamp() normalizes to 0-100 |
| Missing sections in response | Default scores (0) applied |
| No job description | Job match step is skipped entirely |
| Azure API timeout | Streamlit shows error, user can retry |
| Missing .env config | EnvironmentError raised at startup |

---

## Cost Analysis

| Operation | Tokens | Cost (GPT-4o-mini) |
|-----------|--------|---------------------|
| ATS Analysis | ~2000 in + ~800 out | ~$0.001 |
| Job Match | ~3000 in + ~500 out | ~$0.001 |
| Full Analysis | ~5000 in + ~1300 out | ~$0.002 |

At $0.002 per analysis, you could run **500 analyses for $1**.

---

## Security

- API keys in .env, never committed to git
- No resume data stored on disk — processed in memory only
- No external calls except Azure OpenAI
- Session state cleared on browser refresh
