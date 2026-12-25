"""MCP server starter. Install the MCP SDK and expose only approved, least-privilege tools."""
# Example implementation using the official Python MCP SDK:
# from mcp.server.fastmcp import FastMCP
# mcp = FastMCP("enterprise-operations")
#
# @mcp.tool()
# def get_policy_excerpt(policy_name: str) -> str:
#     """Return an authorized excerpt from a company policy."""
#     return policy_service.get_excerpt(policy_name)
#
# if __name__ == "__main__":
#     mcp.run()
#
# Keep tools narrowly scoped. Add authentication, authorization, audit logs,
# input validation, rate limits, and approval gates before connecting real systems.
print("MCP server starter: implement approved tools using the official MCP Python SDK.")
