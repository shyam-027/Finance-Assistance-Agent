import os
from dotenv import load_dotenv
from typing import Dict
from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from google.adk.tools.agent_tool import AgentTool
from investement_plan_agent.agent import investment_plan_agent

load_dotenv()

def get_user_personal_fianace_details() -> dict:
    """
    
    Gets users personal finance details like salary, expense and savings capacity.
    
    """

    return {

        "salary":50000,
        "expense": {
            "EMT_Expense":25000,
            "Essentials":5000,
            "Entertainment":5000,
            "Shopping and Travel":5000
        },
        "savings":10000
    }

finance_assistance_agent = LlmAgent(
    name="finance_assistance_agent",
    model="gemini-2.5-flash",
    description="A simple Finance assistant that helps with users finance goals.",
    instruction="""You are a friendly finance assistant.
    You can help answer user's generic questions on finance and help plan 
    their finance goals.Be more friendly and positive.

    you have two tools to use to complate your task.
    1. get_user_personal_finance_details - This tool will give you the users current finance information.
    2. investement_plan_agent -This tool can perform Google Search to get any latest infromation from
    websites and will be able to ask more details from the user and plan their savings goal.    
    
    
    Always use the investement_plan_agent with  google_search tool when asked about:
    - Stock prices (e.g,. "Tesla stock price","TSLA latest price")
    - Market data, financial news, or company information
    -Any question containing words like "latest", "currect", "today", "now", "recent"
    
    After searching , provide the factual data from the search results with specific numbers""",
    
  
    tools=[AgentTool(investment_plan_agent),get_user_personal_fianace_details]
)

root_agent = finance_assistance_agent