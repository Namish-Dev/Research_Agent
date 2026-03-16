from langchain_core.messages import HumanMessage

from llm import build_llm


def main() -> None:
    llm = build_llm(temperature=0.3)
    response = llm.invoke([HumanMessage(content="write a small para about black clover anime")])
    print(response.content)


if __name__ == "__main__":
    main()
