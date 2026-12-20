// Package hahnbanach computes with the convex sets and the functionals of N7
// Chapter 4: the gauge of a convex polygon, the interval of one step of the
// extension for a polyhedral sublinear functional, and a line that separates
// two finite sets of the plane (alg:hahn-gauge, alg:hahn-one-step and
// alg:hahn-separate).
//
// Gauge returns p_C(x) for a convex polygon C with 0 inside, given by its
// corners in counterclockwise order. Each edge gives an inequality
// <a_i, x> <= b_i with b_i > 0, and p_C(x) = max_i <a_i, x>/b_i, or 0 if all
// these numbers are negative.
//
// OneStep works with p(x) = max_j <u_j, x> on R^n, the line M = R m, the
// functional f(t m) = t phi on M and a vector x0 outside M. It returns the
// interval [lo, hi] of the values F(x0) for which the extension F of f to
// M + R x0 stays below p.
//
// Separate finds the nearest points of the convex hulls of two finite sets
// P and Q of the plane, and from them a functional f(x) = <z, x> and a level
// c with f > c on P and f < c on Q.
package hahnbanach

import "math"

// Vec is a point of the plane.
type Vec [2]float64

func dot(a, b Vec) float64 { return a[0]*b[0] + a[1]*b[1] }

func sub(a, b Vec) Vec { return Vec{a[0] - b[0], a[1] - b[1]} }

// Gauge returns the Minkowski functional of the convex polygon with the given
// corners, listed counterclockwise around a point 0 inside it.
func Gauge(corners []Vec, x Vec) float64 {
	// region gauge
	g := 0.0
	n := len(corners)
	for i := range corners {
		v, w := corners[i], corners[(i+1)%n]
		a := Vec{w[1] - v[1], v[0] - w[0]} // the outer normal of the edge
		b := dot(a, v)                     // b > 0 since 0 is inside
		g = math.Max(g, dot(a, x)/b)
	}
	return g
	// endregion
}

// infMax returns the infimum over t of max_j (a_j t + b_j). It is finite when
// some a_j >= 0 and some a_j <= 0, and +Inf is never returned in that case.
func infMax(a, b []float64) float64 {
	// region infmax
	best := math.Inf(-1)
	for j := range a {
		if a[j] == 0 {
			best = math.Max(best, b[j])
		}
		for k := range a {
			if a[j] > 0 && a[k] < 0 {
				// the value where the rising piece j meets the falling piece k
				best = math.Max(best, (a[j]*b[k]-a[k]*b[j])/(a[j]-a[k]))
			}
		}
	}
	return best
	// endregion
}

// OneStep returns the interval of the allowed values F(x0) when f(t m) = t phi
// is extended from R m to R m + R x0 below p(x) = max_j <u_j, x>.
func OneStep(u [][]float64, m, x0 []float64, phi float64) (lo, hi float64) {
	// region onestep
	a := make([]float64, len(u))
	b := make([]float64, len(u))
	nb := make([]float64, len(u))
	for j, uj := range u {
		var um, ux float64
		for i := range uj {
			um += uj[i] * m[i]
			ux += uj[i] * x0[i]
		}
		a[j], b[j], nb[j] = um-phi, ux, -ux
	}
	hi = infMax(a, b)   // inf over t of p(t m + x0) - t phi
	lo = -infMax(a, nb) // sup over t of t phi - p(t m - x0)
	return lo, hi
	// endregion
}

// nearestOnSegment returns the point of the segment [s, t] nearest to 0.
func nearestOnSegment(s, t Vec) Vec {
	d := sub(t, s)
	dd := dot(d, d)
	if dd == 0 {
		return s
	}
	lam := math.Min(1, math.Max(0, -dot(s, d)/dd))
	return Vec{s[0] + lam*d[0], s[1] + lam*d[1]}
}

// Separate returns z, c with <z, p> > c for p in P and <z, q> < c for q in Q,
// and ok = false when the convex hulls of P and Q meet. It panics if P or Q
// is empty.
func Separate(p, q []Vec) (z Vec, c float64, ok bool) {
	// region separate
	var diff []Vec
	for _, pi := range p {
		for _, qj := range q {
			diff = append(diff, sub(pi, qj))
		}
	}
	z = diff[0]
	for _, s := range diff {
		for _, t := range diff {
			if w := nearestOnSegment(s, t); dot(w, w) < dot(z, z) {
				z = w
			}
		}
	}
	zz := dot(z, z)
	for _, s := range diff {
		if dot(z, s) < zz*(1-1e-12) {
			return z, 0, false // z is not the nearest point: 0 is in the hull
		}
	}
	if zz == 0 {
		return z, 0, false
	}
	minP, maxQ := math.Inf(1), math.Inf(-1)
	for _, pi := range p {
		minP = math.Min(minP, dot(z, pi))
	}
	for _, qj := range q {
		maxQ = math.Max(maxQ, dot(z, qj))
	}
	return z, (minP + maxQ) / 2, true
	// endregion
}
