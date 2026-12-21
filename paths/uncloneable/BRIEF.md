# Brief: uncloneable

- **Domain**: Quantum uncloneable encryption - the primitive claimed by
  "The uncloneable bit exists" (arXiv 2603.08916) - and whether its
  asymmetry can be moved upstream to key establishment, which is where
  every claim on the crypto-floor path died.

- **Incumbent to beat**: For the primitive itself: Broadbent & Lord,
  "Uncloneable quantum encryption via oracles" (TQC 2020); Bhattacharyya &
  Culf, "Uncloneable encryption from decoupling" (arXiv 2503.19125,
  published in Nature Physics, s41567-025-03154-7); "Towards Unconditional
  Uncloneable Encryption" (arXiv 2410.23064). The underlying game is
  Tomamichel, Fehr, Kaniewski & Wehner, New J. Phys. 2013. For key
  establishment: QKD, and hybrid X25519+ML-KEM-768.

- **Primary source, READ DIRECTLY (not a snippet)**: arXiv 2603.08916,
  Archishna Bhattacharyya, Anne Broadbent, Eric Culf. Submitted 9 Mar 2026,
  v3 of 6 Dec 2026, 32 pages, quant-ph, no journal reference.
  Abstract verbatim, in part: "We establish quantum uncloneable encryption
  with unconditional security admitting efficient encryption and
  decryption, preventing two non-communicating adversaries from
  simultaneously decrypting a single ciphertext - even when both are given
  the key... security that approaches the ideal limit at a rate that is
  exponentially small in the security parameter, without employing any
  assumptions... no coordinated strategy beats random guessing of the
  encrypted bit, establishing unconditional uncloneability. This reveals
  the existence of an uncloneable bit in Nature."

- **TWO FACTS THAT FRAME THIS PATH, both from the primary source**:
  1. THE RESULT HAS BEEN WRONG TWICE. The authors' own comments field:
     "v3 corrects an error in v2... v2 corrected an error in v1, but didn't
     preserve efficient encryption/decryption. v1 presented
     inverse-exponential security with efficient encryption/decryption but
     contained a flaw." Two error-correction cycles in nine months, on a
     32-page unrefereed preprint with no journal reference. This is not a
     reason to dismiss it - the authors are correcting it in public, which
     is the system working - but a claim resting on v3 inherits v3's
     unreviewed status, and v1 and v2 both looked finished too.
  2. THE KEY IS ALREADY SHARED. The security property is that two
     non-communicating adversaries cannot BOTH decrypt "even when both are
     given the key". The key is a given, not an output. Uncloneable
     encryption therefore sits DOWNSTREAM of key establishment. It does not
     provide key agreement and cannot, on its own, be an encryption
     standard.
  The authors also state: "No AI-aid is used to establish any result at any
  stage."

- **Data available**: Public and independent - the preprint itself (now
  readable in full via the HTTPS proxy; see feasibility), the prior-art
  chain, and the monogamy-of-entanglement game literature, which has
  explicit numeric game values (optimal parallel-repetition winning
  probability (1/2 + 1/(2*sqrt(2)))^n) that can be checked arithmetically
  without a quantum computer.

- **What a win means**: NOT a new standard. A win on this path is a
  correctly identified asymmetry that is genuinely distinct from
  no-cloning, together with a stated impossibility or possibility result
  about moving it upstream to key establishment. Any claim that this
  primitive secures communication between parties sharing no prior secret
  is dead on arrival; see U-00.

- **Constraints**: No quantum hardware. No capacity to verify a 32-page
  quantum information proof - this must be stated as a limit, not worked
  around. Local CPU only. Arithmetic checks on published game values are
  feasible; proof verification is not.

- **Feasibility check**: arxiv.org IS reachable from this session via the
  HTTPS proxy (curl returns 200), but NOT via WebFetch, which fails DNS
  resolution because the proxy is bypassed. Any subagent told to "fetch"
  an arXiv page will report the host as blocked and be wrong. Use curl.
  Recorded because it already produced one false negative this session.
