
# Pulse – Module Extraction AI Agent

This project extracts **modules and submodules** from help/documentation websites
and outputs a **structured JSON**. It uses crawling + HTML parsing and heuristic
hierarchy inference.

## Features
- Accepts one or more documentation URLs
- Crawls internal linked pages
- Extracts meaningful content only
- Infers modules & submodules
- Streamlit UI + CLI
- JSON output
- Error handling and logging

## Tech Stack
- Python 3.10+
- requests
- beautifulsoup4
- streamlit
- urllib3

## Setup
```bash
pip install -r requirements.txt
```

## Run (CLI)
```bash
python module_extractor.py --urls https://help.instagram.com
```

## Run (UI)
```bash
streamlit run app.py
```

## Assumptions
- Headings (h1–h4) represent documentation hierarchy
- Internal links only are crawled
- Navigation/footer content is ignored

## Limitations
- Heuristic-based (not LLM-based)
- Extremely deep nesting may reduce accuracy

## Tested URLs
- https://support.neo.space/hc/en-us
- https://wordpress.org/documentation/
- https://help.zluri.com/
- https://www.chargebee.com/docs/2.0/
