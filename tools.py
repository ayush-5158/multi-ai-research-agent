from langchain.tools import tool
import requests
import os 
from bs4 import BeautifulSoup
from tavily import TavilyClient
from dotenv import load_dotenv
load_dotenv()
from rich import print

tavily = TavilyClient(os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query:str)->str:
    """
    Search the web for recent and reliable information on a topic. Returns titles,urls and snippets.
    """

    result = tavily.search(query=query,max_results=5)

    out = []
    for news in result['results']:
        title = news['title']
        url = news['url']
        content = news['content']

        out.append(
            f"Title : {title} \n URL : {url} \n content : {content[:300]} \n"
        )

    return "\n----\n".join(out)

print(web_search.invoke("Report on USA vs Iran war"))