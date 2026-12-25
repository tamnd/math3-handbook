// Package periodmatrix computes the period matrix of a hyperelliptic surface
// and values of the Riemann theta function.
package periodmatrix

import (
	"errors"
	"math"
	"math/cmplx"
)

// region circles

// Circles carries out steps 1 to 3 of the algorithm for y^2 = h(x). The
// slice e holds the 2g+1 or 2g+2 distinct roots of h, in the order of the
// text. Row k of the result holds the integrals of x^j dx/y, 0 <= j < g,
// along the curve over the segment from e[k] to e[k+1]. The signs are such
// that neighbours have the intersection number +1. The number n is even.
func Circles(e []complex128, n int) [][]complex128 {
	g := (len(e) - 1) / 2
	c := make([][]complex128, 2*g)
	var u complex128 // direction of the last curve at its end e[k]
	for k := range c {
		m, r := (e[k]+e[k+1])/2, (e[k+1]-e[k])/2
		x, s := make([]complex128, n), make([]complex128, n)
		for i := range x {
			x[i] = m + r*complex(math.Cos(2*math.Pi*float64(i)/float64(n)), 0)
			q := complex(1, 0)
			for l, root := range e {
				if l != k && l != k+1 {
					q *= x[i] - root
				}
			}
			s[i] = cmplx.Sqrt(q)
			if i > 0 && cmplx.Abs(s[i]-s[i-1]) > cmplx.Abs(s[i]+s[i-1]) {
				s[i] = -s[i]
			}
		}
		sign := complex(1, 0)
		v := -1i * r * s[n/2]
		if k > 0 && imag(cmplx.Conj(u)*v) < 0 {
			sign = -1
		}
		u = sign * 1i * r * s[0]
		c[k] = make([]complex128, g)
		for i := range x {
			term := sign * complex(0, 2*math.Pi/float64(n)) / s[i]
			for j := range c[k] {
				c[k][j] += term
				term *= x[i]
			}
		}
	}
	return c
}

// endregion

// Matrices carries out steps 4 and 5. The first index of A, B and Z is the
// cycle, and the second is the differential.
func Matrices(e []complex128, n int) (A, B, Z [][]complex128, err error) {
	c := Circles(e, n)
	g := len(c) / 2
	A, B = newMatrix(g), newMatrix(g)
	for i := 0; i < g; i++ {
		for j := 0; j < g; j++ {
			A[i][j] = c[2*i][j]
			if i > 0 {
				A[i][j] += A[i-1][j]
			}
			B[i][j] = c[2*i+1][j]
		}
	}
	Z, err = RightDivide(B, A)
	return A, B, Z, err
}

func newMatrix(g int) [][]complex128 {
	m := make([][]complex128, g)
	for i := range m {
		m[i] = make([]complex128, g)
	}
	return m
}

// RightDivide returns the matrix Z with Z A = B. It uses column operations
// with pivots on copies of A and B.
func RightDivide(B, A [][]complex128) ([][]complex128, error) {
	g := len(A)
	a, z := newMatrix(g), newMatrix(g)
	for i := range a {
		copy(a[i], A[i])
		copy(z[i], B[i])
	}
	for k := 0; k < g; k++ {
		p := k
		for j := k + 1; j < g; j++ {
			if cmplx.Abs(a[k][j]) > cmplx.Abs(a[k][p]) {
				p = j
			}
		}
		if a[k][p] == 0 {
			return nil, errors.New("periodmatrix: the matrix A is singular")
		}
		for i := 0; i < g; i++ {
			a[i][k], a[i][p] = a[i][p], a[i][k]
			z[i][k], z[i][p] = z[i][p], z[i][k]
		}
		d := a[k][k]
		for i := 0; i < g; i++ {
			a[i][k] /= d
			z[i][k] /= d
		}
		for j := 0; j < g; j++ {
			f := a[k][j]
			if j == k || f == 0 {
				continue
			}
			for i := 0; i < g; i++ {
				a[i][j] -= f * a[i][k]
				z[i][j] -= f * z[i][k]
			}
		}
	}
	return z, nil
}

// region theta

// Theta returns the sum of the terms of the theta series with |n_i| <= N, and
// a bound for the sum of the other terms. The number lambda > 0 must not be
// larger than the smallest eigenvalue of Im Z. If N is too small for the
// bound, the bound is +Inf.
func Theta(z []complex128, Z [][]complex128, lambda float64, N int) (sum complex128, bound float64) {
	g := len(z)
	n := make([]int, g)
	var walk func(i int)
	walk = func(i int) {
		if i < g {
			for n[i] = -N; n[i] <= N; n[i]++ {
				walk(i + 1)
			}
			return
		}
		var q complex128
		for j := range n {
			q += 2 * complex(float64(n[j]), 0) * z[j]
			for k := range n {
				q += complex(float64(n[j]*n[k]), 0) * Z[j][k]
			}
		}
		sum += cmplx.Exp(1i * math.Pi * q)
	}
	walk(0)

	eta := 0.0
	for _, w := range z {
		eta = math.Max(eta, math.Abs(imag(w)))
	}
	t := func(m int) float64 {
		return math.Exp(-math.Pi*lambda*float64(m*m) + 2*math.Pi*eta*float64(m))
	}
	r := math.Exp(-math.Pi*lambda*float64(2*N+3) + 2*math.Pi*eta)
	if r >= 1 {
		return sum, math.Inf(1)
	}
	T := t(N+1) / (1 - r)
	S := 1 + 2*T
	for m := 1; m <= N; m++ {
		S += 2 * t(m)
	}
	return sum, 2 * float64(g) * T * math.Pow(S, float64(g-1))
}

// endregion
