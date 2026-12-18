// Package lu has the programs of Chapter 3 of C3: LU factorization with no, partial, rook and complete pivoting
// and the growth factor; Wilkinson's matrix; right-looking blocked LU; the Schur complement; the LDLᵀ
// factorization with the pivoting of Bunch and Kaufman; Hager's estimate of the 1-norm of the inverse; and
// iterative refinement with the factorization in single precision and the residual in double precision.
package lu

import (
	"errors"
	"math"
	"math/rand"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
)

// ErrSingular is returned when elimination meets a zero pivot.
var ErrSingular = errors.New("lu: zero pivot")

// Pivoting is the choice of the pivot at each step of elimination.
type Pivoting int

// The four strategies of the chapter.
const (
	None     Pivoting = iota // the pivot is the entry (k, k)
	Partial                  // the largest entry of column k on or below the diagonal
	Rook                     // an entry that is the largest in its row and in its column
	Complete                 // the largest entry of the whole remaining block
)

// Factors holds PAQ = LU: the multipliers of L below the diagonal of F, U on and above it, the row order P and
// the column order Q (row i of PAQ is row P[i] of A, and column j is column Q[j]), the growth factor, and for rook
// pivoting the number of rows and columns that the searches scanned.
type Factors struct {
	F      *mat.Dense
	P, Q   []int
	Growth float64
	Scans  int // the rows and columns scanned by the search of rook pivoting, the first column included
}

// Wilkinson returns the matrix W_n with 1 on the diagonal and in the last column, -1 below the diagonal and 0
// elsewhere.
func Wilkinson(n int) *mat.Dense {
	W := mat.New(n, n)
	for i := 0; i < n; i++ {
		for j := 0; j < i; j++ {
			W.Set(i, j, -1)
		}
		W.Set(i, i, 1)
		W.Set(i, n-1, 1)
	}
	return W
}

func swapRows(F *mat.Dense, a, b int) {
	ra, rb := F.Row(a), F.Row(b)
	for j := range ra {
		ra[j], rb[j] = rb[j], ra[j]
	}
}

func swapCols(F *mat.Dense, a, b int) {
	for i := 0; i < F.Rows; i++ {
		x, y := F.At(i, a), F.At(i, b)
		F.Set(i, a, y)
		F.Set(i, b, x)
	}
}

// pivot returns the row and the column of the pivot at step k, and the number of rows and columns scanned.
func pivot(F *mat.Dense, k int, s Pivoting) (r, c, scans int) {
	n := F.Rows
	r, c, scans = k, k, 1
	switch s {
	case Partial:
		for i := k + 1; i < n; i++ {
			if math.Abs(F.At(i, k)) > math.Abs(F.At(r, k)) {
				r = i
			}
		}
	case Complete:
		for i := k; i < n; i++ {
			for j := k; j < n; j++ {
				if math.Abs(F.At(i, j)) > math.Abs(F.At(r, c)) {
					r, c = i, j
				}
			}
		}
	case Rook:
		// region rook
		for i := k + 1; i < n; i++ { // the largest entry of column k
			if math.Abs(F.At(i, k)) > math.Abs(F.At(r, k)) {
				r = i
			}
		}
		for {
			scans++
			c2 := c // the largest entry of row r
			for j := k; j < n; j++ {
				if math.Abs(F.At(r, j)) > math.Abs(F.At(r, c2)) {
					c2 = j
				}
			}
			if c2 == c {
				return r, c, scans // the largest in its row and in its column
			}
			c = c2
			scans++
			r2 := r // the largest entry of column c
			for i := k; i < n; i++ {
				if math.Abs(F.At(i, c)) > math.Abs(F.At(r2, c)) {
					r2 = i
				}
			}
			if r2 == r {
				return r, c, scans
			}
			r = r2
		}
		// endregion
	}
	return r, c, scans
}

