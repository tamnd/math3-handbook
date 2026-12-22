// Package continuation follows the roots of a plane curve and counts its
// points, the algorithms of G6 Chapter 1. Continue takes a polynomial
// F(x, y), a path x(t) and a simple root y0 of F(x(0), y), and follows the
// root along the path by a predictor step and Newton's method, with step
// halving when one step and two half steps disagree (alg:rsurf-continue).
// Points lists the points of a projective plane curve over the field F_p, and
// Singular lists those where the three partial derivatives also vanish
// (alg:rsurf-singular).
package continuation

import (
	"errors"
	"math"
	"math/cmplx"
)

// Term is the monomial C x^I y^J.
type Term struct {
	C    complex128
	I, J int
}

// Poly is a polynomial in x and y, the sum of its terms.
type Poly []Term

func pow(z complex128, n int) complex128 {
	r := complex(1, 0)
	for ; n > 0; n-- {
		r *= z
	}
	return r
}

// Eval returns F(x, y).
func (f Poly) Eval(x, y complex128) complex128 {
	var s complex128
	for _, t := range f {
		s += t.C * pow(x, t.I) * pow(y, t.J)
	}
	return s
}

// Dx returns the partial derivative of F in x.
func (f Poly) Dx() Poly {
	var d Poly
	for _, t := range f {
		if t.I > 0 {
			d = append(d, Term{t.C * complex(float64(t.I), 0), t.I - 1, t.J})
		}
	}
	return d
}

// Dy returns the partial derivative of F in y.
func (f Poly) Dy() Poly {
	var d Poly
	for _, t := range f {
		if t.J > 0 {
			d = append(d, Term{t.C * complex(float64(t.J), 0), t.I, t.J - 1})
		}
	}
	return d
}

// Path is a path x(t) in the plane for 0 <= t <= 1.
type Path func(t float64) complex128

// Circle returns the path that starts at c + r e^{i a} and turns n times
// counterclockwise about c on the circle of radius r.
func Circle(c complex128, r, a float64, n int) Path {
	return func(t float64) complex128 {
		return c + complex(r, 0)*cmplx.Exp(complex(0, a+2*math.Pi*float64(n)*t))
	}
}

// ErrStep reports that the step fell below the smallest allowed size, which
// happens when the path passes too close to a point where F_y = 0.
var ErrStep = errors.New("continuation: step too small, path too close to a branch point")

// step goes from the root y over x(t) to a root over x(s): a predictor along
// the tangent, then at most 20 Newton steps until |F| < tau.
func step(f, fx, fy Poly, x Path, t, s float64, y complex128, tau float64) (complex128, bool) {
	xt, xs := x(t), x(s)
	d := fy.Eval(xt, y)
	if d == 0 {
		return y, false
	}
	Y := y - fx.Eval(xt, y)/d*(xs-xt)
	for k := 0; ; k++ {
		v := f.Eval(xs, Y)
		if cmplx.Abs(v) < tau {
			return Y, true
		}
		if k == 20 {
			return Y, false
		}
		d = fy.Eval(xs, Y)
		if d == 0 {
			return Y, false
		}
		Y -= v / d
	}
}

// Continue follows the root y0 of F(x(0), y) along the path x and returns the
// root over x(1) that it reaches (alg:rsurf-continue). The first step is h and
// the tolerance is tau. It needs F_y(x(0), y0) != 0, and it returns ErrStep if
// the step must shrink below 1e-9.
func Continue(f Poly, x Path, y0 complex128, h, tau float64) (complex128, error) {
	fx, fy := f.Dx(), f.Dy()
	if fy.Eval(x(0), y0) == 0 || cmplx.Abs(f.Eval(x(0), y0)) >= tau {
		return y0, errors.New("continuation: y0 is not a simple root over x(0)")
	}
	h0, t, y := h, 0.0, y0
	for t < 1 {
		s := math.Min(t+h, 1)
		y1, ok1 := step(f, fx, fy, x, t, s, y, tau)
		m := (t + s) / 2
		ym, ok2 := step(f, fx, fy, x, t, m, y, tau)
		var y2 complex128
		ok3 := false
		if ok2 {
			y2, ok3 = step(f, fx, fy, x, m, s, ym, tau)
		}
		if !ok1 || !ok2 || !ok3 || cmplx.Abs(y1-y2) > math.Sqrt(tau) {
			h /= 2
			if h < 1e-9 {
				return y, ErrStep
			}
			continue
		}
		t, y = s, y2
		if h < h0 {
			h *= 2
		}
	}
	return y, nil
}

// HTerm is the monomial C x^I y^J z^K with an integer coefficient.
type HTerm struct {
	C       int64
	I, J, K int
}

// HPoly is a homogeneous polynomial in x, y and z, the sum of its terms.
type HPoly []HTerm

// Point is a point (x : y : z) of the projective plane over F_p.
type Point [3]int64

func mod(a, p int64) int64 {
	a %= p
	if a < 0 {
		a += p
	}
	return a
}

func powmod(a int64, n int, p int64) int64 {
	r := int64(1) % p
	for ; n > 0; n-- {
		r = r * a % p
	}
	return r
}

// evalmod returns F(x, y, z) modulo p.
func (f HPoly) evalmod(q Point, p int64) int64 {
	var s int64
	for _, t := range f {
		v := mod(t.C, p) * powmod(q[0], t.I, p) % p
		v = v * powmod(q[1], t.J, p) % p
		v = v * powmod(q[2], t.K, p) % p
		s = (s + v) % p
	}
	return s
}

// partial returns the partial derivative of F in the variable v, 0, 1 or 2.
func (f HPoly) partial(v int) HPoly {
	var d HPoly
	for _, t := range f {
		e := [3]int{t.I, t.J, t.K}
		if e[v] == 0 {
			continue
		}
		c := t.C * int64(e[v])
		e[v]--
		d = append(d, HTerm{c, e[0], e[1], e[2]})
	}
	return d
}

// plane lists the points of P^2(F_p) once each, as (a : b : 1), (a : 1 : 0)
// and (1 : 0 : 0).
func plane(p int64) []Point {
	var ps []Point
	for a := int64(0); a < p; a++ {
		for b := int64(0); b < p; b++ {
			ps = append(ps, Point{a, b, 1})
		}
	}
	for a := int64(0); a < p; a++ {
		ps = append(ps, Point{a, 1, 0})
	}
	return append(ps, Point{1, 0, 0})
}

// Points returns the points of the curve F = 0 over F_p, for a prime p.
func Points(f HPoly, p int64) []Point {
	var ps []Point
	for _, q := range plane(p) {
		if f.evalmod(q, p) == 0 {
			ps = append(ps, q)
		}
	}
	return ps
}

// Singular returns the points of the curve F = 0 over F_p where F_x, F_y and
// F_z also vanish (alg:rsurf-singular).
func Singular(f HPoly, p int64) []Point {
	d := [3]HPoly{f.partial(0), f.partial(1), f.partial(2)}
	var ps []Point
	for _, q := range Points(f, p) {
		if d[0].evalmod(q, p) == 0 && d[1].evalmod(q, p) == 0 && d[2].evalmod(q, p) == 0 {
			ps = append(ps, q)
		}
	}
	return ps
}

// Same reports whether two nonzero vectors give the same point of P^2(F_p),
// that is, whether all their 2 x 2 minors vanish modulo p.
func Same(a, b Point, p int64) bool {
	for i := 0; i < 3; i++ {
		for j := i + 1; j < 3; j++ {
			if mod(a[i]*b[j]-a[j]*b[i], p) != 0 {
				return false
			}
		}
	}
	return true
}
