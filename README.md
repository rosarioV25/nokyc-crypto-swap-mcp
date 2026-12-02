# NoKycCryptoSwap — Zero-Key Crypto Swap REST API & Remote MCP Server

[![Official MCP Registry](https://img.shields.io/badge/MCP%20Registry-com.nokyccryptoswap%2Fswap-10b981?style=flat-square)](https://registry.modelcontextprotocol.io/v0.1/servers?search=nokyccryptoswap)
[![Glama Verified](https://img.shields.io/badge/Glama.ai-Verified%20MCP-38bdf8?style=flat-square)](https://glama.ai/mcp/connectors/com.nokyccryptoswap.mcp/no-kyc-crypto-swap-no-kyc-crypto-swap-and-040-solana-dex)
[![Zero API Key](https://img.shields.io/badge/Auth-Zero%20API%20Key-8b5cf6?style=flat-square)](https://nokyccryptoswap.com/developers.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](LICENSE)

> **Non-custodial, zero-API-key crypto swap infrastructure for AI agents, trading bots, and Web3 developers.**
> - **920+ Cross-Chain No-KYC Coins**: BTC, USDT (TRC20/ERC20/SOL), TON, ETH, XRP, XMR, LTC, DOGE, SUI, BNB & more.
> - **0.40% Solana DEX Aggregation** *(53% cheaper than Phantom's 0.85% built-in swap)* — supports **any SPL token or Pump.fun Contract Address (CA)**.
> - **~30-Second EVM ↔ Solana Fast Bridge** (0.40% fee) across Base, Arbitrum, Ethereum, BSC, Polygon, Optimism, and Avalanche.
> - **100% Non-Custodial**: Never touches private keys — returns unsigned transactions (`VersionedTransaction` / EVM calldata) or one-time deposit addresses.

- **Web Swapper:** [https://nokyccryptoswap.com](https://nokyccryptoswap.com/)
- **Telegram Mini App & Bot:** [@NoKycCryptoSwapBot](https://t.me/NoKycCryptoSwapBot)
- **Developer Docs:** [https://nokyccryptoswap.com/developers.html](https://nokyccryptoswap.com/developers.html)
- **Remote MCP Endpoint:** `https://mcp.nokyccryptoswap.com/mcp`
- **Public REST API:** `https://api.nokyccryptoswap.com`
- **OpenAPI 3.1 Spec:** [openapi.json](https://nokyccryptoswap.com/openapi.json) | **LLM Context:** [llms.txt](https://nokyccryptoswap.com/llms.txt)

---

## Quick Start: Remote MCP Server (Zero Install, Zero Key)

Connect any MCP-compatible AI agent (**Claude Desktop**, **Cursor**, **Windsurf**, **OpenAI Agents SDK**, **LangChain**, **CrewAI**) directly over Streamable HTTP:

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

### Available MCP Tools (6)

| Tool | Description |
| --- | --- |
| `search_tokens` | Search 920+ cross-chain coins or **any Solana SPL / Pump.fun mint CA** with live USD prices |
| `get_swap_quote` | Live quote across Solana DEX (0.40%), EVM ↔ SOL Bridge (0.40%), or 740+ No-KYC cross-chain pairs |
| `create_nokyc_swap` | Create an instant non-custodial cross-chain No-KYC swap order returning a one-time deposit address |
| `build_solana_swap_tx` | Build an unsigned base64 Solana `VersionedTransaction` (0.40% fee) ready for local signing |
| `build_bridge_tx` | Build an unsigned fast (~30s) EVM ↔ Solana cross-chain bridge transaction (0.40% fee) |
| `check_swap_status` | Poll real-time confirmation & payout hash for any No-KYC cross-chain swap order |

---

## Public Zero-Key REST API

Base URL: `https://api.nokyccryptoswap.com`

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/v1/health` | Service status & endpoint directory |
| `GET` | `/v1/tokens?q=PENGU` | Search 920+ coins or any Solana Contract Address (CA) |
| `GET` | `/v1/quote?from=sol&to=usdc&amount=1` | Auto-routed live swap quote |
| `POST` | `/v1/swap/solana` | Build unsigned base64 Solana DEX swap tx (0.40% fee) |
| `POST` | `/v1/swap/nokyc` | Create instant No-KYC cross-chain swap order |
| `POST` | `/v1/swap/bridge` | Build unsigned EVM ↔ Solana fast bridge tx (~30s) |
| `GET` | `/v1/status/:orderId` | Live status & payout tx hash |

### Example: Live Quote (`curl`)

```bash
curl "https://api.nokyccryptoswap.com/v1/quote?from=btc&to=sol&amount=0.05"
```

See runnable scripts in [`examples/solana_swap.py`](examples/solana_swap.py) and [`examples/nokyc_swap.mjs`](examples/nokyc_swap.mjs).

---

## Security & Non-Custodial Guarantee

- **Zero Custody:** All Solana DEX and EVM bridge endpoints return **unsigned transactions**. Private keys never leave your local signer or hardware wallet.
- **Transparent Fees:** 0.40% on Solana DEX & EVM-SOL Bridge (less than half of Phantom's 0.85% and MetaMask's 0.875%), included transparently in every live quote.
- **No Account / No API Key Needed:** Rate-limited fairly at the Cloudflare edge for autonomous bots and AI agents.

---

## License

MIT © 2026 [NoKycCryptoSwap](https://nokyccryptoswap.com/)
