# Movie-Assistant_ai

# 🎬 CineMind AI – Movie Assistant (LangChain + Groq)

## Setup Commands

1. Create project folder  
mkdir MovieAssistantProject  

2. Enter folder  
cd MovieAssistantProject  

3. Create virtual environment  
python -m venv venv  

4. Activate environment (Windows)  
venv\Scripts\activate  

5. Install dependencies  
pip install langchain langchain-groq streamlit OR TRY  THIS IF NOT WORKING ---> MAIN SUGGESTED
python -m pip install --upgrade pip
pip install langchain langchain-groq langchain-community langchain-text-splitters pypdf
pip install streamlit

6. Run the application  
streamlit run app.py  

## Flow
User Input → Prompt Template → Groq LLM → AI Movie Recommendation Output
