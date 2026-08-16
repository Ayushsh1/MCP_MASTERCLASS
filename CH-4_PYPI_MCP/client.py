from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os

#create a client
async def main():

    #create an instance of the MultiServerMCPClient
    client = MultiServerMCPClient(
    #mcp server congig (json)
        {
            "agentic_terminal":{
                "transport":"stdio",
                "command": "uvx",
                "args":["agentic_terminal"]
            }
        }
    )   

    #list the tools
    tools = await client.get_tools()
    for tool in tools:
        print(f"Tool: {tool.name}, Description: {tool.description}")

    fetch_tool = tools[0]
    result = await fetch_tool.ainvoke({"query":"What is the capital of France?"})
    print(f"Result: {result}")    

if __name__ == "__main__":
    asyncio.run(main())   