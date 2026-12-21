// Package spectrum computes the examples of N7 Chapter 8 for complex
// matrices: the norm of the resolvent on a grid of points, the boundary of the
// numerical range, and the estimates of the spectral radius from the norms of
// the powers (alg:sptr-resolvent, alg:sptr-numerical-range and
// alg:sptr-radius).
//
// A matrix is a slice of rows. Norm returns the operator norm for the
// Euclidean norm, the largest singular value, by the power method on A*A.
// Inverse uses Gauss-Jordan elimination with partial pivoting.
//
// ResolventNorms returns ||(z - A)^{-1}|| at each point z, and +Inf where
// z - A is singular, that is at the eigenvalues.
//
// NumericalRange returns m points on the boundary of the numerical range. For
// the angle t it takes a unit eigenvector x of the largest eigenvalue of the
// Hermitian matrix (e^{-it} A + e^{it} A*)/2 and returns <x, A x>.
//
// RadiusEstimates returns ||A^n||^{1/n} for n = 1, ..., nmax.
package spectrum

import (
	"math"
	"math/cmplx"
)

// Matrix is a square complex matrix, stored by rows.
type Matrix [][]complex128

func zeros(n int) Matrix {
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]complex128, n)
	}
	return a
}

// Mul returns the product a b.
func Mul(a, b Matrix) Matrix {
	n := len(a)
	c := zeros(n)
	for i := 0; i < n; i++ {
		for k := 0; k < n; k++ {
			if a[i][k] == 0 {
				continue
			}
			for j := 0; j < n; j++ {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Adjoint returns the conjugate transpose of a.
func Adjoint(a Matrix) Matrix {
	n := len(a)
	c := zeros(n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			c[j][i] = cmplx.Conj(a[i][j])
		}
	}
	return c
}

func apply(a Matrix, x []complex128) []complex128 {
	y := make([]complex128, len(a))
	for i, row := range a {
		for j, v := range row {
			y[i] += v * x[j]
		}
	}
	return y
}

func inner(x, y []complex128) complex128 {
	var s complex128
	for i := range x {
		s += cmplx.Conj(x[i]) * y[i]
	}
	return s
}

func length(x []complex128) float64 {
	return math.Sqrt(real(inner(x, x)))
}

func start(n int) []complex128 {
	x := make([]complex128, n)
	for i := range x {
		x[i] = complex(1+0.1*float64(i), 0.05*float64(i))
	}
	return x
}

// topVector runs the power method on the Hermitian matrix h + c I, whose
// eigenvalues are at least 0, and returns a unit vector for the largest one.
func topVector(h Matrix, c float64) []complex128 {
	x := start(len(h))
	r0 := length(x)
	for i := range x {
		x[i] /= complex(r0, 0)
	}
	prev := -1.0
	for it := 0; it < 5000; it++ {
		y := apply(h, x)
		for i := range y {
			y[i] += complex(c, 0) * x[i]
		}
		r := length(y)
		if r == 0 {
			break
		}
		for i := range y {
			y[i] /= complex(r, 0)
		}
		x = y
		if math.Abs(r-prev) <= 1e-15*r {
			break
		}
		prev = r
	}
	return x
}

// Norm returns the largest singular value of a. It first divides a by its
// largest entry modulus m, so that the entries of b* b do not underflow.
func Norm(a Matrix) float64 {
	m := 0.0
	for _, row := range a {
		for _, v := range row {
			m = math.Max(m, cmplx.Abs(v))
		}
	}
	if m == 0 {
		return 0
	}
	b := zeros(len(a))
	for i, row := range a {
		for j, v := range row {
			b[i][j] = v / complex(m, 0)
		}
	}
	x := topVector(Mul(Adjoint(b), b), 0)
	return m * length(apply(b, x))
}

// Inverse returns the inverse of a, and false if a is singular.
func Inverse(a Matrix) (Matrix, bool) {
	n := len(a)
	w := zeros(n)
	inv := zeros(n)
	for i := 0; i < n; i++ {
		copy(w[i], a[i])
		inv[i][i] = 1
	}
	for col := 0; col < n; col++ {
		p := col
		for i := col + 1; i < n; i++ {
			if cmplx.Abs(w[i][col]) > cmplx.Abs(w[p][col]) {
				p = i
			}
		}
		if cmplx.Abs(w[p][col]) < 1e-14 {
			return nil, false
		}
		w[col], w[p] = w[p], w[col]
		inv[col], inv[p] = inv[p], inv[col]
		d := w[col][col]
		for j := 0; j < n; j++ {
			w[col][j] /= d
			inv[col][j] /= d
		}
		for i := 0; i < n; i++ {
			if i == col || w[i][col] == 0 {
				continue
			}
			f := w[i][col]
			for j := 0; j < n; j++ {
				w[i][j] -= f * w[col][j]
				inv[i][j] -= f * inv[col][j]
			}
		}
	}
	return inv, true
}

func shift(a Matrix, z complex128) Matrix {
	n := len(a)
	b := zeros(n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			b[i][j] = -a[i][j]
		}
		b[i][i] += z
	}
	return b
}

// ResolventNorms returns ||(z - A)^{-1}|| for each z in zs.
func ResolventNorms(a Matrix, zs []complex128) []float64 {
	// region resolvent
	r := make([]float64, len(zs))
	for k, z := range zs {
		inv, ok := Inverse(shift(a, z))
		if !ok {
			r[k] = math.Inf(1)
			continue
		}
		r[k] = Norm(inv)
	}
	// endregion
	return r
}

func rotatedHermitian(a Matrix, t float64) Matrix {
	n := len(a)
	h := zeros(n)
	e := cmplx.Exp(complex(0, -t))
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			h[i][j] = (e*a[i][j] + cmplx.Conj(e*a[j][i])) / 2
		}
	}
	return h
}

func frobenius(a Matrix) float64 {
	s := 0.0
	for _, row := range a {
		for _, v := range row {
			s += real(v)*real(v) + imag(v)*imag(v)
		}
	}
	return math.Sqrt(s)
}

// NumericalRange returns m points on the boundary of the numerical range of a.
func NumericalRange(a Matrix, m int) []complex128 {
	// region numerical-range
	p := make([]complex128, m)
	for k := 0; k < m; k++ {
		t := 2 * math.Pi * float64(k) / float64(m)
		h := rotatedHermitian(a, t)
		x := topVector(h, frobenius(h))
		p[k] = inner(x, apply(a, x))
	}
	// endregion
	return p
}

// RadiusEstimates returns ||A^n||^{1/n} for n = 1, ..., nmax.
func RadiusEstimates(a Matrix, nmax int) []float64 {
	// region radius
	e := make([]float64, nmax)
	p := a
	for n := 1; n <= nmax; n++ {
		e[n-1] = math.Pow(Norm(p), 1/float64(n))
		p = Mul(p, a)
	}
	// endregion
	return e
}
