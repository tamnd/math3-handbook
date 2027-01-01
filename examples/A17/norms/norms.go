// Package norms computes singular values and the unitarily invariant norms of
// real matrices, and checks the theorems of Chapter 5.
//
// A17, Chapter 5: Unitarily invariant norms. SVD computes a singular value
// decomposition by the one-sided method of Jacobi, and SingularValues lists
// the singular values in decreasing order. KyFan, Schatten and Gauge compute
// the norms of Section 5.2 from the singular values. Truncate is the matrix
// A_k of Section 5.5, a best approximation of rank at most k in every
// unitarily invariant norm. Polar returns the polar factor of Section 5.6,
// and SymmetricPart the nearest symmetric matrix. Compound computes the
// compound matrix C_k(A) of Section 5.7. WeaklyMajorized compares two lists.
// The tests check the examples of the chapter, and the theorems of Mirsky,
// Fan, Horn and the arithmetic-geometric mean inequality on random matrices.
// Each region "// region <name>" ends at the next line "// endregion".
package norms

import (
	"errors"
	"math"
	"sort"
)

// region matrices

// Matrix is a dense real matrix, stored by rows.
type Matrix [][]float64

// New returns the zero matrix with m rows and n columns.
func New(m, n int) Matrix {
	a := make(Matrix, m)
	for i := range a {
		a[i] = make([]float64, n)
	}
	return a
}

// Diag returns the diagonal matrix with the entries d.
func Diag(d []float64) Matrix {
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
		b[i] = append([]float64(nil), a[i]...)
	}
	return b
}

// T returns the transpose of a.
func (a Matrix) T() Matrix {
	b := New(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			b[j][i] = a[i][j]
		}
	}
	return b
}

// Mul returns the product ab.
func Mul(a, b Matrix) Matrix {
	c := New(len(a), len(b[0]))
	for i := range a {
		for l := range b {
			if a[i][l] == 0 {
				continue
			}
			for j := range b[l] {
				c[i][j] += a[i][l] * b[l][j]
			}
		}
	}
	return c
}

// Add returns sa + tb.
func Add(s float64, a Matrix, t float64, b Matrix) Matrix {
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

// endregion

// region singular values

// SVD returns U, s and V with a = U diag(s) V^T. For an m x n matrix with
// p = min(m, n), U is m x p and V is n x p, both with orthonormal columns,
// and s is decreasing. It uses the one-sided method of Jacobi: plane
// rotations on the right make the columns of a orthogonal.
func SVD(a Matrix) (Matrix, []float64, Matrix) {
	m, n := len(a), len(a[0])
	if m < n {
		v, s, u := SVD(a.T())
		return u, s, v
	}
	u := a.Clone()
	v := Identity(n)
	for sweep := 0; sweep < 100; sweep++ {
		rotated := false
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				var alpha, beta, gamma float64
				for i := 0; i < m; i++ {
					alpha += u[i][p] * u[i][p]
					beta += u[i][q] * u[i][q]
					gamma += u[i][p] * u[i][q]
				}
				if gamma == 0 || math.Abs(gamma) <= 1e-15*math.Sqrt(alpha*beta) {
					continue
				}
				rotated = true
				zeta := (beta - alpha) / (2 * gamma)
				t := 1 / (math.Abs(zeta) + math.Sqrt(1+zeta*zeta))
				if zeta < 0 {
					t = -t
				}
				c := 1 / math.Sqrt(1+t*t)
				s := c * t
				for i := 0; i < m; i++ {
					up, uq := u[i][p], u[i][q]
					u[i][p], u[i][q] = c*up-s*uq, s*up+c*uq
				}
				for i := 0; i < n; i++ {
					vp, vq := v[i][p], v[i][q]
					v[i][p], v[i][q] = c*vp-s*vq, s*vp+c*vq
				}
			}
		}
		if !rotated {
			break
		}
	}
	s := make([]float64, n)
	for j := 0; j < n; j++ {
		for i := 0; i < m; i++ {
			s[j] += u[i][j] * u[i][j]
		}
		s[j] = math.Sqrt(s[j])
	}
	order := make([]int, n)
	for j := range order {
		order[j] = j
	}
	sort.SliceStable(order, func(x, y int) bool { return s[order[x]] > s[order[y]] })
	uu, vv, ss := New(m, n), New(n, n), make([]float64, n)
	for k, j := range order {
		ss[k] = s[j]
		for i := 0; i < m; i++ {
			if s[j] > 0 {
				uu[i][k] = u[i][j] / s[j]
			}
		}
		for i := 0; i < n; i++ {
			vv[i][k] = v[i][j]
		}
	}
	complete(uu, ss)
	return uu, ss, vv
}

// complete replaces the columns of u that belong to singular values near 0 by
// unit vectors orthogonal to the other columns (Gram-Schmidt on the standard
// basis), so that u has orthonormal columns.
func complete(u Matrix, s []float64) {
	m := len(u)
	tol := 1e-12 * math.Max(1, s[0])
	for k := range s {
		if s[k] > tol {
			continue
		}
		for e := 0; e < m; e++ {
			w := make([]float64, m)
			w[e] = 1
			for j := range s {
				if j == k || (s[j] <= tol && j > k) {
					continue
				}
				var d float64
				for i := 0; i < m; i++ {
					d += u[i][j] * w[i]
				}
				for i := 0; i < m; i++ {
					w[i] -= d * u[i][j]
				}
			}
			var nn float64
			for i := 0; i < m; i++ {
				nn += w[i] * w[i]
			}
			if nn > 0.25 {
				for i := 0; i < m; i++ {
					u[i][k] = w[i] / math.Sqrt(nn)
				}
				break
			}
		}
	}
}

