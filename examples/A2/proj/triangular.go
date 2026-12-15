package proj

import (
	"errors"
	"math"
	"math/cmplx"
	"math/rand"
)

// CMatrix is a complex matrix, stored as a slice of rows.
type CMatrix [][]complex128

// ErrNoEigenvector reports that the search for an eigenvector failed.
var ErrNoEigenvector = errors.New("proj: no eigenvector found")

// Triangularize returns an upper triangular t and an invertible q with
// a q = q t. It works by deflation: it finds an eigenvector v of the lower
// right block, puts v first in a new basis, and goes on with the block that
// is left. The diagonal of t holds the eigenvalues of a.
func Triangularize(a CMatrix) (t, q CMatrix, err error) {
	n := len(a)
	t, q = clone(a), identity(n)
	for k := 0; k < n-1; k++ {
		// region deflate
		// b is the lower right block of t, and b v = lambda v.
		_, v, err := Eigenpair(block(t, k))
		if err != nil {
			return nil, nil, err
		}
		j := largest(v) // v_j is not zero, so P is invertible
		// left multiplication by P^-1 changes the rows k to n-1
		for c := 0; c < n; c++ {
			col := make([]complex128, n-k)
			for i := range col {
				col[i] = t[k+i][c]
			}
			col = solveExchange(v, j, col)
			for i := range col {
				t[k+i][c] = col[i]
			}
		}
		for _, m := range []CMatrix{t, q} { // right multiplication by P
			for r := range m {
				m[r] = mulExchange(m[r], k, v, j)
			}
		}
		for i := k + 1; i < n; i++ { // P^-1 b P has the first column lambda e_1
			t[i][k] = 0
		}
		// endregion
	}
	return t, q, nil
}

// The exchange matrix P has the columns v, then the standard vectors e_i
// for i != j in order. Since v_j != 0, P is invertible.

// solveExchange returns y with P y = x.
func solveExchange(v []complex128, j int, x []complex128) []complex128 {
	y := make([]complex128, len(x))
	y[0] = x[j] / v[j]
	p := 1
	for i := range x {
		if i != j {
			y[p] = x[i] - y[0]*v[i]
			p++
		}
	}
	return y
}

// mulExchange returns the row r times diag(I_k, P).
func mulExchange(r []complex128, k int, v []complex128, j int) []complex128 {
	out := append([]complex128{}, r[:k]...)
	var s complex128
	for i := range v {
		s += r[k+i] * v[i]
	}
	out = append(out, s)
	for i := range v {
		if i != j {
			out = append(out, r[k+i])
		}
	}
	return out
}

// Eigenpair returns an eigenvalue and a unit eigenvector of the square
// matrix b, by Rayleigh quotient iteration from random complex starts.
func Eigenpair(b CMatrix) (complex128, []complex128, error) {
	n := len(b)
	if n == 1 {
		return b[0][0], []complex128{1}, nil
	}
	norm := 0.0
	for i := range b {
		for _, z := range b[i] {
			norm = math.Max(norm, cmplx.Abs(z))
		}
	}
	tol := 1e-13 * (1 + norm) * float64(n)
	rng := rand.New(rand.NewSource(1))
	for start := 0; start < 20; start++ {
		x := make([]complex128, n)
		for i := range x {
			x[i] = complex(rng.NormFloat64(), rng.NormFloat64())
		}
		normalize(x)
		mu := rayleigh(b, x)
		for it := 0; it < 60; it++ {
			if residual(b, x, mu) <= tol {
				return mu, x, nil
			}
			y, ok := solveShifted(b, mu, x)
			if !ok { // mu is an eigenvalue to working precision: move it a little
				mu += complex(1e-10*(1+norm), 0)
				continue
			}
			x = y
			normalize(x)
			mu = rayleigh(b, x)
		}
	}
	return 0, nil, ErrNoEigenvector
}

func rayleigh(b CMatrix, x []complex128) complex128 {
	var s complex128
	for i := range b {
		var bx complex128
		for j := range x {
			bx += b[i][j] * x[j]
		}
		s += cmplx.Conj(x[i]) * bx
	}
	return s // x has length 1
}

func residual(b CMatrix, x []complex128, mu complex128) float64 {
	s := 0.0
	for i := range b {
		r := -mu * x[i]
		for j := range x {
			r += b[i][j] * x[j]
		}
		s += real(r)*real(r) + imag(r)*imag(r)
	}
	return math.Sqrt(s)
}

// solveShifted solves (b - mu I) y = x by elimination with partial pivoting.
func solveShifted(b CMatrix, mu complex128, x []complex128) ([]complex128, bool) {
	n := len(b)
	w := make(CMatrix, n)
	for i := range b {
		w[i] = make([]complex128, n+1)
		copy(w[i], b[i])
		w[i][i] -= mu
		w[i][n] = x[i]
	}
	for c := 0; c < n; c++ {
		r := c
		for i := c + 1; i < n; i++ {
			if cmplx.Abs(w[i][c]) > cmplx.Abs(w[r][c]) {
				r = i
			}
		}
		if w[r][c] == 0 {
			return nil, false
		}
		w[c], w[r] = w[r], w[c]
		for i := c + 1; i < n; i++ {
			f := w[i][c] / w[c][c]
			for j := c; j <= n; j++ {
				w[i][j] -= f * w[c][j]
			}
		}
	}
	y := make([]complex128, n)
	for i := n - 1; i >= 0; i-- {
		s := w[i][n]
		for j := i + 1; j < n; j++ {
			s -= w[i][j] * y[j]
		}
		y[i] = s / w[i][i]
	}
	for _, z := range y {
		if cmplx.IsInf(z) || cmplx.IsNaN(z) {
			return nil, false
		}
	}
	return y, true
}

func normalize(x []complex128) {
	s := 0.0
	for _, z := range x {
		s += real(z)*real(z) + imag(z)*imag(z)
	}
	s = math.Sqrt(s)
	for i := range x {
		x[i] /= complex(s, 0)
	}
}

func largest(v []complex128) int {
	j := 0
	for i := range v {
		if cmplx.Abs(v[i]) > cmplx.Abs(v[j]) {
			j = i
		}
	}
	return j
}

func block(t CMatrix, k int) CMatrix {
	b := make(CMatrix, len(t)-k)
	for i := range b {
		b[i] = append([]complex128{}, t[k+i][k:]...)
	}
	return b
}

func clone(a CMatrix) CMatrix {
	c := make(CMatrix, len(a))
	for i := range a {
		c[i] = append([]complex128{}, a[i]...)
	}
	return c
}

func identity(n int) CMatrix {
	m := make(CMatrix, n)
	for i := range m {
		m[i] = make([]complex128, n)
		m[i][i] = 1
	}
	return m
}

// CMul returns the product ab.
func CMul(a, b CMatrix) CMatrix {
	p := make(CMatrix, len(a))
	for i := range a {
		p[i] = make([]complex128, len(b[0]))
		for j := range b[0] {
			for l := range b {
				p[i][j] += a[i][l] * b[l][j]
			}
		}
	}
	return p
}
