# CareerPath Agent 🎯

An Agentic AI Career Guidance System built by Team Pentaforce that demonstrates 4 core AI pillars: Perception, Reasoning, Action, and Adaptation. 

This project aligns with **SDG 8** (Decent Work & Economic Growth) by providing personalized, live-grounded career roadmaps.

## 🚀 Features
- **Perception:** Extracts a structured profile from natural conversation.
- **Reasoning:** Uses Chain-of-Thought and RAG to rank careers based on multi-variable alignment.
- **Action:** Generates actionable, phased learning roadmaps.
- **Adaptation:** Re-evaluates in real-time when new constraints are introduced.

## 🛠️ Tech Stack
- **Python** & **Streamlit** (UI)
- **Google Gemini 1.5 Flash/Pro** (LLM)
- **ChromaDB** (Vector Database for RAG)
- **Google Search** (Live Market Grounding)

## 💻 How to Run Locally
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file in the root directory and add your Gemini API Key:
   ```env
   GEMINI_API_KEY="your_api_key_here"
   ```
4. Run the application: `streamlit run app.py`
