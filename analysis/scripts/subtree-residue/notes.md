# Notes: primeConditionDepCoeff subtree
SRC = projects/11-abc-roth-subspace-class-groups/src/
Main: P/AbcPolynomialMethod/GradedOperatorSlices/PrimeConditionDepCoeff.lean:28
Skeleton: signIdentityScale P/AbcPolynomialMethod/GradedOperatorSlices/ArithmeticCondition.lean:118 (conditions defined :12-111)
Arg mapping (signIdentityScale arg : Condition <- lemma):
1 aMemIntermediateField PrimeNeZeroCondition_81 <- prodIdentityStep_2 (GeneralPosition/ProdIdentityStep.lean:196)
2 subInProof PrimeCondition_35 <- primeCondition_11 (WittCellGeometry/PrimeCondition.lean:34)
3 trace PrimeCellCondition <- measurableSetSubring_7
4 submoduleIdentity PrimeConditionLiftConditionCondition <- traceFilterUpwards
5 cells PrimeDepCondition_33 <- depLiftIdentity (ArtinHasseExponentials/DepLiftIdentity.lean:384)
6 shift AddSubmonoidPderivCondition <- depMvPolynomial_4
7 res PrimeDepCondition_32 <- depCoeff_3
8 len PrimeSubCondition <- subRel_2
9 scale DistBoundCondition <- arithmeticInProof_251
10 cardBound_2 RealDepCondition <- toNNRealHVdef
11 box LiftConditionCondition_28 <- scaleDep_2
12 signIdentity LiftConditionCondition_27 <- scaleDep
13 isOpenMemTarget LiftConditionCondition_23 <- shiftLen
14 word LiftConditionCondition_29 <- lenSignIdentity
15 block LiftConditionCondition_6 <- scaleLen
16 kernel LiftCondition_5 <- boxBlock
17 hValueEqZero_4 ArithmeticCondition_420 <- scaleSignIdentity
18 point PrimeDepCondition_34 <- depLinearMap_2
19 upper DepConditionHeightTransferCondition (-> PrimesSubCondition_2) <- hdistLog
20 lower ArithmeticCondition_35 (-> SpaceAnalyticOnNhdCondition) <- scaleLen_2
21 unit PrimeDepCondition_35 <- depUniv_5
22 maxIdentitySubmodule PrimeDepCondition_23 <- depConstantTuple
23 bound DepCardCondition_4 <- depSqrtLog
24 glue ArithmeticCondition_53 <- hzeroDepDepHcont

