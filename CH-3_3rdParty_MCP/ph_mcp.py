
from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os
import sys

# Get the project root directory (go up 2 levels from CH-3_3rdParty_MCP)
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
venv_python = os.path.join(project_root, ".venv", "Scripts", "python.exe")

mcp_server_script = os.path.join((os.path.dirname(os.path.abspath(__file__))),"ph_server.py")
print(mcp_server_script)

#create a client
async def main():

    #create an instance of the MultiServerMCPClient
    client = MultiServerMCPClient(
    #mcp server congig (json)
        {
            "phmcp_stdio":{
                "transport":"stdio",
                "command":  venv_python,
                "args":[str(mcp_server_script)]
            }
        }
    )   

    #list the tools
    tools = await client.get_tools()
    for tool in tools:
        print(f"Tool: {tool.name}")

    perform_tool = [tool for tool in tools if tool.name == "compare_performers"][0]   
    result = await perform_tool.ainvoke({"performer_names":["Lana Rhoades", "Riley Reid", "Abella Danger"]})
    print(f"Result: {result}")

if __name__ == "__main__":
    asyncio.run(main())   