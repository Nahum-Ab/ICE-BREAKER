import os
import sys
from dotenv import load_dotenv


# Langchain and it's tools
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool

from langchain.agents import create_react_agent, AgentExecutor

from langchain import hub

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# searching agent
from tools.tools import get_profile_url_tavily

load_dotenv()


def lookup(name: str) -> str:
    llm = ChatOllama(temperature=0, model="llama3")

    template = """
                given the full name {name_of_person} I want you to get me a link to their Twitter profile page
                and extract from it there username. Your answer should contain only the URL
    """

    prompt_template = PromptTemplate(
        template=template, input_variables=["name_of_person"]
    )

    tools_for_agent = [
        Tool(
            name="Crawl Google 4 Twitter profile page",
            func=get_profile_url_tavily,
            description="useful for when you need get the Twitter page URL",
        )
    ]

    react_prompt = hub.pull("hwchase17/react")  # hwchase's well known prompt

    agent = create_react_agent(llm=llm, tools=tools_for_agent, prompt=react_prompt)
    agents_executor = AgentExecutor(
        agent=agent, tools=tools_for_agent, verbose=True, handle_parsing_errors=True
    )

    result = agents_executor.invoke(
        input={"input": prompt_template.format_prompt(name_of_person=name)}
    )

    twitter_profile_url = result["output"]
    return twitter_profile_url


if __name__ == "__main__":

    twitter_url = lookup(name="@AbinetNahum")
    print(twitter_url)
