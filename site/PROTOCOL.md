# Prospective protocol: Origin Margin

## Question and source boundary

Does an exact integer translation by a shared origin improve finite-precision score and ranking preservation for the quadratic Signed MaxSim construction in Killingback, Ingale, Zamani and Musco (arXiv:2607.05803v1, equations 2–12)? Compare the literal raw-ID construction with a centered construction, a pairwise factored-polynomial control and a direct sparse-product control. The source theorem is about exact real arithmetic, and the source explicitly calls its polynomial construction a theoretical tool. Numerical failures do not refute it or measure the trained Fallon model.

The proposed application name is **Origin Margin**. Naming and UI choices may change; the study cohort, endpoints and arithmetic cannot change after scoring without a dated prospective amendment or explicit exploratory label.

## Frozen cohort

Exactly 480 contexts, in nested order: 10 origins × 3 integer gaps × 8 query profiles × 2 weight profiles. Each context has one query and 16 fixed documents. No random seed, external dataset, learned model or evaluation-dependent exclusion.

Origins are `0, 2^4, 2^8, 2^12, 2^16, 2^24, 2^32, 2^48, 2^53, 2^60`. Gaps are `1, 16, 256`. The eight feature offsets are 1…8. Offset t maps to the exact positive integer ID `origin + gap*t`. IDs and origin are decimal strings in saved JSON, never silently cast to JavaScript Number. The centered coordinate is exact integer `ID−origin`, computed before converting to a floating-point scalar. This origin is global context metadata shared by both encoders, independent of the paired query/document or any observed scores. The centered coordinates remain positive integers. The extra metadata and finite domain are explicit; no unrestricted vocabulary-capacity or bit-complexity claim is made.

Query profiles are signed offset/weight pairs:

1. `{1:+1}`
2. `{2:−1}`
3. `{1:+1, 2:−1}`
4. `{1:+1, 3:+1}`
5. `{1:−1, 2:−1, 3:−1}`
6. `{2:+1, 4:−1}`
7. `{4:+1, 6:−1, 8:+1}`
8. `{1:−1, 4:+1, 7:−1}`

The 16 document support profiles, indexed j=0…15, are `[], [1], [2], [3], [4], [5], [6], [7], [8], [1,2], [1,3,5], [2,4,6,8], [1,4,7], [1,2,3,4], [5,6,7,8], [1,2,3,4,5,6,7,8]`. For j mod 3=0, every document sign is positive; for j mod 3=1, every sign is negative; for j mod 3=2, signs are positive on odd offsets and negative on even offsets. Document 0 is empty and still receives the zero sentinel representation.

Weight profile 0 has magnitude 1 everywhere. Profile 1 has the periodic magnitude list `[1/2, 3/2, 2, 1/4, 1, 3/4, 4, 1/2]`. Query offset t uses entry `(t−1) mod 8`. Document j, offset t uses entry `(t+j−1) mod 8`. The signed query/document weight is its specified sign times this magnitude. All weights are exact rational strings; all support entries are nonzero and unique. Every row is ordered by ascending exact integer ID. The frozen JSON stores the actual vectors and metadata, not just a generator seed. Total: 7,680 query-document pairs per method.

## Exact reference

Compute the direct sparse inner product with exact rational arithmetic, joining on exact integer IDs. This is the primary reference for scores and strict document orderings. Separately evaluate the literal quadratic embedding and Signed MaxSim construction with exact rational arithmetic to verify that the bounded inputs instantiate equations 2–12 faithfully. Both checks include the zero sentinel. They are a component-level implementation, not a new theorem or full paper reproduction.

## Numeric methods and operation order

Run each of four methods in binary32 and binary64: eight numerical methods on the identical contexts. No FMA, BLAS, GPU, TF32 or mixed-precision kernel. Binary32 is emulated by rounding each elementary operation through Python struct's IEEE binary32 representation; binary64 uses Python float elementary operations. Preserve exact finite float bit/hex values and explicit non-finite labels in JSON. Do not emit non-standard JSON NaN/Infinity literals. Input conversion, multiplication, addition and subtraction each round separately. Negation changes sign exactly. No implicit higher-precision dot accumulation.

**Raw 3D construction:** convert exact feature ID to dtype x and absolute weight to dtype a. Query embedding is `[a, a*x, a*(x*x)]`, with x*x rounded before multiplication by a. For a document absolute weight b and coordinate y, set C=`b+1` (rounded), then coefficients `[b−C*(y*y), (2*C)*y, −C]`, with each intermediate operation rounded. Multiply corresponding coordinates; sum as `(product0+product1)+product2`, rounding each product and addition. This is one explicit direct numerical realization of the paper, not a claim about unknown released code.

**Centered 3D construction (extension):** use exactly the same arithmetic, replacing each coordinate with exact integer `ID−origin` before conversion. Query and document encoders retain independence given the shared origin and use the same number of 3D embeddings. It is representation recentering, not learned centering or a fitted transform.

For raw and centered methods, include zero vector/sign +1 as the first document candidate; remaining candidates are in ascending original integer ID. Select by the magnitude-channel inner product. Ties select the first candidate, an authored deterministic policy. The exact theorem's matches have unique maxima; finite-precision ties may change routing and must be reported. Multiply the selected magnitude score by query sign and selected document sign, then accumulate contributions in ascending query ID order. Do not apply the signs before argmax.

