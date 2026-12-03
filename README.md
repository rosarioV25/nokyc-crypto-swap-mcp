# NoKycCryptoSwap — Zero-Key Crypto Swap REST API & Remote MCP Server

[![API & MCP Live Health](https://github.com/rosarioV25/nokyc-crypto-swap-mcp/actions/workflows/health.yml/badge.svg)](https://github.com/rosarioV25/nokyc-crypto-swap-mcp/actions/workflows/health.yml)
[![Official MCP Registry](https://img.shields.io/badge/MCP%20Registry-com.nokyccryptoswap%2Fswap-10b981?style=flat-square)](https://registry.modelcontextprotocol.io/v0.1/servers?search=nokyccryptoswap)
[![Glama MCP Score](https://glama.ai/mcp/connectors/com.nokyccryptoswap.mcp/no-kyc-crypto-swap-no-kyc-crypto-swap-and-040-solana-dex/badges/score.svg)](https://glama.ai/mcp/connectors/com.nokyccryptoswap.mcp/no-kyc-crypto-swap-no-kyc-crypto-swap-and-040-solana-dex)
[![MCP Spec](https://img.shields.io/badge/MCP-2025--06--18-38bdf8?style=flat-square)](https://nokyccryptoswap.com/.well-known/mcp/server-card.json)
[![Zero API Key](https://img.shields.io/badge/Auth-Zero%20API%20Key-8b5cf6?style=flat-square)](https://nokyccryptoswap.com/developers)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](LICENSE)

> **Non-custodial, zero-API-key crypto swap infrastructure for AI agents, trading bots, and Web3 developers.**
> - **920+ Cross-Chain No-KYC Coins**: BTC, USDT (TRC20/ERC20/SOL), TON, ETH, XRP, XMR, LTC, DOGE, SUI, BNB & more.
> - **0.40% Solana DEX Aggregation** *(53% cheaper than Phantom's 0.85% built-in swap)* — supports **any SPL token or Pump.fun Contract Address (CA)**.
> - **0.40% Same-Chain EVM DEX & Bidirectional EVM ↔ Solana Best-Rate Bridge** *(54% cheaper than MetaMask's 0.875%)* — races **LI.FI** and **deBridge DLN** in parallel across Base, Arbitrum, Ethereum, BSC, Polygon, Optimism, Avalanche, and Solana (~5–30s).
> - **100% Non-Custodial**: Never touches private keys — returns unsigned transactions (`VersionedTransaction` / EVM calldata) or one-time deposit addresses.

### 1-Click MCP Install

[![Install in Cursor](https://img.shields.io/badge/Cursor-1--Click%20Install%20MCP-10b981?style=for-the-badge)](cursor://anysphere.cursor-deeplink/mcp/install?name=nokyc-crypto-swap&config=eyJ1cmwiOiJodHRwczovL21jcC5ub2t5Y2NyeXB0b3N3YXAuY29tL21jcCJ9)
[![Install in VS Code](https://img.shields.io/badge/VS%20Code-1--Click%20Install%20MCP-38bdf8?style=for-the-badge)](vscode:mcp/install?%7B%22name%22%3A%22nokyc-crypto-swap%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.nokyccryptoswap.com%2Fmcp%22%7D)

- **Web Swapper:** [https://nokyccryptoswap.com](https://nokyccryptoswap.com/)
- **Telegram Mini App & Inline Bot:** [@NoKycCryptoSwapBot](https://t.me/NoKycCryptoSwapBot) *(supports Inline Mode in any chat: `@NoKycCryptoSwapBot 0.05 btc sol`, `/fees`, `/min`, `/price`, `/status`)*
- **Developer Docs & Interactive Widget Builder:** [https://nokyccryptoswap.com/developers](https://nokyccryptoswap.com/developers)
- **Remote MCP Endpoint:** `https://mcp.nokyccryptoswap.com/mcp`
- **MCP Server Card:** [/.well-known/mcp/server-card.json](https://nokyccryptoswap.com/.well-known/mcp/server-card.json)
- **Public REST API:** `https://api.nokyccryptoswap.com`
- **OpenAPI 3.1 Spec:** [openapi.json](https://nokyccryptoswap.com/openapi.json) | **LLM Context:** [llms.txt](https://nokyccryptoswap.com/llms.txt) | [llms-full.txt](https://nokyccryptoswap.com/llms-full.txt)

---

## Quick Start: Remote MCP Server (Zero Install, Zero Key)

Connect any MCP-compatible AI agent (**Claude Desktop**, **Cursor**, **VS Code**, **Windsurf**, **OpenAI Agents SDK**, **LangChain**, **CrewAI**) over Streamable HTTP (`2025-06-18` / `2025-03-26` / `2024-11-05`, `Mcp-Session-Id`, tool annotations, `outputSchema`, `structuredContent`, prompts & resources):

```json
{
  "mcpServers": {
    "nokyc-crypto-swap": {
      "type": "streamable-http",
      "url": "https://mcp.nokyccryptoswap.com/mcp"
    }
  }
}
```

### Available MCP Tools (7)

| Tool | Read-Only | Description |
| --- | --- | --- |
| `search_tokens` | Yes | Search 920+ cross-chain coins, EVM DEX tokens (`group=evm`), or **any Solana SPL / Pump.fun mint CA** with live USD prices |
| `get_min_amount` | Yes | Check live minimum swap amount & destination memo/tag (`extraId`) requirement before ordering |
| `get_swap_quote` | Yes | Live quote across Solana DEX (0.40%), same-chain EVM DEX / LI.FI + deBridge EVM ↔ SOL Bridge (0.40%), or 920+ No-KYC cross-chain pairs |
| `create_nokyc_swap` | No | Create an instant non-custodial cross-chain No-KYC swap order returning a one-time deposit address |
| `build_solana_swap_tx` | Yes | Build an unsigned base64 Solana `VersionedTransaction` (0.40% fee) ready for local signing |
| `build_bridge_tx` | Yes | Build an unsigned LI.FI + deBridge same-chain EVM DEX or bidirectional EVM ↔ Solana bridge transaction (~5–30s, 0.40% fee, optional `provider: auto|lifi|debridge`) |
| `check_swap_status` | Yes | Poll real-time status & payout hash for ChangeNOW orders, deBridge/LI.FI EVM tx hashes, or Solana bridge signatures |

Also exposes MCP **Prompts** (`no_kyc_cross_chain_swap`, `cheapest_solana_dex_swap`, `evm_solana_fast_bridge`, `check_order_status`) and **Resources** (`nokyc://fees`, `nokyc://bridge-chains`, `nokyc://endpoints`).

---

## Public Zero-Key REST API v2.2

Base URL: `https://api.nokyccryptoswap.com` (Edge cached via Cloudflare Cache API, CORS `*`)

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/v1/health` | Service status, version (`2.2.0`), & endpoint directory |
| `GET` | `/v1/prices?symbols=btc,sol` | Edge-cached (60s) USD/EUR spot prices for 30+ coins (Kraken primary) |
| `GET` | `/v1/tokens?q=PENGU&group=all` | Search 920+ coins, EVM DEX tokens (`group=evm`), or any Solana Contract Address (CA) (cached 300s) |
| `GET` | `/v1/min-amount?from=btc&to=sol` | Live minimum input amount & `requiresExtraId` flag (cached 300s) |
| `GET` | `/v1/quote?from=sol&to=usdc&amount=1` | Auto-routed live swap quote (Solana DEX / LI.FI+deBridge EVM / No-KYC, cached 5s) |
| `POST` | `/v1/swap/solana` | Build unsigned base64 Solana DEX swap tx (0.40% fee) |
| `POST` | `/v1/swap/nokyc` | Create instant No-KYC cross-chain swap order |
| `POST` | `/v1/swap/bridge` | Build unsigned LI.FI + deBridge same-chain EVM DEX or EVM ↔ Solana bridge tx (~5–30s, 0.40%) |
| `GET` | `/v1/status/:orderId` | Live status & payout tx hash (ChangeNOW / deBridge / LI.FI / Solana txHash) |

### Supported Bridge Chain IDs (`POST /v1/swap/bridge`)

| Chain | Chain ID | Native Token Address |
| --- | --- | --- |
| Ethereum Mainnet | `1` | `0x0000000000000000000000000000000000000000` |
| Optimism | `10` | `0x0000000000000000000000000000000000000000` |
| BNB Smart Chain (BSC) | `56` | `0x0000000000000000000000000000000000000000` |
| Polygon | `137` | `0x0000000000000000000000000000000000000000` |
| Base | `8453` | `0x0000000000000000000000000000000000000000` |
| Arbitrum One | `42161` | `0x0000000000000000000000000000000000000000` |
| Avalanche C-Chain | `43114` | `0x0000000000000000000000000000000000000000` |
| Solana | `7565164` | `11111111111111111111111111111111` |

### Example: Live Quote & Min-Amount Check (`curl`)

```bash
curl "https://api.nokyccryptoswap.com/v1/min-amount?from=btc&to=sol"
curl "https://api.nokyccryptoswap.com/v1/quote?from=btc&to=sol&amount=0.05"
```

See runnable scripts in [`examples/solana_swap.py`](examples/solana_swap.py) and [`examples/nokyc_swap.mjs`](examples/nokyc_swap.mjs).

---

## Free Embeddable Swapper Widget

Customize your pair, currency, dark/transparent background, and partner tag visually at **[nokyccryptoswap.com/developers#embed](https://nokyccryptoswap.com/developers#embed)**, or drop in 1 line of HTML:

```html
<iframe
  id="nkcs-embed"
  src="https://nokyccryptoswap.com/embed?from=btc&to=sol&amount=0.05&theme=dark"
  width="100%"
  height="760"
  style="max-width:480px;border:0;border-radius:20px;overflow:hidden;background:#07090f;"
  allow="clipboard-read; clipboard-write"
  referrerpolicy="no-referrer"
  loading="lazy"
  title="NoKycCryptoSwap Instant Widget"
></iframe>
```

---

## Security & Non-Custodial Guarantee

- **Zero Custody:** All Solana DEX and EVM bridge endpoints return **unsigned transactions**. Private keys never leave your local signer or hardware wallet.
- **Transparent Fees:** 0.40% on Solana DEX & EVM-SOL Bridge (less than half of Phantom's 0.85% and MetaMask's 0.875%), included transparently in every live quote.
- **Edge Rate Limiting & No API Key Needed:** Protected at the Cloudflare Edge WAF (20 POST req / 10s per IP) with zero registration required.

---

## License

MIT © 2026 [NoKycCryptoSwap](https://nokyccryptoswap.com/)
