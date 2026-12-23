"""P7: point-in-time cross-sectional momentum on USD-M perpetuals. Signals/weights only plus realised hold returns and funding.
Universe at decision time t uses only data through t-1: >=600 valid hours in the trailing 720h, trailing-720h std of hourly log
return >= 20 bps (drops stablecoin/fiat-like pairs), then the top 20 by trailing-720h quote volume."""
import numpy as np, pandas as pd

def load(path="data/pit/panel.npz"):
    z = np.load(path, allow_pickle=False)
    idx = pd.to_datetime(z["idx"], unit="us", utc=True)
    return z["open"].astype(np.float64), z["close"].astype(np.float64), z["qav"].astype(np.float64), z["funding"].astype(np.float64), list(z["syms"]), idx

def periods(path, start, end, lookback=24, hold=8, topn=20, k=4, win=720, min_valid=600, min_std=0.002):
    op, cl, qv, fr, syms, idx = load(path)
    H, S = op.shape
    ok = np.isfinite(cl)
    lr = np.zeros_like(cl); okr = np.zeros(cl.shape, bool)
    okr[1:] = ok[1:] & ok[:-1]; lr[1:][okr[1:]] = np.log(cl[1:][okr[1:]] / cl[:-1][okr[1:]])
    z0 = lambda a, dt: np.vstack([np.zeros((1, S), dt), np.cumsum(a, axis=0, dtype=dt)])
    c_valid, c_ok = z0(ok, np.int32), z0(okr, np.int32)
    c_lr, c_lr2, c_qv = z0(lr, np.float64), z0(lr * lr, np.float64), z0(np.nan_to_num(qv), np.float64)
    opf = pd.DataFrame(op).ffill().values
    t0, t1 = pd.Timestamp(start, tz="UTC"), pd.Timestamp(end, tz="UTC")
    out = []
    for i in np.where((idx >= t0) & (idx <= t1) & (idx.hour % hold == 0))[0]:
        if i < win + lookback or i + hold >= H: continue
        nv = c_valid[i] - c_valid[i - win]; no = c_ok[i] - c_ok[i - win]
        s1 = c_lr[i] - c_lr[i - win]; s2 = c_lr2[i] - c_lr2[i - win]
        with np.errstate(invalid="ignore", divide="ignore"):
            mu = s1 / no; sd = np.sqrt(np.maximum(s2 / no - mu * mu, 0))
        elig = (nv >= min_valid) & (no >= 500) & (sd >= min_std) & ok[i - 1] & np.isfinite(op[i - lookback]) & np.isfinite(op[i])
        cand = np.where(elig)[0]
        if len(cand) < 2 * k + 2: continue
        vol = c_qv[i] - c_qv[i - win]
        cand = cand[np.argsort(-vol[cand])][:topn]
        sig = cl[i - 1, cand] / op[i - lookback, cand] - 1
        order = np.argsort(sig); lo, hi = cand[order[:k]], cand[order[-k:]]
        w = {syms[j]: 0.5 / k for j in hi}; w.update({syms[j]: -0.5 / k for j in lo})        # momentum: long winners, short losers
        ret = {syms[j]: float(opf[i + hold, j] / op[i, j] - 1) for j in cand}
        fund = {syms[j]: float(np.nan_to_num(fr[i + hold, j])) for j in cand}                   # settlement at end of the hold
        out.append({"t": idx[i], "w": w, "ret": ret, "fund": fund, "uni": [syms[j] for j in cand]})
    return out
