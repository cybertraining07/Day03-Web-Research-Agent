
import ollama

from search_engine import search_web
from webpage_reader import read_webpage

MODEL = "qwen3:4b-instruct"


def research_topic(question, max_sources=3):
    """Research a question using web search and local Qwen3."""

    print("\nSearching the web...")

    search_results = search_web(question, max_results=5)

    if not search_results:
        return "No search results were found.", []

    sources = []

    for result in search_results[:max_sources]:
        url = result["url"]

        if not url:
            continue

        print(f"Reading: {url}")

        page = read_webpage(url)

        if page["error"] or not page["content"]:
            continue

        sources.append({
            "title": page["title"] or result["title"],
            "url": url,
            "content": page["content"]
        })

    if not sources:
        return (
            "Search results were found, but no readable articles were available.",
            []
        )

    research_context = ""

    for number, source in enumerate(sources, start=1):
        limited_content = source["content"][:2500]

        research_context += (
            f"\nSOURCE [{number}]\n"
            f"Title: {source['title']}\n"
            f"URL: {source['url']}\n"
            f"Content:\n{limited_content}\n"
        )

    prompt = f"""
You are a careful AI web research assistant.

Answer the user's question using ONLY the supplied source material.

Rules:
1. Do not invent facts or statistics.
2. Cite factual claims using numbered references such as [1] or [2].
3. Explain disagreements between sources.
4. Identify information that cannot be verified.
5. If the sources do not answer the question, say so.
6. Give a clear, organized answer.

USER QUESTION:
{question}

RESEARCH SOURCES:
{research_context}
"""

    print("\nAnalyzing research with Qwen3...")

    try:
        response = ollama.chat(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0,
                "num_ctx": 8192
            }
        )

        answer = response["message"]["content"]
        return answer, sources

    except Exception as error:
        print("\nQWEN3 ERROR")
        print("Error type:", type(error).__name__)
        print("Error details:", str(error))

        return "The AI model could not complete the research.", sources
