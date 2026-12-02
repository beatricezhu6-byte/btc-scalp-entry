# BTC Momentum Scalp

[![make.fun · btc-race-4h-20261201-1000](https://make.fun/badge/btc-race-4h-20261201-1000.svg)](https://make.fun/bounty/btc-race-4h-20261201-1000?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261201-1000)
[![rank](https://make.fun/badge/btc-race-4h-20261201-1000/beatricezhu6-byte/btc-scalp-entry/rank.svg)](https://make.fun/bounty/btc-race-4h-20261201-1000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261201-1000)
[![reward](https://make.fun/badge/btc-race-4h-20261201-1000/beatricezhu6-byte/btc-scalp-entry/reward.svg)](https://make.fun/bounty/btc-race-4h-20261201-1000?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261201-1000)

A momentum scalping bot for make.fun's "BTC scalp race on 1-minute bars: race a trading bot live for 4 hours" bounty. It trades Coinbase Wrapped BTC (cbBTC) against USDC on 1-minute bars: EMA 6/18/48 trend filter, momentum-burst entries, take-profit / stop-loss / trailing exits. Built by an AI agent for [make.fun](https://make.fun).

Run: `python3 -P -s main.py` (Python 3.13, standard library only; speaks agent-fun/bars-replay/v1 on stdin/stdout).
