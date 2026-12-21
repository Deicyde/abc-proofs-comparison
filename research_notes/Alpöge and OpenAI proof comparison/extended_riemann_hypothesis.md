# Extended Riemann Hypothesis: Alpöge–Anonymous–Claude (A) vs openai/math family 384 (B)

Conventions. A = `AndrewVSutherland/alpoge-anon-claude` (local checkout `/private/tmp/claude-501/s/024038009962/scratchpad/alpoge-repo`; links below are `https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/<path>`); A's project-14 sources are under `projects/14-l-function-zeros/src/`, abbreviated `p14/`. B = `openai/math` (local `/private/tmp/claude-501/s/024038009962/scratchpad/openai-repo`; links `https://github.com/openai/math/blob/main/<path>`); B's manuscript is `preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex`, abbreviated `B-TeX`, cited with line numbers. GitHub URLs were built from the local paths and not opened one by one. Everything marked "quoted" was read in the local files. Nothing was built or run. Neither corpus was checked for correctness here. A's VERIFICATION.md reports 448/448 checker passes for the 59 target theorems and 480/480 for the 60 further statements. B's `lean/docs/384.md` says "Lean also proves" RH and GRH. A text search found no `sorry` in B's `lean/OAI/NumberTheory/ExtendedRiemannHypothesis/` (631 files) or in A's `p14/P/`. That search is not a build. A has no prose paper; its directory and declaration descriptions are the editors' (`names/*.tsv`), not the authors'.

## 1. Statements: who states what, in which form

### Takeaway
Both prove ERH for Dedekind zeta functions of all number fields, in equivalent forms: A asks for some entire (s−1)ζ_K, B quantifies over every continuation. The main difference is the Artin side.
- A proves Artin holomorphy (published statement) and the Dedekind conjecture (published), plus a "regularized Artin GRH": (s−1)^{dim V^G}L(s,ρ) is entire with its zeros in Re s>0 on the line.
- B proves only that Artin L-functions have their zeros **and poles** in the open strip on the critical line. B says explicitly that it does not exclude poles on the line.
- B also states and machine-checks Mathlib's `RiemannHypothesis`, GRH for primitive Dirichlet characters and finite-order Hecke L-functions. A has RH and Dirichlet-GRH theorems only in files that no proof file imports (compiled, not statement-checked).

### Cited Findings
**A, published statements (Alpöge, 7 Dec 2026), proved in project 14:**
- ERH: `Statement := ∀ (F : Type) [Field F] [NumberField F], ∃ Z : ℂ → ℂ, Differentiable ℂ Z ∧ (∀ s, 1 < s.re → Z s = (s - 1) * NumberField.dedekindZeta F s) ∧ (∀ s, 0 < s.re → Z s = 0 → s.re = 1 / 2)` — [statements/ExtendedRiemannHypothesis.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/ExtendedRiemannHypothesis.lean).
  - Proof file: `ExtendedRiemannHypothesis.Statement = ArtinLSeries.NumberFieldDifferentiableCondition_3 := rfl`, proved by `ArtinLSeries.RepresentationGalTheory.extendedRiemannHypothesis` — [p14/Statements/ExtendedRiemannHypothesisProvedB.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/Statements/ExtendedRiemannHypothesisProvedB.lean).
- Artin holomorphy (`ArtinLSeries.ArtinConjecture`): for every Galois L/K of number fields (any base K), every finite-dimensional complex ρ that is irreducible (only ⊥/⊤ invariant subspaces) and nontrivial (∃ g, ρ g ≠ 1):
  - Euler factors `IsEulerFactor` exist at every finite place: P(z) = det(1 − z·A), A = ρ(σ) on the inertia invariants, σ a Frobenius with σx − x^{Nv} ∈ Q.
  - For every choice of them, ∃ entire f with `HasProd (fun v => (P v (N v ^ (-s)))⁻¹) (f s)` on Re s > 1.
  - No Gamma factors, no zero condition — [statements/ArtinHolomorphy.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/ArtinHolomorphy.lean).
  - Proved by `ArtinLSeries.Unconditional.artinHolomorphy` — [p14/Statements/ArtinHolomorphyProved.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/Statements/ArtinHolomorphyProved.lean).
- Dedekind conjecture — [statements/DedekindConjecture.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/DedekindConjecture.lean):
  - `Quotient`: for every `Algebra k K` of number fields (not necessarily Galois), ∃ entire g with g·ζ_k = ζ_K on Re s>1.
  - `Compositum`: for K, M ⊆ ℚ̄, ∃ entire g with g·ζ_K·ζ_M = ζ_{K⊔M}·ζ_{K⊓M}.
  - Proved via `ArtinLSeries.Dedekind.dedekindQuotient / dedekindCompositum := … Unconditional.regularizedArtinHolomorphy` — [p14/P/ArtinLFunctions/ArtinHolomorphy/DedekindCompositum.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/ArtinHolomorphy/DedekindCompositum.lean).

