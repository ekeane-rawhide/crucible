"""PaperAccount: one instrument, fixed notional, target-position interface. Orders set at bar close fill at the NEXT bar's open.
Costs: fee_bps per side (default 5 => 10 bps round trip) plus optional slip_bps per fill against you. No compounding."""


class PaperAccount:
    def __init__(self, name, notional=1000.0, fee_bps=5.0, slip_bps=0.0, start_equity=10000.0):
        self.name, self.notional, self.fee, self.slip = name, notional, fee_bps, slip_bps
        self.start_equity = start_equity
        self.side = 0
        self.entry = None
        self.entry_ts = None
        self.pending = None
        self.realized = 0.0
        self.trades = []
        self.last_close = None

    def set_target(self, target):
        self.pending = int(target)

    def fill_at_open(self, bar):
        """Fill any pending target at this bar's open. Returns list of fill events."""
        ev = []
        if self.pending is None:
            return ev
        tgt, self.pending = self.pending, None
        if tgt == self.side:
            return ev
        s = self.slip / 1e4
        if self.side != 0:
            px = bar.o * (1 - self.side * s)
            gross = self.side * (px / self.entry - 1) * 1e4
            net = gross - 2 * self.fee
            pnl = self.notional * net / 1e4
            self.realized += pnl
            t = {"account": self.name, "side": self.side, "entry_ts": self.entry_ts, "exit_ts": bar.ts, "entry": self.entry,
                 "exit": px, "gross_bps": gross, "net_bps": net, "pnl": pnl}
            self.trades.append(t)
            ev.append({"event": "trade", **t})
            self.side, self.entry, self.entry_ts = 0, None, None
        if tgt != 0:
            self.side, self.entry, self.entry_ts = tgt, bar.o * (1 + tgt * s), bar.ts
            ev.append({"event": "entry", "account": self.name, "side": tgt, "ts": bar.ts, "price": self.entry})
        return ev

    def mark(self, bar):
        """Equity at bar close, treating an open position as if closed now (pays the full round-trip fee)."""
        self.last_close = bar.c
        u = 0.0
        if self.side != 0:
            u = self.notional * (self.side * (bar.c / self.entry - 1) * 1e4 - 2 * self.fee) / 1e4
        return self.start_equity + self.realized + u

    def snapshot(self):
        return {k: getattr(self, k) for k in ("name", "side", "entry", "entry_ts", "pending", "realized", "notional", "fee", "slip", "start_equity")}

    def restore(self, d):
        for k in ("side", "entry", "entry_ts", "pending", "realized"):
            setattr(self, k, d[k])
