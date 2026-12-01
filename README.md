\# AI Web Research Agent



A local AI-powered web research assistant built with Python, Ollama, and Qwen3. It searches the web, extracts relevant webpage content, and generates structured answers with source references.



\## Features



\- Web search using DDGS with the Google backend.

\- Webpage extraction using Requests and BeautifulSoup.

\- Multi-source research.

\- Local AI analysis using Qwen3.

\- Numbered source references and source URLs.

\- Interactive command-line interface.

\- Basic filtering of advertising redirect URLs.



\## Architecture



1\. `search\_engine.py` — searches the web and filters invalid links.

2\. `webpage\_reader.py` — downloads webpages and extracts readable content.

3\. `research\_agent.py` — combines retrieved information and generates answers.

4\. `main.py` — provides the interactive research interface.



\## Technology Stack



\- Python

\- Ollama

\- Qwen3 4B Instruct

\- DDGS

\- Requests

\- BeautifulSoup4



\## Requirements



\- Windows, macOS, or Linux

\- Python 3.10 or newer

\- Ollama

\- Qwen3 model installed locally



\## Installation



Clone the repository:



```bash

git clone https://github.com/cybertraining07/Day03-Web-Research-Agent.git

cd Day03-Web-Research-Agent

```



Create a virtual environment:



```bash

python -m venv ai-env

```



Activate it on Windows:



```powershell

.\\ai-env\\Scripts\\Activate.ps1

```



Install dependencies:



```bash

pip install ollama ddgs requests beautifulsoup4

```



Download the model:



```bash

ollama pull qwen3:4b-instruct

```



\## Run



```bash

python main.py

```



Ask a research question and the agent will search for information, retrieve webpage content, and generate an answer.



Type `exit` to quit.



\## Limitations



\- Search results and webpage accessibility depend on external websites.

\- Some websites block automated requests.

\- Answers depend on the quality and relevance of retrieved sources.

\- Numbered references identify retrieved sources but do not guarantee that every claim has been independently verified.

\- Qwen3 runs locally, so response speed depends on available hardware.



\## Project Purpose



This project demonstrates practical skills in AI agent development, web research, information retrieval, prompt engineering, Python integration, and local LLM deployment.



Part of my Daily AI Agents development series.



