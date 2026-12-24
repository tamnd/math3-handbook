// Package immersions holds the programs of G9 Differential Topology,
// Chapter 11: corrugated curves, turning numbers, an explicit eversion of the
// sphere, and a test that proves with intervals that no map of a family of
// closed surfaces has a crease.
package immersions

import "math"

// Interval is the closed interval from Lo to Hi. Each operation rounds the
// lower end down and the upper end up, as in the package of Chapter 2. The
// rounding here is a little coarser and much faster.
type Interval struct{ Lo, Hi float64 }

// down gives a number that is at least one step of float64 below x: a step is
// at most 2^-52 |x| or, near 0, at most 2^-1022. For an infinite x it can give
// NaN, and then no test succeeds.
func down(x float64) float64 { return x - (math.Abs(x)*0x1p-52 + 0x1p-1022) }

// up gives a number that is at least one step of float64 above x.
func up(x float64) float64 { return x + (math.Abs(x)*0x1p-52 + 0x1p-1022) }

func point(x float64) Interval { return Interval{x, x} }

func (a Interval) Add(b Interval) Interval { return Interval{down(a.Lo + b.Lo), up(a.Hi + b.Hi)} }
func (a Interval) Sub(b Interval) Interval { return Interval{down(a.Lo - b.Hi), up(a.Hi - b.Lo)} }
func (a Interval) Neg() Interval           { return Interval{-a.Hi, -a.Lo} }

func (a Interval) Mul(b Interval) Interval {
	p, q, r, s := a.Lo*b.Lo, a.Lo*b.Hi, a.Hi*b.Lo, a.Hi*b.Hi
	return Interval{down(min(p, q, r, s)), up(max(p, q, r, s))}
}

// Sq contains x*x for x in a. It is often smaller than a.Mul(a), which allows
// two different numbers of a.
func (a Interval) Sq() Interval {
	p, q := a.Lo*a.Lo, a.Hi*a.Hi
	if a.Lo <= 0 && a.Hi >= 0 {
		return Interval{0, up(max(p, q))}
	}
	return Interval{down(min(p, q)), up(max(p, q))}
}

// Scale multiplies by the number x.
func (a Interval) Scale(x float64) Interval {
	p, q := a.Lo*x, a.Hi*x
	return Interval{down(min(p, q)), up(max(p, q))}
}

// inverse contains 1/x for x in a, where a.Lo > 0.
func inverse(a Interval) Interval { return Interval{Lo: down(1 / a.Hi), Hi: up(1 / a.Lo)} }

// root contains the square roots of the numbers of a, where a.Lo > 0.
func root(a Interval) Interval {
	return Interval{Lo: down(math.Sqrt(a.Lo)), Hi: up(math.Sqrt(a.Hi))}
}

// Jet encloses, on a box, a function of u, v and t with some of its partial
// derivatives. The entries are f, f_u, f_v, f_t, f_uu, f_uv, f_vv, f_ut, f_vt.
type Jet [9]Interval

// second[k] names the two first derivatives behind the entry k+4 of a Jet.
var second = [5][2]int{{1, 1}, {1, 2}, {2, 2}, {1, 3}, {2, 3}}

// Num is the constant function x.
func Num(x float64) Jet { return Jet{point(x)} }

// Var is the coordinate i (1 for u, 2 for v, 3 for t) on the interval a.
func Var(i int, a Interval) Jet {
	j := Jet{a}
	j[i] = point(1)
	return j
}

func (a Jet) Add(b Jet) Jet {
	for i := range a {
		a[i] = a[i].Add(b[i])
	}
	return a
}

func (a Jet) Sub(b Jet) Jet {
	for i := range a {
		a[i] = a[i].Sub(b[i])
	}
	return a
}

func (a Jet) Mul(b Jet) Jet {
	c := Jet{a[0].Mul(b[0])}
	for i := 1; i <= 3; i++ {
		c[i] = a[i].Mul(b[0]).Add(a[0].Mul(b[i]))
	}
	for k, ij := range second {
		i, j := ij[0], ij[1]
		c[k+4] = a[k+4].Mul(b[0]).Add(a[0].Mul(b[k+4])).
			Add(a[i].Mul(b[j])).Add(a[j].Mul(b[i]))
	}
	return c
}

// Sq is the square of a.
func (a Jet) Sq() Jet {
	c := Jet{a[0].Sq()}
	for i := 1; i <= 3; i++ {
		c[i] = a[0].Mul(a[i]).Scale(2)
	}
	for k, ij := range second {
		p := a[ij[0]].Mul(a[ij[1]])
		if ij[0] == ij[1] {
			p = a[ij[0]].Sq()
		}
		c[k+4] = a[0].Mul(a[k+4]).Add(p).Scale(2)
	}
	return c
}

// Scale multiplies by the number x.
func (a Jet) Scale(x float64) Jet {
	for i := range a {
		a[i] = a[i].Scale(x)
	}
	return a
}

// chain is the chain rule for g(a), from enclosures of g, g' and g".
func (a Jet) chain(g, g1, g2 Interval) Jet {
	c := Jet{g}
	for i := 1; i <= 3; i++ {
		c[i] = g1.Mul(a[i])
	}
	for k, ij := range second {
		p := a[ij[0]].Mul(a[ij[1]])
		if ij[0] == ij[1] {
			p = a[ij[0]].Sq()
		}
		c[k+4] = g1.Mul(a[k+4]).Add(g2.Mul(p))
	}
	return c
}

// ok reports whether all numbers of a[0] are positive, and Inv and Sqrt may
// be used. Otherwise they give intervals without bounds.
func (a Jet) ok() bool { return a[0].Lo > 0 && !math.IsInf(a[0].Hi, 1) }

func everything() Jet {
	var c Jet
	for i := range c {
		c[i] = Interval{Lo: math.Inf(-1), Hi: math.Inf(1)}
	}
	return c
}

// Inv is 1/a for a positive function a.
func (a Jet) Inv() Jet {
	if !a.ok() {
		return everything()
	}
	r := inverse(a[0])
	r2 := r.Mul(r)
	return a.chain(r, r2.Neg(), r2.Mul(r).Scale(2))
}

// Sqrt is the square root of a positive function a.
func (a Jet) Sqrt() Jet {
	if !a.ok() {
		return everything()
	}
	r := root(a[0])
	g1 := inverse(r).Scale(0.5)
	return a.chain(r, g1, g1.Mul(inverse(a[0])).Scale(-0.5))
}

// Const is the constant function x.
func (a Jet) Const(x float64) Jet { return Num(x) }
