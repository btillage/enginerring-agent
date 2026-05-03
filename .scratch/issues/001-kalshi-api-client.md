---
number: 1
title: "feat: Bootstrap Kalshi REST API client with authentication"
labels: ready-for-agent
status: open
---

## Description

Build the foundational HTTP client for communicating with the Kalshi Trade API v2. This client must handle authentication, retries, rate limiting, and structured error handling.

## Acceptance Criteria

- [ ] Authenticates using API key + secret (HMAC-SHA256 signature)
- [ ] Implements GET /markets, GET /markets/{ticker}, GET /portfolio/positions
- [ ] Retries on 429 (exponential backoff) and 5xx errors (max 3 retries)
- [ ] Raises typed exceptions for 4xx errors (BadRequest, Unauthorized, NotFound)
- [ ] All I/O is async via httpx
- [ ] Integration tests use respx to mock Kalshi API responses
- [ ] 100% test coverage for client module

## Context

Part of the `api/` module. Uses `httpx.AsyncClient`. Authentication follows Kalshi docs: https://trading-api.readme.io/reference/authentication

## Type
AFK

## Related
- Constitution principle: "Correctness Over Cleverness"
- CONTEXT.md terms: Market, Contract, Order, Position
