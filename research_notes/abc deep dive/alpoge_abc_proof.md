# Alpöge–Anon–Claude abc over ℚ: reconstruction from the Lean (deep dive)

Working notes, saved incrementally. Paths are relative to
`projects/11-abc-roth-subspace-class-groups/src/` of https://github.com/AndrewVSutherland/alpoge-anon-claude
(local clone `/private/tmp/claude-501/s/024038009962/scratchpad/alpoge-repo`).
Names are editors' inventions; meanings below come from definition bodies.

## 0. Top-level chain (verified)

- Statement: `AbcStatement.AbcInequality := ∀ n, NaturalInequalityAt (1/(n+1)) (tower 3 (12n+90))`,
  i.e. coprime a+b=c ⇒ c ≤ tower₃(12n+90)·rad(abc)^{1+1/(n+1)} (statements/AbcInequalityRationals.lean).
- `Arithmetic.abcInequalityRationals` = `.1` of `AbcPolynomialMethod.abc_and_logarithmicRadicalBound`
  (P/AbcPolynomialMethod/AbcOverRationals/RationalAbcTheorem.lean:25).
- That is `abcStatementAbcInequality` (P/AbcPolynomialMethod/TowerConstants/UniformPrimeVanishingOfLiftingInputs.lean:21) applied to
  * `primeConditionDepCoeff : DepCardCondition logSqrtLog` and `arithmeticInProof_60 : MaxLogCondition` (the two "lifting inputs"),
  * a proof of `∀ B, UniformCriterionBudget IntegerPrimeVanishingCriterion B → ∀ j ≥ 2, LogRadicalBoundAbove j (logRadicalCutoff B j)`
    (the abc-specific reduction),
  * size/tower conversions.
- `uniformPrimeVanishing_of_lifting_inputs` (same file :17): `UniformCriterionBudget IntegerPrimeVanishingCriterion (towerConstantsSize arithmeticInProof_7)`.

## 1. The single-triple contradiction (verified)

`logRadicalBound_of_vanishing_and_certificate` / private `logLeTrans_2`
(P/AbcPolynomialMethod/ExplicitBoundsAssembly/HradNotLt.lean:23–92). For ONE triple a ≤ b, a+b=c coprime with
log c ≥ B and log rad(abc) ≤ (1−1/j) log c:
1. encode (SmallRadicalEncoding) → integer point z on the variety {a = w_a∏u_{a,e}^{e+1}, b = …, a+b = …};
2. apply `IntegerPrimeVanishingCriterion` with J = 4 log c, M = b·c → a prime p ∤ bc, p > k, such that every F in
   the iterated null space `null(2)` vanishes at the Witt-vector point of z in W_{m+1}(F̄_p);
3. `PrimePlaceCarrierCondition_3`: grpOver((X₁(X₀+X₁))^{2κ+1}) ∈ null(2);
4. evaluate: grpOver(f)(Witt z) = f(z^{p^m}) (lemma `wittVectorEqAeval_2`, :10), so
   (b^{p^m}(a^{p^m}+b^{p^m}))^{2κ+1} = (bc)^{p^m(2κ+1)} = 0 in F̄_p (via `add_pow_char_pow`), contradicting p ∤ bc.

## 2. Witt-coordinate polynomial spaces (verified, P/AbcPolynomialMethod/WittCoordinatePolynomials/DepRestrictSupport.lean)

- `idealMvPowerSeries K dep` (:26) = K[X_{l,j} : l ∈ ι, j < dep l], one variable per Witt component.
- weight of X_{l,j} = p^{j+1}/p^{dep l} (`natDegreeBound` :34). With dep = n: X_{l,0} weight p^{1−n}, X_{l,n−1} weight 1;
  the ghost polynomial w_{n−1} is weight-homogeneous of weight 1.
