# Gmail MCP Server

This is a Model Context Protocol (MCP) server that allows AI agents (like Claude Desktop) to interact directly with your Gmail account.

## Features
- **Send Emails**: Draft and send plain text or HTML emails with attachments.
- **Search Emails**: Search your inbox using standard Gmail search queries.
- **Read Emails**: Fetch full email details and message bodies.
- **Delete Emails**: Manage your inbox by deleting messages.

## Prerequisites
1. Python 3.10+
2. A Google Cloud Console project with the Gmail API enabled.
3. OAuth 2.0 Client IDs downloaded as `client-secret.json`.

## Setup Instructions

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Add Google Credentials:**
   Place your downloaded `client-secret.json` file in the root directory of this project. 
   *(Note: This file is ignored by git to protect your credentials).*

3. **Configure Claude Desktop (or other MCP clients):**
   Add the following to your `claude_desktop_config.json`:
   ```json
   {
     "mcpServers": {
       "gmail": {
         "command": "python",
         "args": ["-m", "mcp_gmail"]
       }
     }
   }
   ```
   *(Make sure to provide the absolute path to the python executable and the script if necessary).*

4. **First Run Authentication:**
   The first time the server accesses your Gmail, it will open a browser window asking you to log in and grant permissions. After this, a `token files/` directory will be created to store your session securely.

## Built With
- [FastMCP](https://github.com/jlowin/fastmcp)
- Google API Python Client
- Pydantic
