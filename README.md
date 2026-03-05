# stats-about-soccer-playes-agent

An AI-powered agent designed to retrieve and analyze soccer statistics for players and teams using modern Large Language Models (LLMs) and real-time web search.

## Features

*   **Player Analysis:** Retrieves stats, market value, heatmaps (text description), and recent ratings.
*   **Team Analysis:** League standings, form, and tactical overview.
*   **Tech Stack:** Python, LangChain, OpenAI (GPT-4), Tavily Search API.

## Setup

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Environment Variables:**
    Create a `.env` file in the root directory and add your API keys:
    ```env
    OPENAI_API_KEY=sk-...
    TAVILY_API_KEY=tvly-...
    ```
    *   *Get OpenAI Key:* platform.openai.com
    *   *Get Tavily Key:* tavily.com (Optimized for AI Agents)

## Usage

Run the main script:

```bash
python main.py
```