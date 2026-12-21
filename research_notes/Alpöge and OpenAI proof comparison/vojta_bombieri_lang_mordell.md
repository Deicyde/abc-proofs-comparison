# Vojta's conjecture and its consequences (Bombieri–Lang, effective/uniform Mordell): A (alpoge-anon-claude) vs B (openai/math family 383)

Conventions. A = `AndrewVSutherland/alpoge-anon-claude`, readable edition (local checkout `/private/tmp/claude-501/s/024038009962/scratchpad/alpoge-repo`; GitHub https://github.com/AndrewVSutherland/alpoge-anon-claude, branch name assumed `main`). B = `openai/math` (local checkout `/private/tmp/claude-501/s/024038009962/scratchpad/openai-repo`; GitHub https://github.com/openai/math). Citations give the repository path and line numbers. "Quoted" means read directly in Lean or TeX. "Editorial" means A's `names/*.tsv` descriptions, which the editors wrote and the authors did not; the Lean text is the authority. A has no prose paper. B's TeX is `preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex` (cited below as "B-TeX"). I did not run any builds or repository code. The import-closure and name-usage counts come from my own read-only Python scripts that parse `import` lines and grep names. Correctness is never asserted beyond what the repositories themselves report.

---

## 1. Which Vojta inequality does each side prove? (exact statements)

### Takeaway
Both sides prove the truncated ("more general abc", Vojta 1998 Conj. 2.3) inequality h_{K_X+D}(x) ≤ N^{(1)}_S(D,x) + d(x) + ε h_A(x) + C, for smooth proper integral varieties of any dimension over number fields, with D an étale-locally normal crossings divisor and A big. Each prime counts once, and in bounded degree d has coefficient 1. A is more explicit: it gives tower-type constants and an explicit exceptional set made of all small-integer-polynomial hypersurfaces in a transcendence basis. A also has an "all degrees" form with a degree-independent exceptional set, at the cost of a (log[F:Q])^B·(1+d) error. B is only computable: its algorithm comes from proof search and B gives no running-time bound. B may prescribe the constant C, and it has a relative form where the base field varies and a tame-ramification "charge" T(E/F) replaces d. Both restrict the Vojta inequality to number fields. Finitely generated fields enter on both sides only through the Bombieri–Lang/Lang–Vojta consequences.

### Cited Findings
**A: what the statement says (`statements/VojtaConjecture.lean`)**
- **Variety.** An integral scheme, proper and `SmoothOfRelativeDimension dim` over Spec k, with k a number field. Any dimension. Projectivity and geometric integrality are not required (l.99–108). — [A statements/VojtaConjecture.lean#L99-L108](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/VojtaConjecture.lean#L99-L108)
- **Divisors.** Divisors are Cartier data (local equations, l.142–145).
  - K is canonical: it is the divisor of φ·dτ₁∧…∧dτ_n (l.159–162).
  - D has normal crossings (`IsNormalCrossings`, l.164–165, using `HasNormalCrossings`, l.93–97). At every closed point, after a flat, formally smooth local extension with the same maximal ideal, the local equation is associated to a product of part of a regular system of parameters. So this is étale/formal-local normal crossings, not necessarily simple normal crossings.
  - A is big: h⁰(mA) ≥ c·m^dim for infinitely many m (l.156–157).
  — [A VojtaConjecture.lean#L93-L165](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/VojtaConjecture.lean#L93-L165)
- **Heights and the truncated count.**
  - Local heights are Weil functions certified on affine charts by an explicit "modulus" N (l.170–176, l.274–278).
  - The height is Σ_w λ(P,w)/[F:k], normalised further by [k:Q] (l.182, l.322–325).
  - The truncated count is `truncatedCount` = Σ_{w not over S} min(λ_D(P,w), log Nw)/[F:k], with log Nw := 0 at archimedean places (l.79–81, l.186). This is level-1 truncation: each prime counts at most once.
  - The inequality is `Inequality`: h_K + h_D ≤ N^{(1)}_{D,S} + ε h_A + err (l.322–325).
  — [A VojtaConjecture.lean#L170-L186, L322-L325](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/VojtaConjecture.lean#L170-L186)
- **Part 1, `vojtaExplicit := VojtaExplicitWith fiveExponentials threeFold` (l.334–345, l.376).**
  - Constants: fiveExponentials b = tower 5 (10^16 (b+1)^5) (l.252). threeFold b j = tower 3 ((j+2)^(2^(2·10^15 (b+1)^5))) (l.262). Here tower h x is x topped by h iterated powers of 2 (l.12–14).
  - The data Δ : `Data K D A g` (l.294–308) consist of a finite atlas with coordinates and a transcendence basis τ, a canonical form φ·dτ, local equations of K, D and A, and sections σ of mA. Everything must be "AlgOfSize g" over τ, i.e. a root of a nonzero integer polynomial of degree ≤ g whose coefficient ℓ¹-norm is ≤ 2^g (l.22–29).
  - Exceptional set `Data.exceptional e` (l.312–314): supp K ∪ supp D ∪ supp A ∪ (complement of the atlas) ∪ (zeros of σ₀) ∪ ⋃{non-unit locus of H(τ) : H ∈ ℤ[τ] nonzero, deg ≤ e, ‖H‖₁ ≤ 2^e}.
  - The statement asserts that this set is closed and ≠ X for every e, that such data exist, and that every Weil function has a modulus N.
  - **Bounded degree.** Take P ∉ exceptional(max(G g, B)), r ≥ [F:k] and B = threeFold(g + r[k:Q], ⌊1/ε⌋). Then err = logRoot F + B + weilTerm(S,ε,N), where logRoot F = log|disc F|/[F:Q] (l.332) and weilTerm = (8+ε) log N + 2(log 2 + Σ_{v∈S} log Nv) (l.327–328). **The coefficient of the root discriminant is 1.**
  - **All degrees.** Take B = threeFold(g, ⌊1/ε⌋). Then err = 2^B (B + weilTerm)(log 2[F:Q])^B (1 + logRoot F). Here the exceptional set does not depend on the degree.
  — [A VojtaConjecture.lean#L294-L345](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/VojtaConjecture.lean#L294-L345)
- **Part 2, `vojtaBothDegrees := VojtaBothDegrees` (l.347–359).** This is the non-explicit form.
  - For every r there is a proper closed Z ⊇ supp K ∪ supp D ∪ supp A such that h_K + h_D ≤ N^{(1)}_{D,S} + ε h_A + logRoot F + C for [F:k] ≤ r and P ∉ Z.
  - There are Z and B such that h_K + h_D ≤ N^{(1)} + ε h_A + C (log 2[F:Q])^B (1 + logRoot F) for every algebraic point P ∉ Z.
  - The proof shows that this part is a formal corollary of Part 1: `vojtaBothDegrees : VojtaBothDegrees := posClosed_2 vojtaExplicit` (proof file l.287–297, l.317).
  — [A VojtaConjecture.lean#L347-L359](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/VojtaConjecture.lean#L347-L359); [A projects/06-vojta/src/P/VarietiesOverNumberFields/LocalHeightSums/VojtaConjecture.lean#L287-L317](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/06-vojta/src/P/VarietiesOverNumberFields/LocalHeightSums/VojtaConjecture.lean#L287-L317)
- **Field of definition.** A's points are `V.Point F` for any number field F ⊇ k. The term is logRoot F for that F, which may be larger than k(P). — [A VojtaConjecture.lean#L118-L127](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/VojtaConjecture.lean#L118-L127)

**B: what the statement says**
- **Theorem A (B-TeX l.253–266).** X is smooth, proper and integral over a number field K. D is a reduced divisor with geometric normal crossings, possibly empty. A is a big line bundle. Given r ≥ 1 and rational ε > 0, "one can compute a proper closed K-subset Z ⊂ X containing D and a positive integer C" with h_{K_X+D}(x) ≤ d(F) + N^{(1)}_S(D,x) + ε h_A(x) + C for all x ∉ Z with F = K(x) and [F:K] ≤ r. "If dim X > 0, one may prescribe any integer in place of C, allowing Z to change."
  - Normal crossings are understood étale-locally. Dimension 0 is allowed and geometric integrality is not required (l.268–269).
  - "We give no bound for the running time" (l.288).
  - With O(1) in place of C the result holds for arbitrary Weil heights and every real ε > 0 (l.288–296).
  — [B-TeX](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex)
- **B's count (l.232–239).** N^{(1)}_S(D,x) = (1/[F:Q]) Σ_{w∤S₀, x mod w ∈ D} log #κ(w), computed in a fixed proper model over O_{K,S₀}. "Each w counts at most once, even at a crossing." d(F) = log|Disc F|/[F:Q]. Vojta's relative term is d(F) − d(K). — B-TeX l.223–246
- **B's Lean formalisation.**
  - `truncated_height_inequality` (`lean/ComparatorChallenges/TruncatedVojta.lean` l.282–292): the same shape with `normalizedLogDiscriminant P.F + count M D.support P.desc + ε * h_A x + C` and `Module.finrank K P.F ≤ r`. — [B lean/ComparatorChallenges/TruncatedVojta.lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/TruncatedVojta.lean)
  - Computability: `solve_correct` gives a partial recursive f : Input →. Cut × ℤ that outputs (exceptional cut, C > 0) for every finitely encoded problem. `prescribed_correct` does the same with a given C when dim > 0 (`EffectiveVojta.lean` l.1040–1058). — [B lean/ComparatorChallenges/EffectiveVojta.lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/EffectiveVojta.lean)
  - **Relative form** `relative_truncated_height_inequality` (`UnboundedVojta.lean` l.285–299). For points P over E and any number field F with [F(P):F] ≤ b:
    - h_{K+D}(x) ≤ count + charge(F,E) + η h_L(x) + C·cost(u,F), for every u > 0;
    - charge(F,E) = Σ_{w of E}(e_{w/F} − 1) log Nw/[E:Q] (l.267–271);
    - cost(u,F) = [F:Q]^u (1 + d(F)) (l.263–265);
    - Z is chosen before u, F and E.
    — [B lean/ComparatorChallenges/UnboundedVojta.lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/UnboundedVojta.lean)
  - The B Lean scope note states: "A relative inequality allows the base number field to vary." — [B lean/docs/383.md](https://github.com/openai/math/blob/main/lean/docs/383.md)
- **Original coefficient.** B notes that in Vojta's original bounded-degree conjecture (LNM 1239, Conj. 5.2.6) the discriminant had coefficient dim X, and that Vojta 1998 gives coefficient-one formulations (Conj. 2.1 and 2.3) (B-TeX l.467–472). B also cites Levin: Levin (PAMS 2012) gave examples showing that, if Vojta's conjecture holds, the exceptional set must depend on the degree bound (B-TeX l.475–479). — B-TeX l.462–479

### Inferences
- **Same core inequality, high confidence.** A's `Inequality` and B's Theorem A are the same inequality on the same class of (X, D, A): smooth proper integral, any dimension, étale-local NC boundary, big A, level-1 truncation, coefficient 1 on d in bounded degree. Small differences:
  - A writes h_K + h_D with K given as a canonical Cartier divisor; B writes h_{K_X+D}.
  - A lets F be any field of definition with [F:k] ≤ r. B uses F = K(x) and shows that count + d can only increase under extension (B-TeX l.331–346).
  - A's err includes an explicit Weil-function modulus term. B fixes heights by finite presentations.
- **Where A is stronger (high confidence on the comparison of statements):**
  1. Explicit constants: a triple tower in (g + r[k:Q], ⌊1/ε⌋) against B's "computable, no running-time bound".
  2. An explicit exceptional set: hypersurfaces H(τ) = 0 with bounded integer H, plus fixed loci. B's Z is the output of an algorithm.
  3. An all-algebraic-points form with a degree-independent exceptional set and error O((log[F:Q])^B (1 + d(F))). B's degree-unbounded statement, the relative form with F = E, gives error C_u [E:Q]^u (1 + d(E)) for each u > 0. Since (log x)^B = o(x^u), A's error is strictly smaller for large degree.
- **Where B is stronger or different:**
  1. C can be prescribed in positive dimension.
  2. The relative inequality lets the base field F vary with coefficient 1 on the tame charge T(E/F) ≤ d(E) − d(F) + …. The charge omits wild different exponents, so it can be smaller than the discriminant term.
  3. Theorem A covers dimension 0 and empty D.
- **No conflict with Levin.** A's degree-independent exceptional set does not contradict Levin's examples, because A's all-degree error term is not coefficient-1 in d (medium-high confidence).
- **Fields.** The Vojta inequality is for number fields only on both sides; neither proves a function-field Vojta here. A's Variety is over a `NumberField k`, and B's Theorem A is over a number field K.

### Gaps
- I did not check whether A's `IsNormalCrossings` (formal-local, via a flat formally smooth extension) and B's `HasNormalCrossings` (Lean) are literally equivalent definitions. Both TeX and Lean say "étale-locally".
- B gives no explicit growth bound for C(r, ε) in Theorem A, so the two constants cannot be compared numerically.
- I could not confirm the GitHub branch name for A's links; local paths are authoritative.

---

## 2. Consequences on each side (Bombieri–Lang, Lang, Mordell, Faltings, Shafarevich)

### Takeaway
A has a much broader explicit consequence package. It includes:
- effective Bombieri–Lang with Ackermann-type height bounds;
- Lang–Vojta finiteness for integral points over finitely generated fields of characteristic 0;
- "Brody hyperbolic ⇒ finitely many points over every number field";
- uniform Bombieri–Lang depending only on degree data;
- effective Mordell with explicit polynomial-in-degree bounds;
- a uniform Mordell count depending only on genus g and [F:Q];
- effective Faltings (Mordell–Lang off cosets);
- effective Shafarevich.

B proves four things:
- Lang's geometric conjecture, with an intrinsic, proper closed E(X,D);
- an ample-height bound on X ∖ E(X,D) for points of bounded degree;
- strong Bombieri–Lang over finitely generated fields of characteristic 0;
- finiteness of integral sections over finitely generated rings.

B's uniform Mordell is only a remark via Caporaso–Harris–Mazur, depending on genus and the number field, and it is not formalised. Effective Faltings, Mordell–Lang and Shafarevich appear only in A. Confirmed for the two documents examined: B-TeX mentions Faltings only historically, and Shafarevich does not occur in B-TeX.

### Cited Findings
**A (quoted from `statements/`)**
- **`BombieriLangConjecture.Statement = BombieriLangBound ∧ LangVojtaFiniteness`** (l.217–224).
  - `BombieriLang` (l.105–108): for a projective variety V over a number field k whose function field has transcendence degree n > 0 and is "of general type", the F-points are not Zariski dense for every number field F ⊇ k. "General type" here means n+1 m-pluricanonical forms with independent ratios, regular at all divisorial valuations.
  - `BombieriLangWith (ack 17 (g+5))` (l.138–147): either the coordinates satisfy a bounded integer relation of size G(g), or h(x)/[F:Q] ≤ G(g + [F:Q])(1 + log|disc F|).
  — [A statements/BombieriLangConjecture.lean#L105-L224](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/BombieriLangConjecture.lean#L105-L224)
- **`LangVojtaGenerated` (l.205–211).** Take k of characteristic 0 and finitely generated over ℚ, a model Y, and a boundary given by homogeneous forms g_l of degree d with (Y, boundary) of log general type. Then there is one homogeneous G with G ≢ 0 on Y such that, for every finitely generated F/k and every finite T ⊂ F, the set of points y with G(y) ≠ 0 that are "off the boundary" at every valuation subring of F containing T is finite. The exceptional hypersurface is chosen before F and T. — [A BombieriLangConjecture.lean#L193-L211](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/BombieriLangConjecture.lean#L193-L211)
- **`HyperbolicFinite` (l.174–179).** If every holomorphic map ℂ → X(ℂ) into the projective variety X (embedded via k ⊂ ℂ) is constant, i.e. X is Brody hyperbolic, then X(F) is finite for every number field F ⊇ k.
  - The editorial description of `P/ArithmeticHyperbolicity` reads: "from Brody/Kobayashi hyperbolicity of cones … through plurisubharmonic L2 methods and regular pluriforms on projective models to Bombieri-Lang height bounds".
  — [A BombieriLangConjecture.lean#L174-L179](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/BombieriLangConjecture.lean#L174-L179); [A names/directories.tsv](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/names/directories.tsv)
- **`UniformBombieriLang.Statement = Uniform ∧ Lang ∧ Count`** (l.86–100). The setting: k algebraically closed of characteristic 0; X ⊂ k^N cut out by polynomials of degree ≤ σ, with N ≤ σ; K finite of degree ≤ σ over ℚ(t), t algebraically independent; bound B = ack 23 (σ+1).
  - `Uniform`: if X dominates a general-type variety, K-points lie on a hypersurface of degree ≤ B not containing X.
  - `Lang`: K-points are covered by ≤ B irreducible closed sets of degree ≤ B, none dominating general type.
  - `Count`: if every point of X generates a general-type field, then #X(K) ≤ B.
  — [A statements/UniformBombieriLang.lean#L86-L100](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/UniformBombieriLang.lean#L86-L100)
- **`UniformMordellCount`** (l.12, 19, 62–63, 70–71): for a smooth proper geometrically integral curve C/F of genus ≥ 2, #C(F) ≤ G(genus + [F:Q]), with G = jump^[16](b ↦ ack(4b+21)(b+5)) and jump G b = G^[G^[99] b] b. **The bound depends only on the genus and [F:Q]. It does not depend on the Mordell–Weil rank, the discriminant of F, or the height of C.** — [A statements/UniformMordellCount.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/UniformMordellCount.lean)
- **`UniformMordellCountSharp`** (l.101–114): Count gives #C(F) ≤ ack 11 (g + [F:Q] + 5). Model: if #C(F) > ack 18 (g+5), then C has a plane model of degree ≤ ack 18 (g+5) and height ≤ ack 18 (g + [F:Q] + 5)·(1 + log|disc F|). — [A statements/UniformMordellCountSharp.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/UniformMordellCountSharp.lean)
- **`EffectiveMordell` / `MordellPlaneCurves`.** For an irreducible plane curve G of total degree ≤ δ over K, with [K:Q] = d, geometric genus ≥ 2 and coefficient heights ≤ H, every K-point satisfies h ≤ (15δd)^{2·10^9 d}(1 + H + log|disc K|) + (15δd)^{4·10^16 d}. — [A statements/EffectiveMordell.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/EffectiveMordell.lean); [A statements/MordellPlaneCurves.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/MordellPlaneCurves.lean)
- **`EffectiveMordellSharp.AllDegrees`** (l.97–118), proved in project 06 (`EffectiveMordellSharpProvedB.lean`):
  - Mordell: h ≤ δ^{2^420}(H + log|disc K|/[K:Q] + (1 + log[K:Q])^{2^55}).
  - Siegel (integral points with 2g + n > 2): the same with an added S-term Σ_{v∈S} log Nv/[K:Q].
  - `Special` covers smooth plane curves and superelliptic curves with explicit bounds.
  — [A statements/EffectiveMordellSharp.lean#L60-L126](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/EffectiveMordellSharp.lean); [A README.md table](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/README.md)
- **`EffectiveFaltings`** (l.89–119). For a closed X in an abelian variety A over a number field F: every F-point P of X either lies in a translate P·H ⊆ X of an infinite subgroup H, or has height ≤ a(g)·(heights of equations and addition laws) + a(g + [F:Q])·(1 + log|disc F|). Here a is computable and a(b) ≤ ack 17 (b+5). — [A statements/EffectiveFaltings.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/EffectiveFaltings.lean)
- **`EffectiveShafarevich`** (l.94–99): a genus-≥2 curve with good reduction outside S has a plane model of degree 8g−8 and height ≤ ack 28 (g + [F:Q] + 5)·conductorSize(F,S). — [A statements/EffectiveShafarevich.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/EffectiveShafarevich.lean)
- **`SharpMordellConjecture.SharpMordell`** (l.624–626). For pointed curves ("pairs") of genus γ with n marks and 2γ + n > 3, any "Psi height" satisfies h ≤ (1+ε)·conductor + C over fields of degree ≤ r. The conductor is (Σ_{bad l} log Nl + log|disc F|)/[F:Q] (l.618–619). Ackermann versions use the factor 1 + 1/(s+1) (l.649–700). — [A statements/SharpMordellConjecture.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/SharpMordellConjecture.lean)
- **Where each consequence is proved (README table).** VojtaConjecture in project 06. BombieriLangConjecture.LangVojtaFiniteness in project 01. BombieriLangBound in 05. UniformBombieriLang in 04. UniformMordellCount in 08. EffectiveFaltings and EffectiveShafarevich in 02. EffectiveMordell in 03. EffectiveMordellSharp.AllDegrees in 06. — [A README.md#L60-L102](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/README.md)

**B**
- **Geometric locus.** E(X,D) is D together with all positive-dimensional subvarieties Y that are not of log general type relative to D. For a pair of log general type, Theorem 13.x shows that E(X,D) is proper and closed and compatible with extension of algebraically closed fields (B-TeX l.370–401).
- **Theorem (geometric bound), l.6772–6790.** There is b > 0 such that K_V + S − b f^*H is pseudoeffective for every marked morphism generically finite onto an image meeting the open. For curves this gives b·deg f^*H ≤ 2g(C) − 2 + #f^{-1}(D), which is logarithmic algebraic hyperbolicity in the sense of Chen. — B-TeX l.6772–6797
- **Theorem B (l.404–414).** For a projective pair of log general type over a number field, U = X ∖ E(X,D), and 0 < c < τ (the slope threshold): c·h_H(x) ≤ d(F) + N^{(1)}_S(D,x) + O_{r,c}(1) for x ∈ U with [F:K] ≤ r. — B-TeX
- **Theorem C (l.437–452).** Let K be finitely generated of characteristic 0 and (X,D) of log general type. For every finitely generated K'/K: (i) if D = ∅, U(K') is finite; (ii) the integral sections of a finite-type model over a finitely generated ℤ-algebra A with fraction field K' that land in U are finite.
  - "Our arguments for Theorems B and C give neither an algorithm to compute E(X,D) nor effective finiteness on its complement" (l.457–460).
  - Lean versions: `height_bound_on_open` and `strong_bombieri_lang` (`TruncatedVojta.lean` l.382–423).
  — B-TeX; [B TruncatedVojta.lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/TruncatedVojta.lean)
- **Uniform count only via CHM.** B-TeX l.521–524: "The case of rational points also implies, by Caporaso, Harris and Mazur [Theorem 1.1], a uniform bound for the number of rational points on smooth projective curves of a fixed genus at least two over a fixed number field." — B-TeX
- **The discrepancy, documented precisely.**
  - CONTENTS.md, family 383: "On smooth projective curves of genus at least two, the number of rational points is bounded in terms of the genus and the number field alone." — [B CONTENTS.md](https://github.com/openai/math/blob/main/CONTENTS.md)
  - `lean/docs/383.md`: "The finiteness statement does not give a bound for curves in terms of the genus and number field alone." — [B lean/docs/383.md](https://github.com/openai/math/blob/main/lean/docs/383.md)
  - The TeX supports the CONTENTS claim only as an implication through CHM Theorem 1.1, which is conditional on Lang's conjecture there and is supplied here by Theorem C(i). It is not a theorem proved in the paper or in Lean.
- **Effective Mordell for integer triples.** B-TeX has explicit effective abc for integer triples (Theorem 16.1, l.7899–7906): c₀ ≤ max{tow₆(10^15 N), rad(a₀b₀c₀)^{1+η}} with N = 1 + ⌈1/η⌉. It has no stated effective-Mordell corollary. — B-TeX
- **Literature on uniformity (not repository content).**
  - CHM (JAMS 10, 1997, 1–35): the Lang conjecture on varieties of general type implies uniformity for curves of genus ≥ 2. — [AMS JAMS](https://www.ams.org/jams/1997-10-01/S0894-0347-97-00195-1/)
  - Dimitrov–Gao–Habegger (Annals 194, 2021, 237–298): an unconditional bound depending on g, [K:Q] and the Mordell–Weil rank. — [Annals](https://annals.math.princeton.edu/2021/194-1/p04); [arXiv 2001.10276](https://arxiv.org/abs/2001.10276)

### Inferences
- **On the discrepancy, high confidence.** CONTENTS.md overstates relative to the Lean scope: the bound "in terms of genus and number field alone" is CHM's conditional theorem with the condition discharged by Theorem C(i). It is not formalised, and it is not effective; CHM's argument via fibered powers gives no explicit bound. 383.md's sentence is accurate for the Lean. The two are consistent if CONTENTS is read as "the papers imply".
- **On the dependence of A's count, high confidence for the statement and medium for the comparison.** A's `UniformMordellCount` depends only on genus and [F:Q]. That is stronger than CHM (which depends on the field) and stronger than Dimitrov–Gao–Habegger (which depends on the rank). It matches the "degree-only" uniformity that Pacelli and Abramovich–Voloch derived conditionally from strong Lang. Abramovich–Voloch 1996 is cited by B as [AV96]; I did not verify Pacelli.
- **B also gives effective Mordell for a fixed curve, by inference with medium-high confidence.** Apply B's Theorem A to a curve of genus ≥ 2 with D = ∅ and A = K_X. Then h_K(x) ≤ (d(F) + C)/(1 − ε) off a computable finite set, for points of bounded degree: a computable Mordell bound. B does not state this as a corollary. A states explicit, uniform-in-curve bounds.
- **Statements on hyperbolicity differ.** A's `HyperbolicFinite` (Brody hyperbolic ⇒ finite) has no counterpart in B. B's Theorem C needs log general type, and the Green–Griffiths–Lang implication "Brody hyperbolic ⇒ all subvarieties of general type" is classically open. So A's statement has extra (complex-analytic) content beyond Bombieri–Lang (medium-high confidence). The editorial description suggests A obtains regular pluriforms from Brody hyperbolicity by L² methods.
- **Lang's geometric conjecture.** B proves the intrinsic geometric statement: E(X) is proper closed. A's published statements do not include an intrinsic geometric-exceptional-locus statement. A's exceptional sets are explicit hypersurfaces depending on data, or finitely many non-general-type subvarieties covering the points (`UniformBombieriLang.Lang`). Medium confidence; I did not grep all 41 statements for a geometric Lang statement.
- **Finitely generated fields: correction to the brief.** Both sides reach finitely generated fields of characteristic 0. A does it via `LangVojtaGenerated` (integral points, log general type) and `UniformBombieriLang`, where K is finite over ℚ(t). B does it via Theorem C. It is not a B-only feature.

### Gaps
- I did not read the proofs of A's consequence statements, which live in projects 01–05 and 08. Whether each one actually routes through `vojtaExplicit`, or through separate "SharpForm"/"PairForm" lemmas, is unverified. The editorial row for `P/EffectiveVojtaInequality` says it is "used by 50 of the 56 proofs".
- I could not verify Pacelli (Duke 1997) by web search.

---

## 3. Reconstruction of A's argument

### Takeaway
A's Vojta theorem is **not** obtained by feeding abc on P¹, in its relative form, into a covering or Belyi argument. There is no "Belyi" anywhere in A's names or README. Two things are named theorems in the A proof, and they rest on a third, effective component:
1. A scheme-level reduction (`atlasFactorialBound`) to an atlas-level inequality (`NumberFieldDimCondition_7`).
2. Beneath it, the **"SharpForm"**: an arithmetic second-main-theorem-type inequality in which each place may carry its own normal-crossings divisor D_w and the truncation appears as λ_{D_w} − log Nw.
3. The SharpForm comes from an effective "logarithmic-derivative" argument. It works in a limit field of sequences of points, where elements of height o(J) are constants. It uses dual derivations, log-Jacobians, Siegel's lemma for iterated derivatives, a Witt-vector "large-proximity ⇒ small polynomial relation" transfer at large primes, and restriction of scalars O_F → ℤ through a primitive element whose house is bounded by the discriminant.

abc (rational, sharp-all-degrees, and relative) and Vojta share this machinery and much of the import closure. But the abc theorems themselves are **not referenced by name** anywhere in the Vojta-specific files of project 06.

### Cited Findings
**Main signatures, quoted**
1. **Entry point.** `theorem VojtaConjectureProof.theoremProved : VojtaConjecture.Statement := LtaModOfTheory.iff.mpr ⟨Arithmetic.TowerBounds.vojtaExplicit, Arithmetic.TowerBounds.vojtaBothDegrees⟩`. — [A projects/06-vojta/src/Statements/VojtaConjectureProved.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/06-vojta/src/Statements/VojtaConjectureProved.lean)
2. **Top-level assembly.** `theorem vojtaExplicit : VojtaExplicitWith fiveExponentials threeFold := … atlasFactorialBound atlas (…) … towerAbcStatementLe adjoinRange.2 addGt_81 logGt_11` and `theorem vojtaBothDegrees : VojtaBothDegrees := posClosed_2 vojtaExplicit`.
   - `atlasFactorialBound` (l.257–285) takes as hypotheses two instances of `NumberFieldDimCondition_7`: one with error `L + T (g+d) j` (bounded degree) and one with `T g j * (d * (1 + log d)^{T g j} + L)` (all degrees).
   - The existence of size-g data is `equivFinIdentity` (l.77–93).
   - Closedness and properness of the exceptional set are `isClosedImpl` and `exceptionalDivisorNeUniv` (l.127–149). Properness uses the algebraic independence of τ.
   — [A …/LocalHeightSums/VojtaConjecture.lean#L77-L317](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/06-vojta/src/P/VarietiesOverNumberFields/LocalHeightSums/VojtaConjecture.lean)
3. **Atlas-level inequality** `def NumberFieldDimCondition_7 (G) (e) (err)`. For data of size g and P in all charts, off supp K ∪ supp D ∪ supp A, the conclusion is `Exceptional (G g) (P.value ∘ τ) ∨ Exceptional (e g j [F:Q]) (P.value ∘ τ) ∨ h_K(P) + h_D(P) ≤ heightOneSpectrumLog_S(P) + 1/(j+1)·h_A(P) + err g j [F:Q] (log|disc F|)/[F:k] + [k:Q](8 log N + 2 log R)`. This is the dichotomy "small integer relation among the coordinates, or the inequality". — [A …/LocalHeightSums/NumberFieldDimCondition.lean#L25-L40](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/06-vojta/src/P/VarietiesOverNumberFields/LocalHeightSums/NumberFieldDimCondition.lean)
4. **Inputs.** `theorem addGt_81 : NumberFieldDimCondition_7 fiveExponentials (fun g j d => threeFold (g+d) j) (fun g j d L => L + threeFold (g+d) j) := errInProof_3 adjoinRange.2 adjoinRange_12` (AddGt.lean). `theorem logGt_11 : … (fun g j _ => threeFold g j) (fun g j d L => threeFold g j * (d*(1+log d)^{threeFold g j} + L)) := errInProof_3 adjoinRange.2 logCondition_20` (LogGt.lean). — [A …/LocalHeightSums/AddGt.lean, LogGt.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/main/projects/06-vojta/src/P/VarietiesOverNumberFields/LocalHeightSums)
5. **Bridge through log-Wronskian covers.** `theorem adjoinRange_12 : ArithmeticCondition_512 := errImp … SharpForm.adjoinRange_8` (AdjoinRange.lean l.26). `theorem logCondition_24 : LogCondition_31 := errInProof_8 ErrSizeTheory.depthBound_7 SharpForm.logCondition_15` and `logCondition_20 := errImp … logCondition_24` (LogCondition.lean). `errImp` converts truncation of the form min(λ, log Nw) into chart-wise sums (ErrImp.lean). — [A …/LogWronskianCovers/](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/main/projects/06-vojta/src/P/VarietiesOverNumberFields/LogWronskianCovers)
6. **The SharpForm (core inequality).** `def NumberFieldDimCondition_2 (e) (err)` in `P/VojtaSharpForm/GermDepthBounds/ArithmeticCondition2.lean` l.11–23. Conclusion: `Exceptional (e g j [F:Q]) (P.value ∘ τ) ∨ ∀ (c : Place F → chart) (T : Finset (Place F)) (D : T → V.Divisor) (h : T → V.K), [each D w normal-crossings with local equation h w on chart c w] → Σ_w −log‖κ(c w)(P)‖_w + Σ_{w∈T} (−log‖h_w(P)‖_w − log Nw) ≤ 1/(j+1)·Σ_w −log‖a(c w)(P)‖_w + err`. It is instantiated as `ArithmeticCondition_32` with err = L + threeFold(g + d, j), where L = log|disc F| (l.30).
   - In standard notation: h_K(P) + Σ_{w∈T}(λ_{D_w}(P,w) − log Nw) ≤ ε h_A(P) + d(F) + C, **with the divisor allowed to vary with the place**, in the shape of Schmidt's subspace theorem / Vojta's general conjecture with varying D_w.
   — [A …/VojtaSharpForm/GermDepthBounds/ArithmeticCondition2.lean#L11-L30](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/06-vojta/src/P/VojtaSharpForm/GermDepthBounds/ArithmeticCondition2.lean)
7. **Proof of the SharpForm.** `theorem filterInProof_2 : BirationalData := ⟨TowerFactorials.filterInProof_2, hboundLam, hPdimTHcard_2, hstrictErr, dimTower, errInProof_4, formHeightInProof_4⟩` and `theorem adjoinRange_8 : ArithmeticCondition_32 := (computableCurves filterInProof_2).1` (AdjoinRange3.lean l.13–17). — [A …/VojtaSharpForm/GermDepthBounds/AdjoinRange3.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/06-vojta/src/P/VojtaSharpForm/GermDepthBounds/AdjoinRange3.lean)
8. **Frames step.** `theorem locInProof_2 : DualDualConditionExpansionData` bundles:
   - `PlaceDeterminants.haveIPrime`, `transferLattice`, `aevalIdentityMapZero` (bracket) and `bracketHsurj`;
   - `DerivationCharZeroTheory.dualCondition`;
   - `SpaceAnalyticAtCondition.formallyEtaleAlgebraicClosure`;
   - `EffectiveLogDerivatives…hdownHliftIdealSpan` and `hxEval`;
   - `submoduleLeSum := One.integerSimpleLeRfl`.
   — [A …/EffectiveVojtaInequality/UltrafilterFrames/FactorBracket.lean#L14-L30](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/06-vojta/src/P/EffectiveVojtaInequality/UltrafilterFrames/FactorBracket.lean)

**Editorial descriptions (`names/renames.tsv`, namespace rows; not the authors')**
- `Arithmetic.V.EffectiveLogDerivatives`: an "Effective form … of the logarithmic-derivative argument (characteristic-0 function field with transcendence basis and dual derivations, specialized at a rational point): place-by-place determinant bounds, algebraic integrability of bracket-closed derivation spans, and from them effective proximity, abc-type and height inequalities at number-field points unless the coordinates satisfy a small nonzero integer polynomial."
- `Arithmetic.V.UltrafilterLogDerivatives`: "a limit field of sequences of rationals (more generally of number-field elements) of height O(J_i) with J_i tending to infinity, constants being those of height o(J_i); log 1-forms Σ g_i df_i/f_i, bracket-closed spans, normalized limsups of place-by-place determinant sums."
- `Arithmetic.V.PairForm`: "chart covers with a partition of unity in which given forms are sums of products of log-Jacobians of units …; deduction from a place-wise log-Jacobian bound of h(f(y))/[F:Q] ≤ m N(y) + (k+ε) h(y)/[F:Q] + error. **Also its abc specialisation** and Pair models of hypersurfaces."
- `Arithmetic.V.EffectiveForm.ModelProximityRelations`: steps "(via Witt vectors modulo large primes) toward the model large-proximity theorem: … number-field points … whose place-wise proximity to zero of certain model functions is at least a multiple of [F:Q]J, satisfy a nonzero polynomial relation in t of bounded degree".
- `Arithmetic.V.DegreeOneTransfer`: "transfer from Witt-vector identities at every prime p > k to a nonzero polynomial … vanishing on … number-field points of bounded height and large proximity".
- `Arithmetic.V.EffectiveLogDerivatives.IteratedDerivatives`: "an auxiliary polynomial with integer coefficients at most exp(kJ) whose iterated derivatives of order below gk vanish at the point (Siegel's lemma)".
- `Arithmetic.TangentFormHeights`: "(k/m − 1/(n+1))·h(z) ≤ N_Λ(z) + E for twisted symmetric differentials base-point-free at z … N_Λ a truncated counting function".
- `Arithmetic.CompleteVarieties.IdealSheafHeights`: a Vojta-type inequality for ideal sheaves, h_K + Σ_{w∈T}(c·λ_Y − λ_W − log Nw)/[F:k] ≤ d(F) + ε h_A + C.

— [A names/renames.tsv](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/names/renames.tsv)

**Directory descriptions (editorial, `names/directories.tsv`)**
- `P/EffectiveVojtaInequality/RestrictionOfScalars`: "Restriction of scalars from O_F to Z through a primitive integral element whose house is bounded by the discriminant …, the norm form …, splitting O_F into Witt vectors at primes not dividing the discriminant".
- `P/VarietiesOverNumberFields/LogWronskianCovers`: "Log-pair form: chart covers with a partition of unity where f/x^k expands in products of log-Wronskian determinants, giving h(f(y)) ≤ k h(y) + m N_D(y) + error".
- `P/EffectiveLogDerivatives/AckermannBounds`: "vojtaBound ≤ ack 12 (g+5)".

— [A names/directories.tsv](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/names/directories.tsv)

**Dependency facts from my read-only script over `import` lines in project 06**
- The import closure of `Statements.VojtaConjectureProved` has 2,709 modules. By top-level directory: AbcPolynomialMethod 533, NumberFieldHouses 427, ResidueGeometry 295, GaussianGeometryMethod 219, Framework 177, AbcRelativeForms 166, ArithmeticVariants 163, VojtaSharpForm 154, EffectiveVojtaInequality 145, LocalDegreesAtPrimes 110, VarietiesOverNumberFields 98, BombieriLangHeights 78.
- The closure includes `AbcPolynomialMethod.AbcOverRationals.RationalAbcTheorem` (which proves `abcInequalityRationals`). It enters via `AbcRelativeForms.TaylorHenselLifting.AbcStatementSharpInequalityAll` ← `EffectiveVojtaInequality.UltrafilterFrames.FactorBracket`.
- The closure includes `AbcRelativeForms.TowerExponentBounds.ArithmeticRelativeForm2` (which proves `rootRelativeForm`, i.e. `RelativeAt`). It enters via `ArithmeticVariants.SharpInequalityAssembly.QuotMonotoneConditionGradientData` ← `ExplicitTowerBounds.TowerCondition` ← `LogWronskianCovers.LogCondition` ← `LogGt`.
- By name, `rootRelativeForm` and `relativeAt_tower` are referenced nowhere else in project 06. `abcStatementSharpInequalityAll` is referenced only inside `AbcRelativeForms/EtaleCharts` and `ArithmeticVariants/SharpInequalityAssembly`. `abcInequalityRationals` and `explicitRelativeAbc` are referenced nowhere outside their own file.
- What the Vojta path does use from the relative-abc development is intermediate step propositions, e.g. `RelativeForm.NumberFieldCardCondition a (existsLogCard a 9)` (QuotMonotoneConditionGradientData.lean l.63), and the frames field `submoduleLeSum := One.integerSimpleLeRfl : NumberFieldRelativeInequalityAt`. The latter is a matrix condition `∀ K k L m, … MvPolynomialMatrixCondition_11 …` (UniformEffectiveAlgebra/MvPolynomialEffectiveFormCondition.lean l.33–34), not the abc inequality.
- No "Belyi" string occurs in A's `names/renames.tsv`, `names/directories.tsv` or `README.md`.

— local analysis of [A projects/06-vojta/src](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/main/projects/06-vojta/src)

### Inferences
- **Correction to the brief's reading of A, medium-high confidence.** The brief suggested "abc on P¹ in relative form is the primary input and Vojta is derived from it". The Lean does not support this. The relative-abc theorem `RelativeAt` is in the import closure but is never invoked by name in the Vojta chain. The editorial phrase "its uses (Vojta, …)" in the `P/AbcRelativeForms` row is best read as shared tools: models, étale charts, Hasse derivatives, place estimates and step propositions. The editors' own `PairForm` row says abc is a *specialisation* of the Pair/log-Jacobian inequality, which is the reverse direction. Residual risk: a theorem could be duplicated under a different machine name. A full term-level dependency check would need Lean, which was forbidden here.
- **Shape of the argument, medium confidence; reconstructed from signatures and editorial rows.**
  1. **Reduce to a logarithmic-derivative inequality.** Choose a finite atlas and a transcendence basis τ. Write the canonical form as φ·dτ. Express sections and divisors through local equations of bounded "size" g.
  2. **Arithmetic analogue of the lemma on the logarithmic derivative.** For a point P of large height J, or a sequence P_i via ultrafilters, treat the field generated by P's coordinates as a function field over the "constants" of height o(J). Use dual derivations ∂/∂τ_i and log 1-forms Σ g_i df_i/f_i. Bound place-by-place determinants of log-Jacobians. Bracket-closed spans of derivations are shown "algebraically integrable", which is foliation-like (my inference). Iterated derivatives, Siegel's lemma and Witt-vector transfer at large primes produce either a small integer polynomial relation among the τ(P), which yields the exceptional set, or the inequality.
  3. **Second main theorem with ramification.** The truncation λ − log Nw at each place comes from the log-Jacobian vanishing to one order less than λ_D (the classical "N − N^{(1)}" Wronskian mechanism). The discriminant enters through restriction of scalars O_F → ℤ via a primitive element with house bounded by |disc F|. That is where logRoot F appears with coefficient 1 in bounded degree, and with factor (1 + log d)^B in all degrees.
  4. **Assemble.** Convert place-wise chart choices into global heights ("Pair form", log-Wronskian covers). Then `atlasFactorialBound` gives `vojtaExplicit`.
- **Bounded degree vs all degrees, medium-high confidence.** In bounded degree, the dependence on r enters only through the size parameter g + [F:Q] in the tower constant (e = threeFold(g + d, j)). The all-degrees variant (`logGt_11`) instead pays (d(1 + log d)^{threeFold g j} + L)·threeFold g j in err. Dividing by [F:Q] gives the (log[F:Q])^B·(1 + d) error with a degree-independent exceptional set.
- **The exceptional set is produced by the Exceptional/AlgOfSize dichotomy, high confidence.** It is the union of the finitely many hypersurfaces {H(τ) = 0} with deg H ≤ e and ‖H‖₁ ≤ 2^e, together with the fixed support loci. Finiteness is `mvPolynomialBoundedDegree_6`, l.14–38. So it is explicit and depends on (g, r, ε) through e = max(fiveExponentials g, threeFold(g + r[k:Q], ⌊1/ε⌋)).

### Gaps
- Proof bodies of `computableCurves`, `BirationalData`, `errInProof_3`/`errImp` and the frames bundle were not read in detail. The internal roles of individual fields (e.g. `submoduleLeSum`) are inferred from types and editorial rows.
- The role of the "Framework" tensor/Gaussian-geometry layer inside the Vojta proof (177 Framework modules and 219 GaussianGeometryMethod modules in its closure) is not traced here; other researchers cover it.
- Whether A's "algebraic integrability of bracket-closed derivation spans" is an arithmetic algebraicity criterion for foliations, in the sense of Bost / Chudnovsky / Grothendieck–Katz-type statements, is my conjecture. I did not verify it.

---

## 4. Reconstruction of B's argument

### Takeaway
B proves Theorem A in the following order:
1. **Proof search plus compactness** turns a failure of every computable candidate (Z, C) into a single nonstandard point of unlimited height H.
2. A **joint truncated count on products of marked lines** handles points generic over the "small field" of internal rationals of height o(H). It is proved via a Witt-jet obstruction at large primes, combined across primes by the adelic comparison theorem for tensors from "arithmetic tensor geometry".
3. **Logarithmic Jacobians and chart interpolation** at each place give truncated Vojta for rational points.
4. **Campana–Păun cotangent slopes, short logarithmic tangent vectors and conjugates** extend this to algebraic points of bounded degree, with the different accounting for e_w − 1.

Effective abc is a corollary (D = [0]+[1]+[∞]). abc itself was proved first, non-effectively, in the companion paper [W], whose arithmetic lemmas (obstruction theorem, adelic comparison) Theorem A uses. Lang's geometric conjecture is proved separately with logarithmic Witt jets in characteristic p, and finitely generated fields are reached by specialisation and induction on transcendence degree.

### Cited Findings
- **Search principle (Lemma 2.1, l.801–813).** If no countably saturated model of the theory has a single witness to the failure of every standard candidate, one can compute a candidate together with a proof. The proof uses completeness and compactness. The point obtained "avoids every standard proper closed K-subset" and has height H exceeding every standard integer (l.193–215, 546–562). B cites Macintyre's account of Robinson–Roquette for "an earlier use of a nonstandard generic point on a curve" (l.984–986). — B-TeX
- **Target estimate (l.556–562).** h_{K_X+D}(x) ≤ N^{(1)}(D,x) + d_F + o(H) at the nonstandard point. "To do this with only one violation we construct auxiliary points by congruences" (l.212–214, 567–571). — B-TeX
- **Theorem 2.x, "Joint count on marked lines" (l.1223–1236).** For y_i ∈ P¹(L) with affine coordinates algebraically independent over k (the small field), Σ_i (d_i − 2) h(y_i) ≤ R + o(H). Here R = Σ log q over primes q at which some y_i meets the d_i marks. This is a multi-line, truncated, Mason–Stothers-type inequality. — B-TeX
- **Obstruction (Theorem 3.1, l.1345–…).** With integer data z_*, probes S₁, S₂ and simulation primes, no polynomial matrix G over F_p passes both jet tests (G S₁ ≡ I at z_*, G D_i ≡ 0 at the z_i) for large p ≡ 1 mod 4 (outline l.593–647). Sections 3–6 cover transport at simulation primes, auxiliary polynomials in Witt coordinates, and nonvanishing at one target. — B-TeX
- **Tensor geometry (l.649–663).** "The theory of arithmetic tensor geometry developed with AI lets us combine the information from these primes … we use the adelic comparison theorem for tensors of [ACH, Theorem A.1(1)–(3)] in the form of [W, Theorem 9.1]". A "geometric tensor functional" takes the value d log m on an m×m identity matrix with indices at distance d. A binary entropy estimate and a convex-hull/half-perimeter "direct sum rule" give incompatible upper and lower bounds (l.665–692). [ACH] is OpenAI's "Adelic comparison for tensors and Hodge filtrations". Within this manuscript Hodge filtrations appear only through that cited title. — B-TeX; bibliography l.9147ff
- **From heights to vectors (l.694–731).**
  - Section 7: interpolate changes of coordinates by congruences so that the log-Jacobian attains the maximum at selected places; "Auxiliary charts account for the new primes introduced by interpolation".
  - Theorem 7.x ("Rational points", l.4844–4852): h_{K_Y+E}(y) ≤ N^{(1)}(E,y) + o(H) for y ∈ Y(L) generic over ℚ, Y smooth projective over ℚ.
  - Section 8: the cotangent slope theorem (l.4975–4985) and the Campana–Păun foliation criterion [CP19, Thm 1.1].
  - Section 9: "Short logarithmic tangent vectors" (Theorem 9.x, l.5316–5340), via dual lattices, transference, and lifting through conjugates.
  - Section 10: "Effective cotangent determinants" (l.5952–5963) and descent to a proper pair.
  - At a place of ramification index e_w, the loss is ≤ e_w at a contact and ≤ e_w − 1 elsewhere: "The different accounts for e_w − 1 and the truncated count for the remaining unit" (l.722–731).
  — B-TeX
- **Second proof for rational varieties.** Sections 11–12 (Witt sections; Theorem "Transfer from Witt sections", l.6383–6400) give "a second proof of the inequality with empty boundary and an unspecified additive constant" for rational points on smooth projective ℚ-rational varieties (l.733–738). — B-TeX
- **Lang's geometric conjecture (Section 13, l.6753ff, outline l.740–754).** "Logarithmic Witt jets … negatively twisted polynomial … some derivative gives a nonzero symbol in characteristic p … an inequality for a fixed class on a projective bundle … In characteristic zero the resulting inequalities bound cotangent slopes and hence the log canonical class. Varying these hypersurfaces in a family and descending on dimension leads to the intrinsic exceptional locus E(X,D)." References include Buium (p-jets), Borger, Greenberg, Green–Griffiths, Demailly, Dethloff–Lu (log jets), BDPP, Campana–Păun, and Cadorel 2026 (Hasse–Schmidt jet differentials). — B-TeX
- **Theorem B from Theorem A (l.416–429).** Theorem B follows by applying the real-tolerance version of Theorem A on resolutions of subvarieties meeting U and descending on dimension. This is "Vojta's use of this descent for a conjecture of Buium". — B-TeX
- **Finitely generated fields (Section 15, l.7613ff, outline l.756–766).**
  - Model over a curve; add finitely many fibres to the boundary so the total space is of log general type.
  - The geometric bound controls the degrees of sections not in the exceptional locus.
  - "A single closed point of sufficiently large degree separates these sections".
  - Induction on transcendence degree, citing Lang 1960 and Javanpeykar's persistence argument (l.7674).
  - B notes that Bresciani proved geometric Lang + weak Bombieri–Lang over ℚ ⇒ strong Bombieri–Lang over finitely generated fields (l.517–519).
  — B-TeX
- **Order of abc and Vojta in B.** "In the direct proof of abc in [W, Sections 4 and 12, Theorem D] a long list of violations at widely separated heights leads to a contradiction" (l.186–191). "Our proofs use the independently established arithmetic lemmas of [W]. The effective abc conclusions in that paper use Theorem A and Appendix here" (l.365–368). Corollary 1.x ("Three marks") is the specialisation of Theorem A to D = [0]+[1]+[∞] on P¹ (l.308–354). — B-TeX
- **Lean dependency (my import-closure script over `lean/`).**
  - `OAI.NumberTheory.Vojta.Main` has 538 modules in its closure: 294 Vojta (279 of them Geometry), 199 ABC, 45 ExtendedRiemannHypothesis.Price.
  - The ABC modules are Cost, Polar, Decoder, Transport, Witt, Rational, Assembly, Obstruction, FiniteObstruction, Certificate, Probes and similar. `OAI.NumberTheory.ABC.Main` is **not** in the closure.
  - The Vojta and EffectiveVojta proof directories have 803 `.lean` files, about 106k lines, with no occurrence of `sorry`.
  — local analysis of [B lean/OAI/NumberTheory](https://github.com/openai/math/tree/main/lean/OAI/NumberTheory)
- **Earlier work, as B states it.** "Alpöge announced proofs of Vojta's conjecture and the Bombieri–Lang conjecture using Claude … The present work makes no claims of priority, insofar as this notion is applicable, although it was conducted independently of any knowledge about the proofs referred to in the announcement" (l.533–542). — B-TeX

### Inferences
- **The brief's reading of B is confirmed with a nuance, high confidence.** Truncated Vojta (Theorem A) is proved in B, and effective abc is its specialisation to the three-marked line. But abc as a statement was proved earlier and independently, non-effectively, in [W]. B's Vojta proof uses [W]'s *lemmas* (obstruction, transport, adelic comparison) and not [W]'s abc theorem. The Lean closure, which contains ABC lemma modules but not ABC.Main, matches this.
- **Role of jets, Wronskians and log differentials, medium confidence.**
  - Jets appear as *Witt* jets in characteristic p, used both arithmetically (the obstruction) and geometrically (Lang).
  - Classical Wronskians are not named. Their role is played by log-Jacobian determinants and "cotangent determinants".
  - Logarithmic differentials are central to Sections 7–10.
  - Hodge filtrations enter only through the cited ACH tensor paper; B does not use variation of Hodge structure.

### Gaps
- I read only the outline and theorem statements of B, not the 9,400-line proofs.
- The internal structure of [W] (abc paper) and [ACH] is outside my scope.
- I did not check whether B's repository reports independent Lean verification for family 383 beyond the comparator-challenge layout.

---

## 5. Overlaps, differences, and relation to Vojta's dictionary, Nevanlinna theory, McQuillan/Yamanoi, abc ⇒ Vojta, and Belyi

### Takeaway
The two proofs are structurally close, which is notable for independently produced work (B explicitly disclaims knowledge of A's proofs). Both:
- replace "constants" in Nevanlinna/function-field theory with a field of elements of height o(H) attached to a point of huge height. A uses an ultrafilter limit field of sequences, made effective by growth functions; B uses a countably saturated nonstandard model found by proof search.
- reduce log canonical forms to log-Jacobians of coordinate functions, with chart choices per place;
- use Witt vectors and jets at large primes to force small polynomial relations;
- combine information across primes with "tensor geometry" machinery;
- account for d(F) through the different, giving coefficient 1 in bounded degree.

They differ in four ways:
1. Effectivity: A has explicit tower/Ackermann constants; B has computability via proof search.
2. The lever on degree: A has all-degrees (log d)^B; B has a relative charge with a varying base.
3. The source of abc: in A, abc is a parallel specialisation of the same log-Jacobian inequality; in B, abc has a separate ineffective proof in [W] whose lemmas feed Vojta.
4. The geometric Lang input: B has an intrinsic E(X,D) via Witt jets and Campana–Păun; A has explicit hypersurfaces and a Brody-hyperbolic route.

Neither side derives higher-dimensional Vojta from abc on P¹ via Belyi or coverings. Both prove a stronger "multi-coordinate" log-Jacobian inequality directly. That is the extra input beyond abc.

### Cited Findings
- **A's "small field".** A ultrafilter limit field where "constants [are] those of height o(J_i)" (editorial `UltrafilterLogDerivatives`). Effective versions are stated "for a growth function G" with iterated jumps (`EffectiveLogDerivatives`, `IteratedJumpBounds`). — [A names/renames.tsv](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/names/renames.tsv); [A names/directories.tsv](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/names/directories.tsv)
- **B's "small field".** The "small field of internal rationals whose heights are infinitesimal compared with H" (B-TeX l.584–586). Proof search and compactness (Lemma 2.1). — B-TeX
- **Log-Jacobians on both sides.**
  - A: "chart covers with a partition of unity in which given forms are sums of products of log-Jacobians of units" (PairForm). The SharpForm has a chart choice `c : Place F → Fin (q+1)` per place (ArithmeticCondition2.lean l.18).
  - B: "Different places can require different local frames of the log canonical bundle … we interpolate between changes of coordinates" (B-TeX l.694–702); §7.3 "Choosing a chart at each place".
  — A, B as cited
- **Large primes and Witt vectors on both sides.**
  - A: "via Witt vectors modulo large primes" (`ModelProximityRelations`); "transfer from Witt-vector identities at every prime p > k" (`DegreeOneTransfer`).
  - B: Witt jets, simulation primes, p ≡ 1 mod 4 (B-TeX §§3–6).
  — A, B as cited
- **Classical directions (B's own summary).**
  - Elkies: abc ⇒ Mordell via Belyi.
  - van Frankenhuijsen: abc ⇒ Vojta for fixed curves, including the truncated form (vF02, vF07).
  - Vojta CIME Prop. 31.2: the transfer from bounded-degree abc to curves.
  - Vojta 2000: the rational-point inequality for torus-action pairs ⇒ classical abc.
  - Yasufuku: blowups.
  — B-TeX l.481–501
- **Vojta 1998.** The paper shows the truncated conjecture is implied by the untruncated one by passing to a ramified cover (Theorem 3.1). It frames the truncated conjecture as the analogue of the Second Main Theorem with truncated counting functions. — [arXiv math/9806171](https://arxiv.org/abs/math/9806171); B-TeX l.472–475
- **Pasten 2022.** Per the search-result summary, "the only unconditional results towards the arithmetic case of Vojta's conjecture with truncated counting functions are proved in dimension one" before these works. — [arXiv 2205.07841](https://arxiv.org/pdf/2205.07841)
- **McQuillan 1998** (Publ. IHÉS 87, 121–174), "Diophantine approximations and foliations": keywords second main theorem, Green–Griffiths conjecture, foliation. — [Numdam](https://www.numdam.org/item/PMIHES_1998__87__121_0)
- **Yamanoi 2004** (Acta Math. 192, 225–294), "The second main theorem for small functions and related problems". — [PDF via Tsinghua archive](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6651-11511_2006_Article_BF02392741.pdf)
- **Belyi in B** appears only in the literature discussion (B-TeX l.481–486). No "Belyi" occurs in A's names, directories or README (my grep).

### Inferences
- **Nevanlinna analogy, medium-high confidence.** Both "small fields" are the arithmetic counterpart of Yamanoi's "small functions" (characteristic o(T_f(r))) and of the constants in function-field abc/Wronskian proofs. A's "lemma on the logarithmic derivative" is literally named as such in the editorial description. B's log-Jacobian determinant bounds play the same role. This places both proofs on the Nevanlinna side of Vojta's dictionary: second main theorem with truncation via log-derivatives. It is not the Roth/Schmidt/Faltings "auxiliary polynomial on products" tradition, though both use auxiliary polynomials and Siegel-type lemmas in their p-adic/Witt parts.
- **Foliations, medium-low confidence.** B uses Campana–Păun foliations with positive slopes, close in spirit to McQuillan's foliation methods. A's "algebraic integrability of bracket-closed derivation spans" is also a foliation-type statement. I found no reference to McQuillan or Yamanoi in either bibliography: B's list has no McQuillan or Yamanoi, and A has no bibliography.
- **What beyond abc is used, medium confidence.** Classically abc is known to give Vojta only for curves (vF, Vojta CIME §31), and abc ⇒ Vojta in dimension ≥ 2 is not known. Neither A nor B closes that implication. Each proves a strictly stronger "joint" statement:
  - B: Theorem 2.x for several algebraically independent P¹-coordinates simultaneously, with one prime counted once even when it hits several factors ("Even two simple contacts give a gain of one, since we count the prime only once", l.587–590), plus genericity over the small field.
  - A: the tangent-system/Pair inequality for log-Jacobians of several functions, plus the Exceptional dichotomy.
  - Then both add genuinely geometric inputs: cotangent slopes (Campana–Păun) and short tangent vectors in B; dual derivations, charts and restriction of scalars in A.
- **Degree handling (inference from signatures and TeX outline).** A: restriction of scalars O_F → ℤ (a norm form), with house bounded by the discriminant. B: lift through the unordered set of conjugates, with "the denominator enters at most once" for alternating forms.

### Gaps
- An actual step-by-step correspondence between A's `SharpForm` proof and B's Sections 7–10 cannot be established without reading proof bodies.
- I found no independent expert commentary comparing the two proofs. Web results are news aggregators reporting the December 7 announcement (before A's proofs were released on December 12), e.g. [DataCamp blog](https://www.datacamp.com/blog/abc-and-vojta-conjectures-claudes-new-proof-claims) and [aiweekly](https://aiweekly.co/alerts/anthropics-alpge-claims-claude-aided-abc-vojta-proofs). These sources are secondary and of limited reliability.

---

## 6. Literature links and relation to each proof

### Takeaway
B's bibliography carries real weight in four places:
1. Vojta 1998 (the target statement, Conj. 2.3) and Vojta 1987 / CIME 2010 (the dictionary).
2. Its own companion preprints [W] (abc) and [ACH] (tensor adelic comparison), which supply the arithmetic engine.
3. Campana–Păun 2019 (foliations with positive slopes), BDPP, Greenberg, Borger and Buium (Witt jets), Hironaka and Kollár (resolution): the geometric engine.
4. Lang 1960/1986, CHM, Bresciani and Javanpeykar for finitely generated fields and uniformity.

A has no bibliography. Its published statements correspond to classical conjectures and theorems listed below.

### Cited Findings
**Items that carry weight in B (from B-TeX bibliography l.9147ff)**
- [Voj98] VojtaABC, the target: Conj. 2.3, Thm 3.1.
- [W] "The abc conjecture" (OpenAI preprint, Dec 11 2026): arithmetic lemmas, Theorem 2.1, §4, Theorem 9.1.
- [ACH] "Adelic comparison for tensors and Hodge filtrations": Thm A.1(1)–(3).
- [EG] "Euclidean geometry in the asymptotic spectrum of tensors" (OpenAI, Nov 24 2026), [Str88] Strassen, [Zho26] Zhou (arXiv 2611.38525).
- [CP19] Campana–Păun, Publ. IHÉS 129: Thm 1.1, the foliation criterion.
- [GKP16], [BDPP13].
- [Bui96] Buium, p-jets; [Bor11] Borger; [Gre61] Greenberg; [BGA22]; [Wit37] Witt.
- [Hir64] Hironaka; [Kol07] Kollár; [ADK13].
- [Che01] Chen, log algebraic hyperbolicity.
- [Dem11] Demailly; [DL00] Dethloff–Lu; [GG80] Green–Griffiths; [Cad26] Cadorel.
- [Mac80] Macintyre, nonstandard number theory; [Jec03] Jech.
- [Lan60], [Lan86], [CHM97], [AV96], [Bre22], [Jav21], [Voj15], [Fal94], [Lev12], [Elk91], [vF02], [vF07], [Voj00], [Voj10], [Voj87], [Yas11], [Yas18], [Bel79], [GS00], [LS12], [Mas85], [Oes88], [HS00].
- [Alp26]/[Twe]/[Guide]: Alpöge's archive and announcement, and a Claude/Codex/Gemini guide to the 41 statements.

— B-TeX

**The requested list (verification status as found)**
- **Vojta 1987**, *Diophantine Approximations and Value Distribution Theory*, LNM 1239. Source of the dictionary and Conj. 5.2.6 (coefficient dim X). Both proofs prove a strengthening (coefficient 1, truncated). Confirmed by the Springer/CIME search-result summary and by B's bibliography; no direct publisher link verified. — [B-TeX bib](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex)
- **Vojta 1998**, "A more general abc conjecture", IMRN 1998 no. 21, 1103–1116, arXiv math/9806171. This is exactly the statement proved by B's Theorem A and by A's `Inequality` in bounded degree. — [arXiv](https://arxiv.org/abs/math/9806171) (verified)
- **Vojta 2000/2001**, "On the abc conjecture and Diophantine approximation by rational points", Amer. J. Math. 122, arXiv math/9908024. Shows that the rational-point inequality on torus-action pairs implies abc; cited by B. — [arXiv](https://arxiv.org/abs/math/9908024) (verified via search)
- **Vojta CIME notes**, "Diophantine approximation and Nevanlinna theory", in *Arithmetic Geometry* (Cetraro 2007), LNM 2009, Springer 2010/2011. §§24, 26 (dictionary), Thm 31.1 / Prop 31.2 (Belyi, abc ⇒ curves); cited by B. Pages 111–224 as in B, not independently verified. — [Springer volume](https://link.springer.com/10.1007/978-3-642-15945-9); [Vojta slides](https://math.berkeley.edu/~vojta/cime/cimebeamer.pdf) (volume verified)
- **Faltings 1983** (Invent. Math. 73, "Endlichkeitssätze…"), **1991** (Annals 133, "Diophantine approximation on abelian varieties"), **1994** ("The general case of S. Lang's conjecture", Barsotti Symposium, 175–182). 1994 is cited by B; 1983 and 1991 are not. A's `EffectiveFaltings`/`EffectiveFaltingsCosets` are effective versions of the 1991/1994 results. Unverified by web search; the 1994 details come from B's bibliography.
- **Vojta 1991**, "Siegel's theorem in the compact case", Annals 133. A new proof of Mordell. Neither proof follows its Roth-type method. Unverified.
- **Bombieri 1990**, "The Mordell conjecture revisited", Ann. Sc. Norm. Sup. Pisa 17. Unverified. Not cited by B.
- **Lang 1986**, "Hyperbolic and Diophantine analysis", Bull. AMS 14, 159–205. Source of the geometric exceptional set; B proves the geometric conjecture, and A proves "Brody hyperbolic ⇒ Mordellic". Details from B's bibliography; not web-verified.
- **Bombieri–Gubler**, *Heights in Diophantine Geometry*, CUP 2006, with a chapter on Vojta's conjectures. — [Cambridge chapter "Vojta conjectures"](https://cambridge.org/core/books/abs/heights-in-diophantine-geometry/vojta-conjectures/FC5B6F45D285BBE68F4DDAEADEAF4192) (link surfaced in search; contents not checked)
- **Hindry–Silverman**, *Diophantine Geometry: An Introduction*, GTM 201, 2000. B's height conventions. Details from B's bibliography.
- **Elkies 1991**, "ABC implies Mordell", IMRN 1991 no. 7, 99–109, doi 10.1155/S1073792891000144. The classical Belyi route, which neither proof uses for Mordell. — [PDF](https://pazuki.perso.math.cnrs.fr/index_fichiers/Elkies91.pdf) (verified)
- **van Frankenhuijsen 2002** (JNT 95, 289–302) and **2007** (JNT 127, 292–300): abc ⇒ Vojta / radicalized Vojta for curves. These are the classical curve-only transfer. Volumes and pages confirmed only via secondary reference lists and B's bibliography. — [arXiv 0901.3042 (citing them)](https://arxiv.org/pdf/0901.3042) (secondary confirmation)
- **Caporaso–Harris–Mazur 1997**, JAMS 10, 1–35: Lang ⇒ uniformity. Used by B's remark (genus + field); A's `UniformMordellCount` (genus + [F:Q]) is stronger. A 2022 update and corrections appeared in Tunisian J. Math. 4, 183–201. — [AMS](https://www.ams.org/jams/1997-10-01/S0894-0347-97-00195-1/); [MSP 2022](https://msp.org/tunis/2022/4-1/p06.xhtml) (verified)
- **Dimitrov–Gao–Habegger 2021**, Annals 194(1), 237–298: an unconditional uniform bound in g, [K:Q] and rank. A's count removes the rank dependence and is explicit. — [Annals](https://annals.math.princeton.edu/2021/194-1/p04) (verified)
- **Kühne 2021**, "Equidistribution in families of abelian varieties and uniformity", arXiv 2101.10272. Completes uniform Mordell–Lang with DGH; same relation to A as DGH. — [arXiv](https://arxiv.org/abs/2101.10272v4) (verified)
- **Yamanoi 2004**, Acta Math. 192, 225–294, "The second main theorem for small functions and related problems". The Nevanlinna analogue of the "small field" device in both proofs (my inference). — [PDF](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6651-11511_2006_Article_BF02392741.pdf) (verified)
- **McQuillan 1998**, Publ. IHÉS 87, 121–174, "Diophantine approximations and foliations". The foliation and tautological-inequality approach; compare B's Campana–Păun step and A's derivation spans. — [Numdam](https://www.numdam.org/item/PMIHES_1998__87__121_0) (verified)
- **Ru–Vojta 2020**, "A birational Nevanlinna constant and its consequences", Amer. J. Math. 142(3), 957–991. The best prior general results toward Vojta: Schmidt-subspace based and untruncated. Superseded in scope if A/B hold. — [arXiv 1608.05382 via ar5iv](https://ar5iv.arxiv.org/html/1608.05382) (journal details verified via search snippet). The related Vojta arXiv 2008.00405 covers closed subschemes, compare A's `IdealSheafHeights`. — [arXiv](https://arxiv.org/abs/2008.00405v2)
- **Levin**: B cites Levin, "The exceptional set in Vojta's conjecture for algebraic points of bounded degree", PAMS 140 (2012), 2267–2277, arXiv 1011.6561. This is the reason the exceptional set must depend on the degree bound for coefficient-1 forms. The requested "Levin 2009" (likely Annals 170, "Generalizations of Siegel's and Picard's theorems") is unverified and not cited by B.
- **Corvaja–Zannier** (e.g. Annals 2004, integral points on surfaces via the subspace theorem). The subspace-theorem route to integral points that neither proof follows. Unverified; not cited by B.
- **Abramovich**: Abramovich–Voloch 1996, "Lang's conjectures, fibered powers, and uniformity", NYJM 2, 20–34, is cited by B. — [EMIS PDF](https://emis.univie.ac.at/journals/NYJM/j/1996/2-2.pdf) (link surfaced in search)
- **Javanpeykar 2021**, "Arithmetic hyperbolicity: automorphisms and persistence", Math. Ann. 381, 439–457. Used by B in §15 (persistence under field extension, l.511, l.7674); relevant to A's `LangVojtaGenerated` over finitely generated fields. Details from B's bibliography; not web-verified.
- **Lawrence–Venkatesh 2020**, Invent. Math. 221, 893–999: an alternative proof of Mordell via p-adic period maps. It has no direct relation to either proof's method, beyond B's Hodge-filtration-titled tensor paper. — [Springer](https://link.springer.com/10.1007/s00222-020-00966-7) (verified)
- **Bresciani 2022**, ANT 16, 2409–2414: geometric Lang + weak Bombieri–Lang over ℚ ⇒ strong Bombieri–Lang over finitely generated fields. B gives its own specialisation argument instead. Details from B's bibliography.

### Inferences
- The classical items matter differently for the two sides:
  - **Defines the targets:** Vojta 1998 and the Vojta CIME notes.
  - **Contrast with a classical route:** Elkies, van Frankenhuijsen and Belyi represent the curves-only abc ⇒ Vojta route, which neither proof uses.
  - **Benchmarks for the uniformity consequences:** CHM, DGH and Kühne. A's degree-only explicit count would supersede them; B only re-derives CHM's conditional bound.
  - **Analytic analogues of the proofs' mechanisms:** Yamanoi and McQuillan. This is my reading, not a citation by either side.

### Gaps
- Not web-verified: Faltings 1983/1991, Vojta 1991, Bombieri 1990, Lang 1986, Hindry–Silverman, Levin 2009, Corvaja–Zannier, Pacelli 1997, Javanpeykar 2021. I kept the search budget for the items most central to the comparison. Their bibliographic data above come from B's bibliography where noted, otherwise from memory, marked "unverified".
- The Alpöge announcement post on X is cited by B, but I did not fetch it (x.com is typically inaccessible to fetchers). It is known here only through B's bibliography and news aggregators.
