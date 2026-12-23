"""Summarise a run log. Prints plain numbers and the sample-size warning; makes no claim of edge."""
import json, math, sys
from collections import defaultdict
from datetime import datetime, timezone


def summarise(path):
    tr = defaultdict(list)
    vetoes = llm_calls = llm_err = 0
    lat = []
    for line in open(path):
        e = json.loads(line)
        if e["event"] == "trade":
            tr[e["account"]].append(e)
        elif e["event"] == "llm":
            llm_calls += 1
            vetoes += e["action"] == "veto"
            llm_err += bool(e.get("error"))
            lat.append(e["latency_ms"])
    out = {}
    for name, ts in tr.items():
        net = [t["net_bps"] for t in ts]
        n = len(net)
        mean = sum(net) / n
        sd = math.sqrt(sum((x - mean) ** 2 for x in net) / (n - 1)) if n > 1 else float("nan")
        days = defaultdict(float)
        for t in ts:
            days[datetime.fromtimestamp(t["exit_ts"] / 1000, timezone.utc).date()] += t["pnl"]
        eq = peak = dd = 0.0
        for d in sorted(days):
            eq += days[d]
            peak = max(peak, eq)
            dd = max(dd, peak - eq)
        out[name] = {"trades": n, "net_bps_mean": mean, "net_bps_se": sd / math.sqrt(n) if n > 1 else float("nan"),
                     "gross_bps_mean": sum(t["gross_bps"] for t in ts) / n, "hit_rate": sum(x > 0 for x in net) / n,
                     "total_pnl": sum(t["pnl"] for t in ts), "max_drawdown": dd, "days": len(days)}
    out["llm"] = {"calls": llm_calls, "vetoes": vetoes, "errors": llm_err, "median_latency_ms": sorted(lat)[len(lat) // 2] if lat else None}
    return out


if __name__ == "__main__":
    r = summarise(sys.argv[1])
    print(json.dumps(r, indent=1))
    n = min((v["trades"] for k, v in r.items() if k != "llm"), default=0)
    print(f"\nWARNING: {n} trades. Below ~200 trades (and weeks of days) a mean this size cannot be told from luck. "
          "Treat results as logs, not evidence. Evidence needs a pre-registered rule, forward data only, and an adversary (see LEDGER.md).")