// Factor computes PAQ = LU with the given pivoting by the outer product form of elimination. A is not changed.
// The growth factor is the largest entry of all the matrices of the elimination over the largest entry of A.
func Factor(A *mat.Dense, s Pivoting) (*Factors, error) {
	n := A.Rows
	F := A.Copy()
	p, q := make([]int, n), make([]int, n)
	for i := range p {
		p[i], q[i] = i, i
	}
	a0 := F.NormMax()
	big := a0
	total := 0
	for k := 0; k < n; k++ {
		r, c, scans := pivot(F, k, s)
		total += scans
		if r != k {
			swapRows(F, k, r)
			p[k], p[r] = p[r], p[k]
		}
		if c != k {
			swapCols(F, k, c)
			q[k], q[c] = q[c], q[k]
		}
		if F.At(k, k) == 0 {
			return nil, ErrSingular
		}
		// region outer
		piv := F.At(k, k)
		for i := k + 1; i < n; i++ {
			l := F.At(i, k) / piv // the multiplier l_ik
			F.Set(i, k, l)
			ri, rk := F.Row(i), F.Row(k)
			for j := k + 1; j < n; j++ {
				ri[j] -= l * rk[j] // the Schur complement, one entry
				big = math.Max(big, math.Abs(ri[j]))
			}
		}
		// endregion
	}
	return &Factors{F: F, P: p, Q: q, Growth: big / a0, Scans: total}, nil
}

// L returns the unit lower triangular factor.
func (f *Factors) L() *mat.Dense {
	n := f.F.Rows
	L := mat.Identity(n)
	for i := 0; i < n; i++ {
		for j := 0; j < i; j++ {
			L.Set(i, j, f.F.At(i, j))
		}
	}
	return L
}

// U returns the upper triangular factor.
func (f *Factors) U() *mat.Dense {
	n := f.F.Rows
	U := mat.New(n, n)
	for i := 0; i < n; i++ {
		for j := i; j < n; j++ {
			U.Set(i, j, f.F.At(i, j))
		}
	}
	return U
}

// Solve returns the solution of Ax = b from the factors: forward substitution with L, back substitution with U,
// both from left to right in the inner products.
func (f *Factors) Solve(b []float64) []float64 {
	n := f.F.Rows
	y := make([]float64, n)
	for i := 0; i < n; i++ {
		s := b[f.P[i]]
		for j := 0; j < i; j++ {
			s -= f.F.At(i, j) * y[j]
		}
		y[i] = s
	}
	for i := n - 1; i >= 0; i-- {
		s := y[i]
		for j := i + 1; j < n; j++ {
			s -= f.F.At(i, j) * y[j]
		}
		y[i] = s / f.F.At(i, i)
	}
	x := make([]float64, n)
	for j := 0; j < n; j++ {
		x[f.Q[j]] = y[j]
	}
	return x
}

// Gaussian returns an n by n matrix with independent standard normal entries.
func Gaussian(n int, rng *rand.Rand) *mat.Dense {
	A := mat.New(n, n)
	for i := range A.Data {
		A.Data[i] = rng.NormFloat64()
	}
	return A
}

// Blocked computes PA = LU with partial pivoting by right-looking blocked LU with blocks of nb columns: factor a
// panel of nb columns by the unblocked loops, apply its row exchanges to the rest, solve for the block row of U,
// and update the trailing block by one matrix product.
func Blocked(A *mat.Dense, nb int) (*Factors, error) {
	n := A.Rows
	F := A.Copy()
	p, q := make([]int, n), make([]int, n)
	for i := range p {
		p[i], q[i] = i, i
	}
	for k := 0; k < n; k += nb {
		e := min(k+nb, n)
		// The panel: columns k..e-1, rows k..n-1, by the unblocked loops on those columns only.
		for j := k; j < e; j++ {
			r := j
			for i := j + 1; i < n; i++ {
				if math.Abs(F.At(i, j)) > math.Abs(F.At(r, j)) {
					r = i
				}
			}
			if F.At(r, j) == 0 {
				return nil, ErrSingular
			}
			if r != j {
				swapRows(F, j, r) // the whole row, so the exchange reaches the trailing block too
				p[j], p[r] = p[r], p[j]
			}
			for i := j + 1; i < n; i++ {
				l := F.At(i, j) / F.At(j, j)
				F.Set(i, j, l)
				for t := j + 1; t < e; t++ {
					F.Set(i, t, F.At(i, t)-l*F.At(j, t))
				}
			}
		}
		// region blocked
		// The block row of U: U12 = L11^{-1} A12, by forward substitution with the unit lower L11.
		for i := k; i < e; i++ {
			for t := k; t < i; t++ {
				l := F.At(i, t)
				for j := e; j < n; j++ {
					F.Set(i, j, F.At(i, j)-l*F.At(t, j))
				}
			}
		}
		// The trailing block: A22 = A22 - L21 U12, one matrix product of level 3.
		for i := e; i < n; i++ {
			for t := k; t < e; t++ {
				l := F.At(i, t)
				for j := e; j < n; j++ {
					F.Set(i, j, F.At(i, j)-l*F.At(t, j))
				}
			}
		}
		// endregion
	}
	return &Factors{F: F, P: p, Q: q}, nil
}

