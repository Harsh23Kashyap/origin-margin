# Origin Margin

A saved numerical-witness explorer for the quadratic Signed MaxSim construction in *Quantifying and Expanding the Theoretical Capacity of Late-Interaction Retrieval Models* (Killingback, Ingale, Zamani and Musco, arXiv:2607.05803v1).

The app opens an actual saved context, compares raw, shared-origin, factored and sparse methods in binary32/binary64, shows magnitude routing and signed contributions, and exports original JSON or complete selected-method numerical CSV. Browser number formatting is checked against every distinct saved float hex bit pattern. Exact feature IDs remain strings.

## Finding and scope

All 480 contexts and sixteen documents per context were fixed before numerical implementation. Exact rational construction matched all 7,680 sparse reference scores. Raw binary32 lost 24,728 of 37,980 exact strict document comparisons; centered binary32 lost 20. Raw binary64 lost 14,103; centered binary64 lost none. Factored and direct sparse controls preserved all tested scores and orderings in both dtypes. The controls need original-ID access and have different storage/retrieval interfaces.

The source explicitly calls its polynomial construction a theoretical tool. These finite-precision observations do not refute an exact-real theorem, measure learned Fallon/ColBERT behavior, reproduce nDCG/AP results or establish a speedup. All inputs are tiny authored sparse vectors with dyadic weights. No trained model, GPU or corpus is run in the browser or study.

Start with case 289: exact scores −1, 0 and +1 collapse to zero under raw binary64. Then open case 46: centering still loses two binary32 comparisons. The independent checker and clean local rerun passed; fresh Linux evidence must be established separately by the successful release workflow and its downloaded artifacts.

## Reproduce

Python 3.14, no third-party Python packages. Node is used for application syntax and decoding checks. The original native runtime was CPython 3.14.7 on macOS arm64. Binary32 is explicitly rounded via struct; binary64 uses native Python elementary operations. No FMA/BLAS/TF32/GPU.

```sh
python3 study/run.py --out analysis/reproduced
python3 study/check.py analysis/reproduced
python3 study/controls.py
python3 tools/build.py
python3 tools/verify.py
python3 -m http.server 8000 --directory site
```

Compare all 481 files in `analysis/reproduced` with `results`. The workflow runs the study and checker twice in fresh Linux, then compares both runs to every original scientific file. The independent checker uses exact rational joins and integer nearest-even binary rounding, without importing the producer or struct/NumPy. Shared formulas and operation order remain assumptions; signed-zero distinctions are not numerical endpoints.

## Evidence

- `SOURCE_LEDGER.md`: official identity/contact sources, complete 21-page reading coverage, acquisition hashes, licensing, artifact search and missing material.
- `PROTOCOL.md`, `SEAL.json`, `inputs/cases.json`: sealed before implementation and outcomes, in commit 689d4432698bc21155221ec7653cc6586cc7929e.
- `study/`, `results/`: producer, independent checker, analytic/rounding/invalid controls and every saved context.
- `FINDINGS.md`: all controls, negative findings, exact denominators, witnesses, failures and unrun work.
- `READING_NOTES.md`: post-seal clarification of an unverified candidate historical email alias; no cohort or endpoint change.
- `DESIGN.md`, `QA.md`: interface rationale and observed QA scope.
- `PUBLICATION_MANIFEST.json`: reviewed public file identities and excluded private sources/correspondence.

Acquired papers, figures, website snapshots, execution logs and private correspondence are excluded. No source artwork, trained weights or external implementation is redistributed. No faculty affiliation, endorsement, MS availability, admission or funding is implied. No outreach has been sent.
