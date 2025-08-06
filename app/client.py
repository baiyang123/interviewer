from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio

server_params = StdioServerParameters(
    command="python",
    args=["app/interview_kb.py"],
)

async def call_tool():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # 调用 add 工具
            result = await session.call_tool("list_pdfs", arguments={})
            print("工具返回：", result.content[0].text)

if __name__ == "__main__":
    asyncio.run(call_tool())