## Framework objects (verified)
- SubmoduleSystem R (MeasuredSystems/SystemsOfSubmodules.lean:13): module W + for each finite ι a class D ι of submodules of W^ι closed under ⊥,⊓,⊔, matrix image/preimage. 
- MeasuredSubmoduleSystem (MeasuredSubmoduleSystem.lean:13): rel(A,B)∈[0,∞] with rel=0 if A≤B, rel(A,A⊓B)=rel(A,B), additivity along chains, rel(tA⊔B,B)=rel(A,t^{-1}B) (rank-nullity). = relative dimension function. Complete (monotone seq converge), strict, finite mass. => "continuous-geometry"/normalized-dimension structure.
- Ultraproducts: CompleteRankLattice.UltrafilterSubmoduleSystemProduct (MeasuredSystems/UltrafilterSubmoduleSystemProduct.lean:16): val(cls a) = ultralimit of val(a i). So intended models = ultraproducts of finite-dim spaces with normalized dimension.
- L2Filtration (L2Filtrations/L2Filtration.lean:13): R-filtration on rank lattice, left-cont, exhaustive/separated, finite 2nd moment; l2Dist.
- GaussianGeometry K (GaussianModels/GaussianGeometry.lean:23).
- Sample space: MixedAlphabetIndex=ℕ×ℕ, size(n)=n.1+2 (PartitionPathsAndColumnAxioms.lean:21); SampleSpace=∏ Fin(size); partitionEntropy = Shannon entropy wrt uniform (:52). PartitionPath = ℝ → Setoid (:57). bivariateGaussianTail (:198).
- HasGaussianChainLaw (BinaryGaussianModel.lean:43): rank(step_a Fx ⊓ step_b Fx') = P(a ≤ pZ1, b ≤ qZ1+rZ2) with Gram = entropyProfilePairing.
- MixedSampleSpace, IsUniformLocal (Coord.lean:13,29): E depends on finitely many coords and is uniform on finite codomain.
- BotStepLinesCases W n (OnePointZMod.lean:34): ζ : (σ→Ω→ZMod p^n) → (σ×Fin n→ℝ≥0) → W.M.F.
- SubmoduleZModSmulOnePointData (OnePointZMod.lean:46): ζ additive/homog in weights, Gram = Σ a cardEqT b, translation invariance, mvPolynomialDvdAeval (GL-invariance E_α ↦ βE_α+χE_γ), mod (Lipschitz in entropy H(E−E')), mean 0, tail.
- ValuationSubringMvPolynomial ζ κ (Cone.lean:106): pos, zeta axioms, normal (Gaussian rank measure), blocks (p-adic lattice models SubmoduleZModSubfieldModulesData Cone.lean:93).
- SubfieldSubringMassModulesData (Cone.lean:58): ζ: submodules of (Z/p^{m+1})^(ℕ) → filtrations, modular (ζN⊞ζN' = ζ(N⊔N')⊞ζ(N⊓N')), pairing = κ·log_p index.
- CardSubMembershipCondition (ResidueGeometry/AdaptedBases/ZetaSingleInduction.lean:30): ex + lt + uniform + blocks. 
- aMemIntermediateField (GeneralPosition/AMemIntermediateField.lean:215): MatrixMvPolynomialMatrixZeroLocus from d: Y z s t = step of ζ(E_false + z E_true, weights s,t at digit j_β).
- MatrixMvPolynomialMatrixZeroLocus (WittCellGeometry/CellGeometry.lean:68): cells C with law product Gaussian N(0,(j+1)κ)^2; Y; move; meet (Gaussian tail).
- IdealIndRenameBindData P = (A,N,Δ,R,ε,r,s) (CellGeometry.lean:24); distBound_6 (Kernel.lean:129): A=n a σ, N = e/(2b)/(na)·σ, Δ=e/(2b)·N, R=σ², ε=e/(2b), r=1, s=(a−1)σ.
- sizeZMod (Kernel.lean:110): .t z T θ ↦ M_P ⊓ Y(z, 1_T, 0, |T|A − θN) ⊔ idealMvPowerSeries_P.
- cardIdentity (Kernel.lean:115): .t z T θ ↦ ϱ(E z)(G-span{t : Σ_T (t_β/p^{j_β} − Δ + 6) ≤ θN}) ⊔ lift(...).

## Upper (hdistLog, HdistLog.lean:139) and lower (scaleLen_2, ScaleLen2.lean:34) — see report

## Key findings so far
- e(z) = depInProof_23 (ArtinHasseExponentials/DepExpand.lean:247) = ∏_β rangeCoeff_3 c (dep l) (Witt(z_l)) X_β; rangeCoeff_3 (WittVectorRangeCoeffToZModData.lean:13) truncated product of Σ c_i (ξ_k ν^{p^k})^i, homomorphic in Witt addition (Artin–Hasse type; c from p-adic b with b0=b1=1, DecreasingBy.lean:169).
- DepSurjSurjectiveDepData (WittGroupRepresentations/AffineHeight.lean:45): π_N: K[X] → dual(weight<N polys), surj+ker=high weight for N ≤ p; e(z)·(T-weight ≤ θ) ↦ annihilator of (vanish at z to order >θ). => Macaulay inverse system duality; e(z) = evaluation-at-z functional.
- submoduleDep_4 y ω θ (DepRestrictSupport.lean:85) = {F : F(y +_Witt X) has only monomials of weight > θ}.
- weights: asIdealEqP: X_{l,j} ↦ ω_l p^{j+1}/p^{dep l} (DepRestrictSupport.lean:23); finsuppWeight: X_{l,j} ↦ ω_l / p^j (AffineHeight.lean:14).
- cardEqT (WittLinearExtension/WittFrames/DepthClip.lean:29): Gram of ζ E δ_{(α,i)}: [α=γ](min(i,i')+1)κ  (Brownian in digit index).
- Upper (hdistLog): point duality (depLinearMap_2) + Leibniz: e(z)·low ⊂ Σ e(v)·low' + high; + shiftLen comparison (cardIdentity vs Gaussian Y): err (18/5 b+3/4)/σ from Gaussian slab anti-concentration (toNNRealHVdef: ≤ 2/5 w/σ) + lift error 3/(4σ).
- Lower (scaleLen_2): box H; scaleSignIdentity (algebraic duality kills U by coefficient maps); depCoeff_3 short; boxBlock: rank(box) - rank(box ∩ ker) ≥ elimInrDep_9 - 3b/(2σ), using scaleDep_2 Gaussian box measure v ≥ 2 elimInrDep_9 and scaleLen Gaussian tail exp(-(a-1)^2/4) ≤ 1/(6b) (X.tail from W via prodIdentityStep_2).
- logSqrtLog = 4·2^{c(log2 n+2)n^2 a^2}·(128 n^3 a^2 (cn)^4 E^4)^{cn} ≥ 2/elimInrDep_9: 128 = 8·16, 1/ε^4 = 16 b^4 E^4.
- Translation operators U(ξ) on W.M from existsAtTop (GradedOperatorSlices/ExistsAtTop.lean:131) via existsAtTop_2 on p-adic lattice model (needs p≠2), error c/p^D.
- Lift N: traceFilterUpwards(:232) <- primeCondition_11 (WittCellGeometry/PrimeCondition.lean:34) (box-averaging, rank ratio ≤1+η) + measurableSetSubring_7.

## Final conclusions (drafted into report)
- Existence: ArithmeticGaussianGeometry.res (GaussianModels/StepRankIntegrals/ArithmeticGaussianGeometry.lean:26) gives GaussianGeometry over F̄_P for all P; built in maxIdentity_39 (TowerConstants/ArithmeticCondition2.lean:10) from G.nonempty_binaryGaussianModel (GaussianGeometryExistence/Diophantine/BinaryGaussianModel.lean:9) <- dyadic cycle bound + LiouvilleFlat + FlatRealization (ultrafilter limits, FlatEvaluations/MoveHcolsMatrix.lean:13). NOT used in primeConditionDepCoeff (W only quantified).
- Ultraproducts inside subtree: existsAtTop_2 -> ... -> existsStepStab (BinaryFormFiltrations/SaturatedFamilies/StabImC.lean:429) -> existsSubGtCls (PointHyperplaneModels/ModelAxioms/Const.lean:44) (ultraproduct of mass-1 systems) to build idempotent splittings / translation operators.
- Closure script: myscripts/sub_residue/closure2.py (heuristic). Names dyadicCycleLowerBound, nonempty_binaryGaussianModel, LiouvilleFlatCertificate, PrimeDefectAxioms not in closure.
- BlockCopies.pow (PartitionPaths/BlockCopies.lean:262): (1/√q)Σ of q disjoint renamed copies — CLT stability axiom.
- Gaussian box: scaleDep_2 per-β lower bound (Δ−6)φ(A)·Δφ(2Δ) (ScaleDep.lean:~278).
