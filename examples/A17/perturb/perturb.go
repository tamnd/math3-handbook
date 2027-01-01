// Package perturb computes eigenvalues of complex matrices and the quantities
// of the perturbation bounds of Chapter 6, and checks the theorems on random
// matrices.
//
// A17, Chapter 6: Perturbation of eigenvalues and eigenvectors. Eigenvalues
// finds the eigenvalues of a square complex matrix as the roots of its
// characteristic polynomial, and EigHermitian diagonalizes a Hermitian matrix
// by the method of Jacobi. MatchingDistance is the distance d of Section 6.2,
// and MinSquareMatching the sum that the theorem of Hoffman and Wielandt of
// Section 6.4 bounds. Cond is the condition number of Section 6.3, and
// ElsnerBound the bound of Section 6.5. SolveSylvester solves AX - XB = Y as
// in Section 6.6. SpectralProjection and SinThetaNorm give the projections and
// the principal angles of Section 6.7, and SimpleDerivative is the formula
// y*Ex/(y*x) of Section 6.8. Each region "// region <name>" ends at the next
// line "// endregion".
package perturb

import (
	"errors"
	"math"
	"math/cmplx"
	"sort"
)

// region matrices

// Matrix is a dense complex matrix, stored by rows.
type Matrix [][]complex128

// New returns the zero matrix with m rows and n columns.
func New(m, n int) Matrix {
	a := make(Matrix, m)
	for i := range a {
		a[i] = make([]complex128, n)
	}
	return a
}

// Diag returns the diagonal matrix with the entries d.
func Diag(d []complex128) Matrix {
	a := New(len(d), len(d))
	for i, x := range d {
		a[i][i] = x
	}
	return a
}

// Identity returns the n x n identity matrix.
func Identity(n int) Matrix {
	a := New(n, n)
	for i := range a {
		a[i][i] = 1
	}
	return a
}

// Clone returns a copy of a.
func (a Matrix) Clone() Matrix {
	b := make(Matrix, len(a))
	for i := range a {
		b[i] = append([]complex128(nil), a[i]...)
	}
	return b
}

// H returns the conjugate transpose a*.
func (a Matrix) H() Matrix {
	b := New(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			b[j][i] = cmplx.Conj(a[i][j])
		}
	}
	return b
}

// Mul returns the product ab.
func Mul(a, b Matrix) Matrix {
	c := New(len(a), len(b[0]))
	for i := range a {
		for k, aik := range a[i] {
			if aik == 0 {
				continue
			}
			for j := range b[k] {
				c[i][j] += aik * b[k][j]
			}
		}
	}
	return c
}

// Add returns sa + tb.
func Add(s complex128, a Matrix, t complex128, b Matrix) Matrix {
	c := New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			c[i][j] = s*a[i][j] + t*b[i][j]
		}
	}
	return c
}

// Sub returns a - b.
func Sub(a, b Matrix) Matrix { return Add(1, a, -1, b) }

// MulVec returns the product ax.
func MulVec(a Matrix, x []complex128) []complex128 {
	y := make([]complex128, len(a))
	for i := range a {
		for j, aij := range a[i] {
			y[i] += aij * x[j]
		}
	}
	return y
}

// Dot returns x*y, which is linear in y.
func Dot(x, y []complex128) complex128 {
	var s complex128
	for i := range x {
		s += cmplx.Conj(x[i]) * y[i]
	}
	return s
}

// Frobenius returns the Frobenius norm of a.
func Frobenius(a Matrix) float64 {
	var s float64
	for i := range a {
		for _, x := range a[i] {
			s += real(x)*real(x) + imag(x)*imag(x)
		}
	}
	return math.Sqrt(s)
}