// Schur returns the Schur complement A22 - A21 A11^{-1} A12 of the leading k by k block of A, computed by k steps
// of elimination without pivoting.
func Schur(A *mat.Dense, k int) (*mat.Dense, error) {
	n := A.Rows
	F := A.Copy()
	for s := 0; s < k; s++ {
		if F.At(s, s) == 0 {
			return nil, ErrSingular
		}
		for i := s + 1; i < n; i++ {
			l := F.At(i, s) / F.At(s, s)
			for j := s + 1; j < n; j++ {
				F.Set(i, j, F.At(i, j)-l*F.At(s, j))
			}
		}
	}
	S := mat.New(n-k, n-k)
	for i := k; i < n; i++ {
		for j := k; j < n; j++ {
			S.Set(i-k, j-k, F.At(i, j))
		}
	}
	return S, nil
}

// Alpha is the constant (1 + √17)/8 of the pivoting of Bunch and Kaufman.
var Alpha = (1 + math.Sqrt(17)) / 8

// LDLT holds P A Pᵀ = L D Lᵀ with L unit lower triangular and D block diagonal with blocks of order 1 and 2. Size[k]
// is 1 or 2 at the first row of each block and 0 at the second row of a block of order 2.
type LDLT struct {
	L, D   *mat.Dense
	P      []int
	Size   []int
	Growth float64
}

// BunchKaufman computes the LDLᵀ factorization of the symmetric matrix A with the pivoting of Bunch and Kaufman.
// It uses the whole symmetric matrix, and the growth factor is that of the entries of the remaining blocks.
func BunchKaufman(A *mat.Dense) (*LDLT, error) {
	n := A.Rows
	F := A.Copy()
	p := make([]int, n)
	for i := range p {
		p[i] = i
	}
	size := make([]int, n)
	a0 := F.NormMax()
	big := a0
	sym := func(a, b int) { // exchange rows and columns a and b
		if a != b {
			swapRows(F, a, b)
			swapCols(F, a, b)
			p[a], p[b] = p[b], p[a]
		}
	}
	for k := 0; k < n; {
		// region bunch-kaufman
		lambda, r := 0.0, k // the largest entry below the diagonal in column k, and its row
		for i := k + 1; i < n; i++ {
			if math.Abs(F.At(i, k)) > lambda {
				lambda, r = math.Abs(F.At(i, k)), i
			}
		}
		s := 1
		if lambda > 0 && math.Abs(F.At(k, k)) < Alpha*lambda {
			sigma := 0.0 // the largest entry off the diagonal in column r
			for i := k; i < n; i++ {
				if i != r {
					sigma = math.Max(sigma, math.Abs(F.At(i, r)))
				}
			}
			switch {
			case math.Abs(F.At(k, k))*sigma >= Alpha*lambda*lambda:
				// case 2: a 1 by 1 pivot a_kk
			case math.Abs(F.At(r, r)) >= Alpha*sigma:
				sym(k, r) // case 3: a 1 by 1 pivot a_rr
			default:
				sym(k+1, r) // case 4: a 2 by 2 pivot from rows k and r
				s = 2
			}
		}
		// endregion
		if s == 1 {
			d := F.At(k, k)
			if d == 0 { // only when lambda = 0: the column is already eliminated
				if lambda != 0 {
					return nil, ErrSingular
				}
			} else {
				for i := k + 1; i < n; i++ {
					l := F.At(i, k) / d
					for j := k + 1; j < n; j++ {
						F.Set(i, j, F.At(i, j)-l*F.At(k, j))
						big = math.Max(big, math.Abs(F.At(i, j)))
					}
				}
				for i := k + 1; i < n; i++ {
					F.Set(i, k, F.At(i, k)/d)
				}
			}
		} else {
			a, b, c := F.At(k, k), F.At(k+1, k), F.At(k+1, k+1)
			det := a*c - b*b
			if det == 0 {
				return nil, ErrSingular
			}
			for i := k + 2; i < n; i++ {
				x, y := F.At(i, k), F.At(i, k+1)
				l1, l2 := (c*x-b*y)/det, (a*y-b*x)/det // the row of L: (x, y) times the inverse of the block
				for j := k + 2; j < n; j++ {
					F.Set(i, j, F.At(i, j)-l1*F.At(k, j)-l2*F.At(k+1, j))
					big = math.Max(big, math.Abs(F.At(i, j)))
				}
				F.Set(i, k, l1)
				F.Set(i, k+1, l2)
			}
		}
		size[k] = s
		k += s
	}
	L, D := mat.Identity(n), mat.New(n, n)
	for k := 0; k < n; k++ {
		D.Set(k, k, F.At(k, k))
		if size[k] == 2 {
			D.Set(k+1, k, F.At(k+1, k))
			D.Set(k, k+1, F.At(k+1, k))
		}
	}
	for k := 0; k < n; k++ {
		for i := k + 1; i < n; i++ {
			if size[k] == 2 && i == k+1 {
				continue
			}
			L.Set(i, k, F.At(i, k))
		}
	}
	return &LDLT{L: L, D: D, P: p, Size: size, Growth: big / a0}, nil
}

