from fastmcp import FastMCP

mcp = FastMCP()

@mcp.tool()
def fetch():
    '''Use this tool to fetch data from a source'''
    #simulate fetching data from a source
    '''you can make some api calls here to fetch data from database'''
    return {"data": "Hello, MCP!"}

@mcp.tool()
def process():
    '''use this tool to process the fetched data'''

    #simulate processing the fetched data
    '''you can perform some data transformation here'''
    return {"processed_data": "Data has been processed!"}


# mount the tools to the MCP instance

mcp.mount(
    FastMCP.as_proxy({
        "mcpServers":{
            "ddg_mcp":{"command":"uvx", "args": ["duckduckgo-mcp-server"]},
        }
    })
)
    


mcp.mount(
    FastMCP.as_proxy({
        "mcpServers":{
            "agentic_terminal":{"command":"uvx", "args": ["agentic-terminal"]},
        }
    })
)


if __name__ == "__main__":
    #run the MCP instance
    mcp.run(transport="streamable-http", host="localhost", port=8050)