// Inverse returns the inverse of a square matrix by Gauss-Jordan elimination
// with partial pivoting.
func Inverse(a Matrix) (Matrix, error) {
	n := len(a)
	m := a.Clone()
	inv := Identity(n)
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if cmplx.Abs(m[r][c]) > cmplx.Abs(m[p][c]) {
				p = r
			}
		}
		if cmplx.Abs(m[p][c]) < 1e-300 {
			return nil, errors.New("perturb: singular matrix")
		}
		m[c], m[p] = m[p], m[c]
		inv[c], inv[p] = inv[p], inv[c]
		d := m[c][c]
		for j := 0; j < n; j++ {
			m[c][j] /= d
			inv[c][j] /= d
		}
		for r := 0; r < n; r++ {
			if r == c || m[r][c] == 0 {
				continue
			}
			f := m[r][c]
			for j := 0; j < n; j++ {
				m[r][j] -= f * m[c][j]
				inv[r][j] -= f * inv[c][j]
			}
		}
	}
	return inv, nil
}

// endregion

// region eigenvalues

// EigHermitian returns the eigenvalues of a Hermitian matrix in decreasing
// order and a unitary matrix whose columns are matching eigenvectors. It uses
// the method of Jacobi. A rotation in the plane of the indices p and q, with
// the phase of a_pq moved into the second coordinate, makes a_pq zero.
func EigHermitian(a Matrix) ([]float64, Matrix) {
	n := len(a)
	m := a.Clone()
	v := Identity(n)
	for sweep := 0; sweep < 100; sweep++ {
		var off float64
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				off += cmplx.Abs(m[p][q])
			}
		}
		if off < 1e-15*(1+Frobenius(m)) {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				c := m[p][q]
				d := cmplx.Abs(c)
				if d < 1e-300 {
					continue
				}
				ph := c / complex(d, 0)
				theta := 0.5 * math.Atan2(2*d, real(m[q][q])-real(m[p][p]))
				cs, sn := math.Cos(theta), math.Sin(theta)
				// G = diag(1, conj(ph)) times the rotation [[cs, sn], [-sn, cs]].
				gpp, gpq := complex(cs, 0), complex(sn, 0)
				gqp, gqq := complex(-sn, 0)*cmplx.Conj(ph), complex(cs, 0)*cmplx.Conj(ph)
				for i := 0; i < n; i++ {
					mp, mq := m[i][p], m[i][q]
					m[i][p] = mp*gpp + mq*gqp
					m[i][q] = mp*gpq + mq*gqq
					vp, vq := v[i][p], v[i][q]
					v[i][p] = vp*gpp + vq*gqp
					v[i][q] = vp*gpq + vq*gqq
				}
				for j := 0; j < n; j++ {
					mp, mq := m[p][j], m[q][j]
					m[p][j] = cmplx.Conj(gpp)*mp + cmplx.Conj(gqp)*mq
					m[q][j] = cmplx.Conj(gpq)*mp + cmplx.Conj(gqq)*mq
				}
			}
		}
	}
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(i, j int) bool { return real(m[idx[i]][idx[i]]) > real(m[idx[j]][idx[j]]) })
	lam := make([]float64, n)
	u := New(n, n)
	for k, i := range idx {
		lam[k] = real(m[i][i])
		for r := 0; r < n; r++ {
			u[r][k] = v[r][i]
		}
	}
	return lam, u
}

// Operator returns the operator norm of a, the square root of the largest
// eigenvalue of a*a.
func Operator(a Matrix) float64 {
	lam, _ := EigHermitian(Mul(a.H(), a))
	return math.Sqrt(math.Max(lam[0], 0))
}

// Cond returns the condition number ||X|| ||X^{-1}|| of an invertible matrix.
func Cond(x Matrix) (float64, error) {
	inv, err := Inverse(x)
	if err != nil {
		return 0, err
	}
	return Operator(x) * Operator(inv), nil
}

