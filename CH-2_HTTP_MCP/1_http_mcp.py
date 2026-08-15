from fastmcp import FastMCP

#create an instance of the FastMCP class
mcp = FastMCP()

@mcp.tool()
def fetch_http():
    '''Use this tool to fetch data from a source'''
    #simulate fetching data from a source
    '''you can make some api calls here to fetch data from database'''
    return {"data": "Hello, MCP!"}

@mcp.tool()
def process(path: str):
    '''use this tool to process the fetched data'''

    #simulate processing the fetched data
    '''you can perform some data transformation here'''
    return {"processed_data": "Data has been processed at path:" + path}


if __name__ == "__main__":
    #run the mcp server
    mcp.run(transport="streamable-http", host="localhost", port=8050)