// Package moment computes moment maps of linear actions, the pairing of
// Hermitian matrices with the Lie algebra u(n), random unitary matrices and
// the diagonals of Hermitian matrices with a given spectrum.
package moment

import (
	"math"
	"math/cmplx"
	"math/rand"
	"sort"
)

// Matrix is a complex matrix, given by its rows.
type Matrix [][]complex128

// New returns the zero matrix with n rows and k columns.
func New(n, k int) Matrix {
	m := make(Matrix, n)
	for i := range m {
		m[i] = make([]complex128, k)
	}
	return m
}

// Mul returns the product ab.
func Mul(a, b Matrix) Matrix {
	m := New(len(a), len(b[0]))
	for i := range m {
		for j := range m[i] {
			for k := range b {
				m[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return m
}

// Adjoint returns the conjugate transpose of a.
func Adjoint(a Matrix) Matrix {
	m := New(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			m[j][i] = cmplx.Conj(a[i][j])
		}
	}
	return m
}

// Combine returns sa + tb.
func Combine(s complex128, a Matrix, t complex128, b Matrix) Matrix {
	m := New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			m[i][j] = s*a[i][j] + t*b[i][j]
		}
	}
	return m
}

// Bracket returns ab - ba.
func Bracket(a, b Matrix) Matrix { return Combine(1, Mul(a, b), -1, Mul(b, a)) }

// Omega is the form sum dq_j ^ dp_j on complex matrices, summed over all
// entries z = q + ip.
func Omega(v, w Matrix) float64 {
	s := 0.0
	for i := range v {
		for j := range v[i] {
			s += imag(cmplx.Conj(v[i][j]) * w[i][j])
		}
	}
	return s
}

// Pair is the pairing (i/2) tr(A xi) of a Hermitian and an anti-Hermitian
// matrix.
func Pair(a, xi Matrix) float64 {
	m, s := Mul(a, xi), complex128(0)
	for i := range m {
		s += m[i][i]
	}
	return real(complex(0, 0.5) * s)
}

// Gaussian returns a matrix whose entries have independent normal real and
// imaginary parts.
func Gaussian(r *rand.Rand, n, k int) Matrix {
	m := New(n, k)
	for i := range m {
		for j := range m[i] {
			m[i][j] = complex(r.NormFloat64(), r.NormFloat64())
		}
	}
	return m
}

// RandomUnitary applies the method of Gram and Schmidt to the rows of a
// Gaussian matrix.
func RandomUnitary(r *rand.Rand, n int) Matrix {
	u := Gaussian(r, n, n)
	for i := range u {
		for pass := 0; pass < 2; pass++ {
			for k := 0; k < i; k++ {
				c := complex128(0)
				for j := range u[i] {
					c += u[i][j] * cmplx.Conj(u[k][j])
				}
				for j := range u[i] {
					u[i][j] -= c * u[k][j]
				}
			}
		}
		s := 0.0
		for _, z := range u[i] {
			s += real(z)*real(z) + imag(z)*imag(z)
		}
		for j := range u[i] {
			u[i][j] /= complex(math.Sqrt(s), 0)
		}
	}
	return u
}

// region diagonal

// Diagonal returns the diagonal of u diag(spec) u* for a unitary matrix u.
func Diagonal(u [][]complex128, spec []float64) []float64 {
	d := make([]float64, len(u))
	for j, row := range u {
		for k, z := range row {
			d[j] += (real(z)*real(z) + imag(z)*imag(z)) * spec[k]
		}
	}
	return d
}

// endregion

// Hull returns the corners of the convex hull of points in the plane, in the
// positive order.
func Hull(ps [][2]float64) [][2]float64 {
	p := append([][2]float64{}, ps...)
	sort.Slice(p, func(i, j int) bool {
		return p[i][0] < p[j][0] || p[i][0] == p[j][0] && p[i][1] < p[j][1]
	})
	half := func(at func(int) [2]float64) [][2]float64 {
		var h [][2]float64
		for i := range p {
			c := at(i)
			for len(h) > 1 && turn(h[len(h)-2], h[len(h)-1], c) <= 0 {
				h = h[:len(h)-1]
			}
			h = append(h, c)
		}
		return h[:len(h)-1]
	}
	low := half(func(i int) [2]float64 { return p[i] })
	up := half(func(i int) [2]float64 { return p[len(p)-1-i] })
	return append(low, up...)
}

func turn(a, b, c [2]float64) float64 {
	return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
}

// Area returns the area of a polygon with corners in the positive order.
func Area(h [][2]float64) float64 {
	s := 0.0
	for i := range h {
		j := (i + 1) % len(h)
		s += h[i][0]*h[j][1] - h[i][1]*h[j][0]
	}
	return s / 2
}

// Cloud returns the first two diagonal entries of n random matrices with the
// given spectrum of three eigenvalues.
func Cloud(r *rand.Rand, spec []float64, n int) [][2]float64 {
	ps := make([][2]float64, n)
	for i := range ps {
		d := Diagonal(RandomUnitary(r, 3), spec)
		ps[i] = [2]float64{d[0], d[1]}
	}
	return ps
}
