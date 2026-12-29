# ResearchMind · AI Research Agent

A multi-agent AI research system that automates the gathering, scraping, writing, and critiquing of research topics.

## Author
Maintained by **Keshav Jindal** (Gemini migration, deployment, docs).
Original pipeline and UI by **Akarsh Vyas** (first commit).

## How It Works: The Research Pipeline

The `ResearchMind` system operates through a sequential, four-agent automated pipeline leveraging `LangChain` and LLMs.

### 1. Web Search & Intelligence
The **Search Agent** utilizes the `web_search` tool powered by the **Tavily API**. It accepts a user-provided topic, executes complex search queries, and retrieves a structured list of high-quality sources, including titles, full URLs, and context-rich snippets.

### 2. Deep Content Extraction
The **Reader Agent** takes the output from the search step. Using a custom `scrape_url` tool, it leverages **BeautifulSoup** to parse the most relevant URL identified by the search results. It cleans the page by removing unnecessary elements (scripts, styles, navigation, footers), ensuring the LLM processes only high-signal content (up to 3000 characters).

### 3. Report Synthesis
The **Writer Chain** is a dedicated LangChain prompt pipeline. It receives the concatenated data from the search and reader agents. It employs a system prompt specifically designed to act as an expert research writer, forcing a structured output format comprising an introduction, key findings, conclusion, and a source list.

### 4. Expert Critique & Iteration
The **Critic Chain** acts as the final gatekeeper. It evaluates the generated report against strict quality standards, assessing its factual depth and professional tone. It outputs a standardized score (X/10), identifies specific strengths, pinpoints areas for improvement, and provides a concise final verdict, ensuring high-quality, actionable results.



## Setup
1. `pip install -r requirements.txt`
2. Create a `.env` file and add your `GOOGLE_API_KEY` (Gemini) and `TAVILY_API_KEY`.
3. Run the web application:
   ```bash
   streamlit run app.py
   ```
4. Or run the CLI pipeline:
   ```bash
   python pipeline.py
   ```
