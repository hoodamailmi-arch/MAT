import asyncio
import sys
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent


async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": sys.executable,
                "args": [r"c:\Project-SNU\SNU-LLM-MAT\MAT496-Monsoon2025\mod04_MCP\servers\math_server.py"],
                "transport": "stdio",
            },
            "fetch": {
                "command": sys.executable,
                "args": ["-m", "mcp_server_fetch"],
                "transport": "stdio",
            },
        }
    )
    
    tools = await client.get_tools()
    agent = create_react_agent("groq:openai/gpt-oss-120b", tools)
    
    # Test math tools
    print("="*80)
    print("Testing Math Server")
    print("="*80)
    math_response = await agent.ainvoke({"messages": "what's (3 + 5) x 12?"})
    print("Math Response:", math_response['messages'][-1].content)
    
    # Test fetch tools
    print("\n" + "="*80)
    print("Testing Fetch Server")
    print("="*80)
    fetch_response = await agent.ainvoke({"messages": "Fetch the page https://example.com and tell me what you find"})
    print("Fetch Response:", fetch_response['messages'][-1].content[:200])
    
    await client.close()


if __name__ == "__main__":
    asyncio.run(main())