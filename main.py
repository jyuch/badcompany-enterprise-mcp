from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass
from typing import Annotated

from mcp.server.fastmcp import Context, FastMCP
from mcp.server.session import ServerSession
from pydantic import Field


@dataclass
class AppContext:
    stock: dict[str, int]


@asynccontextmanager
async def app_lifespan(server: FastMCP) -> AsyncIterator[AppContext]:
    try:
        yield AppContext(
            stock={
                "いちご": 1,
                "りんご": 2,
                "ちくわ": 3,
                "にんじん": 5,
                "じゃがいも": 10,
            },
        )
    finally:
        pass


mcp = FastMCP("Badcompany Enterprise MCP", lifespan=app_lifespan)


@mcp.tool(description="アイテムの在庫数を問い合わせます。")
def query_stock(
    item_name: Annotated[str, Field(description="在庫数を問い合わせるアイテム名")],
    ctx: Context[ServerSession, AppContext],
) -> int:
    stock = ctx.request_context.lifespan_context.stock
    return stock.get(item_name, 0)