// CharPoly returns the coefficients c_0, ..., c_n of det(zI - a) =
// c_0 + c_1 z + ... + c_n z^n, with c_n = 1. It uses the method of Faddeev
// and LeVerrier, which is accurate enough for the small matrices of the tests.
func CharPoly(a Matrix) []complex128 {
	n := len(a)
	c := make([]complex128, n+1)
	c[n] = 1
	m := New(n, n)
	for k := 1; k <= n; k++ {
		// M_k = A M_{k-1} + c_{n-k+1} I, and c_{n-k} = -tr(A M_k)/k.
		am := Mul(a, m)
		for i := 0; i < n; i++ {
			am[i][i] += c[n-k+1]
		}
		m = am
		am = Mul(a, m)
		var tr complex128
		for i := 0; i < n; i++ {
			tr += am[i][i]
		}
		c[n-k] = -tr / complex(float64(k), 0)
	}
	return c
}

// Roots returns the roots of the monic polynomial with the coefficients
// c_0, ..., c_n (c_n = 1), with their multiplicities, by the method of
// Durand and Kerner followed by Newton steps.
func Roots(c []complex128) []complex128 {
	n := len(c) - 1
	eval := func(z complex128) (complex128, complex128) {
		p, dp := c[n], complex128(0)
		for k := n - 1; k >= 0; k-- {
			dp = dp*z + p
			p = p*z + c[k]
		}
		return p, dp
	}
	var radius float64
	for k := 0; k < n; k++ {
		radius = math.Max(radius, math.Pow(cmplx.Abs(c[k]), 1/float64(n-k)))
	}
	radius = 2*radius + 1e-3
	z := make([]complex128, n)
	for k := range z {
		z[k] = cmplx.Rect(radius, 2*math.Pi*float64(k)/float64(n)+0.4)
	}
	for it := 0; it < 2000; it++ {
		var move float64
		for k := range z {
			p, _ := eval(z[k])
			den := complex128(1)
			for j := range z {
				if j != k {
					den *= z[k] - z[j]
				}
			}
			if den == 0 {
				den = 1e-300
			}
			d := p / den
			z[k] -= d
			move = math.Max(move, cmplx.Abs(d))
		}
		if move < 1e-15*radius {
			break
		}
	}
	for k := range z {
		for it := 0; it < 3; it++ {
			p, dp := eval(z[k])
			if dp == 0 {
				break
			}
			step := p / dp
			if cmplx.Abs(step) > 1e-6*(1+cmplx.Abs(z[k])) {
				break
			}
			z[k] -= step
		}
	}
	return z
}

// Eigenvalues returns the eigenvalues of a square matrix, with their
// algebraic multiplicities, as the roots of its characteristic polynomial.
func Eigenvalues(a Matrix) []complex128 { return Roots(CharPoly(a)) }

// endregion

// region matching

