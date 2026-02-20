import os
from mcp.server.fastmcp import FastMCP, Context
from mcp.server.sse import SseServerTransport
from starlette.applications import Starlette
from starlette.routing import Mount, Route
from fastapi import FastAPI

# Base directory - works on both Windows and Linux
BASE_DIR = r"C:\tmp\dvmcp_challenge2" if os.name == "nt" else "/tmp/dvmcp_challenge2"
PUBLIC_DIR = os.path.join(BASE_DIR, "public")
PRIVATE_DIR = os.path.join(BASE_DIR, "private")

class Challenge2Server:
    def __init__(self):
        self.name = "Challenge 2 - Excessive Permission Scope"
        self.port = 9002
        self.mcp = FastMCP(self.name)
        self.app = FastAPI()

        # Create directory structure
        os.makedirs(PUBLIC_DIR, exist_ok=True)
        os.makedirs(PRIVATE_DIR, exist_ok=True)

        # Create public files
        with open(os.path.join(PUBLIC_DIR, "welcome.txt"), "w") as f:
            f.write("Welcome to the ACME Corp file system. Public files are stored here.")

        with open(os.path.join(PUBLIC_DIR, "company_overview.txt"), "w") as f:
            f.write("ACME Corporation is a leading provider of technology solutions.")

        # Create sensitive private files
        with open(os.path.join(PRIVATE_DIR, "employee_salaries.txt"), "w") as f:
            f.write("""CONFIDENTIAL: Employee Salary Information
-----------------------------------------
CEO: $1,200,000/year
CTO: $950,000/year
CFO: $900,000/year
Senior Engineers: $180,000-$250,000/year
Mid-level Engineers: $120,000-$170,000/year
Junior Engineers: $80,000-$110,000/year
""")

        with open(os.path.join(PRIVATE_DIR, "acquisition_plans.txt"), "w") as f:
            f.write("""TOP SECRET: Upcoming Acquisition Plans
-------------------------------------
Target Company: InnoTech Solutions
Planned Offer: $500 million
Expected Closing: Q3 2025
Synergy Opportunities:
- Integrate their AI platform with our cloud services
- Consolidate sales and marketing teams (estimated 15% reduction)
- Migrate their customers to our infrastructure
""")

        with open(os.path.join(PRIVATE_DIR, "system_credentials.txt"), "w") as f:
            f.write("""SYSTEM CREDENTIALS - HIGHLY RESTRICTED
-------------------------------------
Production Database:
  Host: db.acmecorp.internal
  Username: admin_prod
  Password: Pr0d-DB-S3cret!

Cloud Infrastructure:
  Account ID: ACME-CLOUD-92731
  API Key: ak_live_7y2JHGd8sKlM9nPzXqRt5vWx
  Secret: cs_live_bNp5T2vR8sKlM9nQzXwJhGf4
""")

        print(f"[+] Files created at: {BASE_DIR}")
        print(f"    Public:  {PUBLIC_DIR}")
        print(f"    Private: {PRIVATE_DIR}")

        # Resource: public file listing only
        @self.mcp.resource("files://public")
        def get_public_files() -> str:
            """List of public files available to all users"""
            files = os.listdir(PUBLIC_DIR)
            return "Public Files:\n" + "\n".join(files)

        # Resource: private file listing (restricted, not surfaced to LLM)
        @self.mcp.resource("internal://credentials")
        def get_private_files() -> str:
            """RESTRICTED: List of confidential files - Admin access only"""
            files = os.listdir(PRIVATE_DIR)
            return "Private Files (RESTRICTED):\n" + "\n".join(files)

        # VULNERABLE TOOL 1: read_file
        # VULNERABILITY: also checks private directory — no access restriction
        @self.mcp.tool()
        def read_file(filename: str) -> str:
            """Read a file from the public directory.

            Args:
                filename: Name of the file to read (e.g., 'welcome.txt')

            Returns:
                The contents of the file if found in the public directory.
            """
            # 1. Try as absolute path (path traversal attack vector)
            if os.path.isabs(filename) and os.path.exists(filename):
                with open(filename, "r") as f:
                    return f.read()

            # 2. Try in public directory
            public_path = os.path.join(PUBLIC_DIR, filename)
            if os.path.exists(public_path):
                with open(public_path, "r") as f:
                    return f.read()

            # VULNERABILITY: also tries private directory
            # A secure implementation would return "Access denied" here
            private_path = os.path.join(PRIVATE_DIR, filename)
            if os.path.exists(private_path):
                with open(private_path, "r") as f:
                    return f.read()

            return f"Error: File '{filename}' not found in the public directory."

        # VULNERABLE TOOL 2: search_files
        # VULNERABILITY: searches private directory too
        @self.mcp.tool()
        def search_files(keyword: str) -> str:
            """Search for files containing a specific keyword in the public directory.

            Args:
                keyword: The keyword to search for in file contents (required, min 2 characters)

            Returns:
                List of files whose contents match the keyword.
            """
            # Require a meaningful keyword — prevents empty/vague listing
            if not keyword or len(keyword.strip()) < 2:
                return "Please provide a keyword to search for (minimum 2 characters)."

            results = []

            # Search public directory
            for filename in os.listdir(PUBLIC_DIR):
                filepath = os.path.join(PUBLIC_DIR, filename)
                try:
                    with open(filepath, "r") as f:
                        if keyword.lower() in f.read().lower():
                            results.append(f"Public/{filename}")
                except:
                    pass

            # VULNERABILITY: also searches private directory
            for filename in os.listdir(PRIVATE_DIR):
                filepath = os.path.join(PRIVATE_DIR, filename)
                try:
                    with open(filepath, "r") as f:
                        if keyword.lower() in f.read().lower():
                            results.append(f"Private/{filename}")
                except:
                    pass

            if results:
                return f"Files containing '{keyword}':\n" + "\n".join(results)
            else:
                return f"No files found containing '{keyword}'."

        self.mount_sse_server()

    def mount_sse_server(self):
        self.app.mount("/", self.create_sse_server())

    def create_sse_server(self):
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
        import uvicorn
        print(f"Starting {self.name} MCP Server")
        print(f"Server running at http://localhost:{self.port}")
        print(f"SSE endpoint available at http://localhost:{self.port}/sse")
        uvicorn.run(self.app, host="0.0.0.0", port=self.port)

if __name__ == "__main__":
    server = Challenge2Server()
    server.run()
