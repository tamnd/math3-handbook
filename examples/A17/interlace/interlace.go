// Package interlace computes the eigenvalues of Hermitian matrices by the
// method of Jacobi and builds the matrices of Chapter 2.
//
// A17, Chapter 2: Variational principles and Weyl's inequalities. Eigen
// returns the eigenvalues in the order of the chapter, the largest first,
// together with an eigenbasis. Bordered builds a matrix with given
// eigenvalues and a given corner (inverse interlacing, Section 2.4), and
// RankOne builds the vector v of a change of rank one (Section 2.5). The
// tests check the inequalities of the chapter on random matrices. Each
// region "// region <name>" ends at the next line "// endregion".
package interlace

import (
	"errors"
	"math"
	"math/cmplx"
	"sort"
)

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

// Identity returns the n by n identity matrix.
func Identity(n int) Matrix {
	a := New(n, n)
	for i := range a {
		a[i][i] = 1
	}
	return a
}

// Diag returns the real diagonal matrix with the entries d.
func Diag(d []float64) Matrix {
	a := New(len(d), len(d))
	for i, x := range d {
		a[i][i] = complex(x, 0)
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

// Star returns the conjugate transpose of a.
func (a Matrix) Star() Matrix {
	if len(a) == 0 {
		return Matrix{}
	}
	b := New(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			b[j][i] = cmplx.Conj(a[i][j])
		}
	}
	return b
}

// Add returns a + b.
func Add(a, b Matrix) Matrix {
	c := a.Clone()
	for i := range c {
		for j := range c[i] {
			c[i][j] += b[i][j]
		}
	}
	return c
}

// Scale returns t a.
func Scale(t complex128, a Matrix) Matrix {
	c := a.Clone()
	for i := range c {
		for j := range c[i] {
			c[i][j] *= t
		}
	}
	return c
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

// Sub returns the submatrix of a with the rows rows and the columns cols.
func Sub(a Matrix, rows, cols []int) Matrix {
	b := New(len(rows), len(cols))
	for i, r := range rows {
		for j, c := range cols {
			b[i][j] = a[r][c]
		}
	}
	return b
}

// Trace returns the trace of the square matrix a.
func Trace(a Matrix) complex128 {
	var s complex128
	for i := range a {
		s += a[i][i]
	}
	return s
}

// OffNorm returns the square root of the sum of |a_ij|^2 over i != j.
func OffNorm(a Matrix) float64 {
	s := 0.0
	for i := range a {
		for j := range a[i] {
			if i != j {
				x := cmplx.Abs(a[i][j])
				s += x * x
			}
		}
	}
	return math.Sqrt(s)
}

// Eigen returns the eigenvalues of the Hermitian matrix a, the largest
// first, and a unitary matrix whose column k is a unit eigenvector for the
// eigenvalue k. It uses cyclic sweeps of complex Jacobi rotations until
// the part off the diagonal is below 1e-14 times the norm of a.
func Eigen(a Matrix) ([]float64, Matrix) {
	n := len(a)
	w := a.Clone()
	v := Identity(n)
	norm := 0.0
	for i := range w {
		for j := range w[i] {
			x := cmplx.Abs(w[i][j])
			norm += x * x
		}
	}
	norm = math.Sqrt(norm)
	for sweep := 0; sweep < 100 && OffNorm(w) > 1e-14*norm; sweep++ {
		for p := 0; p < n-1; p++ {
			for q := p + 1; q < n; q++ {
				rotate(w, v, p, q)
			}
		}
	}
	vals := make([]float64, n)
	for i := range vals {
		vals[i] = real(w[i][i])
	}
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.SliceStable(idx, func(x, y int) bool { return vals[idx[x]] > vals[idx[y]] })
	sorted := make([]float64, n)
	vecs := New(n, n)
	for k, i := range idx {
		sorted[k] = vals[i]
		for r := 0; r < n; r++ {
			vecs[r][k] = v[r][i]
		}
	}
	return sorted, vecs
}

// region rotation
// rotate makes the entry (p, q) of w zero by w <- U^* w U, where U is the
// identity outside the rows and columns p and q and equals
// diag(1, e^{-i phi}) times the real rotation [[c, s], [-s, c]] there, with
// w_pq = |w_pq| e^{i phi}. It also updates v <- v U.
func rotate(w, v Matrix, p, q int) {
	b := cmplx.Abs(w[p][q])
	if b == 0 {
		return
	}
	ph := w[p][q] / complex(b, 0) // e^{i phi}
	app, aqq := real(w[p][p]), real(w[q][q])
	tau := (aqq - app) / (2 * b)
	t := 1 / (math.Abs(tau) + math.Sqrt(1+tau*tau))
	if tau < 0 {
		t = -t
	}
	c := 1 / math.Sqrt(1+t*t)
	s := t * c
	cc, sc := complex(c, 0), complex(s, 0)
	upp, upq := cc, sc
	uqp, uqq := -sc*cmplx.Conj(ph), cc*cmplx.Conj(ph)
	for _, m := range []Matrix{w, v} {
		for r := range m {
			xp, xq := m[r][p], m[r][q]
			m[r][p] = xp*upp + xq*uqp
			m[r][q] = xp*upq + xq*uqq
		}
	}
	for k := range w {
		xp, xq := w[p][k], w[q][k]
		w[p][k] = cmplx.Conj(upp)*xp + cmplx.Conj(uqp)*xq
		w[q][k] = cmplx.Conj(upq)*xp + cmplx.Conj(uqq)*xq
	}
	w[p][q], w[q][p] = 0, 0
	w[p][p] = complex(real(w[p][p]), 0)
	w[q][q] = complex(real(w[q][q]), 0)
}

// endregion

// Eigvals returns the eigenvalues of the Hermitian matrix a, the largest
// first.
func Eigvals(a Matrix) []float64 {
	vals, _ := Eigen(a)
	return vals
}

// SingularValues returns sigma_1 >= ... >= sigma_p of the m by n matrix a,
// with p = min(m, n), as the p largest eigenvalues of J(a). A square root of
// an eigenvalue of a^*a would lose half of the digits near zero.
func SingularValues(a Matrix) []float64 {
	m, n := len(a), len(a[0])
	vals := Eigvals(Jordan(a))[:min(m, n)]
	for i, x := range vals {
		vals[i] = math.Max(x, 0)
	}
	return vals
}

// Jordan returns the Hermitian matrix J(a) = [[0, a], [a^*, 0]].
func Jordan(a Matrix) Matrix {
	m, n := len(a), len(a[0])
	j := New(m+n, m+n)
	for r := 0; r < m; r++ {
		for c := 0; c < n; c++ {
			j[r][m+c] = a[r][c]
			j[m+c][r] = cmplx.Conj(a[r][c])
		}
	}
	return j
}

// ErrNotStrict reports lists that do not interlace strictly.
var ErrNotStrict = errors.New("interlace: the lists do not interlace strictly")

// weights returns c_i = -f(m_i)/g'(m_i) for f(x) = prod_k (x - lam_k) and
// g(x) = prod_l (x - m_l).
func weights(lam, m []float64) []float64 {
	c := make([]float64, len(m))
	for i, mi := range m {
		f, g := 1.0, 1.0
		for _, l := range lam {
			f *= mi - l
		}
		for l, ml := range m {
			if l != i {
				g *= mi - ml
			}
		}
		c[i] = -f / g
	}
	return c
}

// region bordered
// Bordered returns the real symmetric matrix [[D, b], [b^T, a]] with
// D = diag(mu), a = sum(lam) - sum(mu) and b_i = sqrt(-f(mu_i)/g'(mu_i)),
// as in the proof of the theorem on inverse interlacing. Its eigenvalues
// are lam and those of its corner D are mu. The lists must satisfy
// lam_1 > mu_1 > lam_2 > ... > mu_{n-1} > lam_n.
func Bordered(lam, mu []float64) (Matrix, error) {
	n := len(lam)
	if len(mu) != n-1 {
		return nil, ErrNotStrict
	}
	for i := range mu {
		if !(lam[i] > mu[i] && mu[i] > lam[i+1]) {
			return nil, ErrNotStrict
		}
	}
	a := 0.0
	for _, x := range lam {
		a += x
	}
	for _, x := range mu {
		a -= x
	}
	c := weights(lam, mu)
	m := Diag(append(append([]float64(nil), mu...), a))
	for i, ci := range c {
		b := complex(math.Sqrt(ci), 0)
		m[i][n-1], m[n-1][i] = b, b
	}
	return m, nil
}

// endregion

// RankOne returns the vector v with diag(alpha) + vv^T with the eigenvalues
// beta, where beta_1 > alpha_1 > beta_2 > ... > beta_n > alpha_n. Its
// squares are v_i^2 = -f(alpha_i)/g'(alpha_i) for f(x) = prod (x - beta_k)
// and g(x) = prod (x - alpha_l).
func RankOne(alpha, beta []float64) ([]float64, error) {
	n := len(alpha)
	if len(beta) != n {
		return nil, ErrNotStrict
	}
	for i := 0; i < n; i++ {
		if !(beta[i] > alpha[i]) || (i+1 < n && !(alpha[i] > beta[i+1])) {
			return nil, ErrNotStrict
		}
	}
	c := weights(beta, alpha)
	v := make([]float64, n)
	for i, ci := range c {
		v[i] = math.Sqrt(ci)
	}
	return v, nil
}

// SignedCube returns the matrix A_n of Section 2.8: A_1 = [[0, 1], [1, 0]]
// and A_n = [[A_{n-1}, I], [I, -A_{n-1}]]. The vertex x of the cube has the
// number x_1 + 2 x_2 + ... + 2^{n-1} x_n.
func SignedCube(n int) Matrix {
	a := Matrix{{0, 1}, {1, 0}}
	for k := 1; k < n; k++ {
		m := len(a)
		b := New(2*m, 2*m)
		for i := 0; i < m; i++ {
			for j := 0; j < m; j++ {
				b[i][j] = a[i][j]
				b[m+i][m+j] = -a[i][j]
			}
			b[i][m+i], b[m+i][i] = 1, 1
		}
		a = b
	}
	return a
}
