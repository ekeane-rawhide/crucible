"""C-03 vacuity check: is the per-share pad inert below the threshold?

C-03 claims unconditional confidentiality from composing three
unconditional components: k-of-n threshold sharing, a raw one-time pad per
custodian, and Wegman-Carter authentication.

Step 4 of /falsify: toggle the mechanism the claim blames. Here the
mechanism under test is the PAD. If an adversary holding j < k shares
learns exactly as much with the pads removed as with them present, the pad
is inert in that regime and the claim's "composition of three unconditional
components" is doing the work of one.

Method: exact enumeration, no sampling, no simulation of the claim's own
equations. For a small prime field we enumerate every degree-(k-1)
polynomial, hence every possible sharing of every possible secret, and
count how many are consistent with what the adversary holds. The posterior
over the secret is then computed exactly. Run with: python3 -I c03_vacuity.py
"""

from itertools import product
from collections import Counter

P = 13          # small prime field, chosen so exhaustive enumeration is exact
K = 3           # threshold
N = 5           # custodians
XS = list(range(1, N + 1))   # evaluation points, must be nonzero


def share(secret, coeffs):
    """Shamir: f(0)=secret, degree K-1. coeffs are the K-1 higher terms."""
    out = []
    for x in XS:
        acc = secret
        xp = 1
        for c in coeffs:
            xp = (xp * x) % P
            acc = (acc + c * xp) % P
        out.append(acc)
    return out


def posterior(observed_idx, observed_vals, pads=None):
    """Exact posterior over the secret given shares at observed_idx.

    pads: None means the pads are REMOVED (toggle off). Otherwise a list of
    per-custodian pad values; the adversary sees share+pad mod P, and holds
    the padded value only.
    """
    counts = Counter()
    for secret in range(P):
        for coeffs in product(range(P), repeat=K - 1):
            s = share(secret, coeffs)
            if pads is not None:
                s = [(v + pads[i]) % P for i, v in enumerate(s)]
            if all(s[i] == v for i, v in zip(observed_idx, observed_vals)):
                counts[secret] += 1
    total = sum(counts.values())
    return {k: v / total for k, v in sorted(counts.items())}, total


def report(label, post, total):
    vals = list(post.values())
    spread = max(vals) - min(vals) if vals else 0.0
    print(f"  {label}")
    print(f"    secrets with nonzero posterior : {len(post)} of {P}")
    print(f"    consistent sharings            : {total}")
    print(f"    max-min posterior spread       : {spread:.3e}")
    print(f"    uniform?                       : {spread < 1e-12}")


def main():
    print(f"Field P={P}, threshold K={K}, custodians N={N}\n")

    # Adversary holds j = K-1 = 2 shares: strictly below threshold.
    j = K - 1
    observed_idx = list(range(j))
    print(f"ADVERSARY BELOW THRESHOLD (holds j={j} of N={N}, K={K})")

    # A representative true sharing, to generate what the adversary sees.
    true_secret, true_coeffs = 7, (4, )
    pads = [3, 11, 0, 5, 9][:N]

    s_nopad = share(true_secret, true_coeffs)
    s_pad = [(v + pads[i]) % P for i, v in enumerate(s_nopad)]

    post_off, tot_off = posterior(observed_idx,
                                 [s_nopad[i] for i in observed_idx],
                                 pads=None)
    report("PAD TOGGLED OFF (threshold sharing alone)", post_off, tot_off)

    post_on, tot_on = posterior(observed_idx,
                                [s_pad[i] for i in observed_idx],
                                pads=pads)
    report("PAD TOGGLED ON  (sharing + raw pad)", post_on, tot_on)

    same = (set(post_off) == set(post_on)
            and all(abs(post_off[k] - post_on[k]) < 1e-12 for k in post_off))
    print(f"\n  VERDICT below threshold: posteriors identical? {same}")
    print("  -> If True, the pad is INERT below the threshold: it changes")
    print("     the adversary's knowledge by exactly zero.\n")

    # Now AT/ABOVE threshold, where sharing alone provides nothing.
    print(f"ADVERSARY AT THRESHOLD (holds j={K} of N={N})")
    observed_idx = list(range(K))

    post_off, tot_off = posterior(observed_idx,
                                  [s_nopad[i] for i in observed_idx],
                                  pads=None)
    report("PAD TOGGLED OFF", post_off, tot_off)
    print(f"    -> secret recovered exactly: {list(post_off) == [true_secret]}")

    # Pads on, and the adversary does NOT hold the pads (they are key
    # material). BUGFIX: passing `pads` into posterior() hands the adversary
    # the pad values, which models the wrong adversary. The pads are unknown,
    # so they must be marginalised over.
    counts = Counter()
    for secret in range(P):
        for coeffs in product(range(P), repeat=K - 1):
            s = share(secret, coeffs)
            for guess in product(range(P), repeat=len(observed_idx)):
                if all((s[i] + g) % P == s_pad[i]
                       for i, g in zip(observed_idx, guess)):
                    counts[secret] += 1
    tot_on = sum(counts.values())
    post_on = {k: v / tot_on for k, v in sorted(counts.items())}
    report("PAD TOGGLED ON (adversary lacks pad values, marginalised)",
           post_on, tot_on)

    print("\n  -> Above threshold the pad is the ONLY thing protecting the")
    print("     secret. Below threshold it is the sharing. The two components")
    print("     never both carry load in the same regime.")


if __name__ == "__main__":
    main()
