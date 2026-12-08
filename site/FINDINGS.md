# Origin Margin: a bounded precision audit of a theoretical retrieval construction

The paper's quadratic Signed MaxSim construction exactly recovered every sparse inner product in rational arithmetic on this authored cohort. Its direct floating-point realization was sensitive to large feature IDs. Translating IDs by a shared origin improved preservation, but did not fully solve binary32 rounding. Pairwise factored evaluation and direct sparse multiplication were the strongest controls and preserved every tested score and ordering.

This is a numerical component study of equations 2–12 in Killingback, Ingale, Zamani and Musco, arXiv:2607.05803v1. The source explicitly calls the polynomial construction a theoretical tool. These observations do not refute its exact-real theorem, reproduce the trained Fallon model, or estimate natural retrieval performance.

## Frozen inputs and reference

The source ledger, full cohort and protocol were sealed in commit `689d4432698bc21155221ec7653cc6586cc7929e` before numerical implementation or evaluation. The complete finite cohort contains 480 contexts: ten global origins, three within-context gaps, eight signed query profiles and two exact dyadic weight profiles. Every context contains sixteen fixed documents. Original feature IDs remain exact integer strings. All four numerical methods were run in binary32 and binary64, for eight methods and 7,680 document scores per method.

Exact rational sparse products are the score reference. A separately evaluated exact quadratic Signed MaxSim construction matched all 7,680 reference scores. Across the cohort there are 37,980 exact strict document comparisons and 19,620 exact tied pairs, totaling 57,600 pairs (120 per context). Primary ranking failures count a reversal, a collapsed strict comparison or an unsupported comparison. Exact ties are not included in that primary denominator.

## Observed numerical results

| Method | Score errors / 7,680 | Strict-ranking failures / 37,980 | Reversals | Collapsed ties | Unsupported scores |
|---|---:|---:|---:|---:|---:|
| Raw 3D, binary32 | 2,456 | 24,728 | 543 | 24,185 | 0 |
| Centered 3D, binary32 | 50 | 20 | 0 | 20 | 0 |
| Factored pairwise, binary32 | 0 | 0 | 0 | 0 | 0 |
| Direct sparse, binary32 | 0 | 0 | 0 | 0 | 0 |
| Raw 3D, binary64 | 1,440 | 14,103 | 537 | 13,566 | 0 |
| Centered 3D, binary64 | 0 | 0 | 0 | 0 | 0 |
| Factored pairwise, binary64 | 0 | 0 | 0 | 0 | 0 |
| Direct sparse, binary64 | 0 | 0 | 0 | 0 | 0 |

Centered versus raw, context by context:

| Dtype | Fewer strict-ranking failures | Equal | More failures |
|---|---:|---:|---:|
| Binary32 | 336 | 144 | 0 |
| Binary64 | 192 | 288 | 0 |

The corresponding comparison of score-error counts is binary32 337 improved / 143 equal / 0 worsened, and binary64 192 / 288 / 0. The binary32 centered method still has ranking failures in ten contexts. The maximum finite absolute score error is 1 for centered binary32. Raw binary32's maximum is 36,283,883,716,604; raw binary64's is 5,312,662,293,228,350,865,405. These compare different rounded evaluations; binary64 is not claimed worse overall because its largest absolute outlier is larger.

Raw binary32 also splits 508 exact tied pairs; raw binary64 splits 578. Centered and both alternative controls split none in this cohort. A deterministic tie-break would hide some failed strict comparisons, so no document-ID tie-break is credited as preserved ranking.

No method produced a non-finite candidate or unsupported score in the fixed inputs. The prospectively specified non-finite handling therefore remains an implemented boundary, not a claimed observed overflow. The initial hypothesis allowed overflow but did not require it. No cases were added or enlarged to manufacture such a result.

## Meaning and costs

The centered extension subtracts the same exact integer origin before each encoder converts its ID to a floating-point coordinate. It retains the source's independent three-dimensional embedding interface given that shared metadata. It is useful here because large absolute IDs need not represent large distances between features. It does not remove all cancellation from expanded polynomial terms when within-context coordinates become wider.

