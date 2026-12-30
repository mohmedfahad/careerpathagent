# CareerPath Agent

CareerPath Agent is an AI-powered career guidance assistant designed to help users discover career paths that fit their skills, interests, education, and real-world constraints. It combines conversational AI, retrieval-augmented generation (RAG), live web-grounded market insights, and adaptive reasoning to provide personalized and explainable career recommendations.

This project supports the goal of SDG 8: Decent Work and Economic Growth by helping individuals make better-informed decisions about education, career transitions, and skill development.

## Preview

![CareerPath Agent Recommendation Report](docs/careerpath_demo.png)

*Streamlit UI rendered with sample output from [`example_chat_output.md`](example_chat_output.md).*

## Why this project?

Choosing a career path can be overwhelming. Students, graduates, and career switchers often struggle to answer questions like:

- What roles match my current strengths?
- Which careers align with my interests and goals?
- What skills do I need to become job-ready?
- How do market trends affect my options?

CareerPath Agent tackles these questions through an interactive chat experience that turns a simple conversation into a structured profile, then recommends realistic career paths with roadmaps.

## Core pillars

The system is designed around four AI-driven pillars:

1. Perception
   - Extracts structured information from natural-language conversation.
2. Reasoning
   - Compares user profile data with career knowledge and market signals.
3. Action
   - Generates actionable reports and learning roadmaps.
4. Adaptation
   - Re-evaluates recommendations when the user changes constraints or preferences.

## Features

- Personalized career matching based on user profile
- Skill and interest extraction from conversational input
- RAG-powered career knowledge retrieval
- Live web search for market and demand signals
- Ranked recommendations with strengths, trade-offs, and skill gaps
- Step-by-step career roadmap generation
- Adaptive recommendations when user feedback changes the plan
- Modern Streamlit-based UI for interactive use

## Tech stack

- Python
- Streamlit
- Google Gemini LLM
- ChromaDB for vector search
- Google Search-driven market grounding
- Python-dotenv for environment configuration

## Project structure

Top-level project files include:

- `app.py` — main Streamlit application and user interaction flow
- `config.py` — API keys, model settings, and system prompts
- `utils.py` — reusable helper functions
- `requirements.txt` — Python dependencies
- `example_chat_output.md` — sample output demonstrating the agent's workflow

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/mohmedfahad/careerpathagent.git
cd careerpathagent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # On macOS/Linux
# .venv\Scripts\activate    # On Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and add your Gemini API key:

```env
GEMINI_API_KEY="your_api_key_here"
```

### 5. Run the app

```bash
streamlit run app.py
```

The app will launch in your browser and guide you through a career discovery conversation.

## How it works

The agent follows a multi-stage workflow:

1. Conversation phase
   - Asks the user a few focused questions about interests, skills, education, goals, and constraints.
2. Perception phase
   - Extracts a structured profile from the conversation.
3. Retrieval phase
   - Searches a career knowledge base using relevant profile details.
4. Web-grounding phase
   - Fetches live market insights for each relevant career.
5. Reasoning phase
   - Ranks the best-fit career options with trade-offs and skill gaps.
6. Action phase
   - Produces a personalized recommendation report and roadmap.
7. Adaptation phase
   - Re-ranks options when the user provides new feedback or constraints.

## Example workflow

A user might say:

> "I am a recent graduate with Python experience and I enjoy solving data problems. I want a remote-friendly role with a low budget."

The system will:

- extract a structured career profile,
- query the relevant career knowledge base,
- compare options such as Data Analyst, BI Analyst, or Junior Data Scientist,
- produce a ranked report with skill gaps and a learning roadmap,
- adapt recommendations if the user changes preferences later.

For a sample interaction and output, see `example_chat_output.md`.

## Notes

- The system is best suited for interactive demos and personalized career guidance experiments.
- Suggestions are generated using AI reasoning and retrieval, so results should be treated as helpful guidance rather than guaranteed career outcomes.
- Ensure your Gemini API key is valid and has access to the required model before running the app.

## Contributing

Contributions are welcome. If you want to improve the model logic, expand the career knowledge base, or enhance the UI, feel free to open a pull request or suggest improvements.