- `submoduleDep ω γ` (:43) = span of monomials of ω-weight ≤ γ (variants <, ≥, >, =).
- `ev z` (:62): X_{l,j} ↦ j-th Witt component of z_l. `aevalIdentity` (:69) = generic Witt vector.
- `D I` (:77): coefficient of Y^I in P(X ⊕_W Y) (Witt addition) — Witt analogue of Hasse derivatives.
- `submoduleDep_4 y ω θ` (:85) = {P : every monomial of P(y ⊕_W X) has ω-weight > θ} = vanishing at y to weighted order > θ.
- `wittVector_2 p K y` (:89) = integer vector y in W(K).
- `grpOver f` (DerivativeIdealElimination/GrpOver.lean:18) = f(X_{l,0}^{p^{n−1}}), Frobenius lift of base coordinates.
- `UltrafilterTendstoAtTopRepData` (GeneralPosition/IhAtom.lean:134) = two positive reals (A, ε), N := ε/A. No ultrafilter.
- `submoduleInProof_6 α` (GeneralPosition/IhAtom.lean:13) = free lattice words over atoms.
- `IhCases ι V` (SubspaceAuxiliaryPolynomial/RulesDep.lean:15): `.t z T θ` (vanish at z in coords T to order > θN), `.c ω γ` (ω-weight < γN).

## 3. Directional vanishing (verified, WittCoordinatePolynomials/Submodule.lean; GeneralPosition/TightAtom.lean:20)

- `sig v e (Z₀,Z₁,Z₂)`: v=0: (X₀,X₁)=(Z₁^e Z₂, Z₀); v=1: (Z₀, Z₁^e Z₂); v=2: (Z₁^e Z₂ − Z₀, Z₀): the v-th of (X₀, X₁, X₀+X₁)
  is set to G^e·Z′ (G=Z₁, Z′=Z₂), in Witt arithmetic (`sigInProof`, Submodule.lean:15).
- `submoduleInProof_101 s` (:20): every monomial has deg_{G_0}/p^m ≥ s.
- `submoduleInProof_122 v e g` (:22) = {P : ∀ I, (D_I P)∘sig_{v,e} has G_0-order/p^m ≥ g − (e+m+1)·wt(I)}.
- `submoduleInProof_171 D N` (AbcOverRationals/EncodingVar.lean:36) = {wt ≤ N} ∩ {X_i-wt ≤ N−D} ∩ ⋂_{v, 1≤e≤r} _122 v e ((e−1)D − (e+m+1)(4m+3)).

## 4. Criterion proof skeleton (verified)

uniformPrimeVanishing_of_lifting_inputs = cardCondition_9 (TowerConstants/AbcStatementTowerCondition.lean:25):
- `constantHInProof`/`maxInProof_61` (ExplicitBoundsAssembly/ConstantH.lean:23–61): IntegerPrimeVanishingCriterion ⇐ PairwiseIsCoprimeCondition
  on an enlarged variable set (IntegerPointAtomBounds/MvPolynomial2.lean): homogenising variable with q-exponent ⌈J/(4(n+1)k² log q)⌉,
  integer weights ⌈4(n+1)k²τ_l⌉, stage-factor VALUES become coordinates with relations homog(u_{jf}) = X_{jf,0}X_{jf,1} (X_{jf,1}=q^{⌊log_q w⌋})
  and a Bezout relation X_{jf,2}X_h + X_{jf,3}X_{jf,0} = 1 at the q-scaled point. Points become y/q^e; criterion must hold for all
  z ≡ q^{−e}y mod p^n (`PairwiseIsCoprimeCondition`, AllDegreesAbc/DerivativeConstant.lean:25; aux prime q ≤ 2J^10, q ∤ M).
- `letILarge` (IntegerPointAtomBounds/LetILarge.lean:246): PairwiseIsCoprime ⇐ CardCondition_10 (rules + length). Core = `completionIdentityBGt`
  (:72–110): assume F ∈ null with F(Witt z) ≠ 0; `nullNeSubfield` gives a stage i and G; `bGt.lower` gives len ≥ 1,
  `completionIdentityIntermediate` (rules sum + upper bounds) gives len < 1. Contradiction.
