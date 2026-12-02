import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars

SYM = "CBBTC"
FAST, SLOW, TREND = 6, 18, 48
TP, SL, TRAIL_TRIG, TRAIL_DROP, MAX_HOLD = 1.008, 0.996, 1.004, 0.997, 40
MIN_BUY = 100_000_000  # 100 USDC in quote units

closes = []
ema_f = ema_s = ema_t = None
entry_close = None
entry_seq = None
peak_close = None


def ema(prev, price, span):
    if prev is None:
        return price
    a = 2.0 / (span + 1)
    return a * price + (1.0 - a) * prev


def on_batch(state, batch):
    global ema_f, ema_s, ema_t, entry_close, entry_seq, peak_close
    price = state.close(SYM)
    if price is None:
        return []
    closes.append(price)
    ema_f = ema(ema_f, price, FAST)
    ema_s = ema(ema_s, price, SLOW)
    ema_t = ema(ema_t, price, TREND)
    if state.warming_up or len(closes) < TREND + 2:
        return []
    holding = state.positions.get(SYM)
    if holding is None:
        entry_close = entry_seq = peak_close = None
        # momentum burst entry: fast above slow above trend and the last
        # bar closed up by at least 0.05%
        if ema_f > ema_s and ema_s > ema_t and closes[-1] > closes[-2] * 1.0005:
            spend = min(state.cash, state.weight_room(SYM))
            if spend >= MIN_BUY:
                entry_close = price
                entry_seq = state.seq
                peak_close = price
                return [{"side": "buy", "symbol": SYM,
                         "notional_quote_units": int(spend),
                         "max_slippage_bps": 100}]
        return []
    # long: track the peak and exit on target, stop, trailing drop, reversal or age
    if peak_close is None or price > peak_close:
        peak_close = price
    if entry_close is None:
        entry_close = price
        entry_seq = state.seq
    sell = False
    if price >= entry_close * TP:
        sell = True
    elif price <= entry_close * SL:
        sell = True
    elif peak_close >= entry_close * TRAIL_TRIG and price <= peak_close * TRAIL_DROP:
        sell = True
    elif ema_f < ema_s:
        sell = True
    elif entry_seq is not None and state.seq - entry_seq >= MAX_HOLD:
        sell = True
    if sell:
        return [{"side": "sell", "symbol": SYM, "qty": holding.qty,
                 "max_slippage_bps": 100}]
    return []


makefun_bars.run(on_batch)
