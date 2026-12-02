"""
NoKycCryptoSwap — Zero-Key Solana DEX Quote & Unsigned Transaction Builder (0.40% fee)
Docs: https://nokyccryptoswap.com/developers.html
"""
import json
import urllib.request

API_BASE = "https://api.nokyccryptoswap.com"


def get_quote(from_token: str, to_token: str, amount: float, slippage_bps: int = 50) -> dict:
    url = f"{API_BASE}/v1/quote?from={from_token}&to={to_token}&amount={amount}&slippageBps={slippage_bps}"
    with urllib.request.urlopen(url, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))


def build_unsigned_solana_tx(input_mint: str, output_mint: str, amount: float, user_pubkey: str) -> dict:
    payload = {
        "inputMint": input_mint,
        "outputMint": output_mint,
        "amount": amount,
        "userPublicKey": user_pubkey,
        "slippageBps": 50,
    }
    req = urllib.request.Request(
        f"{API_BASE}/v1/swap/solana",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


if __name__ == "__main__":
    quote = get_quote("sol", "usdc", 1.0)
    print("Live SOL -> USDC Quote (0.40% vs 0.85% Phantom):")
    print(json.dumps(quote, indent=2))
