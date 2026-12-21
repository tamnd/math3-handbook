// Package complete has the programs of Chapter 12 of C5: the sampling masks, singular value thresholding,
// soft-impute along a path of penalties, alternating least squares, simulated matrices of low rank and robust
// principal components by the alternating direction method. It reads the digits of examples/C5/data with the loader
// of examples/C5/dataset.
//
// Random numbers come from SplitMix64 through cluster.Rng, which the figure programs in figs/C5/_mcp.py implement
// bit for bit, so that both languages hide the same entries and draw the same matrices. A matrix is a [][]float64
// of rows and a set of entries is a [][]bool of the same shape.
package complete

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/sketch"
)

// The seeds and the settings of the chapter.
const (
	MaskSeed    = 12   // the hidden pixels of the digits
	SimSeed     = 5    // the factors of the simulated 200 by 200 matrix of rank 5
	SimMaskSeed = 6    // its observed entries
	LowSeed     = 21   // the low rank part of the robust example
	SparseSeed  = 22   // its sparse part
	GridSteps   = 14   // the path has the penalties lam_max 0.7^j, j = 1, ..., 14
	Ratio       = 0.7  // the ratio of two penalties in a row
	Tol         = 1e-9 // soft-impute stops when ||Z_new - Z||_F^2 <= Tol ||Z||_F^2
	MaxIt       = 2000 // and after MaxIt steps in any case
)

// Zeros returns an n by p matrix of zeros.
func Zeros(n, p int) [][]float64 {
	Z := make([][]float64, n)
	for i := range Z {
		Z[i] = make([]float64, p)
	}
	return Z
}

// Mask returns the observed entries of an n by p matrix: entry (i, j) is observed when the (i p + j + 1)-th
// uniform number of SplitMix64 with the seed is below frac. The masks of one seed are nested in frac.
func Mask(seed uint64, n, p int, frac float64) [][]bool {
	r := cluster.NewRng(seed)
	M := make([][]bool, n)
	for i := range M {
		M[i] = make([]bool, p)
		for j := range M[i] {
			M[i][j] = r.Float() < frac
		}
	}
	return M
}

// Count returns the number of observed entries.
func Count(M [][]bool) int {
	c := 0
	for _, row := range M {
		for _, b := range row {
			if b {
				c++
			}
		}
	}
	return c
}

// Not returns the complement of a mask.
func Not(M [][]bool) [][]bool {
	N := make([][]bool, len(M))
	for i, row := range M {
		N[i] = make([]bool, len(row))
		for j, b := range row {
			N[i][j] = !b
		}
	}
	return N
}

// Centre returns the mean of the observed entries of each column and X minus these means.
func Centre(X [][]float64, M [][]bool) ([]float64, [][]float64) {
	p := len(X[0])
	mu, cnt := make([]float64, p), make([]float64, p)
	for i, row := range X {
		for j, x := range row {
			if M[i][j] {
				mu[j] += x
				cnt[j]++
			}
		}
	}
	for j := range mu {
		mu[j] /= cnt[j]
	}
	Y := Zeros(len(X), p)
	for i, row := range X {
		for j, x := range row {
			Y[i][j] = x - mu[j]
		}
	}
	return mu, Y
}

// AddMeans returns Z with mu[j] added to column j.
func AddMeans(Z [][]float64, mu []float64) [][]float64 {
	W := Zeros(len(Z), len(Z[0]))
	for i, row := range Z {
		for j, z := range row {
			W[i][j] = z + mu[j]
		}
	}
	return W
}

// Transpose returns the transpose of A.
func Transpose(A [][]float64) [][]float64 {
	T := Zeros(len(A[0]), len(A))
	for i, row := range A {
		for j, a := range row {
			T[j][i] = a
		}
	}
	return T
}

// SingularValues returns the singular values of A in decreasing order, the square roots of the eigenvalues of the
// smaller of A^T A and A A^T.
func SingularValues(A [][]float64) []float64 {
	s, _ := gramEig(A)
	return s
}

// gramEig returns the singular values of an n by p matrix A with n >= p and the right singular vectors, from the
// eigenvalues and eigenvectors of A^T A.
func gramEig(A [][]float64) ([]float64, [][]float64) {
	if len(A) < len(A[0]) {
		s, _ := gramEig(Transpose(A))
		return s, nil
	}
	p := len(A[0])
	G := Zeros(p, p)
	for _, row := range A {
		for j, a := range row {
			if a == 0 {
				continue
			}
			g := G[j]
			for k := j; k < p; k++ {
				g[k] += a * row[k]
			}
		}
	}
	for j := range p {
		for k := 0; k < j; k++ {
			G[j][k] = G[k][j]
		}
	}
	vals, vecs := sketch.SymEig(G)
	s := make([]float64, p)
	for c, v := range vals {
		s[c] = math.Sqrt(math.Max(v, 0))
	}
	return s, vecs
}

// SVT returns D_lam(A) = U max(Sigma - lam, 0) V^T, its rank and its nuclear norm. It computes A V W V^T with W
// diagonal, W_cc = max(0, 1 - lam / sigma_c), from the eigenvectors V of A^T A (of A A^T when A is wide).
func SVT(A [][]float64, lam float64) ([][]float64, int, float64) {
	if len(A) < len(A[0]) {
		Z, k, nuc := SVT(Transpose(A), lam)
		return Transpose(Z), k, nuc
	}
	s, V := gramEig(A)
	p := len(A[0])
	P := Zeros(p, p) // V W V^T
	k, nuc := 0, 0.0
	for c, sc := range s {
		if sc <= lam {
			continue
		}
		k++
		nuc += sc - lam
		w := 1 - lam/sc
		v := V[c]
		for a := range p {
			for b := range p {
				P[a][b] += w * v[a] * v[b]
			}
		}
	}
	return mul(A, P), k, nuc
}

