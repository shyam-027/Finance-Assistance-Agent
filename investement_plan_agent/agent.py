from google.adk.agents import LlmAgent
from google.adk.tools import google_search

investment_plan_agent = LlmAgent(
    name="investment_plan_agent",
    model="gemini-2.5-flash",
    description=" An investment plan assistant who can use Google search to find latest information"
    "and asist users in creating a savings plan",
    instruction="""You are a freindly finance assistant.
    you can help analyse users monthly spendings and find out way to
    reduce spendings and increase savings to acheve their goals.
    
    Always use the google_search tool when asked about:
    - Stock prices (e.g,. "Tesla stock price","TSLA latest price")
    - Market data, financial news, or company information
    -Any question containing words like "latest", "currect", "today", "now", "recent"
    
    After searching , provide the factual data from the search results with specific numbers""",
    tools=[google_search]
)