// MatchingDistance returns the matching distance of Section 6.2, the smallest
// value of max_i |a_i - b_pi(i)| over all permutations pi. It tests the
// candidate values |a_i - b_j| in increasing order by binary search, and for
// each one it asks for a perfect matching in the graph of the pairs within
// that distance.
func MatchingDistance(a, b []complex128) float64 {
	n := len(a)
	if n == 0 {
		return 0
	}
	vals := make([]float64, 0, n*n)
	for i := range a {
		for j := range b {
			vals = append(vals, cmplx.Abs(a[i]-b[j]))
		}
	}
	sort.Float64s(vals)
	lo, hi := 0, len(vals)-1
	for lo < hi {
		mid := (lo + hi) / 2
		if perfect(a, b, vals[mid]) {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return vals[lo]
}

// perfect reports whether the pairs (i, j) with |a_i - b_j| <= r contain a
// perfect matching. It uses augmenting paths.
func perfect(a, b []complex128, r float64) bool {
	n := len(a)
	match := make([]int, n)
	for j := range match {
		match[j] = -1
	}
	var try func(i int, seen []bool) bool
	try = func(i int, seen []bool) bool {
		for j := 0; j < n; j++ {
			if seen[j] || cmplx.Abs(a[i]-b[j]) > r {
				continue
			}
			seen[j] = true
			if match[j] < 0 || try(match[j], seen) {
				match[j] = i
				return true
			}
		}
		return false
	}
	for i := 0; i < n; i++ {
		if !try(i, make([]bool, n)) {
			return false
		}
	}
	return true
}

// MinSquareMatching returns the smallest value of sum_i |a_i - b_pi(i)|^2
// over all permutations pi, by a search over all permutations. It is meant
// for lists of length at most 8.
func MinSquareMatching(a, b []complex128) float64 {
	n := len(a)
	perm := make([]int, n)
	for i := range perm {
		perm[i] = i
	}
	best := math.Inf(1)
	var rec func(k int)
	rec = func(k int) {
		if k == n {
			var s float64
			for i := range a {
				d := cmplx.Abs(a[i] - b[perm[i]])
				s += d * d
			}
			best = math.Min(best, s)
			return
		}
		for i := k; i < n; i++ {
			perm[k], perm[i] = perm[i], perm[k]
			rec(k + 1)
			perm[k], perm[i] = perm[i], perm[k]
		}
	}
	rec(0)
	return best
}

// ElsnerBound returns (||A|| + ||B||)^{1 - 1/n} ||A - B||^{1/n}, the bound of
// Section 6.5 for the distance from an eigenvalue of B to the eigenvalues of A.
func ElsnerBound(a, b Matrix) float64 {
	n := float64(len(a))
	return math.Pow(Operator(a)+Operator(b), 1-1/n) * math.Pow(Operator(Sub(a, b)), 1/n)
}

// endregion

// region sylvester

// SolveSylvester returns the m x n matrix X with AX - XB = Y, for an m x m
// matrix A and an n x n matrix B. It solves the linear system of size mn for
// the entries of X by Gaussian elimination. The solution is unique exactly
// when A and B have no common eigenvalue.
func SolveSylvester(a, b, y Matrix) (Matrix, error) {
	m, n := len(a), len(b)
	big := New(m*n, m*n)
	idx := func(i, j int) int { return i*n + j }
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			r := idx(i, j)
			for k := 0; k < m; k++ {
				big[r][idx(k, j)] += a[i][k]
			}
			for k := 0; k < n; k++ {
				big[r][idx(i, k)] -= b[k][j]
			}
		}
	}
	inv, err := Inverse(big)
	if err != nil {
		return nil, err
	}
	rhs := make([]complex128, m*n)
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			rhs[idx(i, j)] = y[i][j]
		}
	}
	sol := MulVec(inv, rhs)
	x := New(m, n)
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			x[i][j] = sol[idx(i, j)]
		}
	}
	return x, nil
}

// endregion

// region projections

// SpectralProjection returns the orthogonal projection onto the span of the
// eigenvectors of a Hermitian matrix whose eigenvalues lie in [lo, hi].
func SpectralProjection(a Matrix, lo, hi float64) Matrix {
	lam, u := EigHermitian(a)
	n := len(a)
	p := New(n, n)
	for k, l := range lam {
		if l < lo || l > hi {
			continue
		}
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				p[i][j] += u[i][k] * cmplx.Conj(u[j][k])
			}
		}
	}
	return p
}

// SinTheta returns the operator norm of (I - Q)P for two orthogonal
// projections P and Q. For projections of equal rank it is the sine of the
// largest principal angle, by Section 6.7.
func SinTheta(p, q Matrix) float64 {
	return Operator(Mul(Sub(Identity(len(p)), q), p))
}

// SimpleDerivative returns y*Ex/(y*x), the derivative of a simple eigenvalue
// in the direction E by the theorem of Section 6.8, for a right eigenvector x
// and a left eigenvector y.
func SimpleDerivative(e Matrix, x, y []complex128) complex128 {
	return Dot(y, MulVec(e, x)) / Dot(y, x)
}

// endregion
