// Package minimal builds minimal surfaces from Weierstrass data with polynomials (G3 Chapter 11,
// alg:msf-weierstrass), solves the minimal surface equation for a graph over a square by relaxation
// (alg:msf-relax), and solves the problem of the catenoid between two rings (alg:msf-catenoid). The function
// MeanCurvature measures H of a patch by central differences, for the tests.
package minimal

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/G3/surface"
)

// Vec is a vector of R^3, the type of package surface.
type Vec = surface.Vec

// Poly is a polynomial with complex coefficients; p[k] is the coefficient of z^k.
type Poly []complex128

// Eval returns p(z) by Horner's rule.
func (p Poly) Eval(z complex128) complex128 {
	var s complex128
	for k := len(p) - 1; k >= 0; k-- {
		s = s*z + p[k]
	}
	return s
}

// Mul returns the product p q.
func (p Poly) Mul(q Poly) Poly {
	if len(p) == 0 || len(q) == 0 {
		return Poly{}
	}
	r := make(Poly, len(p)+len(q)-1)
	for i, a := range p {
		for j, b := range q {
			r[i+j] += a * b
		}
	}
	return r
}

// Add returns a p + b q.
func Add(a complex128, p Poly, b complex128, q Poly) Poly {
	r := make(Poly, max(len(p), len(q)))
	for k := range p {
		r[k] += a * p[k]
	}
	for k := range q {
		r[k] += b * q[k]
	}
	return r
}

// region weierstrass

// Weierstrass returns the antiderivatives Phi_1, Phi_2, Phi_3 with Phi_k(0) = 0 of
// phi_1 = f(1 - g^2)/2, phi_2 = i f(1 + g^2)/2 and phi_3 = f g, for polynomial data f and g.
func Weierstrass(f, g Poly) [3]Poly {
	one := Poly{1}
	g2 := g.Mul(g)
	phi := [3]Poly{
		f.Mul(Add(0.5, one, -0.5, g2)),
		f.Mul(Add(0.5i, one, 0.5i, g2)),
		f.Mul(g),
	}
	var out [3]Poly
	for k, p := range phi {
		q := make(Poly, len(p)+1)
		for j, c := range p {
			q[j+1] = c / complex(float64(j+1), 0)
		}
		out[k] = q
	}
	return out
}

// Patch returns the surface x(u, v) = Re(e^{it} Phi(u + iv)) of the associate family of the data with the
// antiderivatives Phi. The value t = 0 gives the surface of the data.
func Patch(phi [3]Poly, t float64) surface.Patch {
	rot := cmplx.Exp(complex(0, t))
	return func(u, v float64) Vec {
		z := complex(u, v)
		var x Vec
		for k := range phi {
			x[k] = real(rot * phi[k].Eval(z))
		}
		return x
	}
}

// endregion

// MeanCurvature returns H at (u, v) from the formula H = (eG - 2fF + gE)/(2(EG - F^2)), with the first and
// second derivatives of x by central differences with the step h, and N = x_u x x_v / |x_u x x_v|.
func MeanCurvature(x surface.Patch, u, v, h float64) float64 {
	xu, xv := surface.Partials(x, u, v, h)
	c := x(u, v)
	xuu := x(u+h, v).Add(x(u-h, v)).Sub(c.Scale(2)).Scale(1 / (h * h))
	xvv := x(u, v+h).Add(x(u, v-h)).Sub(c.Scale(2)).Scale(1 / (h * h))
	xuv := x(u+h, v+h).Sub(x(u+h, v-h)).Sub(x(u-h, v+h)).Add(x(u-h, v-h)).Scale(1 / (4 * h * h))
	n := xu.Cross(xv)
	n = n.Scale(1 / n.Norm())
	E, F, G := xu.Dot(xu), xu.Dot(xv), xv.Dot(xv)
	e, f, g := n.Dot(xuu), n.Dot(xuv), n.Dot(xvv)
	return (e*G - 2*f*F + g*E) / (2 * (E*G - F*F))
}

// region relax

// Relax solves the minimal surface equation (1 + h_y^2) h_xx - 2 h_x h_y h_xy + (1 + h_x^2) h_yy = 0 on the
// grid of (n+1) x (n+1) points (x0 + i d, y0 + j d) of a square of side n d. The grid h holds the boundary
// values on its edges and a first guess inside. Each sweep visits the inner points in order and sets h[i][j]
// to the value that solves the equation of central differences at that point, with h_x, h_y and h_xy taken
// from the neighbours. Relax runs the given number of sweeps and returns, after each sweep, the largest
// change of a value in that sweep.
func Relax(h [][]float64, d float64, sweeps int) []float64 {
	n := len(h) - 1
	changes := make([]float64, 0, sweeps)
	for s := 0; s < sweeps; s++ {
		worst := 0.0
		for i := 1; i < n; i++ {
			for j := 1; j < n; j++ {
				p := (h[i+1][j] - h[i-1][j]) / (2 * d)
				q := (h[i][j+1] - h[i][j-1]) / (2 * d)
				pq := (h[i+1][j+1] - h[i+1][j-1] - h[i-1][j+1] + h[i-1][j-1]) / 4
				a, c := 1+q*q, 1+p*p
				next := (a*(h[i+1][j]+h[i-1][j]) + c*(h[i][j+1]+h[i][j-1]) - 2*p*q*pq) / (2 * (a + c))
				worst = math.Max(worst, math.Abs(next-h[i][j]))
				h[i][j] = next
			}
		}
		changes = append(changes, worst)
	}
	return changes
}

// endregion

// region catenoid

// Critical returns the root t* of t tanh t = 1 and the largest half distance c* = t*/cosh t* of two rings of
// radius 1 that a catenoid can join, by bisection.
func Critical() (t, c float64) {
	lo, hi := 0.5, 2.0
	for k := 0; k < 100; k++ {
		m := (lo + hi) / 2
		if m*math.Tanh(m) < 1 {
			lo = m
		} else {
			hi = m
		}
	}
	t = (lo + hi) / 2
	return t, t / math.Cosh(t)
}

// Catenoids returns the parameters a1 > a2 of the two catenoids r = a cosh(z/a) through the rings r = 1 at
// z = -c and z = c. It solves t/cosh t = c for t = c/a on each side of t*, by bisection. The result ok is
// false when c > c*, and then no catenoid joins the rings.
func Catenoids(c float64) (a1, a2 float64, ok bool) {
	ts, cs := Critical()
	if c <= 0 || c > cs {
		return 0, 0, false
	}
	root := func(lo, hi float64, up bool) float64 {
		for k := 0; k < 200; k++ {
			m := (lo + hi) / 2
			if (m/math.Cosh(m) < c) == up {
				lo = m
			} else {
				hi = m
			}
		}
		return (lo + hi) / 2
	}
	t1 := root(0, ts, true)
	t2 := root(ts, 50, false)
	return c / t1, c / t2, true
}

// CatenoidArea returns the area pi a (2c + a sinh(2c/a)) of the catenoid r = a cosh(z/a) for -c <= z <= c.
func CatenoidArea(a, c float64) float64 {
	return math.Pi * a * (2*c + a*math.Sinh(2*c/a))
}

// endregion
