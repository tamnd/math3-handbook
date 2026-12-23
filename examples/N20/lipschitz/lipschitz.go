// Package lipschitz has the programs of N20 Chapter 2: the largest and the
// smallest extension of Lipschitz data, and one step of the extension of
// Kirszbraun as a problem on discs.
package lipschitz

import "math"

// Dist is the Euclidean distance.
func Dist(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += (x[i] - y[i]) * (x[i] - y[i])
	}
	return math.Sqrt(s)
}

// region mcshane

// Constant is the smallest Lipschitz constant of the values f at the points a.
func Constant(a [][]float64, f []float64) float64 {
	c := 0.0
	for i := range a {
		for j := range i {
			c = math.Max(c, math.Abs(f[i]-f[j])/Dist(a[i], a[j]))
		}
	}
	return c
}

// Extend returns the values at x of the largest and of the smallest extension
// with the constant l.
func Extend(a [][]float64, f []float64, l float64, x []float64) (hi, lo float64) {
	hi, lo = math.Inf(1), math.Inf(-1)
	for i := range a {
		d := l * Dist(x, a[i])
		hi = math.Min(hi, f[i]+d)
		lo = math.Max(lo, f[i]-d)
	}
	return hi, lo
}

// endregion

// region ball

// BallStep finds the point p of the plane with the smallest value lambda of
// the largest quotient |p - y[i]| / r[i], for radii r[i] > 0.
func BallStep(y [][]float64, r []float64) (p []float64, lambda float64) {
	size := 0.0
	for i := range y {
		size = math.Max(size, math.Hypot(y[i][0], y[i][1]))
	}
	value := func(p []float64) float64 {
		m := 0.0
		for i := range y {
			m = math.Max(m, Dist(p, y[i])/r[i])
		}
		return m
	}
	best := func(s float64) float64 {
		return shrink(-size, size, func(t float64) float64 { return value([]float64{s, t}) })
	}
	s := shrink(-size, size, func(s float64) float64 { return value([]float64{s, best(s)}) })
	p = []float64{s, best(s)}
	return p, value(p)
}

// shrink finds a minimum of a convex function g on [a, b]. Each round cuts off
// a third of the interval.
func shrink(a, b float64, g func(float64) float64) float64 {
	for range 90 {
		c, d := a+(b-a)/3, b-(b-a)/3
		if g(c) <= g(d) {
			b = d
		} else {
			a = c
		}
	}
	return (a + b) / 2
}

// endregion

// Kirszbraun extends the values y at the points x to the new points z, one
// after the other, with the constant l > 0.
func Kirszbraun(x, y, z [][]float64, l float64) [][]float64 {
	x = append([][]float64{}, x...)
	y = append([][]float64{}, y...)
	n := len(x)
	for _, p := range z {
		r := make([]float64, len(x))
		at := -1
		for i := range x {
			r[i] = l * Dist(p, x[i])
			if r[i] == 0 {
				at = i
			}
		}
		var v []float64
		if at >= 0 {
			v = y[at]
		} else {
			v, _ = BallStep(y, r)
		}
		x, y = append(x, p), append(y, v)
	}
	return y[n:]
}

// VectorConstant is the smallest Lipschitz constant of the values y at the points x.
func VectorConstant(x, y [][]float64) float64 {
	c := 0.0
	for i := range x {
		for j := range i {
			if d := Dist(x[i], x[j]); d > 0 {
				c = math.Max(c, Dist(y[i], y[j])/d)
			}
		}
	}
	return c
}

// CellFactor is the smallest factor t for which the bowl (x, |x|^2/2) over each
// of the k*k cells of the unit square agrees with the linear map at the center
// of the cell up to t. It uses a grid of m*m points in each cell.
func CellFactor(k, m int) float64 {
	t := 1.0
	h := 1 / float64(k)
	for i := range k {
		for j := range k {
			c := [2]float64{(float64(i) + 0.5) * h, (float64(j) + 0.5) * h}
			for a := range m {
				for b := range m {
					p := [2]float64{
						(float64(i) + float64(a)/float64(m-1)) * h,
						(float64(j) + float64(b)/float64(m-1)) * h,
					}
					lo, hi := quotients(p, c)
					t = math.Max(t, math.Max(math.Sqrt(hi), 1/math.Sqrt(lo)))
				}
			}
		}
	}
	return t
}

// quotients returns the extreme values of (|v|^2+(p.v)^2) / (|v|^2+(c.v)^2).
// They are the roots of det(P - s C) = 0 with P = I + pp^T and C = I + cc^T.
func quotients(p, c [2]float64) (lo, hi float64) {
	pp, cc, pc := p[0]*p[0]+p[1]*p[1], c[0]*c[0]+c[1]*c[1], p[0]*c[0]+p[1]*c[1]
	// det(P - s C) = (1+cc) s^2 - (2+pp+cc+pp*cc-pc^2) s + (1+pp)
	a, b, d := 1+cc, 2+pp+cc+pp*cc-pc*pc, 1+pp
	r := math.Sqrt(math.Max(0, b*b-4*a*d))
	return (b - r) / (2 * a), (b + r) / (2 * a)
}

// CountSquares counts the Whitney cubes of side 1 for the complement of 0 in
// the plane.
func CountSquares() int {
	good := func(m, l, s int) bool { // the square s*([m,m+1] x [l,l+1])
		near := func(m int) int {
			if m >= 0 {
				return m
			}
			return -m - 1
		}
		x, y := near(m), near(l)
		return 2*s*s <= s*s*(x*x+y*y)
	}
	half := func(m int) int { return (m+8)/2 - 4 }
	n := 0
	for m := -8; m < 8; m++ {
		for l := -8; l < 8; l++ {
			if good(m, l, 1) && !good(half(m), half(l), 2) {
				n++
			}
		}
	}
	return n
}

// Target is the distance from the circle with the center (1/2, 1/2) and the
// radius 1/4, a function with the constant 1.
func Target(x []float64) float64 {
	return math.Abs(Dist(x, []float64{0.5, 0.5}) - 0.25)
}
