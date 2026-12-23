"""Strategy interface. on_bar receives ONLY closed bars (last element = the bar that just closed) and returns the
desired position for the NEXT bar's open: -1 short, 0 flat, +1 long. It must be a pure function of that history
(plus its own state). The engine, not the strategy, handles fills, costs and risk."""
import importlib


class Strategy:
    name = "base"

    def on_bar(self, bars):  # pragma: no cover
        raise NotImplementedError


class Flat(Strategy):
    name = "flat"

    def on_bar(self, bars):
        return 0


class H1Momentum(Strategy):
    """EXAMPLE ONLY. Pre-registered rule H1 (4h time-series momentum). It was KILLED in LEDGER.md (V3): do not expect profit.
    Included to prove the harness reproduces the backtest signals. At each UTC 4h boundary go with the sign of the prior 240-bar return."""
    name = "h1_momentum_KILLED_example"

    def __init__(self):
        self.target = 0

    def on_bar(self, bars):
        nxt = bars[-1].ts + 60_000
        if (nxt // 60_000) % 240 == 0 and len(bars) >= 240:  # next bar opens at 00/04/08/12/16/20 UTC
            r = bars[-1].c / bars[-240].c - 1
            self.target = (r > 0) - (r < 0)
        return self.target


def load_strategy(spec):
    """'h1' | 'flat' | 'package.module:ClassName' for your own strategy."""
    if spec == "h1":
        return H1Momentum()
    if spec == "flat":
        return Flat()
    mod, cls = spec.split(":")
    return getattr(importlib.import_module(mod), cls)()
