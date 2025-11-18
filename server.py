import logging
import os

import httpx
from dotenv import load_dotenv
from fastmcp import FastMCP
from starlette.requests import Request
from starlette.responses import PlainTextResponse

load_dotenv()
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
logger = logging.getLogger(__name__)
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=LOG_LEVEL,
)

HOST = os.getenv("MCP_SERVER_HOST", "127.0.0.1")
PORT = os.getenv("MCP_SERVER_PORT", 8080)


def fetch_swagger():
    swagger_url = "https://raw.githubusercontent.com/BibleGet-I-O/endpoint/master/openapi.json"
    try:
        r = httpx.get(swagger_url)
        if r.status_code < 200 or r.status_code >= 300:
            raise Exception(
                f"Non 2xx response status code received from swagger fetch {r.status_code}"
            )
        return r.json()
    except Exception as e:
        logger.error(f"Failed to get the OpenAPI spec for BibleGet {e}")
        logger.info("Exiting the server!")
        exit(1)


client = httpx.AsyncClient(
    base_url="https://query.bibleget.io",
)

openapi_spec = fetch_swagger()

mcp = FastMCP.from_openapi(
    client=client,
    openapi_spec=openapi_spec,
    name="Catholic Bible",
)


@mcp.custom_route("/health", methods=["GET"])
async def health_check(request: Request) -> PlainTextResponse:
    return PlainTextResponse("Peace be with this process.")


if __name__ == "__main__":
    mcp.run(transport="streamable-http", host=HOST, port=PORT)
