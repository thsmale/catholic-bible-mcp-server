# Catholic Bible MCP Server

This is a MCP (Model Context Protocol) server for interacting with, [BibleGet I/O](https://www.bibleget.io/), a tool for quoting the Sacred Scriptures in the digital era.

## Running Locally

It is recommended to use [uv](https://docs.astral.sh/uv/) to run the project.
When that is set up, running the MCP Server is easy as the following.
```sh
uv run server.py
```

## Configuration
The following env variables can be set to customize the MCP server.
```
LOG_LEVEL
MCP_SERVER_HOST
MCP_SERVER_PORT
```

## Testing

[MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) is a good way to test and debug the MCP server.
In addition, there is a [MCP Client](test/README.md) to test the MCP Server.