**Factored pairwise control:** for each original query/document ID pair, compute exact integer delta=`queryID−documentID`, then convert delta to dtype. Evaluate `a*(b−(b+1)*(delta*delta))` with rounded delta square, b+1, product, subtraction and final multiplication, in that order. Select the same zero-first magnitude argmax and apply signs afterward. This removes expanded-coefficient cancellation but requires pairwise original integer IDs; it sacrifices the independent 3D embedding interface. It is a strong control, not claimed to solve approximate multi-vector search or preserve the source representation interface.

**Direct sparse dtype control:** join on exact original integer IDs and sum signed weight products in ascending query ID order, rounding multiplication and each addition in the chosen dtype. Missing IDs contribute exact zero. This is the strongest simple practical control for these authored sparse inputs; compare it alongside the embedding methods. Its original-ID storage/access differs, so do not claim equal memory or retrieval cost.

**Non-finite handling:** preserve any overflow, infinity or NaN in arithmetic logs. If any candidate magnitude in a query row is non-finite, mark the row and document score unsupported, rather than silently ignoring candidates or treating them as zero. If a signed contribution or accumulated total is non-finite, mark the document score unsupported. Unsupported scores cannot establish a ranking. Distinguish invalid arithmetic from an ordinary finite score discrepancy. No timeout or failing case is discarded.

## Endpoints and denominators

Primary score endpoint: number of the 7,680 document scores per numerical method that do not exactly equal the exact rational sparse reference. Unsupported scores count as failures and are reported separately. Exact equality is intentional: this audits the source's exact-recovery construction, not a production relevance tolerance. Also report exact rational absolute error for finite scores, maximum finite error and per-origin/gap/profile counts. Do not quietly introduce a tolerance after looking at outcomes.

Primary ranking endpoint: for each context, enumerate every ordered document pair (a,b) for which exact score(a)>exact score(b). A numerical method succeeds only if both scores are supported/finite and numeric score(a)>numeric score(b). Report strict reversals, collapsed ties and unsupported comparisons separately, plus their sum and the exact number of target strict pairs. Do not break method ties by document ID to conceal lost distinctions. Each unordered exact-distinct pair contributes once. Exact ties are excluded from this primary denominator; report spurious splitting of exact ties separately.

For each dtype separately, compare centered versus raw strict-ranking failure counts context by context: improved, equal and worsened across all 480 contexts. Report score-error comparisons separately. Do not average binary32 and binary64 into one success rate. Include all controls, ties, negative outcomes and unsupported contexts.

Secondary diagnostics: record complete per-document candidate magnitude matrices, selected candidate IDs/signs, per-query signed contributions, exact target score, computed score and ranking failures. Retain encoded vectors or enough exact arithmetic inputs and operation descriptions to reconstruct each dot product. Browser replay may show derived presentation calculations only when labeled; it must not imply a Python/GPU/model run.

## Hypothesis, budget and stopping

Prospective hypothesis: translating before floating-point conversion will reduce raw-ID cancellation and improve score/ranking preservation, especially for binary64. Centering need not eliminate binary32 failures at larger within-context spans. Factored and sparse controls may do better; preserve that result. Very large raw coordinates can overflow binary32; unsupported results are an intended endpoint, not grounds for shortening the cohort.

Run all 480 contexts, all 16 documents, all eight numerical methods and exact references. No stopping based on results, tuning of origins/gaps or selected-case removal. Record commands, interpreter/platform, elapsed time, first failures and deviations. There are no sampling-based confidence intervals: results describe this complete fixed authored cohort and do not estimate natural retrieval performance. No latency or speedup comparison is planned; methods have different access/storage requirements.

Independent validation: implement a separate exact sparse reference and explicit binary rounding simulator using rational/integer arithmetic rather than producer dtype helpers. Check all contexts, candidate matrices, score/ranking counts and finite/non-finite classifications. Use analytic fixtures, invalid input rejection and eight planted corruptions covering inputs, dtype arithmetic, candidate/argmax/sign, score, ranking and denominators. Document shared formula/runtime assumptions. Preserve first checker failures. Perform a clean local rerun and compare every scientific output byte; separately perform two fresh Linux runs and independent checks, retaining any cross-version/platform differences.

## Application and reporting

Build a saved-case numerical witness explorer: choose a context and document, compare raw/centered/factored/sparse scores with exact reference, inspect magnitude routing and signed contributions, view a lost or reversed document comparison, and export original case JSON plus a complete numerical audit CSV. Exact integer IDs must remain intact. Explain where origin metadata is used and why the pairwise controls have different interfaces.

Keep the paper's trained-model scores, exact-real theorem and this numerical experiment visibly separate. No invented empirical replication, novel theorem, Fallon defect, learned negation result, security claim, MS opening or funding claim. The source already labels its construction theoretical. A negative result or a sparse-control win is a valid outcome. Website, native exports, browser states, desktop/phone/accessibility/error recovery and deployment proof remain required before publication is counted. All outreach remains held.
