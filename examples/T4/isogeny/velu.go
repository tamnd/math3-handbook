// Package isogeny computes isogenies of elliptic curves y^2 = f(x) with f a
// monic cubic, over Q or F_p with p odd: Velu's formulas for a finite
// subgroup, Miller's algorithm for the Weil pairing, and the graph of
// 2-isogenies over F_p. It is the code of T4, Chapter 9.
package isogeny

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// ErrForm reports a curve that is not of the form y^2 = x^3 + a2 x^2 + a4 x + a6.
var ErrForm = errors.New("isogeny: curve must have a1 = a3 = 0")

// Kernel describes a finite subgroup G of E by the x-coordinates of a set S
// of representatives of (G - {O})/{P, -P}. Two[i] is true when the i-th
// point has order 2. Only x-coordinates enter, so the points of G may lie
// over an extension of the field while G itself is defined over it.
type Kernel[E any] struct {
	X   []E
	Two []bool
}

// OrderTwo is the kernel {O, (e, 0)} for a root e of f.
func OrderTwo[E any](e E) Kernel[E] { return Kernel[E]{X: []E{e}, Two: []bool{true}} }

// OrderThree is the kernel {O, (x0, y0), (x0, -y0)} for a root x0 of the
// division polynomial psi_3.
func OrderThree[E any](x0 E) Kernel[E] { return Kernel[E]{X: []E{x0}, Two: []bool{false}} }

// f returns x^3 + a2 x^2 + a4 x + a6.
func f[E any](c *ellcurve.Curve[E], x E) E {
	F := c.F
	return F.Add(F.Mul(F.Add(F.Mul(F.Add(x, c.A2), x), c.A4), x), c.A6)
}

// terms returns v_Q and u_Q for each representative: g = f'(x_Q),
// v_Q = g for a point of order 2 and 2g otherwise, u_Q = 4 f(x_Q).
func terms[E any](c *ellcurve.Curve[E], k Kernel[E]) (v, u []E) {
	F := c.F
	for i, x := range k.X {
		g := F.Add(F.Add(F.Mul(F.Int(3), F.Mul(x, x)), F.Mul(F.Mul(F.Int(2), c.A2), x)), c.A4)
		if !k.Two[i] {
			g = F.Add(g, g)
		}
		v = append(v, g)
		u = append(u, F.Mul(F.Int(4), f(c, x)))
	}
	return v, u
}

// region velu
// Velu returns the curve E/G: with v = sum v_Q and w = sum (u_Q + x_Q v_Q),
// it is y^2 = x^3 + a2 x^2 + (a4 - 5v) x + (a6 - 4 a2 v - 7w).
func Velu[E any](c *ellcurve.Curve[E], k Kernel[E]) (*ellcurve.Curve[E], error) {
	F := c.F
	if !F.Equal(c.A1, F.Zero()) || !F.Equal(c.A3, F.Zero()) {
		return nil, ErrForm
	}
	vs, us := terms(c, k)
	v, w := F.Zero(), F.Zero()
	for i := range vs {
		v = F.Add(v, vs[i])
		w = F.Add(w, F.Add(us[i], F.Mul(k.X[i], vs[i])))
	}
	A4 := F.Sub(c.A4, F.Mul(F.Int(5), v))
	A6 := F.Sub(F.Sub(c.A6, F.Mul(F.Mul(F.Int(4), c.A2), v)), F.Mul(F.Int(7), w))
	return ellcurve.New(F, F.Zero(), c.A2, F.Zero(), A4, A6), nil
}

// endregion

// Apply returns the image of P: X = x + sum (v_Q/(x - x_Q) + u_Q/(x - x_Q)^2)
// and Y = y dX/dx. The points of G go to O.
func Apply[E any](c, d *ellcurve.Curve[E], k Kernel[E], P ellcurve.Point[E]) (ellcurve.Point[E], error) {
	F := c.F
	if P.Inf {
		return d.O(), nil
	}
	vs, us := terms(c, k)
	X, dX := P.X, F.One()
	for i, xq := range k.X {
		t := F.Sub(P.X, xq)
		if F.Equal(t, F.Zero()) {
			return d.O(), nil
		}
		ti, err := F.Inv(t)
		if err != nil {
			return d.O(), err
		}
		t2 := F.Mul(ti, ti)
		X = F.Add(X, F.Add(F.Mul(vs[i], ti), F.Mul(us[i], t2)))
		dX = F.Sub(dX, F.Add(F.Mul(vs[i], t2), F.Mul(F.Mul(F.Int(2), us[i]), F.Mul(t2, ti))))
	}
	return d.Point(X, F.Mul(P.Y, dX)), nil
}

// Roots returns the roots in F_p of f, and of psi_3 = 3x^4 + 4 a2 x^3 + 6 a4 x^2
// + 12 a6 x + 4 a2 a6 - a4^2, the x-coordinates of the points of order 3.
func Roots[E any](c *ellcurve.Curve[E], ff ellcurve.Finite[E]) (two, three []E) {
	F := c.F
	for _, x := range ff.Elements() {
		if F.Equal(f(c, x), F.Zero()) {
			two = append(two, x)
		}
		x2 := F.Mul(x, x)
		p := F.Mul(F.Int(3), F.Mul(x2, x2))
		p = F.Add(p, F.Mul(F.Mul(F.Int(4), c.A2), F.Mul(x2, x)))
		p = F.Add(p, F.Mul(F.Mul(F.Int(6), c.A4), x2))
		p = F.Add(p, F.Mul(F.Mul(F.Int(12), c.A6), x))
		p = F.Add(p, F.Sub(F.Mul(F.Mul(F.Int(4), c.A2), c.A6), F.Mul(c.A4, c.A4)))
		if F.Equal(p, F.Zero()) {
			three = append(three, x)
		}
	}
	return two, three
}
