# Tool-Calling Agent with LangGraph

An intelligent AI agent built with LangGraph that combines Google's Gemini LLM with web search capabilities through Tavily. The agent can autonomously decide when to use web search tools to answer queries requiring current information.

## Features

- 🤖 **Powered by Google Gemini 1.5 Flash** - Fast and efficient language model
- 🔍 **Web Search Integration** - Uses Tavily for advanced web searches
- 🔄 **Autonomous Tool Calling** - Agent decides when to use tools
- 📊 **State Management** - Built with LangGraph for reliable workflow orchestration

## Architecture

The agent uses a graph-based workflow with three main components:

1. **LLM Node** - Processes queries and decides whether to use tools
2. **Tools Node** - Executes web searches when needed
3. **Conditional Routing** - Automatically routes between nodes based on context

## Prerequisites

- Python 3.12+
- Google API Key (Gemini)
- Tavily API Key

## Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd tool-agent
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your API keys:
   - Get Google API key: [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Get Tavily API key: [Tavily](https://tavily.com)

## Usage

Run the agent:

```bash
python main.py
```

### Example Queries

```
Ask your query... What is the current weather in New York?
Ask your query... What are the latest developments in AI?
Ask your query... Who won the latest cricket match?
```

The agent will automatically use web search when needed for current information.

## How It Works

1. User inputs a query
2. LLM analyzes the query and decides if web search is needed
3. If needed, agent calls Tavily search tool
4. Results are processed and synthesized into a response
5. Final answer is returned to the user



## Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph)
- Powered by [Google Gemini](https://ai.google.dev/)
- Search by [Tavily](https://tavily.com)
