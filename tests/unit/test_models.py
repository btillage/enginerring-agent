"""Tests for core domain models."""

from datetime import datetime

import pytest

from kalshi_trader.models.core import Fill, Order, OrderSide, OrderType, Position


class TestOrder:
    """Tests for Order model."""

    def test_order_creation(self) -> None:
        """Should create a valid limit order."""
        order = Order(
            ticker="KXWAR-25-JUL",
            side=OrderSide.YES,
            type=OrderType.LIMIT,
            price=52,
            count=10,
        )
        assert order.ticker == "KXWAR-25-JUL"
        assert order.side == OrderSide.YES
        assert order.price == 52
        assert order.count == 10

    def test_order_price_bounds(self) -> None:
        """Should reject invalid prices."""
        with pytest.raises(ValueError):
            Order(
                ticker="KXWAR-25-JUL",
                side=OrderSide.YES,
                price=0,
                count=10,
            )

        with pytest.raises(ValueError):
            Order(
                ticker="KXWAR-25-JUL",
                side=OrderSide.YES,
                price=100,
                count=10,
            )


class TestPosition:
    """Tests for Position model."""

    def test_apply_fill_increments_qty(self) -> None:
        """Should increase qty when applying a fill."""
        pos = Position(ticker="KXWAR-YES", side=OrderSide.YES, qty=0)
        fill = Fill(
            order_id="123",
            ticker="KXWAR-YES",
            side=OrderSide.YES,
            price=52,
            count=5,
            filled_at=datetime.now(),
        )
        pos.apply_fill(fill)
        assert pos.qty == 5
        assert pos.avg_price == 52

    def test_apply_fill_updates_avg_price(self) -> None:
        """Should update average price correctly."""
        pos = Position(ticker="KXWAR-YES", side=OrderSide.YES, qty=10, avg_price=50)
        fill = Fill(
            order_id="124",
            ticker="KXWAR-YES",
            side=OrderSide.YES,
            price=60,
            count=10,
            filled_at=datetime.now(),
        )
        pos.apply_fill(fill)
        assert pos.qty == 20
        assert pos.avg_price == 55  # (10*50 + 10*60) / 20

    def test_apply_fill_wrong_side_raises(self) -> None:
        """Should raise when fill side does not match position side."""
        pos = Position(ticker="KXWAR-YES", side=OrderSide.YES)
        fill = Fill(
            order_id="125",
            ticker="KXWAR-YES",
            side=OrderSide.NO,
            price=50,
            count=5,
            filled_at=datetime.now(),
        )
        with pytest.raises(ValueError):
            pos.apply_fill(fill)
