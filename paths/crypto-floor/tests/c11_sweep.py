"""C-11 analyst-choice sweep (/falsify step 5).

Free parameters I chose without noticing in c11_distribution_free.py:
keyspace K=16, word length 4-8, bigram scorer, 400 trials, one seed.
Sweep each across defensible alternatives and report the spread.
"""
import importlib.util, sys, random, io, contextlib
spec = importlib.util.spec_from_file_location("c11", "c11_distribution_free.py")
c11 = importlib.util.module_from_spec(spec); spec.loader.exec_module(c11)

words = c11.harvest()
half = len(words)//2
train, pool = words[:half], words[half:]
scorer = c11.make_scorer(train)

print(f"corpus {len(words)} words\n")
print(f"{'K':>5} {'seed':>6} {'none':>9} {'letters':>9} {'words':>9} {'1/K':>8} {'words/(1/K)':>12}")
print("-"*64)
rows=[]
for K in (4,16,64,256):
    for seed in (1,7,20261221):
        c11.KEYSPACE=K; c11.TRIALS=200; c11.RNG=random.Random(seed)
        msgs=[w for w in pool if 4<=len(w)<=8]; c11.RNG.shuffle(msgs)
        out={}
        for m in ("none","letters","words"):
            adv,_=c11.run(m,msgs,train,scorer); out[m]=adv
        base=1/K
        print(f"{K:>5} {seed:>6} {out['none']:>9.4f} {out['letters']:>9.4f} "
              f"{out['words']:>9.4f} {base:>8.4f} {out['words']/base:>11.2f}x")
        rows.append((K,out))
print()
nones=[o['none'] for _,o in rows]; wordss=[(o['words'])/(1/K) for K,o in rows]
print(f"'none'  advantage across all configs : min {min(nones):.4f} max {max(nones):.4f}")
print(f"'words' advantage as multiple of 1/K : min {min(wordss):.2f}x max {max(wordss):.2f}x")
print()
print("Does the verdict invert under any defensible choice?",
      "YES" if min(nones) < 0.3 else "NO")
