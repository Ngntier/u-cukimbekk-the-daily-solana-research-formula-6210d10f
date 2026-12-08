"""Daily Solana research formula: writes the formula to entry.txt."""

import os

FORMULA = (
    "DAILY SOLANA LOOP, 07:00 UTC cron. "
    "1) PULL: CoinGecko Pro price/vol, Helius RPC whale transfers, Birdeye DEX flow, "
    "SolanaFM validators, LunarCrush sentiment, DefiLlama TVL. "
    "2) SCORE: GPT-4o-mini sums news; z-scores vs 30d baseline. "
    "3) DECIDE: alert if |24h price|>8%, volume z>2.5, TVL +/-15%, whale >$5M. "
    "4) ALERT: Telegram + PagerDuty sev-2; dedup (signal,token) 4h, 30min cooldown, "
    "max 5/day, low-sev muted overnight. "
    "5) LOG: Postgres + daily brief; Sunday=baseline-only. "
    "FAILSAFE: 10s timeout, 3 retries exp backoff; missing feed=last good + STALE; "
    "$2/day cap; 2 feeds down=page, halt alerts."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
