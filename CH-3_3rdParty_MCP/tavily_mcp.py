from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os
from dotenv import load_dotenv
load_dotenv()

#create a client
async def main():

    #create an instance of the MultiServerMCPClient
    client = MultiServerMCPClient(
    #mcp server congig (json)
        {
            "tavily_mcp_http":{
                "transport":"streamable-http",
                "url": "http://mcp.tavily.com/mcp/?tavilyApiKey=YOUR_T"
            } 
        }
        

    )   

    #list the tools
    tools = await client.get_tools()
    print("Available tools:", tools)

    search_tool = [tool for tool in tools if tool.name == "tavily_search"][0]
    result = await search_tool.ainvoke({"query":"What is the capital of France?"})
    print(f"Result: {result}")

if __name__ == "__main__":
    asyncio.run(main())  