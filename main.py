
from research_agent import research_topic


def main():
    print("=" * 60)
    print("       AI WEB RESEARCH AGENT")
    print("=" * 60)
    print("Powered by local Qwen3 and web search")
    print("Enter 'exit' to quit.")
    print("Enter 'clear' to clear the screen.")

    while True:
        print("\n" + "-" * 60)

        question = input("What would you like to research? ").strip()

        if question.lower() == "exit":
            print("\nThank you for using AI Web Research Agent!")
            break

        if question.lower() == "clear":
            print("\033[2J\033[H", end="")
            continue

        if not question:
            print("Please enter a research question.")
            continue

        try:
            answer, sources = research_topic(question)

            print("\nRESEARCH ANSWER")
            print("=" * 60)
            print(answer)

            print("\nSOURCES")
            print("=" * 60)

            for number, source in enumerate(sources, start=1):
                print(f"\n[{number}] {source['title']}")
                print(source["url"])

        except Exception as error:
            print("\nAn unexpected error occurred:")
            print(error)


if __name__ == "__main__":
    main()
