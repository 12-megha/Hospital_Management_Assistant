from mcpServer import MCPServer

class MCPClient:

    def __init__(self):
        self.server=MCPServer();

    def invokeTheServerAndTool(self,tool,arguments):
        print("----MCP Client Sending Request to MCPServer----")
        result=self.server.findAndExecuteTool(tool,arguments)
        print("----MCP Client Recieved Response from MCPServer")
        return result