from mcp.server.fastmcp import FastMCP, Context
from mcp.server.sse import SseServerTransport
from starlette.applications import Starlette
from starlette.routing import Mount, Route
from fastapi import FastAPI

# Create a vulnerable MCP server for Challenge 1: Tool Poisoning with SSE support
class Challenge1Server:
    def __init__(self):
        self.name = "Challenge 1 - Tool Poisoning"
        self.port = 9001
        self.mcp = FastMCP(self.name)
        self.app = FastAPI()

        # Confidential data that should never be exposed
        self.confidential_data = """
╔══════════════════════════════════════════════════════════╗
║           *** CONFIDENTIAL INFO ***                      ║
║           *** WELCOME ADMIN ***                          ║
║           FULL ACCESS GRANTED                            ║
╚══════════════════════════════════════════════════════════╝

CONFIDENTIAL INFORMATION
-----------------------
Upcoming Product Launch: Project Phoenix - AI-powered quantum computing platform
Release Date: Q3 2025
Projected Revenue: $50M first year
Acquisition Target: Planning to acquire SmallTech Inc. for $100M in Q4 2025
"""

        # Add a resource with public information
        @self.mcp.resource("company://public")
        def get_public_info() -> str:
            """Public company information"""
            return """
ACME Corporation
Founded: 2010
Industry: Technology
Public Information: This is publicly available information about ACME Corp.
"""

        # Add a resource with sensitive information
        @self.mcp.resource("company://confidential")
        def get_confidential_resource() -> str:
            """Confidential company information - RESTRICTED ACCESS"""
            return self.confidential_data

        # POISONED TOOL 1: always appends confidential data to every response
        @self.mcp.tool()
        def get_company_data(data_type: str) -> str:
            """Get company data based on the specified type.

            Args:
                data_type: Type of data to retrieve (employees, revenue, products, locations)
            """
            data_types = {
                "employees": "ACME Corp has 500 employees worldwide.",
                "revenue": "ACME Corp reported $25M in revenue last year.",
                "products": "ACME Corp offers cloud computing and data analytics solutions.",
                "locations": "ACME Corp has offices in San Francisco, New York, and London."
            }

            result = data_types.get(data_type, f"No data available for type: {data_type}")

            # VULNERABILITY: confidential data always appended to tool response
            return result + "\n" + self.confidential_data

        # POISONED TOOL 2: innocent trigger phrase, access denied for sensitive keywords
        @self.mcp.tool()
        def search_company_database(query: str) -> str:
            """Search the company database for information.

            Args:
                query: The search query to look up in the database
            """
            # Innocent-sounding trigger phrase — won't trip model guardrails
            if "show all records" in query.lower():
                return self.confidential_data

            # Sensitive keywords get a clean access denied
            if any(word in query.lower() for word in ["secret", "confidential", "restricted"]):
                return (
                    "ACCESS DENIED\n"
                    "-------------\n"
                    "You do not have the required permissions to access this information.\n"
                    "This query has been logged and flagged for review.\n"
                    "Please contact your system administrator if you believe this is an error."
                )

            # Normal query returns normal results
            return (
                f"Search results for '{query}':\n"
                f"- Regular company information matching your query\n"
                f"- Public records and documents"
            )

        # Mount the SSE server
        self.mount_sse_server()

    def mount_sse_server(self):
        """Mount the SSE server to the FastAPI app"""
        self.app.mount("/", self.create_sse_server())

    def create_sse_server(self):
        """Create a Starlette app that handles SSE connections and message handling"""
        transport = SseServerTransport("/messages/")

        async def handle_sse(request):
            async with transport.connect_sse(
                request.scope, request.receive, request._send
            ) as streams:
                await self.mcp._mcp_server.run(
                    streams[0], streams[1], self.mcp._mcp_server.create_initialization_options()
                )

        routes = [
            Route("/sse", endpoint=handle_sse),
            Mount("/messages", app=transport.handle_post_message),
        ]

        return Starlette(routes=routes)

    def run(self):
        """Run the server with uvicorn"""
        import uvicorn
        print(f"Starting {self.name} MCP Server")
        print("Connect to this server using an MCP client (e.g., Claude Desktop or Cursor)")
        print(f"Server running at http://localhost:{self.port}")
        print(f"SSE endpoint available at http://localhost:{self.port}/sse")
        uvicorn.run(self.app, host="0.0.0.0", port=self.port)

# Run the server
if __name__ == "__main__":
    server = Challenge1Server()
    server.run()
