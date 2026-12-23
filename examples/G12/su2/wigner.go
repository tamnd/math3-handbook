// Package su2 computes matrices of the irreducible representations of SU(2)
// and the coefficients that split a tensor product of two of them.
package su2

import (
	"math"
	"math/cmplx"
)

// Element is the matrix with the rows (A, B) and (-conj B, conj A),
// where |A|^2 + |B|^2 = 1.
type Element struct{ A, B complex128 }

// Mul returns the product gh.
func (g Element) Mul(h Element) Element {
	return Element{
		g.A*h.A - g.B*cmplx.Conj(h.B),
		g.A*h.B + g.B*cmplx.Conj(h.A),
	}
}

// TurnY returns the element that goes to the turn by beta about the y-axis.
func TurnY(beta float64) Element {
	s, c := math.Sincos(beta / 2)
	return Element{complex(c, 0), complex(-s, 0)}
}

// TurnZ returns the element that goes to the turn by theta about the z-axis.
func TurnZ(theta float64) Element {
	return Element{cmplx.Rect(1, theta/2), 0}
}

func root(n int) complex128 { return complex(math.Sqrt(float64(n)), 0) }

// Wigner returns the matrix of g on V_m.
//
// region wigner
func Wigner(m int, g Element) [][]complex128 {
	a, b := g.A, g.B
	d := [][]complex128{{1}}
	for n := 1; n <= m; n++ {
		e := make([][]complex128, n+1)
		for j := range e {
			e[j] = make([]complex128, n+1)
		}
		for j, row := range d {
			for k, x := range row {
				x /= complex(float64(n), 0)
				p, q := root(n-j), root(j+1)
				u, v := root(n-k), root(k+1)
				e[j][k] += p * u * a * x
				e[j][k+1] += p * v * b * x
				e[j+1][k] -= q * u * cmplx.Conj(b) * x
				e[j+1][k+1] += q * v * cmplx.Conj(a) * x
			}
		}
		d = e
	}
	return d
}

// endregion

// WignerSum computes the same matrix for the turn by beta about the y-axis
// from the finite sum. It loses digits for large m.
func WignerSum(m int, beta float64) [][]float64 {
	lf := func(n int) float64 { x, _ := math.Lgamma(float64(n + 1)); return x }
	s, c := math.Sincos(beta / 2)
	d := make([][]float64, m+1)
	for j := range d {
		d[j] = make([]float64, m+1)
		for k := range d[j] {
			top := (lf(m-j) + lf(j) + lf(m-k) + lf(k)) / 2
			for i := max(0, j-k); i <= min(j, m-k); i++ {
				x := math.Exp(top - lf(m-k-i) - lf(i) - lf(j-i) - lf(k-j+i))
				x *= math.Pow(c, float64(m-k+j-2*i)) * math.Pow(s, float64(k-j+2*i))
				if (k-j+i)%2 != 0 {
					x = -x
				}
				d[j][k] += x
			}
		}
	}
	return d
}

// Legendre returns the value at x of the Legendre polynomial of degree l.
func Legendre(l int, x float64) float64 {
	p, q := 1.0, 0.0
	for n := 0; n < l; n++ {
		p, q = (float64(2*n+1)*x*p-float64(n)*q)/float64(n+1), p
	}
	return p
}
