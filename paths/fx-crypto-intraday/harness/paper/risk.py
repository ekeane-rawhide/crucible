"""Hard limits applied by the engine, not the strategy. Any breach forces target 0 (flat)."""
import os


class Risk:
    def __init__(self, max_daily_loss_bps=100.0, max_trades_per_day=40, stale_seconds=300, kill_file="KILL"):
        self.max_daily_loss_bps, self.max_trades_per_day = max_daily_loss_bps, max_trades_per_day
        self.stale_seconds, self.kill_file = stale_seconds, kill_file

    def killed(self):
        return os.path.exists(self.kill_file)

    def breach(self, acct, day_start_equity, equity, trades_today):
        """Return a reason string if new risk must be blocked today, else None. Loss limit is in bps of the account's notional."""
        loss_bps = (day_start_equity - equity) / acct.notional * 1e4
        if loss_bps >= self.max_daily_loss_bps:
            return f"daily loss {loss_bps:.1f} bps >= {self.max_daily_loss_bps}"
        if trades_today >= self.max_trades_per_day:
            return f"trades today {trades_today} >= {self.max_trades_per_day}"
        return None