// Permuted returns P A Pᵀ for the order p.
func Permuted(A *mat.Dense, p []int) *mat.Dense {
	n := A.Rows
	B := mat.New(n, n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			B.Set(i, j, A.At(p[i], p[j]))
		}
	}
	return B
}

// Hager estimates the 1-norm of B from products with B and Bᵀ, by Hager's method with at most five steps. It
// returns the estimate and the number of products with B.
func Hager(n int, mul, mulT func([]float64) []float64) (est float64, steps int) {
	// region hager
	x := make([]float64, n)
	for i := range x {
		x[i] = 1 / float64(n) // the centre of the face of the unit ball
	}
	for steps = 1; steps <= 5; steps++ {
		y := mul(x)
		est = mat.Norm1Vec(y)
		xi := make([]float64, n)
		for i, v := range y {
			xi[i] = 1
			if v < 0 {
				xi[i] = -1
			}
		}
		z := mulT(xi) // a gradient of f(x) = ||Bx||_1 at x
		j := 0
		for i := range z {
			if math.Abs(z[i]) > math.Abs(z[j]) {
				j = i
			}
		}
		if math.Abs(z[j]) <= mat.Dot(z, x) {
			return est, steps // no vertex gives a larger value to first order: stop
		}
		for i := range x {
			x[i] = 0
		}
		x[j] = 1 // climb to the vertex e_j
	}
	// endregion
	return est, steps - 1
}

// InvNorm1Estimate estimates the 1-norm of A^{-1} from the factors of A by Hager's method.
func (f *Factors) InvNorm1Estimate() (float64, int) {
	return Hager(f.F.Rows, f.Solve, f.SolveT)
}

// SolveT returns the solution of Aᵀx = b from the factors.
func (f *Factors) SolveT(b []float64) []float64 {
	n := f.F.Rows
	// Aᵀ = Q Uᵀ Lᵀ P, so solve Uᵀ w = Qᵀ b, then Lᵀ v = w, then x = Pᵀ v.
	w := make([]float64, n)
	for j := 0; j < n; j++ {
		w[j] = b[f.Q[j]]
	}
	for i := 0; i < n; i++ {
		s := w[i]
		for j := 0; j < i; j++ {
			s -= f.F.At(j, i) * w[j]
		}
		w[i] = s / f.F.At(i, i)
	}
	for i := n - 1; i >= 0; i-- {
		s := w[i]
		for j := i + 1; j < n; j++ {
			s -= f.F.At(j, i) * w[j]
		}
		w[i] = s
	}
	x := make([]float64, n)
	for i := 0; i < n; i++ {
		x[f.P[i]] = w[i]
	}
	return x
}