- `cardLeSelfPow` (TowerConstants/Rules.lean:104): CardCondition_10 ⇐ DepCardCondition (axioms of len) + MaxIdentityOrderReductionCondition (sum rule).
- `PrimesSubNormFinrankData` (TowerConstants/DepthCondition.lean:37): len ≥ 0, triangle, len(x, x'⊓x'') ≤ len(x,x')+len(x,x''),
  upper (vanishing at w::ws to order (c−a−2e)N forces vanishing at z ⇒ len(atom(z,T',a), ⊔_w atom(w,T,c)) ≤ 1/k),
  lower (F(z)≠0 and F·G ∈ K for all G of weight < 3eN ⇒ len(atom(z,T,a), K) ≥ 1).
- `RulesSumCondition_3` (:65): (Σ_f dp(z,ϖ_f)g_f − γ − u)·len(src,K) ≤ Σ_f dp·g_f·(len(src,P_f) + len(src, atom(z,{ϖ_f},θ))) + η,
  dp(v,l) = log max(1,|y_{v,l}|)/J.
- len = F·rel(S x, S x') with rel(a,b) = val a − val(a⊓b) in a `RealValuedLattice` (Framework/SubmoduleSystems/MeasuredSystems/RealValuedLattice.lean:13–25).

## 5. Subagent reports (to spot-check; summarised)
Residue side (primeConditionDepCoeff): GaussianGeometry K = mass-1 continuous-dimension submodule system with ℝ-filtrations indexed by
partition paths of Ω=∏Fin(a+2) (uniform measure), joint step ranks bivariate Gaussian with covariance = entropy pairing, CLT-stable (`power`).
Upper bound = Witt translation + Macaulay inverse-system duality with Artin–Hasse-type exponentials e(z) + Gaussian anti-concentration.
Lower bound = Gaussian box of degrees not in the kernel (Roth-lemma-like). Dyadic cycle/flats not used inside this subtree (only via existence).
Arithmetic side (MaxIdentityOrderReductionCondition): ArithmeticGaussianGeometry = GaussianGeometry ℚ + ℓ-adic lattice structures pl ℓ at
every prime + primeDefectBound (product formula + Hadamard) + reductions res P / red P to F̄_P geometries. ArakelovDegree = abstract
functional (Hahn–Banach/Farkas dual certificate) satisfying Bost-type slope inequalities. Existence: dyadic four-cycle lower bound →
tensor valuation → flat → Liouville flat certificate → binary Gaussian model (ultrafilter limits over tensor powers) → arithmetic geometry.
Sum rule = submodularity of degLog + local gain Σ_{ℓ|y} v_ℓ(y)log ℓ = log y; transferred to ONE residue prime P ∈ [J^10, 2J^10]
chosen by counting among ≥ J^9/2 primes; aux prime q ∈ [J^10, 2J^10].

## 6. Aux polynomial, elimination, stage 1 (verified statements; reading marked)
SRC = alpoge-repo/projects/11-abc-roth-subspace-class-groups/src/
- Encoding (EncodingVar.lean:18-32, :96 SmallRadicalEncoding): vars Fin2 ⊕ Fin3 ⊕ Fin3×Fin r; abcForm = (X0, X1, X0+X1) = (a, b, c);
  factorizationRelation v: abcForm v = W_v * prod_e U_{v,e}^{e+1}. Hypotheses: 0<a<=b, coprime, a+b=c, c>=4, log rad(abc) <= (1-1/j) log c.
  Conclusion: tau_l in [0,1/4], log|z_l| <= tau_l * 4 log c, and for both stages s<2:
  stageDegreeBound s + 1/k <= sum_f stageMultiplicity s f * log(stageFactor_f(z)) / (4 log c).   [Roth-index inequality, J = 4 log c]
- Grouping (PrimeFactorsFactorization.lean:48): q_p = ceil(v_p/r), k_p = floor(v_p/q_p) in [1,r]; U_{v,e} = prod_{k_p=e+1} p^{q_p}; W = prod p^{v_p - q_p k_p};
  sum (k_p - 1) q_p log p >= (1 - 2/r) log x - log rad x.
- Stage 0 data: multiplicity of U_{v,e} (exponent E=e+1) is e*D - 4(m+1)^2 (e+1); degree budget (tau_a+tau_b) D + (N-2D)/4.
  IsFirstStageAdmissible: (N+12(m+1)^2+1)(jr) + 6jD <= rD + 2D(jr).  (reading, high: this forces h = log2 m ~ 4j, hence depthSize j = 4j - floor(j/11) - 2.)
- Aux P (SizeValue.lean:41; Chart.lean:56 PrimeCharPCondition_6; AuxiliaryBinaryForms/DisjointUnion.lean:11-12):
  P != 0 over Fbar_p in Witt coordinates of (X0,X1), Witt length m+1, Witt weight exactly N, X_i-weight <= N-D-i,
  order >= (e-1)D after X_v = G^e Z' for v in {X0, X1, X0+X1} and all e with p not dividing e.
  Existence (reading, high): Gibbs-weighted linear algebra over Fbar_p, energy sum (j+1)p^{j+1} alpha_j, weight exp(-energy/(T p^m)),
  test inequality q(D+i) + q*expLog_2 <= N + (q-2)(T*H_m - 2), q = 3 directions, T = 20t/log 2. NO Siegel lemma (finite field).
- Taylor/translation (WittCoordinatePolynomials/Submodule.lean:22): ev_sig(D_I P) has order >= g - (e+m+1) wt(I).
- Elimination (FactorialCondition.lean:34; FactorialConditionMonicCondition.lean:58,64; PrimeCharPCondition_26):
  exists h != 0 homogeneous binary form, deg h <= kappa = (2m+4) N (2m)! (N+1)^{2m}, with h(X^{p^m}) in ideal(D_I P : wt I <= 4m+3), 4m+3 = 2rm+1+r at r=2.
  Sub-steps (statements verified): eliminate higher Witt digits one at a time (PrimeIsAlgClosedCondition_5: support S -> S\{y}, cost 2 delta),
  get R supported on digit-0 variables in idealDep((2rm+1)delta)^rho (PrimeIsAlgClosedCondition_2), effective Nullstellensatz-type
  power reduction (PrimeIsAlgClosedCondition_6), then some D_I R with wt I <= r equals Frobenius(h) (PrimeCharPCondition_26).
- Stage 0 on the variety: the D_I P (wt <= 4m+3) restricted to the encoding variety carry multiplicity (E-1)D - 4(m+1)^2 E >= (E-1)D - (E+m+1)(4m+3) at U_{v,e}.
  The criterion puts them in null(1) (HkLeSelfPow.lean:32 hF).
- Stage 1 (HkLeSelfPow.lean): places X1 = b and X0+X1 = c, multiplicity 3kappa+2, budget (2kappa+1)/2.
  (X1(X0+X1))^{2kappa+1} = h*q1 + l^{3kappa+2} q2 for l in {X1, X0+X1}. Index check uses c <= b^2 (LtOfLtOfLeHxpos.lean:255):
  (3kappa+2)(tau_b + tau_c) >= (3kappa+2)*3/8 > (2kappa+1)/2 + 1/k.  => in null(2).
- Contradiction (HradNotLt.lean:10,85): ev(Witt z)(Frobenius f) = f(z^{p^m}); criterion gives (bc)^{p^m(2kappa+1)} = 0 mod p, but p does not divide bc.

## 7. Constants (verified definitions; arithmetic is mine, high confidence)
j = n+2; r = 600j; h = depthSize j = 4j - floor(j/11) - 2; m = 2^h; t = 40(m+1)^2; D = 10t(2h+5); N = 2D + 77t; i = 5t; T = 20t/log 2;
kappa = (2m+4) N (2m)! (N+1)^{2m}; k = size j = minSize r N kappa = (r+2)^3 (N+1) + 4 kappa + 2 <= 2^{48 j (m+1)};
cutoff B: log2 log2 B <= 54+15+3 floor(j/11)+1+3 depthSize j <= 12j + 65 (SizeHeight.lean:80, K = 2^26 (m+1));
NaturalInequalityAtOfLogRadicalBound: B <= tower 2 x => constant tower 3 (x+1); x = 12(n+2)+65 => tower 3 (12n+90).
arithmeticInProof_7 n m = ((100 m^3)^200 * 3^{100 n^2})^{maxInProof_5 n * 530}, maxInProof_5 n = 84n+94+max(n,10,2000), maxInProof_5 n * 530 <= 2^21 n.

## 8. Primes (verified statements)
- Helper prime q (DepthCondition.lean:69 PrimeNeZeroCondition_39): q prime, q does not divide M, q <= 2 J^10. Used to twist the point: q^e y' = y mod p^n.
- Witt prime p: p does not divide qM, p > k, sigma^3 <= p (N^3 <= p), with a residue Gaussian geometry W at p.
  Reading (medium-high): p is taken from S.idealNeZero, primes in [J^10, 2J^10], at least J^9/2 of them (MultiPrimeLifting/CardRootAckLamSizesData.lean:77-80),
  chosen by counting among primes where reduction of the arithmetic geometry is faithful.  J ~ 4 log c => p ~ (log c)^10.
- All primes l appear in the l-adic structures A.pl l (product formula / primeDefectBound).

## 9. Ultrafilters (counted, import closure of RationalAbcTheorem: 2509 modules; 1581 P.Framework, 350 P.AbcPolynomialMethod)
91 closure files use Mathlib's Ultrafilter as a word; NONE in P/AbcPolynomialMethod (identifiers named Ultrafilter* there, e.g. UltrafilterTendstoAtTopRepData, contain no ultrafilter).
Locations: Framework/PointHyperplaneModels 19, GaussianModelRealization 14, FlatPrimeFunctionals 13, SubmoduleSystems 10, GaussianModels 8, TensorValuations 7,
MetricUltralimits/CAT0Ultralimits 5, PrimePowerFiltrations 5, Q/WittVectorsAndTensors/TensorValuationMetrics 3, MetricUltralimits/UltraproductsAndIdempotents 2,
ArakelovDegreeBounds 2, LocalDegreesAtPrimes 3, GaussianGeometryEstimates/Ultralimits 1.
Reading: ultrafilters are limits over the scale parameter N -> infinity of finite models (binary Gaussian model from flats; ultraproducts of submodule systems; CAT(0) ultralimits).
They never range over abc triples.

## 10. Literature (analogies are MY reading, not claims made by the repo)
Verified records: Roth 1955 doi:10.1112/S0025579300000644; Esnault-Viehweg 1984 Invent. 78:445-490 https://eudml.org/doc/143180;
Faltings-Wustholz 1994 Invent. 116:109-138 https://eudml.org/doc/144186; Bombieri-Vaaler 1983 Invent. 73:11-32 doi:10.1007/BF01393823;
Bombieri, Sem. Bourbaki 430 (Stepanov) https://numdam.org/item/SB_1972-1973__15__234_0/; Bost, Sem. Bourbaki 795 https://www.numdam.org/item/SB_1994-1995__37__115_0/;
H. Chen, Mem. SMF 120 (2010) doi:10.24033/msmf.432; Boucksom-Chen, Compositio 147 (2011) doi:10.1112/S0010437X11005355;
Buium, Invent. 122 (1995) 309-340 https://eudml.org/doc/144323; Strassen, Crelle 384 (1988) 102-152 https://geodesic.mathdoc.fr/item/JRAM_1988__384_153001;
Christandl-Vrana-Zuiddam, JAMS 36 (2023) doi:10.1090/jams/996.
Unverified: Stothers 1981 QJM; Mason 1984 LMS LN 96; Macaulay 1916 inverse systems; Artin-Hasse exponential.

## 11. Normalised one-page summary (common notation)
Given coprime a<=b, a+b=c, H = log c, R = log rad(abc), eps = 1/(n+1). Suppose R <= (1 - 1/j) H with j = n+2 (equivalently H >= (1+eps) R), and H >= B(n).
1. Grouping, with r = 600j: each x in {a,b,c} is written x = W * prod_{e<r} U_e^{e+1}. This gives sum_e e*log U_e >= (1 - 2/r) log x - log rad x.
2. Point z = (a, b, W_v, U_{v,e}) in Z^{5+3r}, every |entry| <= c, heights normalised by J = 4H.
3. Choose a prime p, s = m+1 Witt digits, m = 2^{4j - floor(j/11) - 2}. p does not divide q b c; p > k; p ~ H^10 (from [J^10, 2J^10]).
   Here q <= 2 J^10 is a helper prime.
4. Stage 0. P != 0 over Fbar_p in the Witt coordinates of (X0, X1). Its Witt weight is N = 2D + 77t, with D = 10t(2h+5) and t = 40(m+1)^2.
   It vanishes to order (e-1)D along X_v = G^e Z' in all three directions X0, X1 and X0+X1.
   It is built by Gibbs-weighted counting, not by Siegel's lemma.
5. Elimination: Frobenius(h) lies in (D_I P : wt I <= 4m+3), where h != 0 is a binary form of degree <= kappa.
   The translation loss is (e+m+1)(4m+3) <= 4(m+1)^2 (e+1), which is where the multiplicity e*D - 4(m+1)^2 (e+1) comes from.
6. The vanishing criterion has two stages, run in one abc-free framework:
   - Stage 0: the index inequality sum(mult * log U / J) >= (tau_a + tau_b) D + (N - 2D)/4 + 1/k comes from the abc violation, and it puts the D_I P into null(1).
   - Stage 1: the places are b and c with multiplicity 3kappa+2, the budget is (2kappa+1)/2, and the step uses c <= b^2. It puts (b(a+b))^{2kappa+1} into null(2).
7. Final step: null(2) vanishes at Witt(z) mod p, so (bc)^{p^m(2kappa+1)} = 0 mod p. That contradicts p not dividing bc.
Constants: k <= 2^{48 j (m+1)} and log2 log2 B <= 12j + 65. This yields the bound tower 3 (12n + 90).

## 12. Fingerprints
- Witt-coordinate polynomial ring over Fbar_p. Weight of X_{l,i} is p^{i+1}/p^{dep l}. Frobenius lift: f -> f(X^{p^m}).
- Witt-Taylor operators: D_I is the coefficient of Y^I in P(X +_W Y). Translation loss is (e+m+1) wt(I). Elimination weight is 4m+3 = 2rm+1+r.
- Three-direction substitution X_v = G^e Z' for v in {X0, X1, X0+X1}.
- Gibbs energy is sum (j+1) p^{j+1} alpha_j. Weight is exp(-energy/(T p^m)), with T = 20t/log 2. Test inequality: q(D+i) + q*expLog_2 <= N + (q-2)(T H_m - 2).
- Grouping: q_p = ceil(v_p/r), k_p = floor(v_p/q_p), r = 600j.
- Stage-0 multiplicity is e*D - 4(m+1)^2 (e+1). Stage-0 budget is (tau_a+tau_b) D + (N-2D)/4.
- Stage-1 form is (X1(X0+X1))^{2kappa+1}, with multiplicity 3kappa+2 and budget (2kappa+1)/2.
- kappa = (2m+4) N (2m)! (N+1)^{2m}; minSize = (r+2)^3 (N+1) + 4kappa + 2.
- Depth schedule: depthSize j = 4j - floor(j/11) - 2. Final constant: tower 3 (12n+90).
- Primes: p and q both come from around [J^10, 2J^10], J = 4 log c. Also sigma^3 <= p.
- Framework: an abstract "len" on free lattice words of vanishing atoms. It is realised as rel in a Gaussian geometry, where Witt digits act as Brownian increments with Gram matrix (min(i,i')+1) kappa.
- Arithmetic Gaussian geometry with l-adic structures and primeDefectBound (a product formula). Arakelov degree with step >= -binEntropy.
- Existence of the geometry comes from the dyadic four-cycle lower bound, via tensor valuations, flats, a Liouville flat certificate and an ultrafilter-limit binary model.
