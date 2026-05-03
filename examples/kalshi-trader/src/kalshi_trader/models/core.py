"""Pydantic models for Kalshi domain entities."""

from datetime import datetime
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, Field


class OrderSide(StrEnum):
    """Side of an order."""

    YES = "yes"
    NO = "no"


class OrderType(StrEnum):
    """Type of order execution."""

    LIMIT = "limit"
    MARKET = "market"


class Order(BaseModel):
    """A request to buy or sell a Contract."""

    id: str | None = None
    ticker: str = Field(..., description="Market ticker, e.g. KXWAR-25-JUL")
    side: OrderSide
    type: OrderType = OrderType.LIMIT
    price: int = Field(..., ge=1, le=99, description="Price in cents")
    count: int = Field(..., gt=0, description="Number of contracts")
    created_at: datetime | None = None


class Fill(BaseModel):
    """A partial or complete execution of an Order."""

    order_id: str
    ticker: str
    side: OrderSide
    price: int
    count: int
    filled_at: datetime


class Position(BaseModel):
    """The net quantity of a Contract held."""

    ticker: str
    side: OrderSide
    qty: int = 0  # positive = long, negative = short
    avg_price: int = 0  # average entry price in cents
    unrealized_pnl: int = 0  # in cents

    def apply_fill(self, fill: Fill) -> None:
        """Update position with a new fill."""
        if fill.side != self.side:
            raise ValueError("Fill side does not match position side")

        total_cost = self.qty * self.avg_price + fill.count * fill.price
        self.qty += fill.count
        if self.qty > 0:
            self.avg_price = total_cost // self.qty
        else:
            self.avg_price = 0


class Market(BaseModel):
    """A prediction market on Kalshi."""

    ticker: str
    title: str
    category: str
    open_time: datetime
    close_time: datetime
    settlement_value: Literal[0, 100] | None = None  # cents, 0 or 100
