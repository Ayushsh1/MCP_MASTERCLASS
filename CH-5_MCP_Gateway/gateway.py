from fastmcp import FastMCP

mcp = FastMCP()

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