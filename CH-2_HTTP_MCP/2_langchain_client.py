from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os


#dynamic path to the mcp server script
#path to the mcp server script
mcp_server_script =os.path.join((os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "CH-1_CREATEMCP", "1_first_mcpserver_stdio.py")
print(mcp_server_script)

#path to virtual environment python executable
venv_path = os.path.join((os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), ".venv")
print(venv_path)


#create a client
async def main():

    #create an instance of the MultiServerMCPClient
    client = MultiServerMCPClient(
    #mcp server congig (json)
        {
            "data_fetch_mcp_stdio":{
                "transport":"stdio",
                "command": os.path.join(venv_path, "Scripts", "python.exe"),
                "args":[str(mcp_server_script)]
            },
            "data_fetch_mcp_http":{
                "transport":"streamable-http",
                "url": "http://localhost:8050/mcp"
            } 
        }
        

    )   

    #list the tools
    tools = await client.get_tools()
    print("Available tools:", tools)

if __name__ == "__main__":
    asyncio.run(main())   