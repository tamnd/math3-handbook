package simulate

import "math"

// Matrix is a dense real matrix, stored by rows.
type Matrix [][]float64

// Zeros returns the r by c zero matrix.
func Zeros(r, c int) Matrix {
	m := make(Matrix, r)
	for i := range m {
		m[i] = make([]float64, c)
	}
	return m
}

// Mul returns the product a b.
func Mul(a, b Matrix) Matrix {
	c := Zeros(len(a), len(b[0]))
	for i := range a {
		for k := range b {
			for j := range b[0] {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Expm returns e^M by scaling and squaring: it divides M by 2^s so that
// the norm is at most 1/2, sums the Taylor series to 20 terms, and squares
// s times.
func Expm(M Matrix) Matrix {
	n := len(M)
	norm := 0.0
	for i := range M {
		row := 0.0
		for j := range M[i] {
			row += math.Abs(M[i][j])
		}
		norm = math.Max(norm, row)
	}
	s := 0
	for norm > 0.5 {
		norm /= 2
		s++
	}
	A := Zeros(n, n)
	for i := range M {
		for j := range M[i] {
			A[i][j] = M[i][j] / math.Ldexp(1, s)
		}
	}
	E, term := Zeros(n, n), Zeros(n, n)
	for i := 0; i < n; i++ {
		E[i][i], term[i][i] = 1, 1
	}
	for k := 1; k <= 20; k++ {
		term = Mul(term, A)
		for i := range term {
			for j := range term[i] {
				term[i][j] /= float64(k)
				E[i][j] += term[i][j]
			}
		}
	}
	for ; s > 0; s-- {
		E = Mul(E, E)
	}
	return E
}

// Sample returns A_d = e^{A h} and B_d = (integral of e^{A s} over [0, h]) B.
// Both are blocks of the exponential of the block matrix [[A h, B h], [0, 0]].
// region sample
func Sample(A, B Matrix, h float64) (Ad, Bd Matrix) {
	n, m := len(A), len(B[0])
	M := Zeros(n+m, n+m)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			M[i][j] = A[i][j] * h
		}
		for j := 0; j < m; j++ {
			M[i][n+j] = B[i][j] * h
		}
	}
	E := Expm(M)
	Ad, Bd = Zeros(n, n), Zeros(n, m)
	for i := 0; i < n; i++ {
		copy(Ad[i], E[i][:n])
		copy(Bd[i], E[i][n:])
	}
	return Ad, Bd
}

// endregion sample
