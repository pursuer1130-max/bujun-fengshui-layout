"""Optional read-only MCP adapter for bundled Feng Shui references."""
from pathlib import Path
from typing import Annotated, Any, Literal

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from pydantic import Field, StrictInt

from . import case_library as library

server = FastMCP(
    "fengshui-photo",
    instructions="先分阳宅与阴宅，区分原文、作者意见与现场证据。用中文关键词检索。图像观察和标注需要宿主工具，不由此服务完成。",
    log_level="WARNING",
)
READ_ONLY = ToolAnnotations(readOnlyHint=True, openWorldHint=False)
ROOT = Path(__file__).resolve().parents[1]
Limit = Annotated[StrictInt, Field(ge=1, le=10)]
Query = Annotated[str, Field(min_length=1, max_length=200)]


@server.tool(annotations=READ_ONLY)
def fengshui_lookup(
    query: Query, domain: Literal["yang", "yin", "all"] = "all", limit: Limit = 3
) -> dict[str, Any]:
    """Search books and specialist notes using space-separated Chinese terms.
    Examples: yang 住宅/商铺 '收银 卸货', yin 墓地 '平洋 水口'. Preserve source limitations.
    """
    return library.lookup_notes(query, domain, limit)


@server.tool(annotations=READ_ONLY)
def fengshui_cases(query: Query, limit: Limit = 3) -> dict[str, Any]:
    """Find source-linked case notes, e.g. '沙发床 通道'. These are analogies only."""
    records, locations = library.load_records(library.DEFAULT_INPUT)
    library.validate_records(records, locations)
    return library.search_records(records, query=query, limit=limit)


@server.tool(annotations=READ_ONLY)
def fengshui_guide(
    topic: Literal[
        "skill", "yangzhai", "yinzhai", "photo-analysis", "photo-annotation",
        "layout-assessment", "schools-and-inputs", "professional-report",
        "cases/method-comparison", "cases/commercial-knowledge", "cases/exterior-knowledge",
        "cases/patterns", "classics/index", "book-source-checks",
    ] = "skill",
) -> str:
    """Read a bundled guide to layout, schools, reporting or annotation. No image uploads."""
    path = ROOT / "SKILL.md" if topic == "skill" else ROOT / "references" / f"{topic}.md"
    return path.read_text(encoding="utf-8")


def main():
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
