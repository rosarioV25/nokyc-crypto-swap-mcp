/**
 * NoKycCryptoSwap — Zero-Key Cross-Chain No-KYC Quote & Order Example (Node 18+)
 * Docs: https://nokyccryptoswap.com/developers.html
 */

const API_BASE = "https://api.nokyccryptoswap.com";

async function main() {
  // 1. Live Cross-Chain No-KYC Quote (BTC -> SOL)
  const qRes = await fetch(`${API_BASE}/v1/quote?from=btc&to=sol&amount=0.05`);
  const quote = await qRes.json();
  console.log("Live BTC -> SOL Quote:", JSON.stringify(quote, null, 2));

  // 2. Search any Solana token or Pump.fun Contract Address (CA)
  const tRes = await fetch(`${API_BASE}/v1/tokens?q=PENGU&group=solana`);
  const tokens = await tRes.json();
  console.log("Top PENGU match:", JSON.stringify(tokens.tokens?.[0], null, 2));

  // 3. To create a live No-KYC swap order returning a one-time deposit address:
  // const orderRes = await fetch(`${API_BASE}/v1/swap/nokyc`, {
  //   method: "POST",
  //   headers: { "Content-Type": "application/json" },
  //   body: JSON.stringify({
  //     from: "btc",
  //     to: "sol",
  //     amount: 0.05,
  //     recipientAddress: "YOUR_SOLANA_WALLET_ADDRESS"
  //   })
  // });
  // console.log(await orderRes.json());
}

main().catch(console.error);
