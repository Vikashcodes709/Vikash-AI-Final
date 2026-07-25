from tavily import TavilyClient
from config import TAVILY_API_KEY

client = TavilyClient(api_key=TAVILY_API_KEY)


def search_web(query):

    try:

        result = client.search(
            query=query,
            search_depth="advanced",
            max_results=5
        )

        text = ""

        for item in result["results"]:

            text += f"""
Title: {item['title']}

Content: {item['content']}

Source: {item['url']}

"""

        return text

    except Exception as e:

        return f"❌ Web Error: {e}"