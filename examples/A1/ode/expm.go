// Package ode has the matrix exponential and the phase portraits of A1,
// Chapter 9: Markov chains, graphs and differential equations, Sections
// 9.4 to 9.6.
package ode

import "math"

// Matrix is a dense matrix of float64, stored by rows.
type Matrix [][]float64

func identity(n int) Matrix {
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]float64, n)
		a[i][i] = 1
	}
	return a
}

func mul(a, b Matrix) Matrix {
	c := make(Matrix, len(a))
	for i := range a {
		c[i] = make([]float64, len(b[0]))
		for k, v := range a[i] {
			for j, w := range b[k] {
				c[i][j] += v * w
			}
		}
	}
	return c
}

// scaled returns c a, a new matrix.
func scaled(a Matrix, c float64) Matrix {
	b := make(Matrix, len(a))
	for i, row := range a {
		b[i] = make([]float64, len(row))
		for j, v := range row {
			b[i][j] = c * v
		}
	}
	return b
}

func addTo(a, b Matrix) {
	for i := range a {
		for j := range a[i] {
			a[i][j] += b[i][j]
		}
	}
}

// norm returns the largest sum of the sizes of the entries of a row.
func norm(a Matrix) float64 {
	m := 0.0
	for _, row := range a {
		s := 0.0
		for _, v := range row {
			s += math.Abs(v)
		}
		m = math.Max(m, s)
	}
	return m
}

// Terms is the degree of the Taylor polynomial in Expm.
const Terms = 12

// Expm returns e^{tA} by scaling and squaring: it halves tA s times until
// its norm is at most 1/2, sums the Taylor polynomial of degree Terms, and
// squares the result s times.
func Expm(a Matrix, t float64) Matrix {
	n := len(a)
	// region expm
	s := 0
	for x := math.Abs(t) * norm(a); x > 0.5; x /= 2 {
		s++ // halve until the norm of tA / 2^s is at most 1/2
	}
	b := scaled(a, t/math.Ldexp(1, s))
	e, term := identity(n), identity(n)
	for k := 1; k <= Terms; k++ {
		term = scaled(mul(term, b), 1/float64(k)) // B^k / k!
		addTo(e, term)
	}
	for range s {
		e = mul(e, e) // e^{2B} = e^B e^B
	}
	return e
	// endregion
}
