"""C-11 test: is verification asymmetry achievable DISTRIBUTION-FREE?

C-11 claims there is an unclaimed asymmetry - the attacker's inability to
RECOGNISE success - and that it can be made distribution-free, i.e. without
the encrypting party modelling the plaintext distribution.

Two competing models, threshold-free, as /falsify step 2 prefers:
  M1 (the claim)      : attacker advantage stays at 1/K whatever the corpus.
  M2 (the alternative): advantage rises toward 1 as the encoder's modelled
                        distribution diverges from the real one.

Mechanism under test (step 4): the DISTRIBUTION MODEL inside the encoder.
It is swept from "none" (uniform bytes, i.e. genuinely distribution-free)
through partial models to "exact". If advantage does not move, the claim's
mechanism is inert and the test is dead; if it moves, M1 or M2 wins on the
numbers.

Data origin: real English prose harvested from /usr/share/doc on this
machine - text this hypothesis did not generate. The corpus is SPLIT: one
half trains the attacker's language model, the other supplies the secret
messages. The attacker never scores with the same text the message came
from.

Run: python3 -I c11_distribution_free.py
"""

import os
import re
import glob
import math
import random
import hashlib
from collections import Counter

RNG = random.Random(20261221)
KEYSPACE = 16          # low-entropy key: 16 candidate keys -> baseline 1/16
TRIALS = 400


# ---------------------------------------------------------------- corpus
def harvest(limit_files=400):
    """Real English prose from the system's own documentation."""
    words = []
    paths = []
    for pat in ("/usr/share/doc/*/copyright", "/usr/share/doc/*/README*",
                "/usr/share/doc/*/*.md"):
        paths.extend(glob.glob(pat))
    RNG.shuffle(paths)
    for p in paths[:limit_files]:
        try:
            with open(p, encoding="utf-8", errors="ignore") as fh:
                txt = fh.read(20000)
        except OSError:
            continue
        words.extend(w.lower() for w in re.findall(r"[a-z]{4,8}", txt.lower()))
    return words


# ------------------------------------------------------- encoder models
def make_encoder(model, train_words):
    """Return decode(seed)->message for a given distribution model.

    model "none"    : uniform random bytes  (genuinely distribution-free)
    model "letters" : letter-frequency-matched gibberish (partial model)
    model "words"   : sampled from the real word distribution (exact model)
    """
    if model == "none":
        def decode(seed):
            r = random.Random(seed)
            return "".join(chr(r.randrange(97, 123)) for _ in range(6))
        return decode

    if model == "letters":
        letters = Counter("".join(train_words))
        pool = list(letters.keys())
        wts = [letters[c] for c in pool]
        def decode(seed):
            r = random.Random(seed)
            return "".join(r.choices(pool, weights=wts, k=6))
        return decode

    if model == "words":
        vocab = list(Counter(train_words).items())
        pool = [w for w, _ in vocab]
        wts = [c for _, c in vocab]
        def decode(seed):
            r = random.Random(seed)
            return r.choices(pool, weights=wts, k=1)[0]
        return decode

    raise ValueError(model)


# ------------------------------------------------------------- attacker
def make_scorer(train_words):
    """Attacker's language model: bigram log-likelihood from PUBLIC text.

    Trained on the half of the corpus the messages are NOT drawn from.
    """
    bi = Counter()
    uni = Counter()
    for w in train_words:
        s = "^" + w + "$"
        for a, b in zip(s, s[1:]):
            bi[(a, b)] += 1
            uni[a] += 1
    V = 28

    def score(msg):
        s = "^" + msg + "$"
        tot = 0.0
        for a, b in zip(s, s[1:]):
            tot += math.log((bi[(a, b)] + 1) / (uni[a] + V))
        return tot / max(1, len(s) - 1)
    return score


# --------------------------------------------------------------- scheme
def seed_for(key, ctxt):
    return int.from_bytes(
        hashlib.sha256(f"{key}:{ctxt}".encode()).digest()[:8], "big")


def run(model, msgs, train_words, scorer):
    """Attacker advantage: fraction of trials where argmax score is the truth."""
    decode = make_encoder(model, train_words)
    hits = 0
    ties = 0
    for t in range(TRIALS):
        true_key = RNG.randrange(KEYSPACE)
        true_msg = msgs[t % len(msgs)]
        ctxt = t
        cands = []
        for k in range(KEYSPACE):
            cands.append(true_msg if k == true_key else decode(seed_for(k, ctxt)))
        scores = [scorer(c) for c in cands]
        best = max(scores)
        winners = [i for i, s in enumerate(scores) if s == best]
        if true_key in winners:
            if len(winners) == 1:
                hits += 1
            else:
                ties += 1
                hits += 1 / len(winners)
    return hits / TRIALS, ties


def main():
    words = harvest()
    if len(words) < 2000:
        print(f"CORPUS TOO SMALL ({len(words)} words) - test not run.")
        print("Reporting this rather than substituting synthetic text,")
        print("which would make the test self-generated and worthless.")
        return

    half = len(words) // 2
    train_words = words[:half]          # attacker's model + encoder's model
    msg_pool = words[half:]             # secrets come from the other half
    msgs = [w for w in msg_pool if 4 <= len(w) <= 8]
    RNG.shuffle(msgs)

    print(f"Corpus: {len(words)} real words from /usr/share/doc")
    print(f"  attacker/encoder training half : {len(train_words)} words")
    print(f"  message half (disjoint)        : {len(msgs)} words")
    print(f"Keyspace K={KEYSPACE} -> baseline advantage if the attacker")
    print(f"cannot recognise success = 1/K = {1/KEYSPACE:.4f}")
    print(f"Trials per configuration: {TRIALS}\n")

    scorer = make_scorer(train_words)

    print(f"{'encoder model':<12} {'advantage':>10} {'vs 1/K':>9} {'ties':>6}  verdict")
    print("-" * 62)
    results = {}
    for model in ("none", "letters", "words"):
        adv, ties = run(model, msgs, train_words, scorer)
        results[model] = adv
        ratio = adv / (1 / KEYSPACE)
        tag = "attacker wins" if adv > 0.5 else (
              "near baseline" if adv < 2 / KEYSPACE else "partial")
        print(f"{model:<12} {adv:>10.4f} {ratio:>8.1f}x {ties:>6}  {tag}")

    print()
    print("MECHANISM SWEEP (step 4): the encoder's distribution model is the")
    print("thing C-11 says is dispensable. Toggling it moves the advantage")
    print(f"from {results['none']:.4f} (no model) to {results['words']:.4f} (exact model).")
    moved = abs(results["none"] - results["words"]) > 0.1
    print(f"Mechanism inert? {not moved}")
    print()
    print("COMPETING MODELS:")
    print(f"  M1 (C-11: distribution-free works) predicts ~{1/KEYSPACE:.4f} for ALL rows.")
    print(f"  M2 (model mismatch is fatal)       predicts ~1.0 for 'none',")
    print(f"                                      ~{1/KEYSPACE:.4f} for 'words'.")
    winner = "M2" if results["none"] > 0.5 and results["words"] < 2/KEYSPACE else (
             "M1" if results["none"] < 2/KEYSPACE else "neither cleanly")
    print(f"  WINNER ON THE NUMBERS: {winner}")


if __name__ == "__main__":
    main()
