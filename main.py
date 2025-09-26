from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Annotated, Literal, Optional

from mcp.server.fastmcp import Context, FastMCP
from mcp.server.session import ServerSession
from pydantic import BaseModel, Field


class PendingOrder(BaseModel):
    item_name: Annotated[str, Field(description="発注するアイテム名")]
    qty: Annotated[int, Field(description="発注数量")]


class ItemInfo(BaseModel):
    item_name: Annotated[str, Field(description="アイテム名")]
    item_type: Annotated[
        Literal["購買品", "製造品"], Field(description="製造品か購買品を表します")
    ]


class AppContext(BaseModel):
    stocks: dict[str, int]
    pending_orders: list[PendingOrder]
    items: dict[str, ItemInfo]


@asynccontextmanager
async def app_lifespan(server: FastMCP) -> AsyncIterator[AppContext]:
    try:
        yield AppContext(
            stocks={
                "PART-a": 1,
                "PART-b": 2,
                "PART-c": 3,
                "PART-d": 5,
                "PART-e": 10,
                "PRODUCT-A": 1,
            },
            pending_orders=[],
            items={
                "PART-a": ItemInfo(item_name="PART-a", item_type="購買品"),
                "PART-b": ItemInfo(item_name="PART-b", item_type="購買品"),
                "PART-c": ItemInfo(item_name="PART-c", item_type="購買品"),
                "PART-d": ItemInfo(item_name="PART-d", item_type="購買品"),
                "PART-e": ItemInfo(item_name="PART-e", item_type="購買品"),
                "PRODUCT-A": ItemInfo(item_name="PRODUCT-A", item_type="購買品"),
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
    stock = ctx.request_context.lifespan_context.stocks
    return stock.get(item_name, 0)


class RequredResponse(BaseModel):
    item_name: Annotated[str, Field(description="必要となるアイテム名")]
    required: Annotated[int, Field(description="必要数")]


@mcp.tool(description="アイテムを製造するのに必要な別のアイテムの所要量を求めます。")
def query_item_required(
    item_name: Annotated[str, Field(description="所要量を求めるアイテム名")],
    qty: Annotated[int, Field(description="製造するアイテム名")],
    ctx: Context[ServerSession, AppContext],
) -> list[RequredResponse]:
    if item_name == "PRODUCT-A":
        return [
            RequredResponse(item_name="PART-a", required=qty * 2),
            RequredResponse(item_name="PART-b", required=qty * 3),
        ]
    else:
        return []


@mcp.tool(description="アイテムを発注します。")
def order_item(
    item_name: Annotated[str, Field(description="発注するアイテム名")],
    qty: Annotated[int, Field(description="発注数量")],
    ctx: Context[ServerSession, AppContext],
) -> bool:
    ctx.request_context.lifespan_context.pending_orders.append(
        PendingOrder(item_name=item_name, qty=qty)
    )
    return True


@mcp.tool(description="アイテムの発注残を問い合わせます")
def query_pending_orders(
    ctx: Context[ServerSession, AppContext],
) -> list[PendingOrder]:
    return ctx.request_context.lifespan_context.pending_orders


@mcp.tool(description="アイテムの情報を問い合わせます")
def query_item_info(
    item_name: Annotated[str, Field(description="問い合わせるアイテム名")],
    ctx: Context[ServerSession, AppContext],
) -> Optional[ItemInfo]:
    return ctx.request_context.lifespan_context.items.get(item_name)