// SingularValues returns the singular values of a in decreasing order, with
// max(m, n) - min(m, n) zeros left out.
func SingularValues(a Matrix) []float64 {
	_, s, _ := SVD(a)
	return s
}

// endregion

// region norms

// Gauge is a symmetric gauge function on lists of numbers.
type Gauge func(x []float64) float64

// KyFanGauge returns the gauge function Phi_(k): the sum of the k largest
// numbers |x_i|.
func KyFanGauge(k int) Gauge {
	return func(x []float64) float64 {
		y := make([]float64, len(x))
		for i, v := range x {
			y[i] = math.Abs(v)
		}
		sort.Sort(sort.Reverse(sort.Float64Slice(y)))
		var s float64
		for i := 0; i < k && i < len(y); i++ {
			s += y[i]
		}
		return s
	}
}

// SchattenGauge returns the gauge function Phi_p for 1 <= p, with
// math.Inf(1) for the maximum.
func SchattenGauge(p float64) Gauge {
	return func(x []float64) float64 {
		if math.IsInf(p, 1) {
			var m float64
			for _, v := range x {
				m = math.Max(m, math.Abs(v))
			}
			return m
		}
		var s float64
		for _, v := range x {
			s += math.Pow(math.Abs(v), p)
		}
		return math.Pow(s, 1/p)
	}
}

// Norm returns the unitarily invariant norm Phi(sigma(a)).
func Norm(phi Gauge, a Matrix) float64 { return phi(SingularValues(a)) }

// KyFan returns the Ky Fan norm: the sum of the k largest singular values.
func KyFan(a Matrix, k int) float64 { return Norm(KyFanGauge(k), a) }

// Schatten returns the Schatten norm with the exponent p.
func Schatten(a Matrix, p float64) float64 { return Norm(SchattenGauge(p), a) }

// Operator returns the operator norm, the largest singular value.
func Operator(a Matrix) float64 { return SingularValues(a)[0] }

// Frobenius returns the Frobenius norm, from the entries.
func Frobenius(a Matrix) float64 {
	var s float64
	for i := range a {
		for _, v := range a[i] {
			s += v * v
		}
	}
	return math.Sqrt(s)
}

// WeaklyMajorized reports whether x is weakly majorized by y: each sum of the
// k largest entries of x is at most the same sum for y, up to tol.
func WeaklyMajorized(x, y []float64, tol float64) bool {
	if len(x) != len(y) {
		return false
	}
	a := append([]float64(nil), x...)
	b := append([]float64(nil), y...)
	sort.Sort(sort.Reverse(sort.Float64Slice(a)))
	sort.Sort(sort.Reverse(sort.Float64Slice(b)))
	var sa, sb float64
	for i := range a {
		sa += a[i]
		sb += b[i]
		if sa > sb+tol {
			return false
		}
	}
	return true
}

// endregion

// region approximations

// Truncate returns A_k, the sum of the first k terms sigma_i u_i v_i^T of the
// singular value decomposition of a.
func Truncate(a Matrix, k int) Matrix {
	u, s, v := SVD(a)
	b := New(len(a), len(a[0]))
	for l := 0; l < k && l < len(s); l++ {
		for i := range b {
			for j := range b[i] {
				b[i][j] += s[l] * u[i][l] * v[j][l]
			}
		}
	}
	return b
}

// ErrNotSquare is returned by Polar for a matrix that is not square.
var ErrNotSquare = errors.New("norms: the matrix is not square")

// Polar returns the polar factor U = W V^T of a square matrix a = W diag(s)
// V^T, so that a = U P with P = V diag(s) V^T positive semidefinite.
func Polar(a Matrix) (Matrix, error) {
	if len(a) != len(a[0]) {
		return nil, ErrNotSquare
	}
	w, _, v := SVD(a)
	return Mul(w, v.T()), nil
}

// SymmetricPart returns (a + a^T)/2, the nearest symmetric matrix to a.
func SymmetricPart(a Matrix) Matrix { return Add(0.5, a, 0.5, a.T()) }

// endregion

// region compound matrices

// Subsets returns the subsets of {0, ..., n-1} with k elements, in
// lexicographic order.
func Subsets(n, k int) [][]int {
	var out [][]int
	cur := make([]int, 0, k)
	var rec func(start int)
	rec = func(start int) {
		if len(cur) == k {
			out = append(out, append([]int(nil), cur...))
			return
		}
		for i := start; i <= n-(k-len(cur)); i++ {
			cur = append(cur, i)
			rec(i + 1)
			cur = cur[:len(cur)-1]
		}
	}
	rec(0)
	return out
}

// Det returns the determinant of a square matrix, by elimination with
// partial pivoting.
func Det(a Matrix) float64 {
	b := a.Clone()
	n := len(b)
	d := 1.0
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(b[r][c]) > math.Abs(b[p][c]) {
				p = r
			}
		}
		if b[p][c] == 0 {
			return 0
		}
		if p != c {
			b[p], b[c] = b[c], b[p]
			d = -d
		}
		d *= b[c][c]
		for r := c + 1; r < n; r++ {
			f := b[r][c] / b[c][c]
			for j := c; j < n; j++ {
				b[r][j] -= f * b[c][j]
			}
		}
	}
	return d
}

// Compound returns the k-th compound matrix C_k(a): the entry in the row S and
// the column T is the minor det a[S, T], with the sets in lexicographic order.
func Compound(a Matrix, k int) Matrix {
	rows, cols := Subsets(len(a), k), Subsets(len(a[0]), k)
	c := New(len(rows), len(cols))
	sub := New(k, k)
	for r, s := range rows {
		for q, t := range cols {
			for i := range s {
				for j := range t {
					sub[i][j] = a[s[i]][t[j]]
				}
			}
			c[r][q] = Det(sub)
		}
	}
	return c
}

// endregion
