import runpy, sys
sys.argv = ['closure2.py', 'Arithmetic.AbcPolynomialMethod.primeConditionDepCoeff', '3']
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path('/private/tmp/claude-501/s/024038009962/scratchpad/myscripts/sub_residue/closure2.py', run_name='__main__')
seen = g['seen']
for key in ['dyadicCycleLowerBound','nonempty_binaryGaussianModel','LiouvilleFlatCertificate','PrimeDefectAxioms','TensorValuation','nonempty_arithmeticGaussianGeometry_of_binaryModel','ArithmeticGaussianGeometry','integratedColumnRank','GaussianFunctionalAxioms','ColumnFunctionalAxioms','HasGaussianChainLaw','bivariateGaussianTail','IndependentRanksMultiply','entropyProfilePairing','partitionEntropy','GaussianGeometry','BlockCopies','ultralimit','UltrafilterSubmoduleSystemProduct','Ultrafilter']:
    hits = [n for n in seen if n == key or n.endswith('.'+key)]
    print(key, len(hits), hits[:3])
parent = g['parent']
for key in ['ArithmeticProofFramework.TensorValuation','ArithmeticProofFramework.ArithmeticGaussianGeometry','ArithmeticProofFramework.integratedColumnRank','ArithmeticProofFramework.ultralimit','ArithmeticProofFramework.CompleteRankLattice.UltrafilterSubmoduleSystemProduct','ArithmeticProofFramework.GaussianGeometry','ArithmeticProofFramework.HasGaussianChainLaw']:
    path=[key]; x=key
    while parent.get(x): x=parent[x]; path.append(x)
    print('PATH', ' <- '.join(path))