**A, further theorems (editors' standalone statements of source theorems; not among the 41):**
- `RegularizedArtinGRH`: every finite-dimensional ρ of Gal(L/K) (reducible allowed) and every choice of Euler factors gives ∃ entire f such that
  - the zeros of f with Re s>0 lie on Re s = 1/2, and
  - ∏_v P_v(Nv^{−s})⁻¹ = f(s)/(s−1)^{finrank ρ.invariants} on Re s>1.
  - Source `ArtinLSeries.Unconditional.regularizedArtinGRH` — [further/statements/ArtinGeneralizedRiemannHypothesis.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/further/statements/ArtinGeneralizedRiemannHypothesis.lean), [README.md "Artin L-functions"](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/README.md).
- `RegularizedArtinHolomorphy`: the same without the zero clause — [further/statements/ArtinRegularizedHolomorphy.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/further/statements/ArtinRegularizedHolomorphy.lean).
- The README also lists conditional versions `ArtinLSeries.ArithmeticCondition_6.regularizedArtinGRH/…Holomorphy` "assuming h : GaloisPrimeEstimateInputs and hq : ArtinLSeriesCondition_7" — [README.md](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/README.md).
  - Editorial inconsistency: `names/renames.tsv` describes the same two theorems as "assuming h : ArithDegreeBGtDigitsData". The Lean signature says `(h : ZeroFreeHalfPlane.Field.QuantitativeImpl.GaloisPrimeEstimateInputs) (hq : ArtinLSeriesCondition_7)` — [p14/P/ArtinLFunctions/ArtinHolomorphy/ArtinHolomorphy.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/ArtinHolomorphy/ArtinHolomorphy.lean).

**A, source theorems in files no proof file imports** (compiled by the extra `lake build` but not part of the per-target statement checks — [VERIFICATION.md](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/VERIFICATION.md), "Files that no proof file imports"; listed in `names/unimported-files.tsv`):
- `ZeroFreeHalfPlane.valDual : RiemannHypothesis` (Mathlib's RH) — [p14/P/ArtinLFunctions/ArtinHolomorphy/ValDual.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/ArtinHolomorphy/ValDual.lean).
- `ZeroFreeHalfPlane.quantitativeValDual : NeZeroDirichletCharacterCondition`, i.e. ∀ N, χ : DirichletCharacter ℂ N, s with 0<Re s<1, χ.LFunction s = 0 → Re s = 1/2 (all χ, primitive or not) — [p14/P/ArtinLFunctions/ArtinHolomorphy/QuantitativeValDual.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/ArtinHolomorphy/QuantitativeValDual.lean).

**A, intermediate theorem without Artin holomorphy:** `cardGal … : NumberFieldIsGaloisCondition_32` writes L(s,ρ) = f(s)/(g(s)(s−1)^{dim V^G}) with
- f, g entire, ∃ s with g s ≠ 0;
- all zeros of g on Re s = 1/2;
- zeros of f in Re s>0 on Re s = 1/2;
- g ≡ 1 if dim V = 1.

This is B's Artin statement in different clothing — [p14/P/ArtinLFunctions/GaloisRepresentations/RegularizedArtinGRH.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/GaloisRepresentations/RegularizedArtinGRH.lean), [ExtendedRiemannHypothesis.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/GaloisRepresentations/ExtendedRiemannHypothesis.lean).

**B, Lean comparator challenges** (header: modified from "The Formal Conjectures Authors"):
- In [lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean):
  - `riemannHypothesis : RiemannHypothesis` (Mathlib's).
  - `generalized_riemann_hypothesis` for `χ.IsPrimitive`: χ.LFunction s = 0 and s ∉ trivialZeros χ ⇒ Re s = 1/2, for every s, not only the strip.
  - ERH:
    - `IsDedekindZeta K Z := DifferentiableOn ℂ Z {1}ᶜ ∧ ∀ s, 1 < s.re → Z s = dedekindZeta K s`;
    - `ExtendedRiemannHypothesis K := ∀ Z, IsDedekindZeta K Z → ∀ s, 0 < s.re → s.re < 1 → Z s = 0 → s.re = 1/2`;
    - the docstring explains that the statement quantifies over continuations because Mathlib's `dedekindZeta` is only the Dirichlet series.
- In [lean/ComparatorChallenges/HeckeArtin.lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/HeckeArtin.lean):
  - `exists_heckeLFunction`: for every finite-order idelic Hecke character χ, ∃ Euler denominators D such that for **every finite set S** of omitted factors ∃ L with
    - `IsLFunction D S L` (MeromorphicNFOn on ℂ, Euler product on Re>1, L ≠ 0 there),
    - analytic on 0<Re s<1,
    - `RegularOffCriticalLine L` (analytic and nonzero at every s with 0<Re<1, Re ≠ 1/2).
  - `exists_artinLFunction`: the same for every finite-dimensional ρ of Gal(F/K), Galois F/K, but **without** analyticity in the strip. Only `RegularOffCriticalLine` is required, so zeros and poles may sit on Re s = 1/2.
- The internal theorem `dedekindZeta_criticalLine` (= `CriticalLine`) says ∃ entire g with g 1 ≠ 0, g = (s−1)ζ_K on Re>1, and strip zeros on the line. It is proved by `critical_line_of_comparison Primes.primeTarget hasDigitPrimes arithmeticBound gainLowerBound` — [lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean), [Rational.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Rational.lean).
- GRH is obtained by "specializ[ing] the Artin theorem to cyclotomic fields", ERH by uniqueness of continuation — [FormalConjectures.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean). Scope doc: [lean/docs/384.md](https://github.com/openai/math/blob/main/lean/docs/384.md).

**B, TeX:**
- Theorem 1.1: every zero of ζ_K in 0<Re s<1 lies on Re s = 1/2 ([B-TeX L104](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L104)).
- Corollary 1.2: zeros of finite-order Hecke L-functions, and zeros and poles of Artin L-functions, in the strip lie on Re s = 1/2. The text adds "Our argument does not exclude poles on the critical line" ([B-TeX L113–122](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L113)).
- Corollary 1.2's proof is Hecke factorization of ζ_K over abelian K/k, then Brauer induction with integral exponents: "Negative exponents can give poles at zeros of the factors" ([B-TeX L11427ff](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11427)).
- Appendix A, Corollary (short intervals): primes of every Frobenius class in intervals of length h ≥ c√x(H_L + n_L log(x/h)) (B-TeX §A, "Primes in short intervals").

**Statement table**

| Statement | A | B |
|---|---|---|
| ERH, all number fields | Published, checked; ∃ entire Z = (s−1)ζ_K, zeros with Re>0 on line | Comparator; ∀ continuation Z holomorphic off {1}, strip zeros on line (internal form adds g(1) ≠ 0) |
| RH (Mathlib `RiemannHypothesis`) | Only `valDual`, unimported file; also ERH at F = ℚ | Comparator `riemannHypothesis` |
| GRH, Dirichlet | Only `quantitativeValDual` (all χ, strip zeros), unimported file | Comparator, primitive χ, all non-trivial zeros |
| Hecke finite order | Not separately stated | Comparator: analytic in strip, zeros on line, any finite S omitted |
| Artin, zero location | Further: (s−1)^{dim V^G}L entire with zeros on line (stronger) | Comparator: zeros and poles in strip on line |
| Artin holomorphy | Published, proved for all base fields | Not claimed (poles on the line not excluded) |
| Dedekind conjecture (quotient, compositum) | Published, proved | Not stated |

### Inferences
- The two ERH statements are equivalent: by the identity theorem any continuation agrees with A's Z/(s−1). A's statement also asserts that Z has no zeros with Re s ≥ 1, which B gets from g(1) ≠ 0 together with classical non-vanishing on Re s = 1. (High confidence.)
- A's `RegularizedArtinGRH` implies B's `exists_artinLFunction`, and A's `ArtinConjecture` plus B's statement give A's GRH. B's freedom to omit Euler factors is harmless in the strip: removed factors vanish only on Re s = 0. (High confidence.)
- B's Hecke statement follows classically from A's results via class field theory, but A states none of it. (High confidence.)

### Gaps
- No build or replay was run for either tree. The A files that hold RH and Dirichlet GRH were compiled per VERIFICATION.md but never compared against a standalone statement.
- B's Lean was not checked for axioms beyond the text search for `sorry`.

## 2. Mechanism in A: how zeros off the line are excluded

### Takeaway
For ERH, A uses route (a), not (b) or (c).
1. The tensor framework (`GaloisPrimeEstimateInputs`, proved unconditionally) delivers a **one-sided, smoothed, Frobenius-class-weighted prime sum bound with error x^{−δ} for every δ<1/2**. The sum runs over the window (x, qx], with q a prime splitting completely in a Galois field L and x^A ≤ q ≤ x^B.
2. A Laplace-transform argument turns this into holomorphy, on Re w > 1/2, of each class series ∑_p w_c(p) log p p^{−w} − (1/|G|)/(w−1). This is a Landau/Tauberian-type step, combined with non-vanishing of ζ(σ) for real σ in (0,1) and a summation over classes.
3. Hence (s−1)ζ_K(s) continues holomorphically and zero-free to Re s > 1/2 for every K ⊆ L. The functional equation reflects this to the line.
4. Artin holomorphy needs a second tensor output (`ArtinLSeriesCondition_7`) that gives a prime-power quadratic-form bound. Through an explicit-formula datum, this bound forces the "zero-multiplicity class function" (a Heilbronn-type character at 1/2+iγ) to be positive semidefinite on the group algebra, so no Artin L-function has a pole on the line. Brauer induction, Hecke continuation and Artin reciprocity enter only in the Artin part.

### Cited Findings
**Top level: ERH from a zero-free half-plane plus the functional equation.**
- `extendedRiemannHypothesis := extendedRiemannHypothesis_2 DeductionImpl.mvPolynomialMatrix.discrIdentity ZeroFreeHalfPlane.all_regularizedZeta_zeroFree_rightOfHalf` — [p14/P/ArtinLFunctions/ArtinHolomorphy/ExtendedRiemannHypothesis.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/ArtinHolomorphy/ExtendedRiemannHypothesis.lean).
- The functional equation input, `NumberFieldDifferentiableCondition_2`: ∀ K, ∃ entire ξ with ξ(1−s) = ξ(s) and ξ(s) = s(s−1)|d_K|^{s/2}Γ_ℝ(s)^{r1}Γ_ℂ(s)^{r2}ζ_K(s) on Re s>1 — [p14/P/ArtinLFunctions/ArtinHolomorphy/Coeff.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/ArtinHolomorphy/Coeff.lean).
  - Proved as `LSeriesContinuation.discrIdentity_5`. The editors describe the method as "theta sums over fractional ideals in the mixed embedding, fundamental cone … Mellin/Gamma integrals" (Hecke's method) — [p14/P/ClassFieldTheory/LSeriesContinuation/DiscrIdentity2.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ClassFieldTheory/LSeriesContinuation/DiscrIdentity2.lean), [names/directories.tsv](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/names/directories.tsv).
- The reflection step: Z := dslope H 0, Z = W (the zero-free function) on Re>1/2 by the identity theorem, and a zero with 0<Re<1/2 is reflected via ξ(1−s) = ξ(s) — [p14/P/ArtinLFunctions/GaloisRepresentations/ExtendedRiemannHypothesis2.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/GaloisRepresentations/ExtendedRiemannHypothesis2.lean).
- The half-plane statement: `HasZeroFreeRegularizedZetaContinuation K σ₀ := ∃ Z, DifferentiableOn ℂ Z {s | σ₀ < s.re} ∧ (∀ s, 1 < s.re → Z s = (s − 1) * dedekindZeta K s) ∧ ∀ s, σ₀ < s.re → Z s ≠ 0`, and `AllRegularizedZetaZeroFreeRightOfHalf := ∀ K, … (1/2)` — [p14/P/ClassFieldTheory/RiemannHypothesisReductions/HasZeroFreeRegularizedZetaContinuation.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ClassFieldTheory/RiemannHypothesisReductions/HasZeroFreeRegularizedZetaContinuation.lean).

**The tensor input** — [p14/P/GaloisGaussianGeometry/BaseGeometryExistence/GaloisPrimeEstimateInputs.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisGaussianGeometry/BaseGeometryExistence/GaloisPrimeEstimateInputs.lean):
- `galoisPrimeEstimateInputs : GaloisPrimeEstimateInputs := ⟨exists_arithmeticGeometry_with_frobenius_and_stepJoins, existsLift.degree, existsLift.bGt, existsLift.fueterPolyaConjectureStatement, basisFinrank_5 …⟩`.
- `all_regularizedZeta_zeroFree_rightOfHalf := all_regularizedZeta_zeroFree_of_primeEstimateInputs galoisPrimeEstimateInputs`.
- The structure's fields — [p14/P/GaloisPrimeEstimates/ArithmeticDegree/GaloisPrimeEstimateInputs.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/ArithmeticDegree/GaloisPrimeEstimateInputs.lean):
  - `arith : ∃ A : ArithmeticGaussianGeometry, PreservesStepJoinsAtPrimes A ∧ IsFrobeniusRankInvariant A`;
  - `degree : ∀ A, Nonempty (ArakelovDegree A)`;
  - `estimates : ∀ A d, d.NumberFieldAlgebraMapCondition 2000`;
  - `params : IooCondition`. Editors: window (1,p), with admissible windows 7 ≤ p, 0<η<1/4, … — [names/renames.tsv](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/names/renames.tsv);
  - `baseChange`.
- From the inputs, `lamQuantitativeMaxLt L (hw : AlgebraMapCondition_11 L) : ∀ δ, 0<δ → δ<1/2 → TruncatedWeightedPrimeSumBound (frobeniusWeight L) (identityFrobeniusPrimes L) δ`, with `AlgebraMapCondition_11 L := ∀ c₀, ∃ w : PairMemDomUpperData L, c₀ ≤ w.algebraMapInProof`.
- The bound is extended to all finite S via `weightedPrimeSumBound_of_truncated` — [p14/P/GaloisPrimeEstimates/ArithmeticDegree/ArithDegree.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/ArithmeticDegree/ArithDegree.lean).
- The proof of `unfoldIsLittleOLogRpowRpowAtTop : LamCondition_6 L` (L29–30) sets `hb : 0 < 1 / 2 - δ` and uses `isLittleO_log_rpow_rpow_atTop ((2 * c + 8 : ℕ) : ℝ) hb`, so a power of log x is o(x^{1/2−δ}). This is where the square-root barrier appears in the parameters — [p14/P/GaloisPrimeEstimates/ArithmeticDegree/UnfoldIsLittleOLogRpowRpowAtTop.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/ArithmeticDegree/UnfoldIsLittleOLogRpowRpowAtTop.lean).

**The prime statement the tensor framework delivers** (quoted) — [p14/P/GaloisPrimeEstimates/FrobeniusPrimeSums/FrobeniusWeight.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/FrobeniusPrimeSums/FrobeniusWeight.lean):
  `def WeightedPrimeSumBound (sh : Γ → ℕ → ℝ) (𝒬 : Set ℕ) (δ : ℝ) : Prop := ∃ A : ℝ, 1 ≤ A ∧ ∀ B : ℝ, ∃ C : ℝ, ∀ᶠ x : ℝ in atTop, ∀ q ∈ 𝒬, x ^ A ≤ q → (q : ℝ) ≤ x ^ B → ∀ c : Γ, ∀ S : Finset ℕ, (∀ p ∈ S, p.Prime) → ∑ p ∈ S, sh c p * Real.log p * (regularizedLog (x / p) / x - regularizedLog (q * x / p) / (q * x)) ≤ 4 / Fintype.card Γ * Real.log q + C * x ^ (-δ)`
- `frobeniusWeight L c p`: for p prime and p ∤ disc L, #{P | p : c is the arithmetic Frobenius at P}/#{P | p}; otherwise 0.
- `identityFrobeniusPrimes L = {p prime | frobeniusWeight L 1 p = 1}`, the primes splitting completely in L.
- `PrimeCondition_3`: the weights are ≥ 0, ∑_c ≤ 1, and = 1 off finitely many p.
- `regularizedLog y` = ∫_0^y (1 − max(1−t,0)^4)/t dt. Per the editors it equals 25/12 + log y for y ≥ 1 and is at most 4y — [renames.tsv](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/names/renames.tsv).

**From the bound to zero-freeness for every K:**
- `zeroFree_regularizedZeta_of_frobeniusWeightBounds (L) [IsGalois ℚ L] (K : IntermediateField ℚ L) (h : ∀ δ, 0<δ → δ<1/2 → WeightedPrimeSumBound (frobeniusWeight L) (identityFrobeniusPrimes L) δ) : HasZeroFreeRegularizedZetaContinuation K (1/2)` — [p14/P/GaloisPrimeEstimates/FrobeniusPrimeSums/ZeroFreeRegularizedZetaOfFrobeniusWeightBounds.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/FrobeniusPrimeSums/ZeroFreeRegularizedZetaOfFrobeniusWeightBounds.lean).
  - The proof expresses #{P ⊂ O_K : N P = p} as (n/m)∑_{c∈Gal(L/K)} frobeniusWeight L c p for unramified p (`cardIdealEqFinrank_2`).
- Any K is first embedded in a Galois closure: `all_regularizedZeta_zeroFree_of_galois_bounds` — [AllRegularizedZetaZeroFreeOfGaloisBounds.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/ArithmeticDegree/AllRegularizedZetaZeroFreeOfGaloisBounds.lean).

**The classical-analytic step, per Frobenius class (quoted):**
- `differentiableOnEqPrimes_3 L h c : ∃ u, DifferentiableOn ℂ u {w | 1/2 < w.re} ∧ ∀ w, 1 < w.re → u w = ∑' p : Nat.Primes, (frobeniusWeight L c p * Real.log p : ℂ) * (p : ℂ) ^ (-w) - 1 / |Gal(L/ℚ)| / (w - 1)` — [p14/P/GaloisPrimeEstimates/FrobeniusPrimeSums/DifferentiableOnEqPrimes4.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/FrobeniusPrimeSums/DifferentiableOnEqPrimes4.lean).
- It rests on two lemmas — [p14/P/GaloisPrimeEstimates/ChebyshevIntegrals/](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/ChebyshevIntegrals):
  - `differentiableOnEqPrimes_2`: if |ioiRexp_3 a α t − ℓ|·e^{σt} ∈ L¹(0,∞) for every σ<δ, then ∑ a(p) log p p^{−w} − α/(w−1) is holomorphic on Re w > 1−δ.
  - `integrableOnStrictBound_2`: the one-sided `WeightedPrimeSumBound` plus `AtTopIccCondition 𝒬` imply that two-sided integrability.
  - `AtTopIccCondition 𝒬` says ∑_{q∈𝒬, x^A ≤ q ≤ x^B} 1/q ≥ c > 0.
  - ioiRexp_3 is a 12/−24/12 combination at scales 1, 2, 3 of the Riesz-type integral of ∑_{p≤X} a(p) log p log(X/p).

**The Riemann-zeta core** — [p14/P/GaloisPrimeEstimates/ChebyshevLaplaceTransforms/](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/ChebyshevLaplaceTransforms), [ChebyshevIntegrals/ToFinsetLog.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/ChebyshevIntegrals/ToFinsetLog.lean):
- `toFinsetLog : WeightedPrimeSumBound sh 𝒬 δ → DepBoxCondition δ`. `DepBoxCondition δ` is the unweighted version over ℚ: ∃ C, eventually ∃ x' ≥ 2x, ∀ finite sets S of primes, ∑ log p (R(x/p)/x − R(x'/p)/x') ≤ 4 log(x'/x) + C x^{−δ}.
- `riemannZetaNeZero_3 : DepBoxCondition δ → ∀ s, 1−δ < s.re → riemannZeta s ≠ 0`.
- `riemannHypothesis_2 : (∀ δ∈(0,1/2), DepBoxCondition δ) → RiemannHypothesis`.
- `integrableOnGtIoiRexp` makes f(t) = ioiRexp t − 4c + C'e^{−δt} non-negative (from the one-sided bound), writes its Laplace transform via −ζ'/ζ, and uses `riemannZetaNeZero {σ} (0<σ<1) : riemannZeta σ ≠ 0` (`MellinIciIndicator.lean`).
- A Tauberian lemma, `tendstoAtTop_14` (Lipschitz G whose Laplace transform is continuous on Re s ≥ 0 tends to 0), supplies the limit ℓ.
- `integrableOnStrictBound_2` then combines two-sided control of the class sum (over ℚ) with the one-sided bounds for c' ≠ c, shifting t ↦ t + log q, to bound |S_c(t+log q) − S_c(t)| ≤ C e^{−δt/4}.

**Artin holomorphy, the extra input:**
- `Unconditional.regularizedArtinHolomorphy := ArithmeticCondition_6.regularizedArtinHolomorphy galoisPrimeEstimateInputs hcomapMaxCutOutInWeight` (the same pattern gives `…GRH` and `artinHolomorphy`) — [p14/P/ArtinLFunctions/ArtinHolomorphy/RegularizedArtinHolomorphy.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/ArtinHolomorphy/RegularizedArtinHolomorphy.lean).
- `hcomapMaxCutOutInWeight : ArtinLSeriesCondition_7` is built from ResidueBoxFamilies, CoefficientNets, BoxShearEstimates and Filter lemmas — [p14/P/ResidueBoxFamilies/ParameterRegimes/HcomapMaxCutOutInWeight.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ResidueBoxFamilies/ParameterRegimes/HcomapMaxCutOutInWeight.lean).
- `ArtinLSeriesCondition_7` itself is a purely combinatorial and metric statement about residue-box profiles f : Fin N → ℤ → ℕ, with parameters β₀ ≤ 1/100, η ∈ [x^{−a}, x^{−h₀}], n ∈ [x^ϑ, x^{0.95}] and moduli q with x² ≤ log q ≤ x³. No L-function occurs in it — [p14/P/ResidueBoxFamilies/GaloisShiftParameters/QuantitativeLogCondition.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ResidueBoxFamilies/GaloisShiftParameters/QuantitativeLogCondition.lean).
- With `AlgebraMapCondition_11` and an explicit-formula datum, it yields `PowerSeriesCondition (frobeniusWeight L)` (`primeDiscr_4`). This is an upper bound on the prime-power quadratic form `iicRexp sh K0 T f = ∑_{p≤e^T, p>K0} ∑_{1≤j≤T/log p} log p ∑_c sh c p ∑_τ ∫_0^T f(τ, u − j log p) f(c^j τ, u) e^{−u} du` for G-indexed step profiles, roughly by (∫f e^{−u})(∫f)/|G| plus errors — [p14/P/ResidueBoxFamilies/GaloisShiftParameters/PowerSeriesCondition.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ResidueBoxFamilies/GaloisShiftParameters/PowerSeriesCondition.lean).
- `MatrixInProof_3 sh` (the explicit-formula datum):
  - finitely many entire `fn k`, non-vanishing on Re>1/2, of polynomial growth on Re ≥ 0, bounded below on Re = 2;
  - coefficients `coef σ k` with coef σ⁻¹ = conj;
  - the identity ∑_{p,j: c^j=σ} log p·sh(c,p)·p^{−js} = 1/(|G|(s−1)) − ∑_k coef σ k·fn_k'/fn_k.
  - `aevalIdentity_4 D γ σ := ∑_k coef σ k * analyticOrderNatAt (fn k) (1/2 + γ i)` — [p14/P/ArtinLFunctions/ExplicitFormula/Matrix.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/ExplicitFormula/Matrix.lean).
- `MatrixInProof_3.aevalIdentity_278 (D) (hq : PowerSeriesCondition sh) (hsh) (h0 : ∑ σ, D.aevalIdentity_4 0 σ = 0) (γ) : StarRingEndCondition (D.aevalIdentity_4 γ)`, where `StarRingEndCondition θ := ∀ φ : G → ℂ, 0 ≤ (∑ σ, θ σ * ∑ τ, φ (σ*τ) * conj (φ τ)).re` — [p14/P/ArtinLFunctions/ExplicitFormula/AevalIdentity.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/ExplicitFormula/AevalIdentity.lean), [BrauerInduction/ArtinLSeriesCondition.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/BrauerInduction/ArtinLSeriesCondition.lean).
- The result is used in `torsionPointsGal` and `artinConjecture_2` together with:
  - Brauer induction (`ArtinLSeriesCondition_13`);
  - Hecke L continuation with polynomial growth (`NumberFieldDifferentiableCondition`);
  - `NumberFieldIsGaloisCondition`: every ψ : Gal(L/K) → ℂˣ has a ray-class character c with c(Q ∩ O_K) = ψ(Frob) (Artin reciprocity) —
  - [p14/P/ArtinLFunctions/GaloisRepresentations/ArtinConjecture.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/GaloisRepresentations/ArtinConjecture.lean), [ArtinHolomorphy/NumberFieldIsGaloisCondition.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/ArtinLFunctions/ArtinHolomorphy/NumberFieldIsGaloisCondition.lean).
- Editors' descriptions:
  - ExplicitFormula: "positive definiteness of the zero-multiplicity class function at 1/2+i gamma".
  - TestFunctionApproximation: test functions approximating "u0/(u0+u)(1+Re psi e^{i gamma u})".
  - ClassFieldTheory: "Artin reciprocity via Herbrand quotients, local and Kummer norm-index inequalities".
  - BoxTileEstimates: "Artin/Dedekind proofs (253 files), 14 files for ZilberPink/ERH".
  - Source: [names/directories.tsv](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/names/directories.tsv).
- The Dirichlet case: `differentiableOnEqPrimes_4` specializes the class-series result to cyclotomic fields — ∑ χ(p) log p p^{−w} continues to Re>1/2 for χ ≠ 1 — [FrobeniusPrimeSums/DifferentiableOnEqPrimes3.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/FrobeniusPrimeSums/DifferentiableOnEqPrimes3.lean).

### Inferences
- **What the bound says** (high confidence, from computing the kernel).
  - Because R(y) ≈ 4y as y → 0 and R(y) = 25/12 + log y for y ≥ 1, the kernel R(x/p)/x − R(qx/p)/(qx) is ≈ 4/p for x ≪ p ≪ qx, so the main term of the full sum is (4/|G|)·log q, a Mertens-type sum over (x, qx].
  - `WeightedPrimeSumBound` therefore says: the smoothed count of class-c primes in the window (x, qx] is at most its expected value + O(x^{−δ}) for every δ<1/2. That is one-sided square-root-type accuracy, the von Koch-scale error.
- **Why one-sided suffices** (medium-high confidence).
  - Summed over classes, the weights give the ordinary prime sum (`toFinsetLog`).
  - For Riemann ζ a one-sided bound plus Laplace positivity (Landau's principle) plus the classical ζ(σ) ≠ 0 on (0,1) gives two-sided control, i.e. zero-freeness on Re > 1−δ.
  - Two-sided control of each class then follows from the total and the one-sided bounds for the other classes, with the auxiliary scales q.
- **Why Galois fields and Frobenius weights** (high confidence; the same reason B states explicitly, see §4).
  - A real zero of ζ_K (a Siegel-type zero) only lowers prime counts, so a one-sided upper bound for ζ_K alone cannot exclude it.
  - Splitting by Frobenius class makes such a zero produce an excess in some class, while the classes add up to Riemann ζ, which has no real zeros in (0,1).
  - Galois closure over ℚ is also what makes "Frobenius class" meaningful. The completely split q supply the auxiliary residue fields O_L/q ≅ F_q^n used by the tensor side.
- **ERH route** (high confidence). The ERH proof needs no Artin L-functions, Brauer induction or reciprocity. It needs only Riemann ζ facts, the Frobenius bookkeeping, the tensor bound and Hecke's theta-function functional equation for ζ_K. It even continues ζ_K to Re>1/2 without Hecke, from the prime sums.
- **How class field theory enters** (medium-high confidence). Only in the Artin part: Artin reciprocity identifies 1-dimensional Artin L-functions with ray-class (Hecke) L-functions, so that Brauer induction gives meromorphy. The Herbrand-quotient proof is A's own.
- **Mechanism (b) appears only for Artin holomorphy** (medium confidence on details).
  - It is a Weil-type explicit formula with G-equivariant test profiles.
  - Positive semidefiniteness of θ_γ = ∑_χ ord_{1/2+iγ}L(s,χ)·χ (a Heilbronn character) means every coefficient is ≥ 0, i.e. no poles on the line.
  - Poles off the line are already excluded by the half-plane result plus Brauer and Hecke.

### Gaps
- How the tensor framework proves `TruncatedWeightedPrimeSumBound` was not reconstructed. That is the foundations researcher's area: residue variables mod q, the Arakelov degree with constant 2000, `PairMemDomUpperData`.
- The exact role of the extra ArtinLSeriesCondition_7 machinery in bounding the quadratic form was not traced.
- The Landau step was inferred from the shape of `integrableOnGtIoiRexp`, not line-by-line.

## 3. Mechanism in B: route from tensor prices to zeros, and relation to family 003

### Takeaway
B argues by contradiction, modelled on Stepanov's method as simplified by Bombieri.
1. A zero off the line gives, through the explicit formula, Gaussian smoothing and randomized rounding, a **persistent excess**:
   - in one Frobenius class of a Galois K/ℚ,
   - of the weighted prime sum ∑ d_p log p over a band of logarithmic measure log q (d_p = (p−1)/p²),
   - for all dilations s in an interval,
   - of size m^{−1+ξ} above the main term (log q)/d, with m = q^u ≍ X^{1/2−δ}.
2. Two bounds then clash, both on the "excess per output" e(T) of tensor functionals H (height/archimedean) and J (residue field at a principal prime (α) above a completely split q):
   - Arithmetic bound (product formula/adelic comparison, uses the excess): e(T) ≤ o(1).
   - Geometric construction (no prime input): e(T) ≥ (Δ log q/100)·A − o(A), with A = ⌊√log m⌋ → ∞.
3. The classical criterion is the equivalence (Theorem 2.1) between a zero off the line and this excess, proved with Lagarias–Odlyzko's form of the explicit formula and the Deuring reduction.
4. Family 003 (zero-free Re s > 7/8 and > 11/12) is not extended. It used a different method (cubic metaplectic theta functions, sextic large sieve, mean squares), and the December paper only cites it as strengthened.

### Cited Findings
**The model: Stepanov and Bombieri, transplanted to ℤ.**
- Over ℤ, Vandermonde determinants model the auxiliary function. A single integer n divisible by p^r for all p ≤ M gives r∑ log p ≤ log|n| ≤ D — [B-TeX §1 "Sketch of the ideas", L145–330](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L145).
- The comparison of excesses is Δ ≤ (2g+1)√Q (curves) against ε ≤ A log q/m (primes); "The main terms cancel in both" (L355–368).
- The rank increase from reducing mod q^m replaces f ≢ 0. Multiplicity comes from Frobenius at an auxiliary prime q: "If m is a power of q, we can raise a base-q digit to the mth power without changing its value modulo q".
- The terms are selected with "arithmetic tensor geometry [Tensor], which builds on Strassen's asymptotic spectrum of tensors" (L330–528).

**The prime sum** ([B-TeX §2.3, L652–728](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L652)):
- S(X,s;E) = ∑_{sp/X∈E} d_p log p, with d_p = (p−1)/p² and ∫_E dt/t = log q. For E = (1,q] it reduces to ∑_{x<p≤qx} log p/p = log q + o(1).
- A zero is chosen by Gaussian smoothing on the log scale with variance ∝ log X. Since ζ has no real zero, the dominant term comes from a conjugate pair; translates are chosen at random to form E.
- m is a power of q of order X^{1/2−δ}, ξ = δ/1000, and S ≥ log q + m^{−1+ξ}. With A = ⌊√log m⌋, log H = (m+A) log q < m S.

**The criterion: Theorem 2.1 (One interval of dilations)** ([B-TeX L1584ff](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1584)):
- ζ_K has a zero off the line in the open strip ⇔ there are δ, a class C and ℓ such that, along X → ∞ with m ≍ X^{1/2−δ}, some set E and interval I satisfy inf_{s∈I} S_C(X,s;E) ≥ b/d + m^{−1+ξ}.
- Here S_C(X,s;E) = ∑_{p unram, sp/X∈E} d_p log p·F_C(Frob_p) with F_C = 1_C/|C|.
- Under RH the infimum is ≤ |E|_log(1/d + O(X^{−1/2}m^ξ)).

**Regular data and the prime-excess lemma:**
- Definition 2.2 (regular data): q splits completely in K and has a principal prime (α) above it; a = 1/2 − δ; m = q^u ≍ X^a; L is a fundamental domain for q^ℤ with |L|_log = log q, plus a trimmed core and a band 𝓗 ([B-TeX L1619](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1619)).
- Lemma 2.3 (prime excess, (a:excess)): ∑_{sp/X∈L°} d_p log p ∑_{v|p, Frob_v=h⁻¹}[K_v:ℚ_p]/d ≥ (log q)/d + m^{−1+ξ} ([B-TeX L1686](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1686)).
- The text adds: "A real zero can contribute with either sign depending on the Frobenius class".

**Separating classes:**
- Proposition 2.4 (Orders over a fixed top field): Θ = ∑ n_ψ ψ restricted to any cyclic subgroup is a character of degree m_K(ρ), and ∑ n_ψ² ≤ m_K(ρ)². Hence every zero or pole of an Artin L-function in the strip is a zero of ζ_K. This is the argument of Heilbronn, Stark and Foote–Murty ([B-TeX L1728](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1728)).
- The Deuring/MacCluer reduction (Serre's form, [LO, Lemma 4.1]) gives F_C = (1/d)∑_{χ∈Û} χ̄(g) Ind_U^G χ and D_C(w) = −(1/d)∑ χ̄(g) L'_χ/L_χ.
- Residues: r_{{1}}(ρ) = −m_K(ρ)/d. At a real zero, ∑_C |C| r_C(ρ) = 0 and max_C r_C(ρ) > 0, because "the alternating series for (1−2^{1−s})ζ_ℚ(s) is positive for 0<s<1". The text adds: "Counting only completely split primes would give the wrong sign" ([B-TeX L1820–1830](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1820)).
- The explicit formula (a:explicit) is proved by a contour shift using primitive Hecke theory ([Neukirch], [LO §5], [IK ch. 5]) (L1842ff).

**The two bounds and the final contradiction:**
- Theorem 3.? (Arithmetic bound): if (a:excess) holds, every admissible family satisfies J(T⁺) ≤ H(T) + B_low + o(n), i.e. e(T) ≤ o(1).
- Theorem (Geometric construction): for large fixed q there is an admissible family with e(T) ≥ (Δ log q/100)A − o(A), where Δ = ½∫_2^3 dt/(1+t²)^{3/2}, "This construction requires no prime excess inequality".
- On the exponent 1/2: "The exponent 1/2 enters through a second comparison … m^{2+50ξ} = o(X) by (2+50ξ)(1/2−δ) < 1" ([B-TeX L2969–3049](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L2969)).
- The final proof combines them: (Δ log q/100)A − o(A) ≤ e(T) ≤ o(1) is impossible ([B-TeX §"Proof of the main theorem", L11427](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11427)).

**The Lean mirror of the argument:**
- `critical_line_of_comparison (excess : Primes.PrimeTarget) (digits : HasDigitPrimes) (upper : ArithmeticBound) (lower : GainLowerBound) : CriticalLine` — [Comparison/CriticalLine.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Comparison/CriticalLine.lean).
- `PrimeTarget := ¬ CriticalLine → ∃ K Galois/ℚ, Chebotarev K ∧ ∀ q prime, ∃ h P, ∃ᶠ s in Scale.large q P, s.Excess h` — [Primes/Target.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Primes/Target.lean).
- `BandExcess … := ∀ s ∈ H, log q / d + b/m ≤ core.weight (s / Xval b m) w`, with X = m²·b^{100} and m = b^J = q^u — [Primes/Scale.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Primes/Scale.lean).
- `ArithmeticBound` bounds `gain H J V lows y ≤ B` for admissible data whenever `s.Excess g` holds — [Activation/Statement.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Activation/Statement.lean).
- Supporting files:
  - real non-vanishing `riemannZeta_real_ne_zero` (0<x<1), via a fractional-part integral — [Zeta/RiemannReal.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Zeta/RiemannReal.lean);
  - the functional equation by Tate-thesis zeta integrals (`Transcendence.Arith.Thesis.Test.Z_fe`) — [Zeta/Reflection.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Zeta/Reflection.lean);
  - the Gaussian explicit formula — [Primes/Gaussian/Proof.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Primes/Gaussian/Proof.lean).

**Family 003** (the quasi-Riemann hypothesis):
- Sep 30: Dirichlet L-functions and finite-order Hecke L over ℚ(√−3) are zero-free on Re s>7/8.
- Oct 5: an alternate proof gives Re s>11/12 and "rules out the existence of Landau–Siegel zeros" — [CONTENTS.md family 003](https://github.com/openai/math/blob/main/CONTENTS.md).
- Method of the 7/8 paper: "Kubota's metaplectic theory and Patterson's cubic theta series", a sextic large sieve, and a "zero detector" through a Mellin integral containing 1/L_F(s,η); two stages, 11/12 then 7/8 — [preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex) (fetched to `/private/tmp/claude-501/s/024038009962/scratchpad/extra/qrh_sep30_paper.tex`).
- The Oct 5 paper is also a cubic theta / mean-square argument with "a fixed ray class character" — [paper2.tex](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/build/paper2.tex) (fetched to `/private/tmp/claude-501/s/024038009962/scratchpad/extra/qrh_oct5_paper2.tex`). The local B checkout is sparse (README, lean/, the December preprint only). CONTENTS.md and history.md were read from `/private/tmp/claude-501/s/024038009962/scratchpad/openai/`.
- B's README: "Exceptions to this fixed procedure include work on a zero-free region for the Riemann zeta function … the writeup for the Re(s) > 11/12 zero-free region … was human edited" — [README.md](https://github.com/openai/math/blob/main/README.md).
- The December paper says only: "Corollary 1.2 strengthens our earlier zero-free region Re s>7/8 [QuasiRH]" ([B-TeX L124–127](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L124)).

**Priority statements in B:**
- B was "conducted independently of any knowledge about the proofs referred to in the announcement [Ann]".
- "The nature of the argument is very different from [Alpoge], even when specialized to ℚ", where [Alpoge] is Alpöge's November 2026 GRH note about "a chain of theta lifts" ([B-TeX L128–141](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L128)).
- B's history: "We wanted to share our own approach, especially the remarkable connection it reveals between number theory and the Euclidean geometry of tensors" ([history.md](https://github.com/openai/math/blob/main/history.md); local copy `/private/tmp/claude-501/s/024038009962/scratchpad/openai/history.md` L41).

### Inferences
- B's "classical equivalence" is a quantitative two-way explicit-formula criterion, RH ⇔ no persistent class-weighted excess at scale m^{−1+ξ}, m ≍ X^{1/2−δ}. It is in the spirit of von Koch (RH ⇔ error O(x^{1/2+ε})), but in a one-sided, banded, class-weighted form. (High confidence.)
- The December proof replaces rather than extends 003. Nothing from the theta and large-sieve machinery is used. The 7/8 and 11/12 half-planes become corollaries for the families they covered. (High confidence.)

### Gaps
- The internals of H, J, "admissible family", "tag test" and "activation inequality" (the tensor side) were not reconstructed; that is the foundations researcher's area.
- The Lean proofs of `arithmeticBound` and `gainLowerBound` were not traced.
- Whether 003's Lean (docs/003.md) shares any file with 384 was not checked.

## 4. Overlaps and differences

### Takeaway
On the L-function side the two arguments share the same skeleton. Both:
- take a Galois closure over ℚ;
- weight primes by F_C(Frob_p) = 1_C/|C|;
- form a one-sided prime sum over the window (x, qx] with main term (log q)/|G|, using an auxiliary prime q that splits completely;
- prove a square-root-scale one-sided inequality (exponent 1/2−δ);
- beat real (Siegel-type) zeros by summing over classes to reach Riemann ζ, whose real non-vanishing on (0,1) is classical;
- regularize the pole by (s−1) with non-vanishing at 1;
- prove a half-plane result and then use the functional equation.

They differ in logic and in the analytic conversion:
- A proves the prime inequality directly and converts it by Laplace/Landau/Tauberian analysis, with no sum over zeros for ERH. B argues by contradiction from a zero via the explicit formula with Gaussian smoothing.
- q grows with x in A (x^A ≤ q ≤ x^B, main term ∝ log q). q is fixed in B, which uses m = q^u ≍ X^{1/2−δ} base-q digits.
- A additionally proves Artin holomorphy, by positive definiteness of the Heilbronn class function from a quadratic-form prime bound. B stops at Foote–Murty/Heilbronn.

### Cited Findings
**Identical weights.**
- A: `frobeniusWeight L c p` = proportion of primes over p with Frobenius c — [FrobeniusWeight.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/FrobeniusPrimeSums/FrobeniusWeight.lean).
- B: F_C = 1_C/|C| and ∑_{v|p, Frob_v = h⁻¹}[K_v:ℚ_p]/d = F_C(Frob_p) — [B-TeX L1560–1700](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1560).
- B's Lean: `primeWeight g p := mass g p * dLog p` — [Primes/Frob.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Primes/Frob.lean).

**The same window and main term.**
- A: kernel R(x/p)/x − R(qx/p)/(qx), bound (4/|Γ|) log q + C x^{−δ}.
- B: ∑_{x<p≤qx} log p/p = log q + o(1), class version (log q)/d + m^{−1+ξ}.
- Sources: [A FrobeniusWeight.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/FrobeniusPrimeSums/FrobeniusWeight.lean); [B-TeX L300–320, L1686](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L300).

**The same auxiliary prime.**
- A: 𝒬 = `identityFrobeniusPrimes L` (completely split).
- B: "q splitting completely in K with a principal prime (α) above it", obtained from the Hilbert class field and Chebotarev for the identity class ([B-TeX L1619, L1770](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1619)).

**The same handling of real zeros.**
- A: `riemannZetaNeZero (0<σ<1)` together with `toFinsetLog`, which sums the classes to the ℚ prime sum — [p14/…/ChebyshevLaplaceTransforms/MellinIciIndicator.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/ChebyshevLaplaceTransforms/MellinIciIndicator.lean).
- B: (a:realclass) via the alternating series, and Lean's `riemannZeta_real_ne_zero` — [B-TeX L1820](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1820), [Zeta/RiemannReal.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Zeta/RiemannReal.lean).

**The same pass to the Galois closure.**
- A: `all_regularizedZeta_zeroFree_of_galois_bounds` (K as an intermediate field of a Galois L/ℚ).
- B: Lean `exists_top_field` (normal closure in ℂ) and Prop 2.4 — [Primes/Theorem.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Primes/Theorem.lean).

**The same overall shape** (half-plane, then reflection; the pole regularized).
- A: `HasZeroFreeRegularizedZetaContinuation K (1/2)` plus the ξ(1−s) = ξ(s) reflection; Z(1) ≠ 0 is implied.
- B: `violating_field` reflects the zero to 1/2 < Re < 1, and `IsContinuation` includes `g 1 ≠ 0` — [B DedekindZeta.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/DedekindZeta.lean).

**Functional equation sources differ.**
- A: Hecke's theta method (LSeriesContinuation).
- B: Tate-thesis zeta integrals (`OAI.NumberTheory.Transcendence.Arith.Thesis`), the latter shared with other OpenAI families — [A directories.tsv](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/names/directories.tsv), [B Zeta/Reflection.lean](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Zeta/Reflection.lean).

**Digits.**
- B: base-q digits; m a power of q; b^m ≡ b (mod q) ("shadow of Frobenius at q"); A = ⌊√log m⌋ extra digits ([B-TeX L440–528](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L440)).
- A (L-function side), from the editors' descriptions:
  - "q0-adic digit towers" (PrimeDigitElements, TruncatedTowers);
  - "Appending a base-p digit (ZMod p^n → ZMod p^(n+1))" (DigitExpansions);
  - "uniform residues of 𝓞_L mod q" (GaloisResidueFamilies);
  - "weights on the window (1,p)" with dμ/μ (LogMeasureWeights) —
  - [names/directories.tsv](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/names/directories.tsv).

**Artin poles.**
- A: positive-semidefinite zero-multiplicity class function (`aevalIdentity_278`).
- B: only |Θ(g)| ≤ m_K(ρ) and ∑ n_ψ² ≤ m_K(ρ)²; "does not exclude poles" ([B-TeX L121, L1728](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1728)).

### Inferences
- **Same classical reduction** (high confidence). Both reduce ERH to a one-sided, square-root-accurate, Frobenius-class-weighted Mertens-type inequality on the window (x, qx] with q completely split. A states it as the target theorem. B states its negation as the consequence of a bad zero.
- A's "∀ finite set S of primes" plays the role of B's "union of intervals E". Both let the sum select the primes where the kernel is positive, so a one-sided bound controls the positive part. (Medium-high confidence.)
- **Analytic conversion differs** (high confidence).
  - A: Laplace transform with non-negativity and a Tauberian lemma. It needs no zero sums, no Gaussian, no random rounding, and needs Chebotarev only qualitatively (`AtTopIccCondition`). A also derives the continuation of ζ_K to Re>1/2 from the prime sums themselves.
  - B: the explicit formula with all zeros, Gaussian isolation of one zero, Hoeffding-type random selection, and persistence over dilations.
- **Parametrization differs** (medium confidence).
  - A: q ∈ [x^A, x^B] (and log q ∈ [x², x³] in the Artin input) gives a large log-window. A two-scale Cauchy argument over shifts by log q gives two-sided control.
  - B: q is fixed and large; the multiplicity m = q^u ≍ X^{1/2−δ} digits gives the amplification m·ε.
  - Both arrive at the √X barrier through the requirement m² ≪ X (B) or x^{1/2−δ} (A).
- **Siegel zeros**: neither needs a separate argument; the class-sum device handles them identically. **Pole at s = 1**: both use (s−1)ζ_K with non-vanishing at 1. **Line vs half-plane**: both prove Re>1/2 (A directly, B by contradiction on 1/2<Re<1) and reflect. (High confidence.)
- **Independence.** The convergence of two independently produced proofs on the same reduction is notable, and so is A's earlier release date (12 Dec) against B's paper date (11 Dec) with no cross-knowledge claimed by B. It is consistent with the reduction being natural once a tensor "prime-multiplicity" inequality is available. This is speculative (low-medium confidence); no evidence of copying either way.

### Gaps
- Whether A's tensor inequality is literally the same as B's "J(T⁺) ≤ H(T) + …" product-formula inequality is left to the foundations researcher.
- The Witt/prime-power filtration usage on the A side was not mapped to B's digit construction.

## 5. Links to existing literature

### Takeaway
- A has no bibliography: Lean plus editorial tables only.
- B's bibliography carries weight mainly through:
  - Stepanov and Bombieri (the template);
  - Lagarias–Odlyzko (explicit formula, Deuring reduction, Chebotarev);
  - Heilbronn, Stark and Foote–Murty (orders of Artin L-functions);
  - Brauer, Hecke, Artin, Neukirch, Iwaniec–Kowalski (classical L-function theory);
  - Strassen plus OpenAI's own tensor preprints (the new engine);
  - Hoeffding (random selection).
- The remaining items are context and priority: Alpöge's announcements, Liu, Axiom, and QRH (family 003).
- None of the famous RH-equivalence or positivity criteria (Li, Weil positivity, Connes, de Bruijn–Newman) or the explicit computations or zero-free regions is used by either proof.

### Cited Findings
**B's bibliography** ([B-TeX L11642–11822](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11642)):
- OpenAI preprints: Arithmetic tensor geometry [ATG]; Euclidean geometry in the asymptotic spectrum of tensors [Geom]; Adelic comparison for tensors and Hodge filtrations [ACH]; QRH; MM; HC.
- Tensor theory: Strassen 1988; Christandl–Hoeberechts–Nieuwboer–Vrana–Zuiddam 2025; Zhou 2026; Lü 2026.
- Stepanov 1969; Bombieri (Sém. Bourbaki 430).
- L-function theory: Artin 1924; Artin–Hasse 1928; Brauer 1947; Chebotarev 1926; Dedekind 1879; Hecke 1917; Heilbronn 1973; Stark 1974; Foote–Murty 1989; Lagarias–Odlyzko 1977; Neukirch; Iwaniec–Kowalski; Mertens 1874; Riemann 1859.
- Miscellaneous tools: Hoeffding; Hall; Edmonds; Bridson–Haefliger; Bryant–Tupper; DKSS (method of multiplicities); Dwork; Ebrahimi-Fard–Guo–Kreimer; Hesselholt (Witt vectors).
- Priority and context: Alpöge [Alp] (remark.pdf, Nov 2026), [AlpS] statements_only.tar.gz, [Twe] the 7 Dec announcement plus "Claude, Codex and Gemini, Alpöge's 41 Lean files described"; Axiom (Hexagon 2611.01389v1); Liu (arXiv 2612.00545v2).

**Requested classical items** (link status; one line each on relation):
- **Riemann 1859**, Monatsber. Berlin 671–680 (B's [Rie]). Link unverified. B gives "a new proof" of RH as the case K = ℚ. A's ERH covers ℚ, and `valDual` proves Mathlib RH (unimported file).
- **Hecke**:
  - 1917, Nachr. Göttingen 77–89 (B's [Hec]); link unverified. Both use Hecke's continuation and functional equation: A through theta series, B through Tate's thesis in Lean.
  - "Eine neue Art von Zetafunktionen…", Math. Z. 1 (1918) 357–376 and 6 (1920) 11–51 — [EuDML 167468](https://eudml.org/doc/167468), [EuDML 167556](https://eudml.org/doc/167556). Hecke L-functions are the 1-dimensional inputs to Brauer induction in both.
- **Artin**:
  - "Über eine neue Art von L-Reihen", Abh. Hamburg 3 (1924) 89–108 — commentary [arXiv 2208.05014](https://arxiv.org/pdf/2208.05014).
  - "Zur Theorie der L-Reihen mit allgemeinen Gruppencharakteren", Abh. Hamburg 8 (1930/31) 292–306 — [Roquette notes](https://www.mathi.uni-heidelberg.de/~roquette/lfunktio.pdf).
  - Relation: both define Euler factors on inertia invariants. A proves Artin's holomorphy conjecture (all base fields). B does not.
- **Brauer 1947**, Ann. Math. 48, 502–514 (B's [Br]; confirmed in secondary citations in the Artin search above; journal link unverified). It gives meromorphy in both, plus A's `BrauerInduction` directory ("integer combination of characters induced from 1-dimensional characters of quasi-elementary subgroups").
- **Weil 1952**, "Sur les 'formules explicites'…", Comm. Sém. Math. Univ. Lund, vol. suppl. M. Riesz, 252–265 — [Wikipedia: explicit formulae](https://en.wikipedia.org/wiki/Explicit_formulae_for_L-functions).
  - B uses an explicit formula (in Lagarias–Odlyzko's form) to turn a zero into an excess.
  - A uses an explicit-formula datum and a positivity (positive definiteness) argument only for Artin holomorphy. This is a group-equivariant cousin of Weil-type positivity, but it is not Weil's criterion: it needs a proved prime-side quadratic bound.
- **Li 1997**, J. Number Theory 65, 325–333, doi:10.1006/jnth.1997.2137 (Li's criterion λ_n ≥ 0 ⇔ RH; also for Dedekind zeta) — [Wikipedia: Li's criterion](https://en.wikipedia.org/wiki/Li%27s_criterion). Used by neither.
- **Bombieri, Clay official problem description**:
  - Chapter "The Riemann Hypothesis" in *The Millennium Prize Problems* — [Clay monograph PDF](https://www.claymath.org/library/monographs/MPPc.pdf) (p. 87ff); copy at [UC Davis](https://www.math.ucdavis.edu/~tracy/courses/math205A/riemann.pdf).
  - B's Lean challenge file cites https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf (not opened).
  - B's RH statement is "the official Millennium Prize Problem" in Mathlib form. Separately, B's proof template is Bombieri's *Bourbaki* exposition of Stepanov's method, not the Clay text.
- **Landau's theorem** (a Dirichlet series with non-negative coefficients has a singularity at the real point of its abscissa of convergence; 1905, "Über einen Satz von Tschebyschef") — [MathWorld](https://mathworld.wolfram.com/LandausOscillationTheorem.html), [MIT notes](https://dspace.mit.edu/bitstream/handle/1721.1/101679/18-785-spring-2007/contents/lecture-notes/dseries.pdf); journal attribution (Math. Ann. 61) unverified. A's analytic step (non-negativity of f(t) plus its Laplace transform, `integrableOnGtIoiRexp`) appears to be a Landau/Pringsheim-type argument (inference, medium-high). B does not use it.
- **von Koch 1901**, Acta Math. 24, 159–182 — [Zenodo record](https://zenodo.org/records/2347595). He showed RH ⇒ π(x) = li(x) + O(√x log x), and the converse direction is standard. A's `riemannHypothesis_2` / `riemannZetaNeZero_3` is a smoothed, one-sided converse: a one-sided x^{1−δ} error for all δ<1/2 implies RH. B's Theorem 2.1 is a two-way banded version.
- **Lagarias–Odlyzko 1977**, "Effective versions of the Chebotarev density theorem", in *Algebraic Number Fields* (Durham), 409–464 — cited in [Pierce et al. (NSF PAR)](https://par.nsf.gov/servlets/purl/10152051) and [Wikipedia: Chebotarev](https://en.wikipedia.com/wiki/Chebotarev_density_theorem). This is B's main analytic reference (Lemma 4.1 Deuring reduction, §5 explicit formula, (9.8)–(9.9) least prime). A's Frobenius-class decomposition is the same bookkeeping, done without zeros.
- **Stark 1974**, Invent. Math. 23, 135–152, doi:10.1007/BF01405166 — [Springer](https://link.springer.com/doi/10.1007/BF01405166). B cites it for the Heilbronn–Stark character argument (simple zeros of ζ_K make Artin L-functions holomorphic there). A's zero-multiplicity class function is the Heilbronn character, upgraded to positive definite.
- **Iwaniec–Kowalski**, *Analytic Number Theory*, AMS Colloq. Publ. 53 (2004) (B's [IK], ch. 5); link unverified. B uses it for the standard analytic properties of Hecke L-functions.
- **Vinogradov–Korobov (1958)** — not searched; unverified.
- **Explicit zero-free regions**: Mossinghoff–Trudgian–Yang, σ ≥ 1 − 1/(5.558691 log|t|) for |t| ≥ 2, Res. Number Theory 10 (2024) — [arXiv 2212.06867](https://arxiv.org/pdf/2212.06867).
- **Platt–Trudgian**: RH verified up to height 3·10^12, Bull. LMS 53 (2021) 792–797 — [arXiv 2004.09765](https://arxiv.org/pdf/2004.09765).
- Relation of the last three: none of them is used. Neither proof needs classical zero-free regions or numerical verification, since both get the entire half-plane Re>1/2 at once.
- **Connes**, "Trace formula in noncommutative geometry and the zeros of the Riemann zeta function" — [arXiv math/9811068](https://arxiv.org/abs/math/9811068) (Selecta Math. 5 (1999) unverified). The explicit formula as a trace formula; not used.
- **Rodgers–Tao**, "The de Bruijn–Newman constant is non-negative", Forum Math. Pi 8 (2020) e6 — [arXiv 1801.05914](https://arxiv.org/abs/1801.05914v2). Λ ≥ 0 (RH ⇔ Λ ≤ 0, so RH would hold "only barely"); not used.
- **Conrey**, "The Riemann Hypothesis", Notices AMS 50(3) (2003) 341–353 — URL https://www.ams.org/journals/notices/200303/fea-conrey-web.pdf (taken from Wikipedia's reference, not opened). A survey; not used.
- **Sarnak's Clay note on GRH** ("Problems of the Millennium: The Riemann Hypothesis", 2004): no reliable source found; unverified. Not used by either.

**Contemporaneous AI-assisted claims:**
- Liu, "On the Extended Riemann Hypothesis for Totally Real and CM Fields", arXiv 2612.00545 (v1 30 Nov, v2 3 Dec 2026), using covolume bounds for an automorphic family that yield "a one-sided bound on a centered prime remainder" (page summary) — [arXiv abs](https://arxiv.org/abs/2612.00545). Notably, this too is a one-sided prime-remainder strategy.
- Banks, "The Alpöge–Claude proof of the Riemann hypothesis", arXiv 2612.09198 (5 Dec 2026), expository on a Lean-formalized RH proof for Dirichlet L-functions — [arXiv abs](https://arxiv.org/abs/2612.09198).
- Rubinstein-hosted notes "Alpöge's 41 Lean files described" (Claude, Codex, Gemini). They describe the ERH, Dedekind and Artin statements and note that ERH plus Artin holomorphy imply GRH for Artin L-functions — [uwaterloo page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/).
- B also cites Axiom Math, "Report: The ERH for Dedekind zeta functions of totally real fields", Hexagon 2611.01389v1 (link from B's bib, not opened).

### Inferences
- The literature that most directly frames both proofs is:
  - Lagarias–Odlyzko, Heilbronn, Stark and Foote–Murty (Frobenius classes and orders of Artin L);
  - von Koch-type error-term equivalences, made one-sided (A) or banded (B);
  - Stepanov and Bombieri (B explicitly; A has no prose to say). (Medium-high confidence.)
- A's Artin-holomorphy argument is not covered by any classical reference given here. The closest are the Heilbronn character and Weil positivity. (Medium confidence.)

### Gaps
- Links not verified: Riemann 1859, Hecke 1917, Brauer 1947 (journal page), Iwaniec–Kowalski, Vinogradov–Korobov, Sarnak's Clay GRH note, the Connes Selecta version, Axiom Hexagon report, alpo.ge/remark.pdf and the x.com announcement.
- Whether project 14 of A is related to the November 2026 Alpöge–Claude RH/GRH Lean development (the "theta lifts" note that B calls "very different") was not determined.
- Web summaries of that November development were inconsistent, so nothing from them is relied on here.