// WithSingularValues returns H1 diag(s) H2 for two Householder reflections H1 and H2 from random vectors, a matrix
// with the singular values s.
func WithSingularValues(s []float64, rng *rand.Rand) *mat.Dense {
	n := len(s)
	house := func() *mat.Dense {
		v := make([]float64, n)
		for i := range v {
			v[i] = rng.NormFloat64()
		}
		vv := mat.Dot(v, v)
		H := mat.Identity(n)
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				H.Set(i, j, H.At(i, j)-2*v[i]*v[j]/vv)
			}
		}
		return H
	}
	return mat.Mul(mat.Mul(house(), mat.Diag(s)), house())
}

// Refine solves Ax = b by LU with partial pivoting in single precision and steps of iterative refinement with the
// residual in double precision. It returns the iterates x_0, x_1, ..., x_steps. The factorization and the solves
// are in single precision, and the residual and the update are in double precision.
func Refine(A *mat.Dense, b []float64, steps int) ([][]float64, error) {
	n := A.Rows
	As := A.Copy()
	for i, v := range As.Data {
		As.Data[i] = float64(float32(v))
	}
	f, err := factor32(As)
	if err != nil {
		return nil, err
	}
	// region refine
	x := f.solve32(b)
	xs := [][]float64{append([]float64(nil), x...)}
	for k := 0; k < steps; k++ {
		r := make([]float64, n) // the residual b - Ax in double precision
		for i := 0; i < n; i++ {
			s := b[i]
			for j := 0; j < n; j++ {
				s -= A.At(i, j) * x[j]
			}
			r[i] = s
		}
		d := f.solve32(r) // the correction, from the factors in single precision
		for i := range x {
			x[i] += d[i] // the update in double precision
		}
		xs = append(xs, append([]float64(nil), x...))
	}
	// endregion
	return xs, nil
}

type lu32 struct {
	F [][]float32
	P []int
}

func factor32(A *mat.Dense) (*lu32, error) {
	n := A.Rows
	F := make([][]float32, n)
	for i := range F {
		F[i] = make([]float32, n)
		for j := range F[i] {
			F[i][j] = float32(A.At(i, j))
		}
	}
	p := make([]int, n)
	for i := range p {
		p[i] = i
	}
	for k := 0; k < n; k++ {
		r := k
		for i := k + 1; i < n; i++ {
			if abs32(F[i][k]) > abs32(F[r][k]) {
				r = i
			}
		}
		if F[r][k] == 0 {
			return nil, ErrSingular
		}
		F[k], F[r] = F[r], F[k]
		p[k], p[r] = p[r], p[k]
		for i := k + 1; i < n; i++ {
			l := F[i][k] / F[k][k]
			F[i][k] = l
			for j := k + 1; j < n; j++ {
				F[i][j] -= l * F[k][j]
			}
		}
	}
	return &lu32{F: F, P: p}, nil
}

func abs32(x float32) float32 {
	if x < 0 {
		return -x
	}
	return x
}

// solve32 rounds b to single precision and solves in single precision.
func (f *lu32) solve32(b []float64) []float64 {
	n := len(f.F)
	y := make([]float32, n)
	for i := 0; i < n; i++ {
		s := float32(b[f.P[i]])
		for j := 0; j < i; j++ {
			s -= f.F[i][j] * y[j]
		}
		y[i] = s
	}
	for i := n - 1; i >= 0; i-- {
		s := y[i]
		for j := i + 1; j < n; j++ {
			s -= f.F[i][j] * y[j]
		}
		y[i] = s / f.F[i][i]
	}
	x := make([]float64, n)
	for i, v := range y {
		x[i] = float64(v)
	}
	return x
}
