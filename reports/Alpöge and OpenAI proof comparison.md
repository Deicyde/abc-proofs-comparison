# Two AI proof corpora share tensors, then diverge

The [Alpöge–Claude corpus](https://github.com/AndrewVSutherland/alpoge-anon-claude) and the [OpenAI corpus](https://github.com/openai/math) build their headline proofs on the same object: a planar theory of tensor functionals whose axioms agree up to normalization. **Their abc proofs follow the same path up to and including the construction of a Witt-vector auxiliary polynomial, then finish in unrelated ways.** Elsewhere the overlap narrows. The Vojta proofs share an architecture (a field of slowly growing heights treated as constants, logarithmic Jacobians chosen place by place, Witt vectors at large primes) but reach effectivity by different means. The ERH proofs reduce to the same one-sided, Frobenius-weighted prime-sum inequality but run the reduction in opposite logical directions. The Zilber–Pink proofs share only definitions, and the Alpöge–Claude version is conditional on GRH-strength analytic inputs that the corpus discharges with its own ERH. The scopes are near mirror images: the Alpöge–Claude corpus proves uniform statements over number fields with explicit tower and Ackermann constants, while the OpenAI corpus settles specific equations completely with small constants and adds transcendence and algorithmic results. The Alpöge–Claude corpus exists only as Lean and reports that all 448 checks of its 59 target theorems pass; the OpenAI corpus reports about 42% of its top-line results formalized, and several results compared here exist only in TeX. Every headline result would settle a major open conjecture, neither repository reports community review of any of them, and this report compares statements and arguments as the repositories present them without judging whether any proof is correct.

*Conventions.*
- **Names.** "Alpöge–Claude corpus" and "OpenAI corpus" refer to the two repositories.
- **Links.** File links use GitHub's `blob/HEAD` form. They were built from paths read in local checkouts on 16 December 2026 and were not opened one by one. Line numbers refer to those checkouts.
- **Nothing was run.** Nothing in either repository was built or run for this report.
- **Identifiers.** The Alpöge–Claude edition's editors chose its identifiers on 15–16 December, after the OpenAI releases. Name matches between the corpora therefore carry no evidential weight; only mathematical content counts.
- **Notation.**
  - tow_k(x) is a tower of k twos topped by x, so tow₁(x) = 2^x.
  - ack(k, n) is the Ackermann function.
  - For a number field F, δ_F = log|disc F|/[F:ℚ].
  - h is the absolute logarithmic height.
- **"Unverified"** marks a reference known only from a bibliography or a search summary.

## Six findings frame the comparison

| Topic | What the corpora share | Where they differ | Confidence (from the research notes) |
|---|---|---|---|
| Tensor foundations | Six common axioms for functionals on placed tensors: monotone under restriction, additive under ⊗, a sum rule of "max plus one shared bit", zero at a single point. Also shared: a planar flat whose wire value is Euclidean distance; the half-perimeter law for a shared bit; the CAT(0) midpoint and four-point inequalities; an identical ℓ-adic soft-min envelope. | **Alpöge–Claude:** planar, ℚ-coefficients; proves a dyadic four-cycle lower bound and derives a flat from it. **OpenAI:** every finite dimension and Hilbert spaces; builds flats by induction on dimension and derives two-error bounds from them. | High for the core; medium for the arithmetic superstructures |
| abc | **Auxiliary form:** a Witt-jet binary form in the directions X, Y and X+Y, with half the degree budget in each variable and vanishing of order about ((e−1)/2) times the budget after an e-th-power substitution. **Shared steps:** prime-power grouping, Frobenius elimination, auxiliary primes. | **Alpöge–Claude:** one triple at a time, with a null-space chain and a Gaussian-geometry vanishing criterion that uses ultrafilters. **OpenAI:** probe matrices and a finite obstruction proved by adelic tensor comparison, over many triples. | High |
| Vojta, Bombieri–Lang | Coefficient-one truncated Vojta in every dimension. Common tools: a field of height-o(H) "constants", log-Jacobians chosen per place, Witt vectors at large primes, and the different as the source of d(F). | **Alpöge–Claude:** explicit towers and explicit exceptional hypersurfaces; a route through Brody hyperbolicity. **OpenAI:** computability by proof search; an intrinsic exceptional locus. | High on statements; medium on arguments |
| ERH, Artin | Same Frobenius weights, the window (x, qx], a completely split auxiliary prime q, the square-root barrier, the class-sum treatment of real zeros, and a zero-free half-plane followed by reflection | **Alpöge–Claude:** a direct inequality turned into the half-plane result by a Laplace–Tauberian step; it also proves Artin holomorphy. **OpenAI:** argues by contradiction from a zero via the explicit formula. | High |
| Zilber–Pink | Habegger–Pila defect and optimality; reduction from ℂ to Q̄ | **Alpöge–Claude:** Pila–Zannier counting with large Galois orbits supplied by its own ERH. **OpenAI:** period comparison with Hodge-tensor heights and proof search. | High that the mechanisms are disjoint |
| Scope | Both claim abc, Vojta, ERH and Zilber–Pink | **Alpöge–Claude:** uniform, explicit, astronomical constants, plus 60 further theorems whose statements its editors wrote. **OpenAI:** complete small cases (Beal, FLT, rational Catalan), transcendence and algorithms. | High |

One further fact cuts across the table: **in each corpus, all four headline proofs pass through a single tensor foundation.**

- **Alpöge–Claude.** The framework appears in four places:
  - the import closure of the rational abc proof;
  - the closure of the Vojta proof, with 177 framework modules among 2,709 ([`projects/06-vojta/src`](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/HEAD/projects/06-vojta/src));
  - the ERH proof, whose prime-sum input is built from an `ArithmeticGaussianGeometry` with an `ArakelovDegree` ([`GaloisPrimeEstimateInputs.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/14-l-function-zeros/src/P/GaloisGaussianGeometry/BaseGeometryExistence/GaloisPrimeEstimateInputs.lean));
  - the analytic discharge of the Zilber–Pink proof, with 1,465 framework modules among 3,747.
- **OpenAI.**
  - The Lean closures of `ABC.Main` and `Vojta.Main` both import the 45-module `ExtendedRiemannHypothesis.Price` layer.
  - The ERH paper is built on "Arithmetic tensor geometry" (ATG).
  - The Zilber–Pink paper cites "Adelic comparison for tensors and Hodge filtrations" (AC) 124 times.

The foundation is therefore the natural first target for independent checking on both sides.

## Dates leave priority open and make content the only evidence

| Date (2026) | Event | Source |
|---|---|---|
| 24 Sep – 5 Oct | OpenAI family 016: Zilber–Pink for curves in 𝒜₂. OpenAI family 003: zero-free regions Re s > 7/8 and Re s > 11/12 via cubic metaplectic theta series. | [`CONTENTS.md`](https://github.com/openai/math/blob/HEAD/CONTENTS.md) |
| 26 Oct | Date of "Claude (Anthropic), A 2^{o(n)} time algorithm for 3-SAT", Hexagon 2610.00577v1 (unverified). ATG later credits it for part of a crossing estimate. | [ATG `main.tex` L723–727, L7990–7992](https://github.com/openai/math/blob/HEAD/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) |
| November | Alpöge's note on work with Claude on RH and GRH, `alpo.ge/remark.pdf` (not opened), later cited by OpenAI's ERH paper | [ERH `main.tex` L130–141, L11649–11651](https://github.com/openai/math/blob/HEAD/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex) |
| 24 Nov | OpenAI's Euclidean geometry of tensors (family 379), with Lean for selected results | [`history.md`](https://github.com/openai/math/blob/HEAD/history.md) |
| 30 Nov | Liu: ERH for totally real and CM fields, an AI-assisted proof; cited by OpenAI | [arXiv:2612.00545](https://arxiv.org/abs/2612.00545) |
| 5 Dec | Banks: an exposition of an Alpöge–Claude RH proof for Dirichlet L-functions | [arXiv:2612.09198](https://arxiv.org/abs/2612.09198) |
| 7 Dec | Alpöge announces Claude-assisted results and publishes 41 Lean statements without proofs (`alpo.ge/statements_only.tar.gz`, not opened) | [Alpöge–Claude `README.md`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/README.md); [`history.md` L41](https://github.com/openai/math/blob/HEAD/history.md) |
| 11 Dec (released 12 Dec) | Date of the OpenAI papers on abc, Vojta, ERH, Zilber–Pink, arithmetic tensor geometry (ATG) and adelic comparison (AC) | [`history.md`](https://github.com/openai/math/blob/HEAD/history.md) |
| 12 Dec | Alpöge–Claude proofs released as 14 archives with every identifier coded | [Alpöge–Claude `README.md`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/README.md) |
| 14 Dec | OpenAI family 385: Beal, Erdős–Mollin–Walsh, simultaneous adelic comparison (SAC), height inequalities on P¹ | [`history.md`](https://github.com/openai/math/blob/HEAD/history.md) |
| 15–16 Dec | Readable Alpöge–Claude edition: layout built and verified on 15 Dec; 2,193 final names applied and fully re-verified on 16 Dec | [`README.md`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/README.md); [`VERIFICATION.md`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/VERIFICATION.md) |

Three consequences follow.

**First, name matches are not evidence.** The edition's Claude readers chose identifiers such as `TensorValuation`, `LabelledTensor`, `ArakelovDegree` and `GaussianGeometry` after all the OpenAI releases. The edition's README describes its glosses as descriptive guesses rather than claims about the mathematics ([`README.md`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/README.md)). `Flat` is the one notable exception: it appears in neither identifier table and is classed as an author word, so it was plain text in the coded release ([`names/directories.tsv`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/names/directories.tsv)). It is weak evidence even so, because "flat" is the standard CAT(0) term.

**Second, the dates fix an order but not an influence.**
- OpenAI's Euclidean tensor theory (24 Nov) predates Alpöge's announcement.
- OpenAI's arithmetic papers are dated the day before the Alpöge–Claude proofs appeared.
- SAC, the OpenAI paper closest to the Alpöge–Claude Witt and prime-digit layer, is dated after them.

**Third, each side's documented awareness of the other covers announcements and statements, not proofs.**
- **OpenAI's priority disclaimers.** Each of OpenAI's four December papers has an "Earlier work" paragraph. Each cites Alpöge's announcement, makes no claim of priority, and says the work was done without knowledge of the announced proofs. The paragraphs are at abc L397–406, Vojta L533–541, ERH L130–141 and Zilber–Pink L356–364 of the respective `main.tex` files ([abc](https://github.com/openai/math/blob/HEAD/preprints/The-abc-conjecture-December-11-2026/build/main.tex); [Vojta](https://github.com/openai/math/blob/HEAD/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex); [ERH](https://github.com/openai/math/blob/HEAD/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex); [Zilber–Pink](https://github.com/openai/math/blob/HEAD/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex)).
- **Independence from IUT.** The abc paper adds that its proof is independent of Mochizuki's inter-universal Teichmüller theory (L389–395).
- **OpenAI's stated motive.** OpenAI's history file says it released its own approach after Alpöge's 7 December announcement in order to show a connection between number theory and the Euclidean geometry of tensors ([`history.md` L41](https://github.com/openai/math/blob/HEAD/history.md)).
- **OpenAI's guide to Alpöge's statements.** The OpenAI papers cite notes by Claude, Codex and Gemini titled "Alpöge's 41 Lean files described". M. O. Rubinstein hosts them at `https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/`; the address is quoted from the TeX and not verified as live.
- **A link in the other direction.** ATG credits a Claude-authored preprint for part of its crossing estimate. That is one documented link from Anthropic's model into OpenAI's tensor theory.

The notes found no commentary by named research mathematicians comparing the two frameworks. Confidence is high that none is prominent and low that none exists.

## The Alpöge–Claude corpus is all Lean; the OpenAI corpus formalizes selectively

| Result | Alpöge–Claude (Lean only) | OpenAI: Lean comparator statement | OpenAI: TeX only or not formalized |
|---|---|---|---|
| abc over ℚ | `AbcInequality` with constant tow₃(12n+90), plus a radical-deficit rate; the target passes all checks | Finiteness, existence of K, and quality forms; explicit cutoff; attained least multiplier; primitive-recursive maximizers | The tow₆(10^15 N) constant of the paper's Theorem A; Theorem D on dyadic ranges (no comparator is listed; medium confidence) |
| abc over number fields; n terms | Sharp fixed-degree, all-degree and relative forms; `ManyTermAbc` (further theorem) | `sharp_higher_abc`; `minimal_four_term_exception` | Theorems B and C of the abc paper (non-effective) |
| Vojta and consequences | Explicit Vojta; Bombieri–Lang; Lang–Vojta over finitely generated fields; uniform and effective Mordell; effective Faltings and Shafarevich | Truncated, computable and relative Vojta; height bound off the exceptional locus; strong Bombieri–Lang | Uniform Mordell via Caporaso–Harris–Mazur, stated only as a remark |
| ERH and L-functions | ERH, Artin holomorphy and the Dedekind conjecture. RH and Dirichlet GRH are only in files no proof file imports. | RH; GRH for primitive Dirichlet characters; ERH; zero location for Hecke and Artin L-functions | The notes did not record whether the appendix's short-interval corollary is formalized |
| Zilber–Pink | Pure and mixed, with Ackermann bounds and heights of optima | Computable degree bound; listing algorithm | The Lean proof tree (2,358 files) was not inspected |
| Tensor foundations | Inside every target closure; the dyadic four-cycle bound is a Lean theorem | Mean-width law on finite-dimensional Euclidean charts (family 379) | The Hilbert-space extension. Neither the general tensor bounds nor adelic comparison of Hodge filtrations is a comparator statement (family 382). |
| Family 385 | — | Beal and FLT; the Lean proof of Beal differs from the paper's | Catalan, Nagell–Ljunggren, Erdős–Mollin–Walsh, 3-full bounds |

**Alpöge–Claude verification.** The edition reports building every project from scratch on 16 December 2026 with Lean v4.34.1 and Mathlib `d13f23b`. Each target was checked by:
- con-leche and con-ron, in compare mode and as type-checkers;
- nanoda;
- Lean's default kernel (`leanchecker` v4.36.0, from an export);
- Lean's paranoid kernel;
- `lake comparator`, run with those checkers as external kernels.

Whole closures were also replayed by Lean v4.34.1's kernel and by lean4lean. **All 448 checks of the 59 target theorems and all 50 whole-closure replays pass, as do 480 checks of 60 further theorems** ([`VERIFICATION.md` L4–5, L46–53, L245–251](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/VERIFICATION.md)). The release as received on 12 December passed Lean's kernels, but some independent checkers stopped on some targets without rejecting anything. The edition's edits removed every such stop (same file).

Three limits remain within the corpus's own report:
- **Unimported files.** The RH and Dirichlet-GRH theorems sit in files that no proof file imports, so they were compiled but not compared against stand-alone statements.
- **Editor-written statements.** The 60 further theorems were not announced by the authors, and the editors wrote their stand-alone statements.
- **No prose.** The meaning of every result rests on its own Lean definitions. For example, Zilber–Pink is stated for a self-contained Lie-lattice model rather than for Pink's adelic data.

**OpenAI's self-description.** OpenAI's README says ([`README.md`](https://github.com/openai/math/blob/HEAD/README.md)):
- an unnamed internal model produced the manuscripts;
- unformalized results could have issues;
- about 42% of top-line results are formalized;
- the manuscripts are raw research data;
- OpenAI defers to the community on credit and precedence.

**OpenAI's Lean coverage, by family.**
- **383:** comparator statements for classical and effective abc, sharp higher abc, minimal four-term exceptions, truncated, computable and relative Vojta, strong Bombieri–Lang, and effective Zilber–Pink ([`lean/docs/383.md`](https://github.com/openai/math/blob/HEAD/lean/docs/383.md); [`formalization.yaml` L1269–1450](https://github.com/openai/math/blob/HEAD/lean/formalization.yaml)).
- **384:** RH, GRH for primitive Dirichlet characters, ERH, and Hecke and Artin zero location ([`lean/docs/384.md`](https://github.com/openai/math/blob/HEAD/lean/docs/384.md)).
- **382:** the scope note excludes the general tensor bounds, adelic comparison of Hodge filtrations, the monodromy theorem for periods, and Mumford–Tate ([`lean/docs/382.md`](https://github.com/openai/math/blob/HEAD/lean/docs/382.md)).
- **379:** the mean-width law only on finite-dimensional convex Euclidean charts ([`lean/docs/379.md`](https://github.com/openai/math/blob/HEAD/lean/docs/379.md)).
- **385:** only Beal and FLT ([`lean/docs/385.md`](https://github.com/openai/math/blob/HEAD/lean/docs/385.md)).

**Limits of what was checked on the OpenAI side.**
- Text searches found no `sorry` in the 631 ERH proof files or in the 803 Vojta and EffectiveVojta proof files (about 106,000 lines). A text search is not a build.
- The tensor lemmas that the abc and ERH proofs use sit inside their proof closures, even though the general theorems are not stand-alone comparator targets.
- **OpenAI's Lean and TeX abc constants disagree** (details in the abc section below). The machine-checked claim is the Lean constant.

**Two secondary claims could not be confirmed against primary sources.**
- **A news report on an outside check.** It says an outside check of OpenAI's Lean passed the integer abc tasks. It also says the four-term exceptional-set task failed under both comparator checks because of a proof-term mismatch in an auxiliary lemma, while the kernels accepted it ([Xenospectrum](https://xenospectrum.com/en/openai-abc-conjecture-lean-mochizuki-iut/)).
- **A Wikipedia statement.** Wikipedia's abc article says Andrew Sutherland compiled OpenAI's formalization but that the community had not yet verified it. It cites `math.mit.edu/~drew/abc/` ([Wikipedia](https://en.wikipedia.org/wiki/Abc_conjecture)).

Neither claim is confirmed here.

## Foundations: both corpora axiomatize the same planar tensor functionals

### What each side defines: identical axioms, different generality

**The Alpöge–Claude definitions.** The framework defines a `TensorValuation` on rational tensors whose legs carry labels in a set P ([`LabelledTensor.lean` L88–124](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/Framework/TensorValuations/LabelledTensors/LabelledTensor.lean)). Its axioms are:
- value 0 on the zero tensor;
- monotonicity under rational restriction, with a separate ℚ-linear map on each leg;
- additivity under the Kronecker product;
- compatibility with merging legs;
- the sum rule val(S+T) ≤ max(val S, val T) + val(one bit shared by all legs);
- value zero when all legs sit at one label.

**Label metric, flats and the half-perimeter law.**
- The value per bit of a binary wire defines a label metric d.
- A `Flat` is a valuation on the Euclidean plane with d equal to Euclidean distance ([`FlatAndLiouvilleCertificate.lean` L13–30](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/Framework/TensorValuations/LabelSpaceGeometry/FlatAndLiouvilleCertificate.lean)).
- `Flat.vleftIdentity` proves that one bit shared by legs at y₁,…,y_k costs V(y) = ½∫₀^{2π} max_v (y_{v,1} cos θ + y_{v,2} sin θ) dθ. This is **the half-perimeter of their convex hull** ([`VleftIdentity.lean` L157–165](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/Framework/TensorValuations/LabelSpaceGeometry/VleftIdentity.lean)).

**CAT(0) inequalities.** The framework also proves two inequalities ([`TensorValuationSpec.lean` L23–29](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/Framework/TensorValuations/LabelSpaceGeometry/TensorValuationSpec.lean)):
- If c lies at fraction r along a geodesic from x to v, then d(c,z)² ≤ (1−r)d(x,z)² + r·d(v,z)² − r(1−r)d(x,v)².
- The quadrilateral inequality d(a,c)² + d(b,e)² ≤ d(a,b)² + d(b,c)² + d(c,e)² + d(e,a)².

**OpenAI's Euclidean-geometry paper (24 November).** It constructs, for any field and any real Hilbert space, "prices" with the following properties ([EG `intro.tex` L39–58, L168–177](https://github.com/openai/math/tree/HEAD/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build)):
- a binary wire costs ‖u−v‖;
- a label shared by S costs W(S)·log₂ q, where W(S) = √(2π)·E max_{s∈S}⟨g, s⟩ is the Gaussian mean width;
- spectral flats exist in every finite dimension.

**ATG (11 December)** specializes to planar point sets, with the half-perimeter Δ in place of W. It proves the same squared-midpoint inequality. It adds a two-error estimate: for Y = Z + G + L with Z ∈ 2^{−b}ℤ, G ∈ 2^qℤ, α = log(1 + 3‖L‖_F/‖Y‖_F) and β = b/(b+q),

(1−α−β)(P(Y) − P(Z)) ≤ (α+β)·diam(S)·log D_Y + Δ(S)·log 3

([ATG `main.tex` L234–268, L714–721](https://github.com/openai/math/blob/HEAD/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex)).

**An identical formula.** SAC (14 December) writes W(S) = ½∫₀^{2π} h_S dθ. **That is the Alpöge–Claude formula, symbol for symbol.** It is also Cauchy's perimeter formula, so anyone who normalizes a segment to its own length would arrive at it ([SAC `main.tex` L156–166](https://github.com/openai/math/blob/HEAD/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex)).

**OpenAI's theory is far more general.** It works in any dimension, over Hilbert spaces and over any field. It supports complexity applications, including a claimed matrix-multiplication exponent of 9/4. **The Alpöge–Claude framework is planar and ℚ-coefficient, enough for its arithmetic use.** Its names, directory descriptions and README contain no matrix multiplication, sunflowers or asymptotic spectrum.

### How the core is proved: a square lower bound versus induction on dimension

**The Alpöge–Claude core is a statement about one configuration, `DyadicCycleLowerBound`** ([`DyadicFourCycleTable.lean` L11–30](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/Framework/TensorValuations/DyadicCycleApproximation/DyadicFourCycleTable.lean)). It says there are δ > 0 and C with the following property, for infinitely many N and every J ≤ 2^{δN}:
- the target is the function 2^{−CN}·1[x₀ = x₂ ∧ x₁ = x₃] on (ℤ/2^N)⁴;
- the allowed approximants are sums of J four-cycle sign tables, with bonds of size 2^p on edges 0–1 and 2–3 and 2^{N−p} on edges 1–2 and 3–0;
- no such sum approximates the target modulo integers to accuracy 2^{−2CN}.

**Geometric reading.** The target is two crossing N-bit wires on the diagonals of a unit square, with wire length 2√2·N. The approximants carry 2N bits along the unit sides. Side wires cannot buy diagonal wires, even modulo high powers of 2 and up to tiny errors.

**How it is used.** The statement is a Lean theorem ([`DyadicCycleLowerBound.lean` L10–11](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/Framework/TensorValuations/DyadicCycleApproximation/DyadicCycleLowerBound.lean)). It is the hypothesis from which the framework produces a flat ([`NonemptyLiouvilleFlatCertificate.lean` L13](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/Framework/TensorValuations/LiouvilleFlats/NonemptyLiouvilleFlatCertificate.lean)).

**ATG proves the same type of statement in general**, in its corollary on the lower bound per copy ([ATG L87–97, L279–301](https://github.com/openai/math/blob/HEAD/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex)). Suppose Y^{⊗n} = Z_n + G_n + L_n, where:
- Z_n is a sum of 2^{o(n)} restrictions of wire products with entries in 2^{−b_n}ℤ;
- G_n ∈ 2^{q_n}ℤ;
- b_n/q_n → 0;
- ‖L_n‖_F/‖Y‖_F^n → 0.

Then some wire product has weighted wire length at least n·w(Y) − o(n). On an equilateral triangle, sharing n bits needs at least 3n/2 − o(n) bits of wire.

**The logical direction is reversed (high confidence).** The Alpöge–Claude proof derives the flat from the square bound. OpenAI builds modular flats by induction on dimension: when the next dimension fails, it excludes the corners of a cube. It then derives the two-error bounds from the flats ([ATG L1279–1292](https://github.com/openai/math/blob/HEAD/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex)). The Alpöge–Claude square bound also allows exponentially many summands, 2^{δN}, where OpenAI allows 2^{o(n)}, and it uses sign-valued tables with no separate denominator budget.

**Shared proof style (medium confidence).** Both prove their core lower bound by contradiction, by compressing networks with sorting and matching of tagged records. On the Alpöge–Claude side this is the `DyadicCycleBound` gadget files; on the OpenAI side it is ATG Part III ([ATG L3816–4363](https://github.com/openai/math/blob/HEAD/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex)).

**The proofs of the half-perimeter law differ.**
- The Alpöge–Claude proof uses central symmetrization and approximation by zonotopes.
- OpenAI's proof uses triangle support functions and Minkowski sums in any dimension. Its Lean proves the planar law as `flatDiagonalLaw_chart` ([`SpectralFlatLaw.lean`](https://github.com/openai/math/blob/HEAD/lean/OAI/LinearAlgebra/SpectralBooks/SpectralFlatLaw.lean)).

**The crossing identity and its provenance.**
- **Alpöge–Claude.** `mvPolynomialGtBit` writes the identity on two pairs of occupation-number modes as Σ_{j ≤ 4(m+m′)} Ψ_j. Each Ψ_j factors through states of energy ≤ j across one cut and of energy ≤ 4(m+m′) − j across the other, where the energy is Σ_r S_r(2r+1) ([`Isomorphic.lean` L92–178](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/Q/WittVectorsAndTensors/TensorValuationMetrics/Isomorphic.lean)).
- **OpenAI.** EG's "shifted crossing" splits two crossing wires into two terms with complementary rank bounds on the two cuts. It attributes the construction to an Anthropic preprint and to Khoruzhii ([EG `curvature.tex` L21–37](https://github.com/openai/math/tree/HEAD/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build)).
- **Status.** That the Alpöge–Claude identity is this construction is a medium-confidence inference. Neither the Hexagon preprint nor Khoruzhii's note was read; both are unverified.

### Where they meet: a verbatim ℓ-adic envelope, analogous superstructures

**The ℓ-adic local functional is the same construction on both sides (high confidence).**
- **Alpöge–Claude.** It takes the infimum, over decompositions T = Σ t_j with |t_j(x)|_ℓ ≤ ℓ^{−m_j}, of G·log Σ_j exp((F(t_j) − m_j)/G), and regularizes over tensor powers ([`SInfIntegral.lean` L12–19](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/Framework/FlatPrimeFunctionals/PadicTensorValuations/SInfIntegral.lean)).
- **OpenAI (AC).** It sets c(T) = H(T) + λ·log F_v(T), takes r(T) = inf over decompositions T = Σ T_i of soft_w(c(T_i)), and sets p_v(T) = lim r(T^n)/n ([AC `main.tex` L1509–1524](https://github.com/openai/math/blob/HEAD/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex)).

**The product-formula inequalities have the same shape (medium-high confidence).**
- **Alpöge–Claude.** `PrimeDefectAxioms` require Δ_ℓ ≤ J and Σ_ℓ log ℓ·(J(s) − Δ_ℓ(s)) ≤ (log-weight + entropy) + ε ([`PartitionPathsAndColumnAxioms.lean` L173–181](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/Framework/GaussianModelRealization/PartitionPaths/PartitionPathsAndColumnAxioms.lean)).
- **OpenAI, AC Theorem A.1.** It gives P_v(T) ≤ H(T) + λ·log F_v(T) and Σ_v n_v(E P_v(T) − H(T)) ≥ 0 ([AC L386–414](https://github.com/openai/math/blob/HEAD/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex)).
- **OpenAI, SAC.** It gives Σ_p E[H(T) − P_λ(T)] ≤ λ·h_∞(T). In the matrix case this reads Σ_p log(q/Σ_j |d_j|_p^λ) ≤ λ·log‖T‖_F ([SAC L93–103, L215–239](https://github.com/openai/math/blob/HEAD/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex)).

**The Liouville step has analogues on both sides.** The Alpöge–Claude Liouville certificate works as follows. Suppose congruences x^{⊗m} ≡ y_p mod p^{b_p} hold with F(y_p) ≤ sm and ∏ p^{b_p} ≥ |x^{⊗m}|·e^{cm}. Then the flat value of x is small. This is the counterpart of AC's "height estimate" lemma.

**After this the superstructures are only analogues (medium confidence).**
- **Alpöge–Claude** builds:
  - Gaussian models of filtrations, in which the ranks of intersections of steps are bivariate Gaussian tails;
  - an axiomatized Arakelov degree on submodule systems, with places at all primes ([`ArakelovDegree.lean` L45–61](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/Framework/SubmoduleSystems/LatticeSystemsAndDegrees/ArakelovDegree.lean));
  - binary-form filtrations on P¹;
  - prime-digit models whose measure is dμ/μ on [1, p).
- **OpenAI** builds:
  - Hodge filtrations at complex embeddings, with plurisubharmonic archimedean functionals;
  - Witt jets whose capacity on j digits is j times the ordinary capacity;
  - Frobenius folding over a period of logarithmic length log q ([SAC L600–643](https://github.com/openai/math/blob/HEAD/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex)).

The Alpöge–Claude framework exists in two versions: one in projects 01–13 and one in project 14. All 1,581 framework files exist in both, but only 48 are byte-identical. The core definitions match; the window parameters of the prime-digit layer differ ([`README.md`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/README.md)).

### Literature: Strassen's spectrum, Cauchy's formula, CAT(0) spaces

**The Alpöge–Claude corpus has no bibliography.** Its lineage can only be read from content. **OpenAI's load-bearing citations are internal:** ATG cites EG 56 times, AC cites ATG 21 times, and SAC cites the ERH paper 14 times.

**Classical homes of the shared notions** (the notes' classification, high confidence):
- **Tensor functionals** are logarithms of points of Strassen's asymptotic spectrum. Strassen 1986–1991 is cited by OpenAI; its DOIs are unverified. See also the quantum functionals of Christandl–Vrana–Zuiddam ([arXiv:1709.07851](https://arxiv.org/abs/1709.07851)) and the Wigderson–Zuiddam survey (unverified).
- **The shared-label value** is the Bryant–Tupper mean-width diversity (unverified). OpenAI relies on Zhou's account of it ([arXiv:2611.38525](https://arxiv.org/abs/2611.38525)).
- **The midpoint and quadrilateral inequalities** belong to CAT(0) geometry. OpenAI cites Bridson–Haefliger; no link was verified.
- **Spaces of filtrations with CAT(0) structure** connect to Bruhat–Tits buildings and to Kleiner–Leeb, Boucksom–Eriksson and Cornut (all unverified).
- **The Arakelov-degree layer** resembles Bost's slope method ([Bost, Sém. Bourbaki 795](https://www.numdam.org/item/SB_1994-1995__37__115_0/); [survey arXiv:0908.4024](https://arxiv.org/pdf/0908.4024)). OpenAI cites Bost–Künnemann, Bost–Chen and Gaudron–Rémond (unverified); the Alpöge–Claude corpus cites nothing.

## abc: one auxiliary polynomial, two unrelated endgames

### Statements: a smaller tower on one side, a computable optimum on the other

| Form | Alpöge–Claude | OpenAI |
|---|---|---|
| Explicit abc over ℚ | For coprime a + b = c and ε = 1/(n+1): c ≤ tow₃(12n+90)·rad(abc)^{1+ε} | **Lean:** c ≤ cutoff(δ)·rad(abc)^{1+δ} for real δ > 0, with cutoff ≈ 3^{2^{2^{3·2^{50⌈64000(1+2δ)/δ⌉}}}}. **TeX Theorem A:** c ≤ max{tow₆(10^15 N), rad(abc)^{1+ε}}, N = 1 + ⌈1/ε⌉. |
| Threshold form | If B ≤ log c, then (1 − 1/j)·log c < log rad(abc) | If log c ≥ heightThreshold(η) and η ∈ (0, 1/2), then (1−η)·log c < log rad(abc) |
| Extras | **Deficit rate:** log c − log rad(abc) ≤ 12·log c/(log₂log₂log₂ c − 78). **Ten explicit consequences.** | **Optimum:** the least multiplier is attained below the cutoff; primitive-recursive lists of all maximizers and of K_ε^q. **Other forms:** finiteness and quality. **TeX only (Theorem D):** at most exp(exp(exp(C/η))) dyadic ranges [2^{2^j}, 2^{2^{j+1}}) contain violations, with C = 10^12. |
| Number fields, fixed degree d | h(x) ≤ (1+ε)(rad_F(x) + δ_F) + C, where C = 2^{2^{(d+3)!^{160}(n+2)²}} and rad_F counts each prime where x or 1−x is not a unit, once | **Three marks (Vojta paper):** h(x) ≤ (1+η)(N^{(1)}_E([0]+[1]+[∞], x) + δ_E) + C(b, η), C computable. **Lean:** h ≤ (1+ε)(rad + charge(F,E)) + C·[F:ℚ]^u(1 + δ_F). |
| All degrees | h(x) ≤ (1 + 1/(t+1))·rad_F(x) + tow₂(2^16(t+2))·(δ_F + (1 + log[F:ℚ])^{2^{2^{13}(t+2)}}) | The base costs [F:ℚ]^u for any u > 0 |
| n+1 terms with zero sum | Coefficient C(n,2) + ε on the radical, with **no exceptional set** (`ManyTermAbc`) | Coefficient 1 + ε off a hypersurface P = 0, with P = 1 for triples. For four terms, the minimal exceptional locus is computable. |

Sources: [`statements/AbcInequalityRationals.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/AbcInequalityRationals.lean); [`AbcInequality.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/TowerConstants/AbcInequality.lean); [`statements/AbcInequalityFields.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/AbcInequalityFields.lean); [`further/statements/ManyTermAbc.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/further/statements/ManyTermAbc.lean); [`EffectiveABC.lean` L19–103](https://github.com/openai/math/blob/HEAD/lean/ComparatorChallenges/EffectiveABC.lean); [`ClassicalABC.lean`](https://github.com/openai/math/blob/HEAD/lean/ComparatorChallenges/ClassicalABC.lean); [`SharpHigherABC.lean`](https://github.com/openai/math/blob/HEAD/lean/ComparatorChallenges/SharpHigherABC.lean); [abc `main.tex` L128–137, L252–272](https://github.com/openai/math/blob/HEAD/preprints/The-abc-conjecture-December-11-2026/build/main.tex); [Vojta `main.tex` L248–306](https://github.com/openai/math/blob/HEAD/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex).

**Over ℚ the Alpöge–Claude constant is one exponential smaller than OpenAI's Lean constant, and three smaller than its TeX constant** (the notes' arithmetic, high confidence). As ε → 0 the three constants behave as follows:
- Alpöge–Claude: tow₃(≈12/ε);
- OpenAI Lean: about tow₄(3.2·10⁶/ε), with a 3 at the base;
- OpenAI TeX: tow₆(≈10^15/ε).

At ε = 1 they are tow₃(90), about tow₅(23), and tow₆(2·10^15). All are far beyond computation.

**OpenAI's Lean and TeX constants disagree.** The TeX constant is imported from Appendix A of the Vojta paper ([Vojta L7899–7939](https://github.com/openai/math/blob/HEAD/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex)). The Lean header credits its constants to a differently titled paper, "Effective abc and exceptional hypersurfaces for higher sums", which is not in the release ([`Effective/Statement.lean`](https://github.com/openai/math/blob/HEAD/lean/OAI/NumberTheory/ABC/Effective/Statement.lean)).

**How the attained optimum works.** OpenAI chooses η = δ/(1+2δ). This puts the quality ratio beyond the cutoff strictly below that of (1, 1, 2). That makes the least multiplier attained and computable for rational ε ([`lean/docs/383.md`](https://github.com/openai/math/blob/HEAD/lean/docs/383.md)). The Alpöge–Claude corpus does not state attainment of the optimum.

**Over number fields both reach the conjectured coefficient 1 + ε on the discriminant term** (high confidence). This is Vojta's 1998 Conjecture 2.3 for P¹ minus three points. The two sides differ as follows.

- **OpenAI's ramification term is sharper** (medium-high confidence). OpenAI replaces δ_E by the tame relative charge Σ_w (e_{w/F} − 1)·log Nw/[E:ℚ]. Dedekind's different theorem bounds this by the discriminant term, and the base F is allowed to vary.
- **The Alpöge–Claude corpus is explicit throughout.** Its all-degree forms depend on the degree only polylogarithmically, where OpenAI's grow like [F:ℚ]^u.
- **The many-term results are incomparable.**
  - The Alpöge–Claude coefficient C(n,2) holds everywhere. It equals the Browkin–Brzeziński exponent 2(n+1) − 5 for three and four terms and exceeds it from five terms on.
  - OpenAI's coefficient 1 + ε needs an exceptional hypersurface. This is consistent with Browkin–Brzeziński, who show a larger slope is forced without exceptions.

### The Alpöge–Claude argument encodes one triple and kills it at a good prime

Over ℚ the proof argues by contradiction, one triple at a time ([`RationalAbcTheorem.lean` L25–35](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/AbcOverRationals/RationalAbcTheorem.lean)). The steps are:

1. **Group prime powers.** A bad triple has log rad(abc) ≤ (1 − 1/j)·log c. Every x > 0 factors as x = w·∏_{e<r} u_e^{e+1}, with the u_e pairwise coprime and (1 − 2/r)·log x − log rad x ≤ Σ_e e·log u_e ([`EncodingVar.lean` L87](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/AbcOverRationals/EncodingVar.lean)). Each prime's excess multiplicity sits in its exponent e, and its first power is paid only once.
2. **Read the triple at a large prime.** The resulting integer point is read at a large prime p as a point of truncated Witt vectors W_{m+1}(F̄_p).
3. **Build the auxiliary form.** The form is a binary form in Witt coordinates ([`Submodule.lean` L15–31](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/WittCoordinatePolynomials/Submodule.lean)):
   - its total weight is at most N, and its weight in each variable at most N − D;
   - substitute X_v = G^e·Z′ in each of the three directions X₀, X₁ and X₀+X₁; afterwards it vanishes to order at least (e−1)D − (e+s)(4s−1) in G₀, where s is the Witt length.
4. **Count monomials.** The count uses an energy Σ_j (j+1)p^{j+1}α_j and Gibbs weights ([`AuxiliaryBinaryForms/DisjointUnion.lean` L6–38](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/AuxiliaryBinaryForms/DisjointUnion.lean)).
5. **Find a good prime.** An iterated null space of Witt-coordinate polynomials is built from the factor powers. The criterion `IntegerPrimeVanishingCriterion` supplies, for any nonzero M of bounded height, a prime p ∤ M at which every element of the null space vanishes at the triple's Witt point ([`RulesDep.lean` L72–102](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/SubspaceAuxiliaryPolynomial/RulesDep.lean)).
6. **Contradiction.** The null space contains the Frobenius lift of (X₁(X₀+X₁))^{2κ+1}. Evaluating at a prime p ∤ bc gives (bc)^{p^m(2κ+1)} = 0 in F̄_p, which is false ([`HradNotLt.lean` L75–96](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/ExplicitBoundsAssembly/HradNotLt.lean)).

**The criterion is the deep step.** It is proved from an arithmetic Gaussian geometry with an Arakelov degree, ultrafilter limits and residue geometries at each prime ([`UniformPrimeVanishingOfLiftingInputs.lean` L16–25](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/TowerConstants/UniformPrimeVanishingOfLiftingInputs.lean)). Those objects exist because of the dyadic four-cycle bound, by way of a binary Gaussian model ([`BinaryGaussianModel.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/GaussianGeometryExistence/Diophantine/BinaryGaussianModel.lean)).

**Where the tower constant comes from.** It comes from a parameter schedule ([`TripleLogb.lean` L20–58](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/AbcOverRationals/TripleLogb.lean)):
- Witt depth 2^{4j − j/11 − 2};
- sizes at most 2^{48j(depth+1)};
- the conversion "B ≤ tow₂(x) implies K = tow₃(x+1)".

The constants (12, 65) reproduce both tow₃(12n+90) and the 78 in the deficit rate. This was checked by the notes' arithmetic, not traced through the proof term (medium-high confidence).

**Size.** The import closure has about 2,509 modules and 324,500 lines.

**Over number fields** the proof first establishes a relative inequality for x of degree r over a base k. It uses the characteristic polynomial of x as a moving divisor, together with étale charts and characteristic-p elimination over W(F̄_p). It then specializes the relative form ([`AbcInequalityFieldsProved.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/13-abc-number-fields/src/Statements/AbcInequalityFieldsProved.lean)).

### The OpenAI argument plays many triples against a tensor product formula

**The direct route** assumes abc fails at ε and takes violations at rapidly increasing heights H_i = log c_i ([abc `main.tex`](https://github.com/openai/math/blob/HEAD/preprints/The-abc-conjecture-December-11-2026/build/main.tex)).
- **Probes.** Each triple gets three integral probe matrices whose placewise minimum violates the product formula: (1/T)·Σ_v min_ℓ log‖S_{i,ℓ}‖_v ≤ −ηH_i/4 (L440–451).
- **Certificate.** The proof seeks a polynomial matrix G over F_p in truncated Witt jets. G must make the three probes agree at every encoded triple and equal the identity at a chosen target (L452–486).
- **Finite obstruction.** A "finite obstruction" theorem shows no such G exists (L769–814). Its ingredients:
  - polarization with a Koszul complex;
  - a decoder modelled on multiplicity codes;
  - Hermite-interpolation transport fixed before p;
  - the adelic comparison theorem, applied to tensors placed at four points of an auxiliary plane.
- **The clash.** An upper bound 𝒫(X_m) ≤ m·𝒫(U) + O(1) meets a lower-bound gain of a positive multiple of log m (L589–673, L3412–3524).

**The effective route** uses one triple plus many helper primes ℓ. Each helper prime has a small replacement D_ℓ ≡ S₁ − S₂ (mod ℓ^b), and these play the role of the other triples (L4962–4994; [`Effective/OneTarget.lean`](https://github.com/openai/math/blob/HEAD/lean/OAI/NumberTheory/ABC/Effective/OneTarget.lean)).

**Both routes share one auxiliary polynomial f_*.** For 0 < ε < 1/100 and large p:
- f_* has degree at most D = TP and is nonzero at the target;
- every monomial has X-degree at least (1/2 − ε)D;
- after X = G^e·Z′ + Δ, every Δ-coefficient through weight ρD is divisible in G₀ to order at least ((e−1)/2 − 2εe)D (L981–1033).

The Lean version uses (1/2 − ε/4)D and ((e−1)/2 − εe)D, and second moments instead of fourth ([`ABC/Count/Statement.lean`](https://github.com/openai/math/blob/HEAD/lean/OAI/NumberTheory/ABC/Count/Statement.lean)).

**Grouping and digits.** Prime powers are grouped as x = ∏_{e≤E} G_{x,e}^e, with R ≤ Σ log G_{x,e} ≤ R + 3H/E. The G_{x,e} are written in base ⌈exp(H/k)⌉ (L512–531).

**Zero estimate.** The zero estimate eliminates the last Witt slot. It uses an invariant derivation 𝒟 with 𝒟^p = ∂_Y and a Wronskian of F, 𝒟F, …, 𝒟^dF (L1245–1310; [`Zero/Wronskian.lean`](https://github.com/openai/math/blob/HEAD/lean/OAI/NumberTheory/ABC/Zero/Wronskian.lean)).

**The Lean and TeX routes differ.** The Lean effective proof is a direct argument (`Line.nonvanishing` plus `one_target`) that does not import the Vojta tree. The TeX routes the explicit constant through the Vojta appendix ([`Effective/Main.lean`](https://github.com/openai/math/blob/HEAD/lean/OAI/NumberTheory/ABC/Effective/Main.lean)). The direct route fits the Lean's smaller constant (high confidence).

**Size.** The closure of `ABC.Main` has 284 local modules, about 34,000 lines. It also imports about 60 tensor modules that were not in the local checkout, so the count is a lower bound.

### Overlap: the first half matches down to the translation loss

| Ingredient | Alpöge–Claude | OpenAI |
|---|---|---|
| Three directions on P¹ | X₀, X₁, X₀+X₁ | X, Y, X+Y; three GL₂(W) coordinate systems |
| Degree budget per variable | ≤ N − D out of a total N ≥ 2D | X-degree ≥ (1/2 − ε)D |
| Vanishing after X = G^e·Z′ | (e−1)D − (e+s)(4s−1) | ((e−1)/2 − 2εe)D; the Vojta appendix's translation loss is (2E+s)(4s+1)P |
| Monomial count | Energy Σ(j+1)p^{j+1}α_j, Gibbs weights | Energy j·p^j; fourth moments (TeX) or second moments (Lean) |
| How the radical enters | x = w∏u_e^{e+1}; (1−2/r)log x − log rad x ≤ Σ e·log u_e | x = ∏G_{x,e}^e; R ≤ Σ log G_{x,e} ≤ R + 3H/E |
| Auxiliary primes | q ≤ 2J^{10}, with congruence lifting | Helper primes ℓ with D_ℓ ≡ S₁ − S₂ mod ℓ^b |
| Comparison step | Null-space chain; Arakelov degree in Gaussian geometry | Probe matrices; finite obstruction; adelic tensor comparison |
| Ultrafilters | Mentioned in 241 files of the closure | None in the abc Lean tree |
| Triples per contradiction | One | Many (direct) or one plus helper primes (effective) |

**The first halves are the same auxiliary-polynomial lemma (high confidence).** Normalized, they agree on:
- the slot weights p^j;
- an energy penalty on positive slots;
- the three directions;
- half the budget in each variable;
- vanishing of about ((e−1)/2) times the budget after an e-th-power substitution;
- a translation loss linear in e times a linear function of the Witt length.

The notes regard independent rediscovery as plausible, but the agreement reaches down to the translation-loss formula. Nothing in either repository shows that either team influenced the other, in either direction.

**The second halves share only a theme.** Both compare sizes in characteristic 0 with rank behaviour at residue fields, summed over places. The Alpöge–Claude corpus does this through ultrafilter limits and an axiomatized Arakelov degree. OpenAI does it through a tensor-valued product formula.

**Classical identifications** (the notes' assessment):
- **Mason–Stothers.** Neither proof is a Mason–Stothers Wronskian argument in mechanism. OpenAI cites the determinant f′g − fg′ only as motivation for keeping the excess multiplicities of all three terms at once (abc L297–316).
- **Thue–Siegel–Roth (medium-high confidence).** This is the closest template: an auxiliary polynomial of controlled degree and height, an index, a zero estimate, and a product-formula contradiction. The difference is that derivatives are replaced by Witt increments in characteristic p, which makes the method sensitive to prime multiplicities rather than archimedean closeness.
- **Buium's p-derivations (medium confidence).** Kinship only; neither corpus cites them.
- **IUT (high confidence).** Neither proof shares content with IUT.

### Literature: Roth-style auxiliary polynomials, not Wronskians or IUT

**Statement and history.**
- The abc statement in its usual form comes from Oesterlé's Bourbaki report ([Numdam](https://www.numdam.org/item/SB_1987-1988__30__165_0/)) and Masser 1985 (unverified).
- The best unconditional bounds come from linear forms in logarithms: Stewart–Tijdeman 1986 (unverified), and Stewart–Yu ([1991](https://link.springer.com/doi/10.1007/BF01445201); [2001](https://projecteuclid.org/journals/duke-mathematical-journal/volume-108/issue-1/On-the-abc-conjecture-II/10.1215/S0012-7094-01-10815-6.full)). Neither corpus uses Baker theory.
- Mason 1984 and Stothers 1981 give the function-field model (unverified).

**Why both corpora go to number fields with explicit constants.**
- Elkies showed that number-field abc implies Mordell, and effective abc implies effective Mordell ([PDF](https://pazuki.perso.math.cnrs.fr/index_fichiers/Elkies91.pdf)).
- Both corpora's number-field statements instantiate Vojta's uniform conjecture ([Vojta 1998, arXiv:math/9806171](https://arxiv.org/abs/math/9806171)), framed by Vojta's 1987 dictionary ([Springer](https://link.springer.com/book/10.1007/BFb0072989/)) and [Bombieri–Gubler](https://www.cambridge.org/core/product/identifier/9780511542879/type/book).

**n-term exponents.** The Browkin–Brzeziński n-conjecture sets the benchmark ([Wikipedia](https://en.wikipedia.org/wiki/N_conjecture); [arXiv:2409.13439](https://arxiv.org/html/2409.13439v2)).

**Explicitness.** Baker's explicit conjectural abc ([PDF](https://publi.math.unideb.hu/paper/972/download/10_5486_PMD_2004_3348.pdf)) shows how far both towers are from conjectured sizes.

**IUT.** IUT ([PRIMS](https://ems.press/journals/prims/issues/1507)) is disputed by Scholze–Stix ([PDF](https://www.math.uni-bonn.de/people/scholze/WhyABCisStillaConjecture.pdf)). Its explicit estimates ([Kodai](https://projecteuclid.org/journals/kodai-mathematical-journal/volume-45/issue-2/Explicit-estimates-in-inter-universal-Teichm%c3%bcller-theory/10.2996/kmj45201.full)) would be far smaller than either tower if accepted, but they rest on the disputed corollary.

**Other routes.** Pasten's Shimura-curve approach ([arXiv:1705.09251](https://arxiv.org/abs/1705.09251)) is an automorphic route different from both.

**Conceptual ancestors, not cited by either corpus:**
- Buium's p-derivations ([PDF](https://maths-people.anu.edu.au/~borger/classes/copenhagen-2016/references/Buium-JAlg.pdf));
- Bost's slope method ([Numdam](https://www.numdam.org/item/SB_1994-1995__37__115_0/)).

**OpenAI's cited external tools** (cited, not independently linked): Witt 1937, Alon–Babai–Itai, Watanabe's Lefschetz theorem, Kopparty–Saraf–Yekhanin multiplicity codes, Hermite interpolation, Schur and Minkowski.

## Vojta and Bombieri–Lang: parallel small-field proofs, different effectivity

### Statements: explicit towers against computable exceptional sets

| | Alpöge–Claude (`VojtaConjecture`) | OpenAI (Theorem A; Lean `TruncatedVojta`, `EffectiveVojta`, `UnboundedVojta`) |
|---|---|---|
| Setting | X integral, proper, smooth over a number field k, any dimension; D with formal-local normal crossings; A big | Same, with étale-local normal crossings; dimension 0 and empty D allowed |
| Bounded degree [F:k] ≤ r | h_K + h_D ≤ N^{(1)}_{D,S} + ε·h_A + δ_F + B + (explicit Weil-function and S-terms). Here B = tow₃((⌊1/ε⌋+2)^{2^{2·10^{15}(g + r[k:ℚ] + 1)^5}}) and g is the size of the defining data. | h_{K_X+D} ≤ d(F) + N^{(1)}_S(D, x) + ε·h_A + C |
| Exceptional set | Explicit: supports, the complement of the atlas, zeros of a section, and every hypersurface H(τ) = 0 with H ∈ ℤ[τ], deg H ≤ e, ‖H‖₁ ≤ 2^e, in a transcendence basis τ | Output of an algorithm found by proof search; no running-time bound |
| Constant | Explicit tower | Computable; if dim X > 0, any prescribed integer |
| Unbounded degree | Error 2^B(B + Weil term)·(log 2[F:ℚ])^B·(1 + δ_F); the exceptional set does not depend on the degree | Relative form: count + charge(F, E) + η·h_L + C·[F:ℚ]^u(1 + δ_F) for every u > 0, with the base F varying |

Sources: [`statements/VojtaConjecture.lean` L93–359](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/VojtaConjecture.lean); [Vojta `main.tex` L223–299](https://github.com/openai/math/blob/HEAD/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex); [`TruncatedVojta.lean` L282–292](https://github.com/openai/math/blob/HEAD/lean/ComparatorChallenges/TruncatedVojta.lean); [`EffectiveVojta.lean` L1040–1058](https://github.com/openai/math/blob/HEAD/lean/ComparatorChallenges/EffectiveVojta.lean); [`UnboundedVojta.lean` L263–299](https://github.com/openai/math/blob/HEAD/lean/ComparatorChallenges/UnboundedVojta.lean).

**The core statements coincide** (high confidence). Both prove Vojta's truncated, coefficient-one inequality for points of bounded degree, with each prime counted at most once.

**Where the Alpöge–Claude corpus is stronger:**
- explicit constants;
- an explicit exceptional set;
- an all-degree form whose error (log[F:ℚ])^B is smaller, for large degree, than OpenAI's [F:ℚ]^u for every u > 0.

**Where OpenAI is stronger:**
- the constant C can be prescribed;
- the base field can vary, with the tame charge in place of the discriminant;
- dimension 0 is covered.

**No conflict with Levin's examples** (medium-high confidence). Levin's examples show that a coefficient-one exceptional set must depend on the degree bound. The Alpöge–Claude exceptional set is degree-independent only in the all-degree form, whose error is not coefficient one.

**The consequences differ more than the core.**

| Consequence | Alpöge–Claude | OpenAI |
|---|---|---|
| Bombieri–Lang | General type implies not Zariski dense. Effective form with constant ack(17, g+5): either a bounded integer relation holds, or h/[F:ℚ] ≤ G(g + [F:ℚ])·(1 + log disc F). | Strong Bombieri–Lang over finitely generated fields of characteristic 0 (Lean), not effective |
| Lang's geometric conjecture | Not stated as an intrinsic locus | E(X,D) is proper and closed; on X ∖ E(X,D), c·h_H ≤ d(F) + N^{(1)}_S + O(1) for 0 < c < τ (Lean) |
| Hyperbolicity | If X is Brody hyperbolic, then X(F) is finite for every number field F | — |
| Uniform Mordell | #C(F) ≤ ack(11, g + [F:ℚ] + 5) | Only a Caporaso–Harris–Mazur remark (genus and field), not in Lean |
| Effective Mordell | h ≤ (15δd)^{2·10^9 d}(1 + H + log disc K) + (15δd)^{4·10^{16} d}; all-degree form δ^{2^{420}}(…) | Not stated (a computable bound follows from Theorem A, by inference) |
| Effective Faltings, Shafarevich | Bounds ack(17, ·) and ack(28, ·) | — |

Sources: [`BombieriLangConjecture.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/BombieriLangConjecture.lean); [`UniformMordellCountSharp.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/UniformMordellCountSharp.lean); [`EffectiveMordell.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/EffectiveMordell.lean); [`EffectiveMordellSharp.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/EffectiveMordellSharp.lean); [Vojta `main.tex` L404–524](https://github.com/openai/math/blob/HEAD/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex).

**Uniform Mordell.** The Alpöge–Claude count depends only on genus and degree. That is stronger than Caporaso–Harris–Mazur, whose bound depends on the field, and stronger than Dimitrov–Gao–Habegger, whose bound depends on the rank. It matches the degree-only bound that Pacelli derived conditionally (high confidence on the statements).

**OpenAI's own documents disagree on uniformity.** Its CONTENTS file claims a uniform bound in terms of genus and number field alone. Its Lean scope note says the finiteness statement gives no such bound ([`lean/docs/383.md`](https://github.com/openai/math/blob/HEAD/lean/docs/383.md)). The TeX supports the CONTENTS claim only as an implication through Caporaso–Harris–Mazur.

**Hyperbolicity.** The Alpöge–Claude statement that Brody hyperbolicity implies finiteness has no OpenAI counterpart. It goes beyond Bombieri–Lang, because the step from Brody hyperbolic to every subvariety being of general type is classically open (medium-high confidence).

### The Alpöge–Claude argument is an effective logarithmic-derivative lemma

**Abc is not the input.** The proof does not derive Vojta from abc on P¹ by Belyi or covering arguments; "Belyi" occurs nowhere in the edition's names or README. The import closure (2,709 modules) contains the rational and relative abc theorems, but the Vojta-specific files never invoke them by name (medium-high confidence; a term-level check would need a build).

**Top-level reduction.** `atlasFactorialBound` reduces the scheme-level statement to an atlas-level dichotomy ([`NumberFieldDimCondition.lean` L25–40](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/06-vojta/src/P/VarietiesOverNumberFields/LocalHeightSums/NumberFieldDimCondition.lean)). Either the coordinates satisfy a small integer polynomial relation, or the inequality holds.

**The core "SharpForm" lets the divisor vary with the place** ([`ArithmeticCondition2.lean` L11–30](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/06-vojta/src/P/VojtaSharpForm/GermDepthBounds/ArithmeticCondition2.lean)). It reads

h_K(P) + Σ_{w∈T}(λ_{D_w}(P, w) − log Nw) ≤ ε·h_A(P) + d(F) + C.

This has the shape of the subspace theorem with varying D_w.

**How the SharpForm is proved.** The editors' descriptions, which are not the authors', say it comes from an effective form of the logarithmic-derivative argument ([`names/renames.tsv`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/names/renames.tsv); [`names/directories.tsv`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/names/directories.tsv)):
- **The limit field.** It works in a limit field of sequences of points of height O(J_i), in which elements of height o(J_i) are constants.
- **The tools.** It uses dual derivations, log-Jacobians, and Siegel's lemma for iterated derivatives.
- **Witt-vector transfer.** A transfer at large primes turns large proximity into a small polynomial relation.
- **Restriction of scalars.** 𝒪_F is restricted to ℤ through a primitive element whose house is bounded by the discriminant. This is where δ_F enters with coefficient one.
- **Effectivity.** Growth functions and iterated jumps make the argument effective.

### The OpenAI argument finds one nonstandard violation by proof search

**Proof search and compactness.** Suppose every computable candidate (Z, C) fails. Completeness and compactness then produce a single point of unlimited height H in a countably saturated model, avoiding every standard proper closed subset (Lemma 2.1, [Vojta `main.tex` L193–215, L801–813](https://github.com/openai/math/blob/HEAD/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex)). The proof works over the field of internal rationals whose heights are infinitesimal compared with H.

**A joint truncated count on products of marked lines** (L1223–1236). For points y_i of P¹ whose coordinates are algebraically independent over that field,

Σ_i (d_i − 2)·h(y_i) ≤ R + o(H),

where R = Σ log q over primes q at which some y_i meets its d_i marks. A prime is counted once even when it hits several factors.

**How the joint count is proved.** It uses a Witt-jet obstruction at large primes p ≡ 1 mod 4. The primes are combined by the adelic comparison theorem, in the form proved in the abc paper (L593–692).

**From rational points to bounded degree.**
- **Rational points (Section 7).** Log-Jacobians with charts interpolated place by place give the inequality for rational points.
- **Bounded degree (Sections 8–10).** Three tools extend it to points of bounded degree:
  - Campana–Păun's cotangent-slope criterion;
  - short logarithmic tangent vectors;
  - conjugates.
- **Ramification.** The different accounts for e_w − 1 at ramified places, and the truncated count for the remaining unit (L694–731).

**Effective abc** is the special case D = [0]+[1]+[∞]. Abc itself was proved earlier, non-effectively, in the companion paper. The Vojta proof uses that paper's lemmas, not its theorem. The Lean closure of `Vojta.Main` (538 modules) matches this: it contains 199 ABC lemma modules but not `ABC.Main`.

**Lang's geometric conjecture and finitely generated fields.**
- **Lang's geometric conjecture** is proved separately with logarithmic Witt jets in characteristic p.
- **Finitely generated fields** are reached by specialization and induction on transcendence degree (L740–766).

### Overlap: Nevanlinna-side proofs that bypass Belyi

**The two proofs share an architecture** (notable given OpenAI's independence statement):
- Both replace the "constants" of Nevanlinna theory with a field of elements of height o(H) attached to a point of huge height. The Alpöge–Claude corpus uses an ultrafilter limit field made effective by growth functions; OpenAI uses a saturated model found by proof search.
- Both reduce log-canonical forms to log-Jacobians of coordinates, with charts chosen per place.
- Both use Witt vectors or Witt jets at large primes to force small polynomial relations.
- Both combine information across primes with tensor machinery.
- Both obtain d(F) with coefficient one through the different.

**They differ in four ways:**
- **Effectivity.** Explicit towers against computability.
- **Degree.** An all-degree (log d)^B error against a varying base with a tame charge.
- **Source of abc.** In the Alpöge–Claude corpus abc is a parallel specialization of the log-Jacobian inequality. In OpenAI it is a separate, earlier proof whose lemmas feed Vojta.
- **Geometric input.** The Alpöge–Claude corpus uses explicit hypersurfaces and a Brody-hyperbolic route. OpenAI uses an intrinsic E(X,D) via Witt jets and Campana–Păun.

**Neither goes through abc on P¹** (medium confidence). Classically, abc gives Vojta only for curves. Each corpus instead proves a stronger "joint" statement in several coordinates directly.

**Both sit on the Nevanlinna side of Vojta's dictionary** (medium-high confidence). Their "small fields" are the arithmetic counterpart of Yamanoi's small functions, and the logarithmic derivative is central to both.

### Literature: Vojta's dictionary and the uniformity benchmarks

**The target statement.** Both prove the statement of [Vojta 1998](https://arxiv.org/abs/math/9806171), Conjecture 2.3. Related Vojta works:
- [Vojta 2000](https://arxiv.org/abs/math/9908024): rational-point inequalities for torus pairs imply abc;
- the [Cetraro notes](https://link.springer.com/10.1007/978-3-642-15945-9): the dictionary, and abc implies Vojta for curves.

**The classical routes neither proof takes.**
- [Elkies](https://pazuki.perso.math.cnrs.fr/index_fichiers/Elkies91.pdf): abc implies Mordell via Belyi.
- van Frankenhuijsen 2002/2007: abc implies Vojta for curves (confirmed only through secondary references).

**Previous best results.**
- According to [Pasten 2022](https://arxiv.org/pdf/2205.07841), unconditional truncated results were previously known only in dimension one (per a search summary).
- [Ru–Vojta 2020](https://ar5iv.arxiv.org/html/1608.05382) gave the best untruncated general results.

**Analytic analogues** of the proofs' mechanisms (the notes' reading; neither corpus cites them):
- [McQuillan's foliations](https://www.numdam.org/item/PMIHES_1998__87__121_0);
- [Yamanoi's small functions](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6651-11511_2006_Article_BF02392741.pdf).

**Uniformity benchmarks.**
- [Caporaso–Harris–Mazur](https://www.ams.org/jams/1997-10-01/S0894-0347-97-00195-1/), with [2022 corrections](https://msp.org/tunis/2022/4-1/p06.xhtml);
- [Dimitrov–Gao–Habegger](https://annals.math.princeton.edu/2021/194-1/p04);
- [Kühne](https://arxiv.org/abs/2101.10272v4);
- [Pacelli](https://arxiv.org/pdf/alg-geom/9601004).

**Other Mordell proofs.** [Lawrence–Venkatesh](https://link.springer.com/10.1007/s00222-020-00966-7) gives an unrelated proof of Mordell.

**OpenAI's geometric engine** (from its bibliography; no links verified): Campana–Păun 2019, Javanpeykar 2021, Bresciani 2022, and Levin's PAMS 2012 paper on degree-dependent exceptional sets.

## ERH and Artin: one prime-sum reduction, run in opposite directions

### Statements: equivalent ERH, but only one side proves Artin holomorphy

| Statement | Alpöge–Claude | OpenAI |
|---|---|---|
| ERH, every number field | Published and checked: some entire Z with Z = (s−1)ζ_F on Re s > 1 has all its zeros in Re s > 0 on Re s = 1/2 | Comparator: every continuation of ζ_K holomorphic off {1} has its zeros in the strip on Re s = 1/2 |
| RH (Mathlib's statement) | `valDual`, in a file no proof imports | Comparator |
| GRH for Dirichlet L-functions | `quantitativeValDual` (all χ, zeros in the strip), in a file no proof imports | Comparator: primitive χ, all nontrivial zeros |
| Hecke L-functions of finite order | Not stated | Comparator: holomorphic in the strip, zeros on the line, any finite set of Euler factors omitted |
| Artin L-functions, zeros | Further theorem: (s−1)^{dim V^G}·L(s, ρ) is entire, with zeros in Re s > 0 on the line | Comparator: zeros **and poles** in the strip lie on the line; poles on the line are not excluded |
| Artin holomorphy | Published, any base field, every choice of Euler factors | Not claimed |
| Dedekind: ζ_K/ζ_k entire; compositum identity | Published | Not stated |

Sources: [`statements/ExtendedRiemannHypothesis.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/ExtendedRiemannHypothesis.lean); [`statements/ArtinHolomorphy.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/ArtinHolomorphy.lean); [`statements/DedekindConjecture.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/DedekindConjecture.lean); [`further/statements/ArtinGeneralizedRiemannHypothesis.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/further/statements/ArtinGeneralizedRiemannHypothesis.lean); [`ExtendedRiemannHypothesis.lean` (comparator)](https://github.com/openai/math/blob/HEAD/lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean); [`HeckeArtin.lean`](https://github.com/openai/math/blob/HEAD/lean/ComparatorChallenges/HeckeArtin.lean); [ERH `main.tex` L104–122](https://github.com/openai/math/blob/HEAD/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex).

**The ERH statements are equivalent by the identity theorem** (high confidence). **The Alpöge–Claude Artin results imply OpenAI's Artin statement** (high confidence). OpenAI's Corollary 1.2 strengthens its own earlier family 003, but, in the paper's own words, does not exclude poles on the critical line.

### The Alpöge–Claude argument proves a one-sided prime bound and converts it

**The tensor input.** The proof is direct ([`ArtinHolomorphy/ExtendedRiemannHypothesis.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/14-l-function-zeros/src/P/ArtinLFunctions/ArtinHolomorphy/ExtendedRiemannHypothesis.lean)). The tensor framework supplies an unconditionally proved bundle `GaloisPrimeEstimateInputs`, consisting of an arithmetic Gaussian geometry with Frobenius-invariant ranks, an Arakelov degree, and estimates with constant 2000. From it the framework delivers a one-sided bound for primes weighted by Frobenius class ([`GaloisPrimeEstimateInputs.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/14-l-function-zeros/src/P/GaloisGaussianGeometry/BaseGeometryExistence/GaloisPrimeEstimateInputs.lean)).

**The bound `WeightedPrimeSumBound`.** Let L/ℚ be Galois with group G. Let w_c(p) be the proportion of primes above an unramified p whose Frobenius is c, and let 𝒬 be the set of primes that split completely in L. Then for every δ < 1/2 there is A ≥ 1 such that for every B there is C with the following property. For all large x, every q ∈ 𝒬 with x^A ≤ q ≤ x^B, every class c and every finite set S of primes,

Σ_{p∈S} w_c(p)·log p·(R(x/p)/x − R(qx/p)/(qx)) ≤ (4/#G)·log q + C·x^{−δ},

where R(y) = ∫₀^y (1 − max(1−t, 0)⁴) dt/t ([`FrobeniusWeight.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/FrobeniusPrimeSums/FrobeniusWeight.lean)).

**What the bound says** (high confidence). R(y) ≈ 4y for small y, and R(y) = 25/12 + log y for y ≥ 1. So the kernel is about 4/p for x ≪ p ≪ qx. The inequality is therefore a one-sided bound for a smoothed Mertens sum over (x, qx], with error of square-root type. Because S is free, the bound controls the positive part.

**From the bound to a zero-free half-plane.**
1. **Laplace transform.** A Laplace-transform argument, with non-negativity, a Tauberian lemma and the classical fact that ζ(σ) ≠ 0 for real σ ∈ (0, 1), shows that Σ_p w_c(p)·log p·p^{−w} − (1/#G)/(w−1) is holomorphic on Re w > 1/2 for each class ([`DifferentiableOnEqPrimes4.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/FrobeniusPrimeSums/DifferentiableOnEqPrimes4.lean); [`MellinIciIndicator.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/ChebyshevLaplaceTransforms/MellinIciIndicator.lean)). Two observations drive this step:
   - summing the classes gives the rational prime sum, where Laplace positivity upgrades one-sided control to two-sided control;
   - each single class then follows from the total and from the other classes' one-sided bounds.
2. **Zero-free half-plane.** Expressing prime-ideal counts through the weights makes (s−1)ζ_K(s) holomorphic and zero-free on Re s > 1/2 for every K ⊆ L ([`ZeroFreeRegularizedZetaOfFrobeniusWeightBounds.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/FrobeniusPrimeSums/ZeroFreeRegularizedZetaOfFrobeniusWeightBounds.lean)).
3. **Reflection.** Hecke's theta-function functional equation reflects the half-plane result to the line.

**No Artin L-function, Brauer induction or reciprocity enters the ERH proof.**

**Artin holomorphy needs a second tensor output**, `ArtinLSeriesCondition_7`. This is a purely combinatorial statement about residue-box profiles in which no L-function appears ([`QuantitativeLogCondition.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/14-l-function-zeros/src/P/ResidueBoxFamilies/GaloisShiftParameters/QuantitativeLogCondition.lean)). The argument runs:
1. **Quadratic form.** Through an explicit-formula datum, the statement bounds a quadratic form in prime powers.
2. **Positivity.** That bound forces the zero-multiplicity class function at 1/2 + iγ to be positive semidefinite on the group algebra ([`AevalIdentity.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/14-l-function-zeros/src/P/ArtinLFunctions/ExplicitFormula/AevalIdentity.lean)). The class function is a Heilbronn-type character in the notes' reading.
3. **No poles.** Positive semidefiniteness excludes poles on the line.
4. **Conclusion.** Brauer induction, Hecke continuation and Artin reciprocity complete the proof. Reciprocity is proved in the corpus via Herbrand quotients.

### The OpenAI argument turns an off-line zero into a persistent excess

**The model.** The proof argues by contradiction on Stepanov's method as simplified by Bombieri, transplanted from curves over finite fields to ℤ ([ERH `main.tex` L145–330](https://github.com/openai/math/blob/HEAD/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex)).

**Setup.** Fix a Galois K/ℚ of degree d and a class C, and put F_C = 1_C/#C. Define S_C(X, s; E) = Σ_{p unramified, sp/X ∈ E} d_p·log p·F_C(Frob_p), with d_p = (p−1)/p², where E has logarithmic measure log q.

**Theorem 2.1 is a two-way criterion** (L1584, L1686). ζ_K has a zero off the line in the strip if and only if some δ, C and interval I of dilations satisfy the following. Along X → ∞ with m = q^u ≍ X^{1/2−δ} and ξ = δ/1000,

inf_{s∈I} S_C(X, s; E) ≥ (log q)/d + m^{−1+ξ}.

Under RH the infimum is at most (log q)·(1/d + O(X^{−1/2}·m^ξ)).

**Ingredients.**
- **The forward direction** uses the Lagarias–Odlyzko explicit formula, Gaussian smoothing on the log scale and a random choice of translates.
- **The auxiliary prime q is fixed.** It splits completely in K and has a principal prime (α) above it. Because m is a power of q, a base-q digit raised to the m-th power keeps its residue mod q; this is how multiplicity enters (L1619).

**The tensor contradiction.** Two tensor functionals give incompatible bounds on an "excess per output" e(T). H is archimedean; J lives on the residue field at (α).
- The **arithmetic bound** uses the excess and the product formula, and gives e(T) ≤ o(1).
- A **geometric construction** with no prime input gives e(T) ≥ (Δ·log q/100)·A − o(A), with A = ⌊√log m⌋ → ∞ and Δ = ½∫₂³ dt/(1+t²)^{3/2} (L2969–3049, L11427).

**Where the exponent 1/2 enters.** It enters through m^{2+50ξ} = o(X), which holds because (2+50ξ)(1/2−δ) < 1.

**Real zeros and Artin L-functions.**
- **Real zeros are handled by classes.** At a real zero the residues satisfy Σ_C #C·r_C(ρ) = 0 and max_C r_C(ρ) > 0, because the alternating series for (1 − 2^{1−s})ζ(s) is positive on (0, 1). The paper notes that counting only completely split primes would give the wrong sign (L1820–1830).
- **Artin L-functions.** Proposition 2.4 (Heilbronn, Stark, Foote–Murty) shows that every zero or pole of an Artin L-function in the strip is a zero of ζ_K. This gives Corollary 1.2, but not holomorphy.

**The Lean version.** The Lean mirror is `critical_line_of_comparison`, with inputs `PrimeTarget`, `HasDigitPrimes`, `ArithmeticBound` and `GainLowerBound` ([`CriticalLine.lean`](https://github.com/openai/math/blob/HEAD/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Comparison/CriticalLine.lean)). The functional equation comes from Tate-thesis zeta integrals ([`Zeta/Reflection.lean`](https://github.com/openai/math/blob/HEAD/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Zeta/Reflection.lean)).

**Relation to family 003.** The December paper replaces OpenAI's family 003 rather than extending it (high confidence). Family 003's 7/8 and 11/12 regions used Kubota–Patterson cubic theta series and a sextic large sieve ([`CONTENTS.md`](https://github.com/openai/math/blob/HEAD/CONTENTS.md)).

### Overlap: identical bookkeeping, different analytic engines

**The two proofs share the whole classical reduction** (high confidence). Both:
- pass to a Galois closure over ℚ;
- weight primes by F_C(Frob_p);
- form a one-sided prime sum over (x, qx] with main term (log q)/#G and q completely split;
- need square-root accuracy, with exponent 1/2 − δ;
- defeat real, Siegel-type zeros by summing classes back to the Riemann zeta function, whose real non-vanishing on (0, 1) is classical;
- regularize the pole by (s−1) with non-vanishing at 1;
- prove a half-plane result and then reflect.

The Alpöge–Claude freedom over finite sets S plays the role of OpenAI's union of intervals E (medium-high confidence).

**They differ in logic and engine.**
- **Logic.** The Alpöge–Claude corpus proves the prime inequality and converts it by Laplace–Tauberian analysis, with no sum over zeros. OpenAI derives the inequality's failure from a hypothetical zero, using all zeros, Gaussian isolation and random selection.
- **The auxiliary prime q.** In the Alpöge–Claude proof q grows with x (x^A ≤ q ≤ x^B). In OpenAI's it is fixed, and the amplification comes from m = q^u digits.
- **Artin holomorphy.** Only the Alpöge–Claude corpus adds it.
- **Functional equation.** Hecke's theta method against Tate's thesis.

**Two further points bear on independence.**
- **OpenAI's own comparison.** OpenAI's ERH paper cites an Alpöge November note on RH and GRH with Claude, which reads a chain of theta lifts as analogous to multiplicity in Stepanov's method. The paper calls its own argument "very different from [Alpöge], even when specialized to Q" ([ERH L130–141](https://github.com/openai/math/blob/HEAD/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex)). Whether the Alpöge–Claude project 14 descends from that November work is undetermined.
- **A third proof with the same strategy.** Liu's contemporaneous ERH preprint for totally real and CM fields also rests on a one-sided bound for a centred prime remainder ([arXiv:2612.00545](https://arxiv.org/abs/2612.00545)). That is a third instance of the same strategy.

### Literature: von Koch, Lagarias–Odlyzko, Heilbronn and Stepanov

**The classical frame** (the notes' reading, medium-high confidence):
- **von Koch.** Von Koch's equivalence between RH and an error of size x^{1/2+ε} ([Zenodo](https://zenodo.org/records/2347595)) appears in one-sided form in the Alpöge–Claude corpus and in banded two-way form in OpenAI's.
- **Landau.** Landau's theorem on Dirichlet series with non-negative coefficients ([MathWorld](https://mathworld.wolfram.com/LandausOscillationTheorem.html)) matches the Alpöge–Claude conversion step.
- **Lagarias–Odlyzko.** Their effective Chebotarev ([via NSF PAR](https://par.nsf.gov/servlets/purl/10152051)) is OpenAI's main analytic reference, for the Deuring reduction and the explicit formula.
- **Stark, Heilbronn, Foote–Murty.** [Stark 1974](https://link.springer.com/doi/10.1007/BF01405166) and Heilbronn's characters frame the Artin side. The Alpöge–Claude positivity argument upgrades the Heilbronn character to a positive-semidefinite one. Weil's explicit formulae ([overview](https://en.wikipedia.org/wiki/Explicit_formulae_for_L-functions)) are the nearest relative, but this is not Weil's criterion.

**Hecke, Artin and Brauer.**
- Hecke's L-functions ([Math. Z. 1](https://eudml.org/doc/167468); [Math. Z. 6](https://eudml.org/doc/167556)) feed Brauer induction on both sides.
- Artin's 1924 and 1930/31 papers are available via an [arXiv commentary](https://arxiv.org/pdf/2208.05014) and [Roquette's notes](https://www.mathi.uni-heidelberg.de/~roquette/lfunktio.pdf).
- Brauer 1947, Hecke 1917, Riemann 1859 and Iwaniec–Kowalski are unverified.

**OpenAI's template** is Stepanov 1969 with Bombieri's Bourbaki exposition (from its bibliography; no link verified).

**Not used by either proof:**
- [Li's criterion](https://en.wikipedia.org/wiki/Li%27s_criterion);
- [Connes's trace formula](https://arxiv.org/abs/math/9811068);
- [de Bruijn–Newman](https://arxiv.org/abs/1801.05914v2);
- explicit zero-free regions ([Mossinghoff–Trudgian–Yang](https://arxiv.org/pdf/2212.06867));
- numerical verification ([Platt–Trudgian](https://arxiv.org/pdf/2004.09765)).

The Clay problem statement is in Bombieri's [Millennium Prize chapter](https://www.claymath.org/library/monographs/MPPc.pdf).

**Contemporaneous AI-assisted claims:**
- [Liu](https://arxiv.org/abs/2612.00545);
- [Banks's exposition](https://arxiv.org/abs/2612.09198);
- Axiom's Hexagon report 2611.01389 (unverified).

## Zilber–Pink: internal GRH and point counting versus periods and proof search

### Statements: Ackermann bounds on a Lie-lattice model versus recursive bounds in Pink's setting

| | Alpöge–Claude | OpenAI |
|---|---|---|
| Framework | **Pure case:** Γ\D for a Lie lattice with integer structure constants; period points J with (ad J)³ = −ad J and a positivity condition; Γ any arithmetic group, with no congruence condition; algebraic structure from bounded Γ-invariant modular forms. **Mixed case:** a weight-0/1/2 Lie-lattice model. | Pink's mixed Shimura data, with any centre and any compact open level, Hecke translates, and canonical models over Q̄ |
| Definitions | Habegger–Pila defect and optimality; covers by atypical subvarieties | Habegger–Pila |
| Bound | At most ack(22, δ+s+1) optimal subvarieties (ack(26, ·) in the mixed case), each a component of a set cut out in weight at most that bound. Uniform over all data of size ≤ s. | Σ_{Z optimal} deg Z ≤ F_S(d) for every irreducible locally closed Y of degree ≤ d. F_S is recursive and depends on S and on the embedding. |
| Heights | Coordinate ratios of optimal points are algebraic of size at most an iterated-Ackermann c(b); C·D^{1/e} bounds over finitely generated fields | — |
| Algorithm | None stated | Lists the optima, defects and special closures of X defined over a number field (congruence level) |
| André–Oort | A separate conjunct | Contained as the defect-zero optima |

Sources: [`statements/ZilberPinkConjecture.lean` L15–313](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/ZilberPinkConjecture.lean); [`statements/ZilberPinkHeights.lean` L240–395](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/ZilberPinkHeights.lean); [Zilber–Pink `main.tex` L197–280](https://github.com/openai/math/blob/HEAD/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex); [`EffectiveZilberPink.lean` L650–1027](https://github.com/openai/math/blob/HEAD/lean/ComparatorChallenges/EffectiveZilberPink.lean).

**Where the Alpöge–Claude statement is stronger** (high confidence):
- explicit, uniform bounds;
- heights of optima;
- non-congruence Γ.

**Where OpenAI's is stronger:**
- Pink-general data;
- arbitrary embeddings;
- a degree-sum bound;
- an explicit listing algorithm, including reducible inputs.

**Coverage of the mixed case is uncertain.** It is not established whether the Alpöge–Claude mixed datum captures every Pink datum (medium confidence on coverage).

### The Alpöge–Claude proof is Pila–Zannier with an internal ERH

**Formally the theorem is conditional.** `rothCondition_3` derives pure and mixed Zilber–Pink, André–Oort-type finiteness and the effective bounds from a hypothesis bundle with two analytic inputs ([`RothCondition.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/15-zilber-pink/src/P/PureShimuraVarieties/ChebotarevInputs/RothCondition.lean); [`KeepCondition.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/15-zilber-pink/src/P/PureShimuraVarieties/ChebotarevInputs/KeepCondition.lean)):
- **A zero-free strip.** For some δ > 0, (s−1)ζ_K(s) is holomorphic and nonzero on Re s > 1 − δ for every number field K.
- **Effective Chebotarev.** For every Galois L/K, every σ ∈ Gal(L/K) and every r > 0, there is a prime p ∤ r with Frobenius σ and p ≤ ([L:ℚ] + log|disc L| + log r + 2)^24.

**Both inputs are GRH-strength.** Known GRH-conditional bounds have this shape; unconditionally only bounds polynomial in the discriminant are known. This is per the notes and not web-verified.

**The corpus discharges both inputs with δ = 1/2 from its own zero-free half-plane** ([`OneHalfPosBoth.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/15-zilber-pink/src/P/PureShimuraVarieties/ChebotarevInputs/OneHalfPosBoth.lean)). Import counts make the split visible:
- **The conditional theorem's closure** has 7,894 modules, none from GaloisPrimeEstimates or ClassFieldTheory.
- **The discharge** has 3,747 modules, including 742 from GaloisPrimeEstimates, 367 from ClassFieldTheory and 1,465 from the tensor framework.

**The Alpöge–Claude Zilber–Pink and André–Oort results therefore depend on its ERH.**

**The conditional part follows the Pila–Zannier and Habegger–Pila architecture** (medium confidence). Every ingredient is internal and there is no o-minimality:
- **Functional transcendence.** An Ax–Schanuel-type inequality for analytic discs ([`UY.lean` L39–41](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/15-zilber-pink/src/P/PureShimuraVarieties/LieLattices/UY.lean)).
- **Point counting.** Pila–Wilkie-type counts: more than C·T^ε points of complexity ≤ T force an analytic disc (L47–54). They are proved by Pfaffian (Khovanskii) zero counts, holomorphic and polydisc counting, and hyperfilter (ultrapower) arguments.
- **Large Galois orbits.** For an algebraic point over k with height parameter η, the complexity of its special closure is at most ([k:ℚ] + η + 2)^c (L81–97). This uses:
  - ℓ-adic Galois images, which need effective Chebotarev;
  - p-adic Sen operators;
  - auxiliary modular forms with zero and multiplicity estimates (editors' descriptions).
- **Reduction to Siegel space.** Lie-lattice data are reduced to subdomains of Siegel space through minuscule symplectic representations.

**André–Oort** is proved separately along a Hecke–Frobenius route at special points. This is the Edixhoven–Yafaev and Klingler–Ullmo–Yafaev style, which historically needed GRH for the same two inputs.

**Effectivity** comes from a size calculus on growth functions ≥ ack(6, ·).

### The OpenAI proof compares periods and never counts points

**What the paper omits.** It has no Pila–Wilkie counting, no Ax–Schanuel theorem as input, no Galois-orbit lower bounds, and no Chebotarev or Riemann-hypothesis input. A keyword search of the TeX finds no occurrences of those terms outside the introduction and bibliography ([Zilber–Pink `main.tex`](https://github.com/openai/math/blob/HEAD/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex)).

**The argument has four stages.**
1. **Reduction to one variety over Q̄.** All complex Y of degree ≤ d reduce to a single variety X_d ⊂ S^r over Q̄. The construction is a family and product trick through powers of a curve C ⊂ S with a finite map to A¹ (Theorem 3.1, L954–967).
2. **Chow-form count.** Suppose M, Q and H bound the degrees, coefficient-field degrees and heights of the optima of X. Lemma 4.1 then bounds their number by (N+1)M²(1+J)^L, with J and L explicit in N, M, Q and H (L1170–1223).
3. **Bounds on individual optima.** These come from a finite-precision comparison between period matrices and rational Hodge tensors. It tests polynomials whose degrees and heights grow more slowly than every power of the putative bound u (L432–492). Three tools are involved:
   - **The dimension inequality** d_Y + dim Z ≤ dim Y + d_Z plays Ax–Schanuel's role, proved at an algebraic point.
   - **A mean-order argument** uses 2-adic arithmetic images and Galois conjugates (L3244–3362).
   - **Hodge-tensor height bounds** come from OpenAI's companion tensor papers (L502–506). The bibliography cites AC 124 times and "Monodromy and algebraic relations among periods" 98 times.
4. **Effectivity by proof search.** The bound is made effective by searching for proofs in a fixed finite fragment of set theory. Compactness over countably saturated models shows the search halts (Lemma 7.2, L2239–2323). That is why F_S is recursive but not explicit.

### Overlap: shared definitions, disjoint mechanisms

**What the proofs share:**
- the Habegger–Pila definitions;
- a reduction from ℂ to Q̄;
- a mild complexity scale: polynomial in the Alpöge–Claude corpus, "subpower" in OpenAI's;
- conceptual use of nonstandard methods: hyperfilters in the Alpöge–Claude counting; ultrapowers and saturated models in OpenAI's search;
- Galois conjugates, and ℓ-adic or 2-adic images.

**The mechanisms are almost disjoint** (high confidence). Each stakes Zilber–Pink on a different foundation that the community has not checked:
- **Alpöge–Claude** rests it on its ERH, and so on its Gaussian-geometry framework.
- **OpenAI** rests it on adelic comparison of Hodge filtrations and on its monodromy paper.

OpenAI's earlier family 016 used the classical Pila–Zannier strategy with G-function-type height bounds. The December paper cites family 016 only as related work.

### Literature: the o-minimal programme on one side, Hodge theory on the other

**The Alpöge–Claude proof internalizes the o-minimal and large-Galois-orbit programme:**
- [Pila–Wilkie](https://projecteuclid.org/journals/duke-mathematical-journal/volume-133/issue-3/The-rational-points-of-a-definable-set/10.1215/S0012-7094-06-13336-7.short);
- [Pila–Zannier](https://ems.press/journals/rlm/articles/1747);
- [Pila 2011](https://annals.math.princeton.edu/2011/173-3/p11);
- Habegger–Pila ([2012](https://www.cambridge.org/core/journals/compositio-mathematica/article/some-unlikely-intersections-beyond-andreoort/256713D3D07BEC2BB49C616E41669C9A); [2016](https://arxiv.org/abs/1409.0771v1)), the source of the defect and optimality definitions both corpora use;
- [Daw–Ren](https://www.cambridge.org/core/journals/compositio-mathematica/article/applications-of-the-hyperbolic-axschanuel-conjecture/8EE3CB331B39E5E9D4A002D3727A5F44);
- [Mok–Pila–Tsimerman](https://annals.math.princeton.edu/2019/189-3/p07);
- [Gao's mixed Ax–Schanuel](https://www.cambridge.org/core/journals/compositio-mathematica/article/mixed-axschanuel-for-the-universal-abelian-varieties-and-some-applications/B7B749EF019FEB8CF9770386D466BB2E);
- [Tsimerman](https://annals.math.princeton.edu/2018/187-2/p02), whose arXiv text records Klingler–Ullmo–Yafaev's GRH-conditional André–Oort;
- [Binyamini–Schmidt–Yafaev](https://arxiv.org/abs/2104.05842);
- [Binyamini's effective counting](https://arxiv.org/pdf/2009.00892);
- [Pila's 2022 monograph](https://www.cambridge.org/core/books/pointcounting-and-the-zilberpink-conjecture/BD14CC45DD9C6E19F049E9F8372938D6).

**OpenAI's paper cites the following as load-bearing:**
- [Pink 2005](https://link.springer.com/chapter/10.1007/0-8176-4417-2_11), with the conjecture preprint (unverified);
- Pink's thesis, Saito's mixed Hodge modules and Cattani–Kaplan(–Schmid) (unverified);
- Habegger–Pila 2016;
- Barroero–Dill (unverified);
- [Binyamini–Daw](https://ar5iv.labs.arxiv.org/html/2105.12760), its nearest effective precedent;
- Klingler–Tayou, for varieties not defined over Q̄ (unverified).

**OpenAI cites none of** Pila–Wilkie, Pila–Zannier, Mok–Pila–Tsimerman or Binyamini's counting. **The origins of the problem** are [Zilber 2002](https://www.cambridge.org/core/journals/journal-of-the-london-mathematical-society/article/exponential-sums-equations-and-the-schanuel-conjecture/F0EC219618A98F3D7C241BF46BB34630) and the [Klingler–Ullmo–Yafaev survey](https://arxiv.org/abs/2107.08838) context; Edixhoven–Yafaev 2003 and Pila–Shankar–Tsimerman 2021 are unverified.

## Beyond the headlines: uniform and astronomical against complete and small

| Theme | Alpöge–Claude | OpenAI | Relation |
|---|---|---|---|
| Beal, Fermat–Catalan | Exponents ≥ 7: every term ≤ 12^{ack(13,29)}. Beal once C^z exceeds that bound (further theorem, via a Formal Conjectures bridge). | Beal for all exponents ≥ 3 (Lean); signed rational Catalan (TeX) | OpenAI's Beal, as stated, implies the Alpöge–Claude partial result |
| Fermat | x^n + y^n = 1 over fields of degree ≤ d has only trivial solutions for n ≥ C(d), tower-type (further theorem) | FLT over ℤ, all n ≥ 3 (Lean) | Incomparable |
| Four-term sums | Σ c_i x_i^N = 0 with N ≥ 7, N ≠ 8: height bound with ack(13, ·). N = 8: an octic exception (published statement and further theorems). | The smallest exceptional locus Z(c) for h ≤ c·rad, c > 1, is computable (Lean) | The octic lies in Z(c) for 1 < c ≤ 2 (the notes' computation) |
| Nagell–Ljunggren, Goormaghtigh | Goormaghtigh: explicit bound on x, y, m, n (further theorem) | Positive Nagell–Ljunggren solved: 121, 400, 343 (TeX) | Disjoint |
| Powerful numbers | Q₂ of k consecutive integers ≤ C·n^{2+ε} for every k; cube-full and powerful neighbours bounded (further theorem) | Erdős–Mollin–Walsh: no three consecutive powerful numbers; Q₂(N³−N) < 2345·N^{3−χ}, χ ≈ 0.0855 (TeX) | Neither implies the other |
| Mordell-type and uniformity | Effective Mordell and Siegel; Faltings, Shafarevich, Szpiro, uniform torsion, Serre uniformity, Lang–Silverman, all explicit (published statements) | Theorem C of the abc paper, not effective; a CHM remark | Alpöge–Claude stronger on effectivity |
| Roth, Ridout, Subspace | Effective thresholds for algebraic numbers (published statements) | Irrationality exponent 2 for real periods, including π (family 382, Lean); spectral height inequalities on P¹ (TeX) | Incomparable |
| Skolem, class groups, sum-product | Skolem decidable; ℓ-torsion ≪ disc^ε; Erdős–Szemerédi over fields of bounded degree (published statements) | — | Alpöge–Claude only |
| Squarefree values, Büchi, Erdős–Ulam, dynamics, resolution of singularities | Explicit bounds or full statements (further theorems, editor-stated) | — | Alpöge–Claude only |
| Transcendence | Only an Ax–Schanuel-type statement for j | Schanuel; p-adic Schanuel; π and the odd zeta values algebraically independent; Leopoldt (family 382, partly Lean) | OpenAI only |

Sources: [`further/formal-conjectures/FermatCatalanBridge.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/further/formal-conjectures/FermatCatalanBridge.lean); [`statements/FourTermEquation.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/statements/FourTermEquation.lean); [`further/statements/PlaneOcticGeometry.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/further/statements/PlaneOcticGeometry.lean); [`further/statements/ExplicitAbcConsequences.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/further/statements/ExplicitAbcConsequences.lean); [`Beal.lean`](https://github.com/openai/math/blob/HEAD/lean/ComparatorChallenges/Beal.lean); [`MinimalFourTermException.lean` L155–387](https://github.com/openai/math/blob/HEAD/lean/ComparatorChallenges/MinimalFourTermException.lean); [Beal `main.tex`](https://github.com/openai/math/blob/HEAD/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex); [Erdős–Mollin–Walsh `main.tex`](https://github.com/openai/math/blob/HEAD/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex); [`lean/docs/382.md`](https://github.com/openai/math/blob/HEAD/lean/docs/382.md).

**The scopes are opposite in kind** (high confidence).
- **OpenAI** settles a handful of classical equations completely. It uses new height inequalities, numerical bounds such as 2^57 or 2^114, and exhaustive search. It explicitly avoids its own abc for these cases, because the tow₆ abc threshold is far beyond search (Beal L199–218).
- **Alpöge–Claude** proves uniform statements across number fields, coefficients and families. Its tower and Ackermann bounds reduce each problem only to a finite search in principle.

**Where both treat the same equation over ℤ, OpenAI's complete answer subsumes the Alpöge–Claude effective finiteness.** Neither touches the Alpöge–Claude number-field generality.

**A meeting point the repositories do not state: the four-term octic.** The notes computed the following from the Alpöge–Claude parametrization; neither repository states it.
- The plane octic sits in the zero-sum plane of P³. It is parametrized by y² = x³ + x + 2 and carries the exceptional 7-full four-term sums.
- It has genus 1, plane degree 8, and four boundary places.
- It therefore satisfies OpenAI's criterion for membership in Z(c) exactly when c ≤ 2.
- If OpenAI's theorem holds, the octic and its two permuted copies lie in OpenAI's minimal exceptional locus for every c ∈ (1, 2]. That range includes c = 7/4, the radical exponent forced by 7-full sums.
- Whether the two loci coincide is undetermined.

**The pattern of the Alpöge–Claude further theorems.** They systematically make explicit the classical literature of the form "abc, Vojta or Lang implies X":
- Granville on squarefree values ([via Murty–Pasten](https://mast.queensu.ca/~murty/Murty-Pasten2.pdf));
- Silverman on non-Wieferich primes ([overview](https://en.wikipedia.org/wiki/Wieferich_prime));
- Hindry–Silverman on integral points ([EuDML](https://eudml.org/doc/143604));
- Abramovich on uniform integral points ([arXiv](https://arxiv.org/abs/alg-geom/9505038));
- [Pacelli](https://arxiv.org/pdf/alg-geom/9601004) and Caporaso–Harris–Mazur on uniform Mordell;
- Vojta on Büchi's problem ([context](https://arxiv.org/pdf/2412.16740));
- Shaffaf, Tao and Ascher–Braune–Turchet on Erdős–Ulam ([Shaffaf](https://arxiv.org/pdf/1501.00159); [ABT](https://arxiv.org/pdf/1901.02616.pdf));
- [Poonen](https://arxiv.org/pdf/0902.3961) on polynomial injections ℚ² → ℚ;
- [Looper](https://arxiv.org/pdf/1901.04385) on uniform boundedness in dynamics.

**Known theorems and open problems among them.**
- **Known theorems:** Ouaknine–Worrell positivity for order ≤ 5 ([arXiv:1307.2779](https://pdf.arxiv.org/pdf/1307.2779)), Ax–Schanuel for j, and Darmon–Granville finiteness per signature ([PDF](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf)).
- **Open problems not known to follow from abc or Vojta:** Skolem decidability in general, effective Roth, and Erdős–Szemerédi over fields of bounded degree.
- **No conflict with the 2026 counterexamples.** The 2026 counterexamples to sum-product over ℝ use number fields of unbounded degree, so they do not contradict the bounded-degree statement ([arXiv:2605.28781](https://arxiv.org/abs/2605.28781)).
- **The one indirect link between the corpora' transcendence and Skolem results.** OpenAI's p-adic Schanuel would discharge one hypothesis of the known conditional Skolem algorithm ([Skolem meets Schanuel](https://arxiv.org/pdf/2204.13417)), while the Alpöge–Claude corpus claims Skolem decidability outright.

**OpenAI's classical anchors** are Bennett–Levin for Nagell–Ljunggren ([arXiv:1312.4037](https://arxiv.org/pdf/1312.4037)), [abc-conditional Erdős–Mollin–Walsh bounds](https://www.arxiv.org/pdf/2210.00281), and the [Goormaghtigh literature](https://arxiv.org/html/2410.03677v2).

## Open questions the repositories leave unresolved

| Question | Why it matters | Where an answer would come from |
|---|---|---|
| Is the Alpöge–Claude crossing identity the construction in the Claude 3-SAT preprint that ATG credits? | It would document shared upstream content in the tensor core | Hexagon 2610.00577v1 and Khoruzhii's note (both unread); [`Isomorphic.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/HEAD/projects/11-abc-roth-subspace-class-groups/src/Q/WittVectorsAndTensors/TensorValuationMetrics/Isomorphic.lean); EG `curvature.tex` L21–37 |
| Do the abc endgames compute the same quantity? That is, does the Alpöge–Claude "length" on lattices of vanishing conditions match OpenAI's tensor functional on probe tensors? | It decides whether the second halves are reformulations of each other or distinct proofs | `TowerConstants/DepthCondition.lean`; abc TeX §§5–10 |
| Does the dyadic four-cycle proof mirror ATG Part III's compression step by step? | Same question for the foundations | `P/Framework/DyadicCycleBound/`; ATG L3816–4363 |
| Which OpenAI draft produced the Lean abc constants, and is Theorem D (dyadic ranges) formalized? | It fixes what OpenAI's machine-checked abc actually claims | `Effective/Statement.lean` header; Vojta TeX Appendix A; `lean/docs/383.md` |
| Does the Alpöge–Claude Vojta proof use its abc theorems logically, and do its consequence statements route through `vojtaExplicit`? | It decides the dependency structure; the notes infer that it does not use them | A term-level dependency check, which needs a build |
| How does the Alpöge–Claude framework prove the truncated weighted prime-sum bound? Is it the same inequality as OpenAI's J(T⁺) ≤ H(T) + …? | This is the core of ERH on both sides | `projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/`; ERH TeX §3 |
| Does project 14 descend from Alpöge's November theta-lift RH/GRH work, which OpenAI calls very different? | Provenance | `alpo.ge/remark.pdf` (unopened); [Banks](https://arxiv.org/abs/2612.09198) |
| Does the Alpöge–Claude mixed Lie-lattice datum capture every Pink datum? Does its Ax–Schanuel-type inequality have Mok–Pila–Tsimerman strength? | It fixes the scope of the Alpöge–Claude Zilber–Pink result | `statements/ZilberPinkConjecture.lean` L170–243; `UY.lean` |
| Is OpenAI's Lean Zilber–Pink proof complete, and does it follow the TeX's proof search? | Verification of the OpenAI Zilber–Pink claim | `lean/OAI/AlgebraicGeometry/ZilberPink/` (2,358 files, not inspected) |
| Is OpenAI's Z(c) for c near 7/4 exactly the three octics? What is the rank of y² = x³ + x + 2 over ℚ? | It decides whether the two four-term exceptional sets agree, and whether infinitely many 7-full sums exist over ℚ | Output of the comparator algorithm; an elliptic-curve database |
| Are the secondary reports of outside checks accurate (the four-term comparator failure; Sutherland compiling OpenAI's abc)? | Verification status | A primary report, such as `math.mit.edu/~drew/abc/` (unverified) |
| Do the formal statements say what is intended? This covers the Alpöge–Claude editor-written further statements, the self-contained definitions of Shimura data and modular forms, and OpenAI's ERH quantified over continuations. | Machine checks certify only the formal statements | The statement files in both repositories |

## Conclusion

The comparison changes what should be checked first. The shared object is an architecture rather than a single lemma. It has three parts: tensor functionals on points of a plane, an ℓ-adic soft-min envelope, and a product-formula inequality that turns tensor lower bounds into height bounds. Both corpora route abc, Vojta and ERH through it, and Zilber–Pink as well (directly in OpenAI's case, through ERH in the Alpöge–Claude case). Where the arguments are closest, in the abc auxiliary polynomial, they agree down to the shape of a translation loss. **The foundation is therefore where verification has the most leverage.**
- In the Alpöge–Claude corpus, the dyadic four-cycle bound and the Gaussian-geometry realization are machine-checked inside every target closure.
- In the OpenAI corpus, the general adelic comparison theorems are not stand-alone comparator targets, even though the lemmas the abc and ERH proofs use sit inside their checked closures.

**The divergences are trades, not accidents.**
- **The Alpöge–Claude corpus** buys explicit constants and uniformity with ultrafilter limits, Gaussian models and an internal GRH. Its Zilber–Pink and André–Oort results inherit that GRH: if its ERH failed, they would fail with it.
- **The OpenAI corpus** buys generality (Pink's framework, varying base fields, transcendence) and algorithmic outputs (primitive-recursive optimal abc constants, lists of optima). It pays with proof search over nonstandard models and with non-explicit constants.

The documented provenance is thin. In one direction, OpenAI's tensor theory credits a Claude preprint. In the other, OpenAI disclaims knowledge of the Alpöge–Claude proofs. With identifiers reassigned after the fact, only mathematical content can bear on independence, such as the matching translation-loss formula. Until the mathematical community has examined these claims, the most precise summary is what each repository reports having machine-checked, and that differs sharply between the two.
