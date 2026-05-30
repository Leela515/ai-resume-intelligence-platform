# Architecture

The platform uses a hybrid AI architecture:

1. n8n orchestrates the workflow.
2. FastAPI exposes the resume analysis API.
3. A rule-based engine extracts skills, calculates match score, and detects gaps.
4. Ollama runs a local LLM to generate career coach analysis.
5. n8n receives the structured response and can forward it to Google Sheets, email, or future frontend systems.