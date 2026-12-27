// Package levi finds Levi forms of polynomials in z, w and their conjugates
// with exact derivatives. It also has the circle means of a function and the
// discs that leave a tube domain.
// It belongs to N15, Chapter 4.
package levi

import (
	"math"
	"math/cmplx"
)

// The numbers of the four variables of a polynomial.
const (
	Z = iota
	ZBar
	W
	WBar
)

// Term is the monomial C z^E[Z] conj(z)^E[ZBar] w^E[W] conj(w)^E[WBar].
type Term struct {
	C float64
	E [4]int
}

// Poly is a sum of monomials.
type Poly []Term

// Eval gives the value of p at the point (z, w).
func (p Poly) Eval(z, w complex128) complex128 {
	x := [4]complex128{z, cmplx.Conj(z), w, cmplx.Conj(w)}
	var sum complex128
	for _, m := range p {
		y := complex(m.C, 0)
		for k, e := range m.E {
			for ; e > 0; e-- {
				y *= x[k]
			}
		}
		sum += y
	}
	return sum
}

// D gives the derivative of p in the variable number k.
func (p Poly) D(k int) Poly {
	var q Poly
	for _, m := range p {
		if m.E[k] > 0 {
			m.C *= float64(m.E[k])
			m.E[k]--
			q = append(q, m)
		}
	}
	return q
}

// region form
// Form gives the Levi form of v at the point (z, w) for the vector (s, t).
func Form(v Poly, z, w, s, t complex128) float64 {
	a := v.D(Z).D(ZBar).Eval(z, w)
	b := v.D(Z).D(WBar).Eval(z, w)
	d := v.D(W).D(WBar).Eval(z, w)
	mixed := 2 * real(b*s*cmplx.Conj(t))
	return real(a)*abs2(s) + mixed + real(d)*abs2(t)
}

// endregion

func abs2(z complex128) float64 { return real(z)*real(z) + imag(z)*imag(z) }

// Tangent gives a unit complex tangent vector of the boundary rho = 0 at the
// point (z, w). The first derivatives of rho must not both be 0 there.
func Tangent(rho Poly, z, w complex128) (s, t complex128) {
	s, t = -rho.D(W).Eval(z, w), rho.D(Z).Eval(z, w)
	n := complex(math.Sqrt(abs2(s)+abs2(t)), 0)
	return s / n, t / n
}

// Quartic gives the defining function |z|^4 + |w|^4 + a |zw|^2 - 1.
func Quartic(a float64) Poly {
	return Poly{
		{1, [4]int{2, 2, 0, 0}},
		{1, [4]int{0, 0, 2, 2}},
		{a, [4]int{1, 1, 1, 1}},
		{-1, [4]int{}},
	}
}

// TangentMin gives the least value of the Levi form of Quartic(a) at unit
// complex tangent vectors, over n+1 boundary points with z, w >= 0, and the
// last point (z, w) at which this value occurs.
func TangentMin(a float64, n int) (least, z, w float64) {
	rho := Quartic(a)
	least = math.Inf(1)
	for i := 0; i <= n; i++ {
		x := float64(i) / float64(n)
		// The ray through (x, 1-x) meets the boundary at this scale.
		y := 1 - x
		r := math.Pow(x*x*x*x+y*y*y*y+a*x*x*y*y, -0.25)
		p, q := complex(r*x, 0), complex(r*y, 0)
		s, t := Tangent(rho, p, q)
		if v := Form(rho, p, q, s, t); v <= least {
			least, z, w = v, r*x, r*y
		}
	}
	return least, z, w
}

// CircleMean gives the mean of f at n points of the circle with center a and
// radius r. The points are the middles of n equal arcs.
func CircleMean(f func(complex128) float64, a complex128, r float64, n int) float64 {
	sum := 0.0
	for i := 0; i < n; i++ {
		sum += f(a + cmplx.Rect(r, 2*math.Pi*(float64(i)+0.5)/float64(n)))
	}
	return sum / float64(n)
}

// TubeDisc gives the point zeta of the disc number t in C^2. The boundary
// circles for 0 <= t <= 1 lie in the tube over the annulus 1 < |x| < 2.
func TubeDisc(t float64, zeta complex128) (z, w complex128) {
	c := complex(t, 0) * zeta
	return complex(1.5-t*t, 0) - c*c, 1.5 * c
}
