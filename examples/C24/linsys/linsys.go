// Package linsys computes the examples of C24 Chapter 2, "Controllability
// and the Kalman rank condition".
//
// It forms the controllability matrix [B, AB, ..., A^{n-1} B], its rank and
// its determinant, the matrix exponential, the controllability Gramian W_T by
// Simpson's rule, the least energy of a move, and the least eigenvalue of a
// symmetric matrix by Jacobi rotations. The file exact.go has the exact part
// with rational numbers: the rank, the decomposition into a controllable part
// and the rest, and the controller form.
package linsys

import "math"

// Matrix is a dense real matrix, stored by rows.
type Matrix [][]float64

// New returns the r by c zero matrix.
func New(r, c int) Matrix {
	m := make(Matrix, r)
	for i := range m {
		m[i] = make([]float64, c)
	}
	return m
}

// Identity returns the n by n identity matrix.
func Identity(n int) Matrix {
	m := New(n, n)
	for i := 0; i < n; i++ {
		m[i][i] = 1
	}
	return m
}

// Mul returns the product a b.
func Mul(a, b Matrix) Matrix {
	c := New(len(a), len(b[0]))
	for i := range a {
		for k := range b {
			if a[i][k] == 0 {
				continue
			}
			for j := range b[0] {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Transpose returns the transpose of a.
func Transpose(a Matrix) Matrix {
	t := New(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			t[j][i] = a[i][j]
		}
	}
	return t
}

// Scale returns s a.
func Scale(s float64, a Matrix) Matrix {
	c := New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			c[i][j] = s * a[i][j]
		}
	}
	return c
}

// addTo adds s a to c in place.
func addTo(c Matrix, s float64, a Matrix) {
	for i := range a {
		for j := range a[i] {
			c[i][j] += s * a[i][j]
		}
	}
}

// Ctrb returns the controllability matrix [B, AB, ..., A^{n-1} B].
func Ctrb(a, b Matrix) Matrix {
	n, m := len(a), len(b[0])
	c := New(n, n*m)
	p := b
	for k := 0; k < n; k++ {
		for i := 0; i < n; i++ {
			for j := 0; j < m; j++ {
				c[i][k*m+j] = p[i][j]
			}
		}
		p = Mul(a, p)
	}
	return c
}

// Rank returns the rank of a by Gaussian elimination with partial pivoting.
// A pivot counts when its absolute value exceeds tol.
func Rank(a Matrix, tol float64) int {
	m := New(len(a), len(a[0]))
	for i := range a {
		copy(m[i], a[i])
	}
	r := 0
	for c := 0; c < len(m[0]) && r < len(m); c++ {
		p := r
		for i := r + 1; i < len(m); i++ {
			if math.Abs(m[i][c]) > math.Abs(m[p][c]) {
				p = i
			}
		}
		if math.Abs(m[p][c]) <= tol {
			continue
		}
		m[r], m[p] = m[p], m[r]
		for i := r + 1; i < len(m); i++ {
			f := m[i][c] / m[r][c]
			for j := c; j < len(m[0]); j++ {
				m[i][j] -= f * m[r][j]
			}
		}
		r++
	}
	return r
}

// Det returns the determinant of the square matrix a.
func Det(a Matrix) float64 {
	n := len(a)
	m := New(n, n)
	for i := range a {
		copy(m[i], a[i])
	}
	d := 1.0
	for c := 0; c < n; c++ {
		p := c
		for i := c + 1; i < n; i++ {
			if math.Abs(m[i][c]) > math.Abs(m[p][c]) {
				p = i
			}
		}
		if m[p][c] == 0 {
			return 0
		}
		if p != c {
			m[c], m[p] = m[p], m[c]
			d = -d
		}
		d *= m[c][c]
		for i := c + 1; i < n; i++ {
			f := m[i][c] / m[c][c]
			for j := c; j < n; j++ {
				m[i][j] -= f * m[c][j]
			}
		}
	}
	return d
}

// Solve returns the solution x of a x = y for an invertible square a.
func Solve(a Matrix, y []float64) []float64 {
	n := len(a)
	m := New(n, n+1)
	for i := range a {
		copy(m[i], a[i])
		m[i][n] = y[i]
	}
	for c := 0; c < n; c++ {
		p := c
		for i := c + 1; i < n; i++ {
			if math.Abs(m[i][c]) > math.Abs(m[p][c]) {
				p = i
			}
		}
		m[c], m[p] = m[p], m[c]
		for i := c + 1; i < n; i++ {
			f := m[i][c] / m[c][c]
			for j := c; j <= n; j++ {
				m[i][j] -= f * m[c][j]
			}
		}
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := m[i][n]
		for j := i + 1; j < n; j++ {
			s -= m[i][j] * x[j]
		}
		x[i] = s / m[i][i]
	}
	return x
}

// Expm returns e^a by scaling and squaring with a Taylor polynomial.
func Expm(a Matrix) Matrix {
	n := len(a)
	norm := 0.0
	for i := range a {
		s := 0.0
		for j := range a[i] {
			s += math.Abs(a[i][j])
		}
		norm = math.Max(norm, s)
	}
	k := 0
	for norm > 0.5 {
		norm /= 2
		k++
	}
	b := Scale(math.Ldexp(1, -k), a)
	e := Identity(n)
	term := Identity(n)
	for j := 1; j <= 20; j++ {
		term = Scale(1/float64(j), Mul(term, b))
		addTo(e, 1, term)
	}
	for ; k > 0; k-- {
		e = Mul(e, e)
	}
	return e
}

// Gramian returns W_T, the integral of e^{As} B B^T e^{A^T s} over [0, T],
// by Simpson's rule with the even number N of steps.
func Gramian(a, b Matrix, T float64, N int) Matrix {
	n := len(a)
	h := T / float64(N)
	step := Expm(Scale(h, a))
	e := Identity(n)
	w := New(n, n)
	for k := 0; k <= N; k++ {
		f := Mul(e, b)
		g := Mul(f, Transpose(f))
		c := 2.0
		if k == 0 || k == N {
			c = 1
		} else if k%2 == 1 {
			c = 4
		}
		addTo(w, c*h/3, g)
		e = Mul(step, e)
	}
	return w
}

// Energy returns the least energy d^T W_T^{-1} d of a control that steers
// x0 to x1 in the time T, with d = x1 - e^{AT} x0 (thm:ctrb-energy).
func Energy(a, b Matrix, T float64, x0, x1 []float64, N int) float64 {
	e := Expm(Scale(T, a))
	d := make([]float64, len(x1))
	for i := range x1 {
		d[i] = x1[i]
		for j := range x0 {
			d[i] -= e[i][j] * x0[j]
		}
	}
	y := Solve(Gramian(a, b, T, N), d)
	s := 0.0
	for i := range d {
		s += d[i] * y[i]
	}
	return s
}

// MinEigenvalue returns the least eigenvalue of the symmetric matrix a, by
// cyclic Jacobi rotations.
func MinEigenvalue(a Matrix) float64 {
	n := len(a)
	m := New(n, n)
	for i := range a {
		copy(m[i], a[i])
	}
	for sweep := 0; sweep < 100; sweep++ {
		off, diag := 0.0, 0.0
		for i := 0; i < n; i++ {
			diag += m[i][i] * m[i][i]
			for j := i + 1; j < n; j++ {
				off += m[i][j] * m[i][j]
			}
		}
		if off <= 1e-30*diag {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if m[p][q] == 0 {
					continue
				}
				theta := (m[q][q] - m[p][p]) / (2 * m[p][q])
				t := math.Copysign(1, theta) / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := 0; k < n; k++ {
					mkp, mkq := m[k][p], m[k][q]
					m[k][p] = c*mkp - s*mkq
					m[k][q] = s*mkp + c*mkq
				}
				for k := 0; k < n; k++ {
					mpk, mqk := m[p][k], m[q][k]
					m[p][k] = c*mpk - s*mqk
					m[q][k] = s*mpk + c*mqk
				}
			}
		}
	}
	least := m[0][0]
	for i := 1; i < n; i++ {
		least = math.Min(least, m[i][i])
	}
	return least
}
