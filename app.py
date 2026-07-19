"""
CareerPath Agent — Main Streamlit Application
An Agentic AI Career Guidance System demonstrating all 4 pillars:
Perception → Reasoning → Action → Adaptation
"""

import streamlit as st
import json
import google.generativeai as genai
from config import GEMINI_API_KEY, GEMINI_MODEL, CONVERSATION_SYSTEM_PROMPT
from agents.perception import extract_profile, get_profile_summary
from agents.reasoning import reason_career_paths, format_reasoning_display, format_career_report
from agents.action import generate_report
from agents.adaptation import adapt_recommendations, format_comparison, format_revised_report
from rag.vector_store import init_vector_store, query_careers
from tools.web_search import search_career_market

# ══════════════════════════════════════════════════════════════
# Page Configuration
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="CareerPath Agent — AI Career Guidance",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ══════════════════════════════════════════════════════════════
# Custom CSS for Premium Look
# ══════════════════════════════════════════════════════════════
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');
    
    * { font-family: 'Outfit', sans-serif; }
    
    /* Main background */
    .stApp {
        background: radial-gradient(circle at 15% 50%, rgba(20, 16, 52, 1), rgba(15, 12, 41, 1) 40%, rgba(10, 8, 25, 1) 100%);
        color: #f0f0f5;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background: rgba(15, 12, 41, 0.7) !important;
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255,255,255,0.05);
    }
    
    /* Chat message styling */
    .stChatMessage {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.04);
        border-radius: 16px;
        padding: 1rem;
        backdrop-filter: blur(16px);
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
        transition: transform 0.2s ease, border 0.2s ease;
    }
    
    .stChatMessage:hover {
        border: 1px solid rgba(102, 126, 234, 0.3);
        transform: translateY(-1px);
    }
    
    /* Headers */
    h1, h2, h3 {
        background: linear-gradient(90deg, #89f7fe 0%, #66a6ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        letter-spacing: -0.5px;
    }
    
    /* Metric cards */
    div[data-testid="stMetric"] {
        background: rgba(102, 126, 234, 0.05);
        border: 1px solid rgba(102, 126, 234, 0.15);
        border-radius: 16px;
        padding: 1rem;
        box-shadow: inset 0 0 20px rgba(102, 126, 234, 0.05);
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: rgba(255,255,255,0.03);
        border-radius: 8px;
        border: 1px solid rgba(255,255,255,0.05);
    }
    
    /* Status indicators */
    .agent-status {
        display: inline-block;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 8px;
        border: 1px solid transparent;
    }
    .status-active { 
        background: rgba(102, 187, 106, 0.15); 
        color: #81c784; 
        border: 1px solid rgba(102, 187, 106, 0.3);
        box-shadow: 0 0 10px rgba(102, 187, 106, 0.2);
    }
    .status-complete { 
        background: rgba(66, 165, 245, 0.1); 
        color: #64b5f6; 
        border: 1px solid rgba(66, 165, 245, 0.2);
    }
    .status-waiting { 
        background: rgba(255, 202, 40, 0.05); 
        color: #ffca28; 
        border: 1px solid rgba(255, 202, 40, 0.1);
        opacity: 0.6;
    }
    
    /* Gradient divider */
    .gradient-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(137, 247, 254, 0.5), rgba(102, 166, 255, 0.5), transparent);
        margin: 1.5rem 0;
        border: none;
    }
    
    /* Phase badge */
    .phase-badge {
        display: inline-block;
        padding: 8px 18px;
        border-radius: 24px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-bottom: 1.5rem;
        border: 1px solid;
    }
    .phase-conversation { background: rgba(137, 247, 254, 0.1); color: #89f7fe; border-color: rgba(137, 247, 254, 0.3); }
    .phase-analyzing { background: rgba(255, 202, 40, 0.1); color: #ffca28; border-color: rgba(255, 202, 40, 0.3); }
    .phase-complete { background: rgba(102, 187, 106, 0.1); color: #81c784; border-color: rgba(102, 187, 106, 0.3); }
    .phase-adapting { background: rgba(186, 104, 200, 0.1); color: #ba68c8; border-color: rgba(186, 104, 200, 0.3); }
    
    /* Smooth animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(15px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .stChatMessage { animation: fadeIn 0.4s cubic-bezier(0.16, 1, 0.3, 1); }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.6rem 2rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
        text-shadow: 0 1px 2px rgba(0,0,0,0.2);
    }
    .stButton > button:hover {
        transform: translateY(-2px) scale(1.02);
        box-shadow: 0 8px 20px rgba(79, 172, 254, 0.4);
    }
    .stButton > button:active {
        transform: translateY(0) scale(0.98);
    }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# Initialize Session State
# ══════════════════════════════════════════════════════════════
def init_session_state():
    """Initialize all session state variables."""
    defaults = {
        "messages": [],                    # Chat history
        "phase": "conversation",           # conversation → analyzing → report → adaptation
        "profile": None,                   # Extracted user profile
        "reasoning": None,                 # Reasoning output
        "original_reasoning": None,        # Stored for comparison
        "report": None,                    # Generated report
        "vector_store": None,              # ChromaDB collection
        "rag_results": None,               # Cached RAG results
        "market_data": None,               # Cached market data
        "adaptation_count": 0,             # Number of adaptations
        "profile_confirmed": False,        # User confirmed profile
        "messages_since_check": 0,         # Counter for profile check
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


init_session_state()


# ══════════════════════════════════════════════════════════════
# Initialize Services
# ══════════════════════════════════════════════════════════════
@st.cache_resource
def setup_services():
    """Initialize Gemini and vector store (cached across reruns)."""
    genai.configure(api_key=GEMINI_API_KEY)
    collection = init_vector_store()
    return collection


# ══════════════════════════════════════════════════════════════
# Sidebar
# ══════════════════════════════════════════════════════════════
def render_sidebar():
    """Render the sidebar with agent info and controls."""
    with st.sidebar:
        st.markdown("# 🎯 CareerPath Agent")
        st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
        
        st.markdown("### AI Career Guidance System")
        st.markdown(
            "Personalized, explainable, and adaptive career guidance "
            "powered by Agentic AI."
        )
        
        st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
        
        # Agent pillars status
        st.markdown("### 🤖 Agent Status")
        
        phase = st.session_state.phase
        
        pillars = [
            ("👁️ Perception", "conversation" in phase or phase == "analyzing"),
            ("🧠 Reasoning", phase in ["analyzing", "report", "adaptation"]),
            ("⚡ Action", phase in ["report", "adaptation"]),
            ("🔄 Adaptation", phase == "adaptation"),
        ]
        
        for name, active in pillars:
            if active and phase != "conversation":
                st.markdown(f'<span class="agent-status status-complete">{name} ✓</span>', unsafe_allow_html=True)
            elif active:
                st.markdown(f'<span class="agent-status status-active">{name} Active</span>', unsafe_allow_html=True)
            else:
                st.markdown(f'<span class="agent-status status-waiting">{name} Waiting</span>', unsafe_allow_html=True)
        
        # SDG badge
        st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
        st.markdown("### 🌍 SDG 8")
        st.markdown("*Decent Work & Economic Growth*")
        
        st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
        
        # Reset button
        if st.button("🔄 Start New Session", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()


# ══════════════════════════════════════════════════════════════
# Chat Conversation (using Gemini)
# ══════════════════════════════════════════════════════════════
def get_chat_response(user_message: str) -> str:
    """Get a conversational response from Gemini."""
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel(
        GEMINI_MODEL,
        system_instruction=CONVERSATION_SYSTEM_PROMPT
    )
    
    # Build conversation history for context
    history = []
    for msg in st.session_state.messages:
        role = "user" if msg["role"] == "user" else "model"
        history.append({"role": role, "parts": [msg["content"]]})
    
    chat = model.start_chat(history=history)
    response = chat.send_message(user_message)
    
    return response.text


# ══════════════════════════════════════════════════════════════
# Pipeline: Profile → Reasoning → Report
# ══════════════════════════════════════════════════════════════
def run_analysis_pipeline(collection):
    """Run the full analysis pipeline: perception → reasoning → action."""
    
    # ── PERCEPTION ──
    with st.status("👁️ **Perception** — Extracting your profile...", expanded=True) as status:
        st.write("Analyzing our conversation to build your profile...")
        profile = extract_profile(st.session_state.messages)
        st.session_state.profile = profile
        
        profile_summary = get_profile_summary(profile)
        st.markdown(profile_summary)
        status.update(label="👁️ **Perception** — Profile extracted ✓", state="complete")
    
    # ── RAG RETRIEVAL ──
    with st.status("📚 **Knowledge Base** — Finding relevant careers...", expanded=True) as status:
        # Build query from profile
        query_parts = []
        if profile.get("skills"):
            query_parts.append(f"Skills: {', '.join(profile['skills'])}")
        if profile.get("interests"):
            query_parts.append(f"Interests: {', '.join(profile['interests'])}")
        if profile.get("goals"):
            query_parts.append(f"Goals: {', '.join(profile['goals'])}")
        if profile.get("education"):
            query_parts.append(f"Education: {profile['education']}")
        
        query_text = ". ".join(query_parts) if query_parts else "career guidance"
        
        rag_results = query_careers(collection, query_text)
        st.session_state.rag_results = rag_results
        
        st.write(f"Found **{len(rag_results)}** relevant career paths from knowledge base")
        for r in rag_results:
            st.write(f"- 📌 {r['metadata'].get('name', 'Unknown')} (relevance: {r.get('relevance_score', 0):.2f})")
        status.update(label="📚 **Knowledge Base** — Careers retrieved ✓", state="complete")
    
    # ── WEB SEARCH ──
    with st.status("🌐 **Web Search** — Fetching live market data...", expanded=True) as status:
        career_names = [r["metadata"].get("name", "") for r in rag_results[:5]]
        market_data = search_career_market(career_names)
        st.session_state.market_data = market_data
        
        st.write("Retrieved current job market insights")
        st.text(market_data[:500] + "..." if len(market_data) > 500 else market_data)
        status.update(label="🌐 **Web Search** — Market data retrieved ✓", state="complete")
    
    # ── REASONING ──
    with st.status("🧠 **Reasoning** — Analyzing career paths...", expanded=True) as status:
        st.write("Performing chain-of-thought analysis...")
        reasoning = reason_career_paths(profile, rag_results, market_data)
        st.session_state.reasoning = reasoning
        st.session_state.original_reasoning = reasoning  # Store for comparison
        
        reasoning_display = format_reasoning_display(reasoning)
        st.markdown(reasoning_display)
        status.update(label="🧠 **Reasoning** — Analysis complete ✓", state="complete")
    
    # ── ACTION ──
    with st.status("⚡ **Action** — Generating your career report...", expanded=True) as status:
        profile_summary = get_profile_summary(profile)
        reasoning_display = format_reasoning_display(reasoning)
        career_report = format_career_report(reasoning)
        
        report = generate_report(profile_summary, reasoning_display, career_report)
        st.session_state.report = report
        
        status.update(label="⚡ **Action** — Report generated ✓", state="complete")
    
    return report


def run_adaptation(user_feedback: str, collection):
    """Run the adaptation pipeline with user feedback."""
    
    with st.status("🔄 **Adaptation** — Revising recommendations...", expanded=True) as status:
        st.write("Analyzing your feedback and updating recommendations...")
        
        # Re-query RAG with updated context
        feedback_query = f"{json.dumps(st.session_state.profile)}. New constraint: {user_feedback}"
        rag_results = query_careers(collection, feedback_query)
        
        revised = adapt_recommendations(
            original_profile=st.session_state.profile,
            original_reasoning=st.session_state.original_reasoning,
            user_feedback=user_feedback,
            rag_results=rag_results,
            market_data=st.session_state.market_data or ""
        )
        
        status.update(label="🔄 **Adaptation** — Revision complete ✓", state="complete")
    
    # Format comparison
    comparison = format_comparison(st.session_state.original_reasoning, revised)
    revised_report = format_revised_report(revised)
    
    # Update state
    st.session_state.reasoning = revised
    st.session_state.adaptation_count += 1
    
    return comparison, revised_report


# ══════════════════════════════════════════════════════════════
# Main Application
# ══════════════════════════════════════════════════════════════
def main():
    """Main application entry point."""
    
    # Initialize vector store
    try:
        collection = setup_services()
    except Exception as e:
        st.error(f"⚠️ Failed to initialize services: {e}")
        st.info("Please check your API key in the .env file and try again.")
        return
    
    # Render sidebar
    render_sidebar()
    
    # ── Header ──
    st.markdown("# 🎯 CareerPath Agent")
    st.markdown("*Your AI-powered career guidance counselor — personalized, explainable, and adaptive*")
    st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
    
    # ── Phase indicator ──
    phase = st.session_state.phase
    phase_labels = {
        "conversation": ("💬 Conversation Phase — Tell me about yourself!", "phase-conversation"),
        "analyzing": ("🔬 Analysis Phase — Processing your profile...", "phase-analyzing"),
        "report": ("📊 Report Ready — Review your career recommendations", "phase-complete"),
        "adaptation": ("🔄 Adaptation Phase — Revising based on your feedback", "phase-adapting"),
    }
    label, css_class = phase_labels.get(phase, ("", ""))
    st.markdown(f'<span class="phase-badge {css_class}">{label}</span>', unsafe_allow_html=True)
    
    # ── Display chat history ──
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"], avatar="🧑‍💻" if msg["role"] == "user" else "🎯"):
            st.markdown(msg["content"])
    
    # ── Initial greeting ──
    if not st.session_state.messages:
        greeting = (
            "Hey there! 👋 I'm **CareerPath Agent**, your AI career counselor.\n\n"
            "I'm here to help you discover career paths that truly fit *you* — "
            "your skills, interests, and real-world constraints.\n\n"
            "Let's start! **What's your current situation?** Are you a student, "
            "a recent graduate, or looking to switch careers?"
        )
        st.session_state.messages.append({"role": "assistant", "content": greeting})
        with st.chat_message("assistant", avatar="🎯"):
            st.markdown(greeting)
    
    # ── Chat input ──
    if user_input := st.chat_input("Type your message here..."):
        # Display user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user", avatar="🧑‍💻"):
            st.markdown(user_input)
        
        # ── CONVERSATION PHASE ──
        if phase == "conversation":
            st.session_state.messages_since_check += 1
            
            # Get conversational response
            with st.chat_message("assistant", avatar="🎯"):
                with st.spinner("Thinking..."):
                    response = get_chat_response(user_input)
                
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            
            # Check if profile is ready (after 3+ user messages)
            if st.session_state.messages_since_check >= 3 and "[PROFILE_READY]" in response:
                st.session_state.phase = "analyzing"
                st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
                
                with st.chat_message("assistant", avatar="🎯"):
                    st.markdown("🚀 **Great! I have enough information. Let me analyze your profile and find the best career paths for you...**")
                    st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
                    
                    # Run the full pipeline
                    report = run_analysis_pipeline(collection)
                    
                    st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
                    st.markdown(report)
                    
                    st.session_state.messages.append({"role": "assistant", "content": report})
                    st.session_state.phase = "report"
                
                st.rerun()
            
            # Force profile extraction after 6 user messages
            elif st.session_state.messages_since_check >= 6:
                # Check if we have enough info
                with st.spinner("Checking if I have enough info..."):
                    profile = extract_profile(st.session_state.messages)
                
                if profile.get("profile_complete", False):
                    st.session_state.phase = "analyzing"
                    
                    with st.chat_message("assistant", avatar="🎯"):
                        st.markdown("🚀 **I think I have a good picture now! Let me analyze your profile and find the best career paths...**")
                        
                        report = run_analysis_pipeline(collection)
                        
                        st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
                        st.markdown(report)
                        
                        st.session_state.messages.append({"role": "assistant", "content": report})
                        st.session_state.phase = "report"
                    
                    st.rerun()
        
        # ── REPORT / ADAPTATION PHASE ──
        elif phase in ["report", "adaptation"]:
            with st.chat_message("assistant", avatar="🎯"):
                with st.spinner("🔄 Adapting recommendations based on your feedback..."):
                    comparison, revised_report = run_adaptation(user_input, collection)
                
                st.markdown(comparison)
                st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
                st.markdown(revised_report)
                
                full_response = f"{comparison}\n\n---\n\n{revised_report}"
                full_response += "\n\n> 💡 **Want to refine further?** Share more constraints or preferences, and I'll adapt again!"
                st.session_state.messages.append({"role": "assistant", "content": full_response})
                st.session_state.phase = "adaptation"
            
            st.rerun()


if __name__ == "__main__":
    main()
