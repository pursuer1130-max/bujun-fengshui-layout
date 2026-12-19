"""Exercise a real stdio server. Install this project first or pass its launch command."""
import asyncio
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def check(session):
    await session.initialize()
    tools = (await session.list_tools()).tools
    assert all(t.annotations.readOnlyHint for t in tools)
    assert {t.name for t in tools} == {"fengshui_lookup", "fengshui_cases", "fengshui_guide"}

    async def data(name, **params):
        reply = await session.call_tool(name, params)
        assert not reply.isError, reply.content
        return reply.structuredContent

    shop = await data("fengshui_lookup", query="收银 卸货", domain="yang", limit=1)
    assert shop["status"] == "ok" and shop["hits"][0]["record_id"] == "COMV7-003"
    site = await data("fengshui_lookup", query="平洋 水口", domain="yin")
    assert site["status"] == "ok" and site["hits"][0]["source_urls"]
    assert (await data("fengshui_cases", query="沙发床 通道"))["hits"]
    assert (await session.call_tool("fengshui_lookup", {"query": "门", "limit": 0})).isError
    guide = "fengshui_guide"
    assert (await session.call_tool(guide, {"topic": "../README"})).isError
    instructions = await session.call_tool(guide, {"topic": "skill"})
    assert not instructions.isError and "fengshui-photo" in instructions.content[0].text
    print("OK", ", ".join(t.name for t in tools))


async def main():
    command = sys.argv[1:] or [sys.executable, "-m", "fengshui_photo.scripts.mcp_server"]
    server = StdioServerParameters(command=command[0], args=command[1:])
    async with stdio_client(server) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await check(session)


if __name__ == "__main__":
    asyncio.run(main())
