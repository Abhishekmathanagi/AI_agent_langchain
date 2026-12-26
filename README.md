# 🤖 Personal AI Search Agent | LangChain

An intelligent, tool-using AI assistant built with **LangChain** that helps users retrieve real-time information from the web and access current weather updates through natural language conversations.

Unlike a basic chatbot, this agent can dynamically decide which external tool to use based on the user's query and combine the retrieved information into a meaningful response.

## 🚀 Project Overview

The Personal AI Search Agent integrates an LLM with external tools to provide more useful, up-to-date answers.

It uses DuckDuckGo for web searches and a custom Weather API tool for retrieving current weather information.

The agent follows the **ReAct (Reasoning and Acting) approach**, allowing the LLM to select tools, execute actions, observe results, and generate a final response.

## ✨ Key Features

- 🔍 **Web Search:** Retrieves relevant information using DuckDuckGo.
- 🌤️ **Real-Time Weather:** Fetches current weather information using Weatherstack API.
- 🤖 **Intelligent Tool Selection:** Automatically chooses the appropriate tool based on user queries.
- 🔄 **Agentic Workflow:** Uses the ReAct pattern to perform tool calls and process observations.
- 💬 **Natural Language Interaction:** Accepts queries in conversational language.
- 🔗 **Multi-Tool Integration:** Combines multiple external tools within a single agent.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Agent development and orchestration |
| OpenAI GPT-4o-mini | Language model |
| DuckDuckGo Search | Web information retrieval |
| Weatherstack API | Current weather information |
| Requests | HTTP API communication |
| Python-dotenv | Environment variable management |

## ⚙️ Architecture

```text
             User Query
                  |
                  v
           LangChain Agent
                  |
                  v
             OpenAI LLM
                  |
          Tool Selection
                  |
          +-------+-------+
          |               |
          v               v
     DuckDuckGo       Weather Tool
       Search          (Weatherstack)
          |               |
          v               v
      Search Results   Weather Data
          |               |
          +-------+-------+
                  |
                  v
             Observation
                  |
                  v
             Agent Response
                  |
                  v
              User Output
```

## 💡 Example Use Cases

**1. General Web Search**

Query: "Who is the current CEO of Microsoft?"

The agent uses DuckDuckGo to retrieve relevant information.

**2. Weather Information**

Query: "What is the current weather in Hyderabad?"

The agent calls the Weatherstack API and retrieves current weather conditions.

**3. Multi-Step Query**

Query: "Find the capital of Madhya Pradesh and tell me its current weather."

The agent:
1. Searches for the capital using DuckDuckGo.
2. Extracts the city name.
3. Calls the Weatherstack API.
4. Combines the retrieved information into a response.

## 📁 Project Structure

```text
AI_agent/
│
├── agent/                  # Virtual environment
├── main.py                 # Agent initialization and execution
├── tools.py                # Custom and search tools
├── requriments.txt         # Project dependencies
├── .env                    # API keys and configuration
├── .gitignore              # Git ignored files
└── README.md               # Project documentation
```

## 🔧 Installation and Setup

**1. Clone the repository**

```bash
git clone <your-github-repository-url>
cd AI_agent
```

**2. Create and activate a virtual environment**

```bash
python -m venv agent
source agent/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requriments.txt
```

**4. Configure environment variables**

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
WEATHERSTACK_API_KEY=your_weatherstack_api_key
```

Never commit your actual `.env` file or API keys to GitHub.

**5. Run the agent**

```bash
python main.py
```

## 🔮 Future Improvements

- Integrate LangGraph for stateful agent workflows.
- Add conversational memory and persistent chat history.
- Integrate LangSmith for tracing, debugging and evaluation.
- Add more tools such as Wikipedia and news search.
- Build an interactive Streamlit interface.
- Improve error handling and API reliability.
- Deploy the agent as a web application.

## 🎯 Learning Outcomes

Through this project, I gained practical experience with:

- Building AI agents using LangChain.
- Understanding the ReAct agent architecture.
- Integrating external APIs as LangChain tools.
- Implementing intelligent tool selection and execution.
- Connecting LLMs with real-world data sources.

---

**Project:** Personal AI Search Agent  
**Category:** Agentic AI | LLM Applications | AI Engineering  
**Built with:** Python, LangChain and OpenAI
