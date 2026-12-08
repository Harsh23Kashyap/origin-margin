# Source and full-reading ledger

Access and live verification: December 8, 2026. This project is an independent numerical component study of a theoretical construction, not a trained retrieval-model reproduction. No evaluation has been run when this ledger and the protocol are sealed.

## Identity and contact

Cameron Musco, Associate Professor, UMass Amherst Manning College of Information and Computer Sciences. Professional email: cmusco@cs.umass.edu. Official sources:

- https://www.cics.umass.edu/about/directory/cameron-musco — live HTTP 200; all 149 extracted text lines read. The official profile confirms affiliation, title, email, research areas and education.
- https://people.cs.umass.edu/~cmusco/ — live HTTP 200; all 571 extracted text lines read. Research, courses, current students, undergraduate/master's alumni, publications and other writing/projects covered through EOF. A cached Parallel version, 514 Markdown lines, was also read fully; its acquisition date was October 17, so current claims use the separate live acquisition. The live page contains newer publication titles than that cached version.

The home page lists historical master's collaboration, not a current MS recruitment opening or funding offer. No specific prospective-MS application/contact rule was found on the inspected profile/home page. Current opening and availability remain unknown. General non-thesis MS research-route constraints apply separately. Harsh's application/enrollment status and actual required-account Sent history are unknown. All outreach is held; nothing is sent or drafted in Gmail. Sender if later authorized: harsh.kashyap2001@gmail.com. Do not copy meeting/access links from the acquired home page into public deliverables.

Session-local claim passed exact full-name, ID and email/older-MIT-email alias checks against all four current canonical JSON registers. Extended substring scan of those registers and the existing private mail chain/checks returned zero. Canonical files were read, not edited. Details and hashes: private analysis/identity-dedup.json.

## Selected paper and reading coverage

**Quantifying and Expanding the Theoretical Capacity of Late-Interaction Retrieval Models**, Julian Killingback, Varad Ingale, Hamed Zamani and Cameron Musco. arXiv:2607.05803v1, submitted July 7, 2026. This is a relevant recent paper, not a claim that it is the professor's latest publication.

- Abstract/version history: https://arxiv.org/abs/2607.05803v1 — live HTTP 200, all 202 extracted text lines read; inspected history lists v1.
- Exact PDF: https://arxiv.org/pdf/2607.05803v1 — 460,016 bytes, SHA-256 `be53e3dd87b83c9f89163fb7c72ee035ac5539cae9b436a7790f0a13777d51ab`.
- Local extraction: 1,298 lines, all read in consecutive ranges 1–240, 241–480, 481–740, 741–1000 and 1001–EOF.
- All 21 pages rendered at 1,700px maximum dimension and visually inspected, pages 1–21. Figure 1, equations and tables inspected in the renders as well as text.
- Coverage: sections 1–8; Definitions 1.1, 3.1–3.5 and 5.1–5.5; Theorems 3.1–3.3, 4.1, 5.1–5.2; Lemmas 3.1, 5.1–5.2 and their full proofs; equations 1–24 plus unnumbered loss/MLP equations; Figure 1; Tables 1–2; acknowledgments/disclosures and references 1–33. No appendix appears in this version. No numbered algorithm is supplied.

The PDF and figures remain private/link-only. arXiv's primary license link is http://creativecommons.org/licenses/by-nc-nd/4.0/ (CC BY-NC-ND 4.0). No permission to distribute adaptations of its prose/figures is inferred. Public code and diagrams will be authored independently from the mathematical descriptions, with source attribution; no PDF, article text, source artwork or trained weights will be redistributed.

## What the source establishes

Lemma 3.1 uses `p(x)=w−C(x−d)^2`, with `C=w+1`, and coefficient vector `(w−Cd², 2Cd, −C)`. Query vectors are `u_i(1,i,i²)`; document vectors use polynomial coefficients plus a zero vector. Theorem 3.1 exactly reconstructs nonnegative sparse inner products in real arithmetic with independent encoders and representation count tied to support. Theorem 3.2's signed limitation requires fixed embedding dimension and one input-dependent vector per nonzero coordinate, with a fixed finite shared document set. It does not say standard MaxSim can never yield negative scores.

Signed MaxSim (equations 6–12) selects a document embedding by the magnitude-channel inner product, then multiplies by the selected document and query signs. The theoretical construction uses ±1 signs and unnormalized polynomial vectors. Figure 1 illustrates ordinary MaxSim tied at 2.1 versus Signed MaxSim scores 1.0/1.5; these are authors' illustrative scores, not this project's observations. Sections 5.2–5.3 generalize polynomial construction to weighted OR and rank-equivalent positive CNF; they do not settle arbitrary negated CNF.

The strongest reported trained-model example is Table 2: Different Vocabulary nDCG@10 0.597→1.000 and Negation Only 0.008→0.788. Each of three evaluation sets contains 2,000 queries over 100k documents; exhaustive top-1,000 retrieval. AP is limited when far more than 1,000 documents are relevant. Training uses synthetic LIMIT-style data, ModernBERT 149M parameters/768 hidden dimensions, 128-dimensional normalized outputs, five-layer projection and extra real-weight MLP for Fallon, BF16 training/TF32 operations. Learned real weights are not identical to the ±1 theoretical construction. Table 1 reports differing learning rates and 223,640 total steps; text also describes validation-based early stopping. This study will not reinterpret those reporting details or claim to rerun training.

Section 8 explicitly characterizes polynomial embeddings as theoretical tools. An audit of rounding in their direct numerical realization is not a counterexample to the exact-real theorem, evidence of Fallon failure or a production retrieval benchmark.

## Artifact search and implementation scope

The paper and author home page do not identify a direct selected-paper code/data/weight release. Scoped Parallel searches for the exact title, arXiv ID, Signed MaxSim, Fallon and GitHub returned paper summaries and code-request pages but no verified official implementation. The authenticated GitHub API inventory for the author's linked account https://github.com/cnmusco contained five repositories; metadata for all five was read. They concern other projects, not this paper. A repository search for Fallon plus retrieval returned zero. This is a bounded availability finding, not proof no artifact exists. Search results and inventories are retained privately.

No upstream implementation is selected, copied or executed; no upstream commit/license is invented. The planned code directly implements the stated quadratic construction and Signed MaxSim equations, with exact sparse inner product as the strongest simple reference. A pairwise factored polynomial control is mathematically equivalent but sacrifices the independent 3D embedding interface. The extension uses a shared origin for both encoders and performs exact integer translation before floating-point conversion. That finite-domain side information is explicit, so no unrestricted dimension-compression claim is made.

No model downloads, ModernBERT/ColBERT/Fallon training or inference, GPU use, generated vocabulary, corpus search, ANN index, nDCG/AP reproduction or natural-language understanding experiment is planned. All inputs are authored sparse integer-ID vectors with small dyadic weights. Browser interaction will replay saved numerical evidence.

## Acquisition and missing material

Raw live HTML and extraction hashes are retained in private sources/live-acquisition.json. A first live-text extraction attempt failed before acquisition because optional bs4 was absent; it was replaced with Python's standard HTMLParser, without installing a dependency or changing source content. A tool-result serialization attempt failed because an apostrophe was not percent-escaped; it was corrected and the full result saved. Neither failure executed evaluation code or changed a cohort.

Current paper version metadata, PDF, all renders and relevant official pages were read. Referenced papers, external talks, course assignments and CV were not read or used for substantive claims. No personal background beyond the user-supplied Amazon, Apple, Neatlogs and Dennis Shasha project descriptions is added. No MS opening, admission, funding, authorship, endorsement or personal execution claim is inferred.