The factored control computes the exact integer ID difference before its floating-point polynomial operations. It avoids expanded coefficient cancellation but requires pairwise access to original IDs, sacrificing the independent 3D dot-product interface. Direct sparse multiplication joins exact IDs directly. Both controls are simpler and more accurate on these deliberately sparse inputs; they must remain beside the extension. No equal-memory, matched-latency, speedup, approximate-index compatibility or production retrieval claim is made.

The weights and scores are small dyadic rationals. This helps the sparse control retain exact scores and limits generalization. All feature supports are authored and tiny; no learned representation, corpus or natural-language query is evaluated. The shared origin is finite-domain side information, not a solution to unrestricted vocabulary or finite-bit representation bounds.

## Checks and first failures

The producer's first complete scoring run passed without a scientific execution failure. Logs and interpreter/platform/elapsed-time evidence are retained privately. The original run used CPython 3.14.7 on macOS arm64, with explicitly rounded scalar operations: struct-based binary32 emulation and native binary64, no fused multiply-add, BLAS, GPU, TF32 or learned model.

The independently written checker uses exact nested sparse joins, a factored rational polynomial oracle and integer nearest-even IEEE rounding. It imports neither the producer nor struct/NumPy and does not use native floating arithmetic to compute simulated results. It checked all 480 contexts, eight methods, 7,680 scores per method, candidate values, encoded vectors, selected routes/signs, contributions, score errors, all ranking lists and every grouped summary. Float decoding/conversion is used to read saved representations. Shared equations and declared operation order remain assumptions. Signed-zero bit distinctions are excluded from numerical equality checking, consistent with score/ranking endpoints; producer outputs still retain them.

Eight planted corruptions were rejected: input identity, dtype candidate value, argmax, selected sign, signed contribution, final score, ranking count and denominator. The first independent check passed. Eight analytic input pairs were checked across all eight methods (64 checks), eight IEEE rounding-boundary fixtures passed, and twelve invalid input fixtures were rejected. The first control run passed.

A clean local rerun and byte comparison are recorded separately; claim success only from analysis/clean-comparison.json. Fresh Linux runs, browser QA, exports and deployment are not established by the local study. They remain required before publication is counted.

Two source-acquisition/serialization mistakes occurred before the seal: optional bs4 was unavailable, so standard HTMLParser was used; an apostrophe needed explicit percent escaping when saving a tool result. Neither executed a study or changed frozen inputs. There was no post-outcome cohort or endpoint adjustment.

## Source result versus this study

The paper reports trained-model nDCG@10 gains on three synthetic retrieval benchmarks. Its Different Vocabulary 0.597→1.000 and Negation Only 0.008→0.788 results are authors' measurements, not ours. Training uses normalized learned vectors and real-valued scalar weights; the exact proof construction uses unnormalized polynomial vectors and ±1 signs. This study is about numerical realization of that construction and does not diagnose Fallon or ordinary trained ColBERT embeddings.

All 21 source pages, sections 1–8, equations 1–24, full proofs, Figure 1, Tables 1–2, disclosures and references 1–33 were read before experiment design. No appendix is present. No direct selected-paper code, model or dataset release was verified in the scoped searches. Source PDFs and figures remain private/link-only. See SOURCE_LEDGER.md for precise coverage, acquisition hashes, licensing and missing artifacts.

## Clean reproduction and concrete witnesses

The clean local rerun passed its independent check and matched every byte of all 481 scientific files (480 cases plus summary). Private proof: analysis/clean-comparison.json. Fresh Linux and deployment remain pending.

Case 289 uses origin 4,294,967,296, gap 1 and a single query feature at exact ID 4,294,967,297 with weight +1. Document 0 is empty and scores exactly 0; document 1 scores −1; document 9 scores +1. Raw binary64 returns 0 for all three. Centered binary64, factored binary64 and direct sparse binary64 retain −1, 0 and +1.

Case 46 is the extension's counterexample: origin 0, gap 256, query profile 6 and dyadic weights. Query IDs 1,024 / 1,536 / 2,048 have weights 1/4 / −3/4 / 1/2. Documents 6 and 14 score exactly −3/16, above document 8 at −1/4. Centered binary32 rounds all three to −1/4, collapsing two strict comparisons. Centered binary64 and both binary32 pairwise controls retain those distinctions. The same within-context pattern repeats under ten origins, accounting for all twenty remaining centered binary32 ranking failures.
