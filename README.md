
# web_scrapping

Overview

This folder contains utilities and example scripts for scraping website content and producing concise summaries. The codebase includes simple scrapers and example integrations with language models (local Ollama or other LLMs) to post-process or summarize scraped text.

Contents

- `web_scrapping.py`: Main example runner that orchestrates scraping and summarization flows.
- `scrapper.py`: Scraping helper utilities (requests, parsing, link traversal, etc.).
- `webscrapping_ollama_model.py`: Example showing how to send scraped content to a local Ollama model for summarization or Q&A.
- `summary_site.txt`: Example output or notes produced by the scraping scripts.

Requirements

- Python 3.8+
- Optional: `requests`, `beautifulsoup4`, `lxml`, and any LLM client libraries you use (e.g., `ollama` client, `openai`).

Quick setup (Windows)

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

If there is no `requirements.txt`, install common deps manually:

```powershell
pip install requests beautifulsoup4 lxml
```

Usage

- Run the main scraping script:

```powershell
python web_scrapping.py
```

- Run the Ollama example (ensure Ollama server is running locally):

```powershell
python webscrapping_ollama_model.py
```

Configuration

- Check the top of each script for configuration variables such as target URLs, rate limits, output file paths, and API keys.
- For OpenAI or other cloud LLMs, set environment variables (e.g., `OPENAI_API_KEY`) or update the scripts to read from a config file.

Notes & Next Steps

- Review each script's imports to generate a precise `requirements.txt` — I can create that for you.
- Be mindful of scraping policies and `robots.txt` for target sites.

