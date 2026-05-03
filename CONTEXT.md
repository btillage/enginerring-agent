# Kalshi Trader Domain Language

## Core Concepts

### Market
A prediction market on Kalshi. Has a unique ticker (e.g., `KXWAR-25-JUL`), a title, and a category.

### Contract
A tradable outcome within a Market. Binary contracts have Yes/No sides. Each side has an `ask` (buy price) and `bid` (sell price).

### Order
A request to buy or sell a Contract. Orders can be:
- **Limit**: Execute at specified price or better
- **Market**: Execute immediately at best available price
- **IOC** (Immediate or Cancel): Fill immediately, cancel unfilled portion
- **GTC** (Good Till Cancel): Remain open until filled or manually cancelled

### Position
The net quantity of a Contract held. Positive = long (bought more than sold), Negative = short (sold more than bought).

### Fill
A partial or complete execution of an Order. A single Order may have multiple Fills.

### Settlement
The resolution of a Market when the underlying event occurs. Contracts settle at $1.00 (Yes) or $0.00 (No).

### Tick
The minimum price increment on Kalshi. Typically $0.01 (1 cent).

### Edge
The expected profit per trade, calculated as (probability of win × payout) - cost. The primary metric for strategy quality.

### PnL (Profit and Loss)
The realized or unrealized gain/loss from trading. Realized PnL comes from closed positions. Unrealized PnL is mark-to-market on open positions.

### Sharpe Ratio
Risk-adjusted return: (mean return - risk-free rate) / standard deviation of returns.

## Trading Lifecycle

```
Discover Market → Analyze Edge → Signal Generation → Risk Check → Place Order →
Monitor Fill → Update Position → Track PnL → Exit Signal → Close Position →
Settle → Realize PnL
```

## Risk Management Terms

### Max Position Size
The maximum dollar value allowed in any single Contract. Hard limit, no exceptions.

### Max Daily Loss
The maximum unrealized + realized PnL allowed in a 24-hour window. Breach triggers trading halt.

### Cooldown
A mandatory waiting period after a loss streak or volatilty spike before new orders can be placed.

### Circuit Breaker
An automatic trading halt triggered by: API error rate > threshold, WebSocket disconnect > 30s, or max daily loss breach.

## Synonyms to Avoid

| Preferred | Avoid |
|-----------|-------|
| Market | Event, Question |
| Contract | Share, Stock, Option |
| Order | Trade (a Trade is the execution of an Order) |
| Position | Holding, Inventory |
| Fill | Execution, Match |
| Settlement | Resolution, Payout |
| Edge | Advantage, Alpha |
| PnL | Profit, Gain, Return |

## Example Dialogue

> "The `KXWAR-25-JUL` Market has two Contracts: `Yes` and `No`. Our strategy signals an Edge of 3.2 cents on the `Yes` Contract. After the Risk Check passes (Position < Max Position Size, PnL > -Max Daily Loss), we place a Limit Order at 52 cents. The Order gets two Fills: 50 contracts at 52c, 30 contracts at 53c. Our Position is now +80. When the Market Settles, if Yes wins, we realize a PnL of (80 × $1.00) - (50 × $0.52 + 30 × $0.53) = $36.10."