// mul returns A B.
func mul(A, B [][]float64) [][]float64 {
	C := Zeros(len(A), len(B[0]))
	for i, row := range A {
		c := C[i]
		for k, a := range row {
			if a == 0 {
				continue
			}
			for j, b := range B[k] {
				c[j] += a * b
			}
		}
	}
	return C
}

// Fill returns P_Omega(Y) + P_Omega^perp(Z): the observed entries of Y and the other entries of Z.
func Fill(Y [][]float64, M [][]bool, Z [][]float64) [][]float64 {
	W := Zeros(len(Y), len(Y[0]))
	for i, row := range Y {
		for j, y := range row {
			if M[i][j] {
				W[i][j] = y
			} else {
				W[i][j] = Z[i][j]
			}
		}
	}
	return W
}

// Objective returns f(Z) = 1/2 ||P_Omega(Y - Z)||_F^2 + lam nuc, with nuc the nuclear norm of Z.
func Objective(Y [][]float64, M [][]bool, Z [][]float64, lam, nuc float64) float64 {
	f := 0.0
	for i, row := range Y {
		for j, y := range row {
			if M[i][j] {
				d := y - Z[i][j]
				f += d * d
			}
		}
	}
	return 0.5*f + lam*nuc
}

// Result is the end of a run of soft-impute: the matrix, the number of steps, its rank and the objective after
// each step.
type Result struct {
	Z     [][]float64
	Steps int
	Rank  int
	Objs  []float64
}

// SoftImpute runs Z <- D_lam(P_Omega(Y) + P_Omega^perp(Z)) from Z0 (zero when nil) until the squared change is at
// most tol times the squared norm of Z, or for maxit steps.
func SoftImpute(Y [][]float64, M [][]bool, lam float64, Z0 [][]float64, tol float64, maxit int) Result {
	Z := Z0
	if Z == nil {
		Z = Zeros(len(Y), len(Y[0]))
	}
	var res Result
	for it := 1; it <= maxit; it++ {
		// region mcp-soft-impute
		Zn, k, nuc := SVT(Fill(Y, M, Z), lam)
		res.Objs = append(res.Objs, Objective(Y, M, Zn, lam, nuc))
		d, z := 0.0, 0.0
		for i, row := range Zn {
			for j, v := range row {
				d += (v - Z[i][j]) * (v - Z[i][j])
				z += Z[i][j] * Z[i][j]
			}
		}
		Z = Zn
		res.Steps, res.Rank = it, k
		if d <= tol*z {
			break
		}
		// endregion
	}
	res.Z = Z
	return res
}

// LamMax returns the largest singular value of P_Omega(Y). Soft-impute gives zero for every penalty at or above it.
func LamMax(Y [][]float64, M [][]bool) float64 {
	return SingularValues(Fill(Y, M, Zeros(len(Y), len(Y[0]))))[0]
}

// Grid returns the penalties lam_max Ratio^j for j = 1, ..., steps.
func Grid(Y [][]float64, M [][]bool, steps int) []float64 {
	top := LamMax(Y, M)
	lams := make([]float64, steps)
	for j := range lams {
		top *= Ratio
		lams[j] = top
	}
	return lams
}

// Path runs soft-impute at each penalty in turn, each run started from the solution of the one before.
func Path(Y [][]float64, M [][]bool, lams []float64) []Result {
	var out []Result
	var Z [][]float64
	for _, lam := range lams {
		r := SoftImpute(Y, M, lam, Z, Tol, MaxIt)
		Z = r.Z
		out = append(out, r)
	}
	return out
}

// RelErr returns ||A - B|| / ||B|| over the entries in sel, or over all entries when sel is nil.
func RelErr(A, B [][]float64, sel [][]bool) float64 {
	num, den := 0.0, 0.0
	for i, row := range B {
		for j, b := range row {
			if sel == nil || sel[i][j] {
				d := A[i][j] - b
				num += d * d
				den += b * b
			}
		}
	}
	return math.Sqrt(num / den)
}

// RMSE returns the root mean square of A - B over the entries in sel.
func RMSE(A, B [][]float64, sel [][]bool) float64 {
	s := 0.0
	for i, row := range B {
		for j, b := range row {
			if sel[i][j] {
				s += (A[i][j] - b) * (A[i][j] - b)
			}
		}
	}
	return math.Sqrt(s / float64(Count(sel)))
}

// Normals returns an n by p matrix of standard normal numbers, row by row.
func Normals(r *cluster.Rng, n, p int) [][]float64 {
	A := Zeros(n, p)
	for i := range A {
		for j := range A[i] {
			A[i][j] = r.Normal()
		}
	}
	return A
}

// LowRank returns A B^T with A (n by r) and B (p by r) of independent standard normal numbers, A first.
func LowRank(seed uint64, n, p, r int) [][]float64 {
	g := cluster.NewRng(seed)
	A := Normals(g, n, r)
	B := Normals(g, p, r)
	return mul(A, Transpose(B))
}

// SparseNoise returns a matrix with about frac of its entries equal to size or -size and the others zero. Entry
// (i, j) takes the uniform numbers 2(i p + j) + 1 and 2(i p + j) + 2: it is nonzero when the first is below frac,
// and negative when the second is below 1/2.
func SparseNoise(seed uint64, n, p int, frac, size float64) [][]float64 {
	g := cluster.NewRng(seed)
	S := Zeros(n, p)
	for i := range S {
		for j := range S[i] {
			u, v := g.Float(), g.Float()
			if u < frac {
				S[i][j] = size
				if v < 0.5 {
					S[i][j] = -size
				}
			}
		}
	}
	return S
}
