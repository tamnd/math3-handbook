// Package hadamard computes in the hyperbolic plane, the first Hadamard manifold with K < 0 (Section 8.9 of G8). It
// solves triangles, compares their chords with the chords of plane triangles, and finds the centre of the smallest
// ball that contains given points.
package hadamard

import "math"

// Point is a point (x, y, z) of the hyperboloid x^2 + y^2 - z^2 = -1, z > 0.
type Point [3]float64

// At returns the point at distance r from (0, 0, 1) in the direction of the angle t.
func At(r, t float64) Point {
	return Point{math.Sinh(r) * math.Cos(t), math.Sinh(r) * math.Sin(t), math.Cosh(r)}
}

// Disc returns the point of the unit disc that belongs to p.
func (p Point) Disc() (x, y float64) { return p[0] / (1 + p[2]), p[1] / (1 + p[2]) }

func lorentz(p, q [3]float64) float64 { return p[0]*q[0] + p[1]*q[1] - p[2]*q[2] }

// onto puts x on the hyperboloid along the line through 0. It returns false if this line does not meet it.
func onto(x [3]float64) (Point, bool) {
	s := -lorentz(x, x)
	if !(s > 0) {
		return Point{}, false
	}
	s = math.Copysign(math.Sqrt(s), x[2])
	return Point{x[0] / s, x[1] / s, x[2] / s}, true
}

// Boost returns the isometry with the axis y = 0 and the least displacement l, applied to p.
func Boost(l float64, p Point) Point {
	c, s := math.Cosh(l), math.Sinh(l)
	return Point{c*p[0] + s*p[2], p[1], s*p[0] + c*p[2]}
}

// region points

// Dist returns the distance d from <p - q, p - q> = 2 cosh d - 2 = 4 sinh^2(d/2), which stays accurate for small d.
func Dist(p, q Point) float64 {
	w := [3]float64{p[0] - q[0], p[1] - q[1], p[2] - q[2]}
	return 2 * math.Asinh(math.Sqrt(max(lorentz(w, w), 0))/2)
}

// Along returns the point of the geodesic from p to q that divides it in the ratio t : 1 - t.
func Along(p, q Point, t float64) Point {
	d := Dist(p, q)
	if d < 1e-14 {
		return p
	}
	a, b := math.Sinh((1-t)*d)/math.Sinh(d), math.Sinh(t*d)/math.Sinh(d)
	x, _ := onto([3]float64{a*p[0] + b*q[0], a*p[1] + b*q[1], a*p[2] + b*q[2]})
	return x
}

// endregion

// region triangle

// ThirdSide returns the side opposite the angle gamma between the sides a and b.
func ThirdSide(a, b, gamma float64) float64 {
	u, v := math.Sinh((a-b)/2), math.Sin(gamma/2)
	return 2 * math.Asinh(math.Sqrt(u*u+math.Sinh(a)*math.Sinh(b)*v*v))
}

// Angles returns the angles opposite the sides a, b, c, which satisfy the strict triangle inequalities. With f = sinh
// they belong to the hyperbolic triangle, and with f(x) = x to the plane triangle.
func Angles(f func(float64) float64, a, b, c float64) [3]float64 {
	s := (a + b + c) / 2
	fs, fa, fb, fc := f(s), f(s-a), f(s-b), f(s-c)
	half := func(x, y, z float64) float64 { return 2 * math.Atan(math.Sqrt(y*z/(fs*x))) }
	return [3]float64{half(fa, fb, fc), half(fb, fc, fa), half(fc, fa, fb)}
}

// endregion

// Chords returns the distance from the point at the fraction s of the side pq to the point at the fraction t of the
// side pr, and the same distance in the plane triangle with the same sides.
func Chords(p, q, r Point, s, t float64) (curved, flat float64) {
	b, c, a := Dist(p, r), Dist(p, q), Dist(q, r)
	inner := (b*b + c*c - a*a) / 2 // of the two sides at p, as vectors of the plane
	return Dist(Along(p, q, s), Along(p, r, t)), math.Sqrt(max(s*s*c*c+t*t*b*b-2*s*t*inner, 0))
}

// region walk

// Farthest returns the index of a point of A with the greatest distance from c, and this distance.
func Farthest(A []Point, c Point) (k int, r float64) {
	for i, a := range A {
		if d := Dist(c, a); d > r {
			k, r = i, d
		}
	}
	return k, r
}

// Walk returns c and the next n steps of the farthest point rule for A. The step i goes the
// fraction 1/(i+1) of the way to a farthest point of A.
func Walk(A []Point, c Point, n int) []Point {
	out := []Point{c}
	for i := 1; i <= n; i++ {
		k, _ := Farthest(A, c)
		c = Along(c, A[k], 1/float64(i+1))
		out = append(out, c)
	}
	return out
}

// endregion

// region ball

// Ball returns the centre and the radius of the smallest ball that contains the points of A, and the number of
// rounds. It starts with the point A[k].
func Ball(A []Point, k int) (c Point, r float64, rounds int) {
	S := []Point{A[k]} // the points that fix the ball
	c = A[k]
	for {
		i, d := Farthest(A, c)
		if d <= r+1e-12 {
			return c, r, rounds
		}
		S = append(S, A[i])
		c, r, S = small(S)
		rounds++
	}
}

// endregion

// small finds the smallest ball for at most four points: one of the balls that two or three of them fix.
func small(S []Point) (c Point, r float64, by []Point) {
	r = math.Inf(1)
	try := func(x [3]float64, on ...Point) {
		if p, ok := onto(x); ok {
			if _, d := Farthest(S, p); d < r {
				c, r, by = p, d, on
			}
		}
	}
	for i, p := range S {
		for j, q := range S[:i] {
			try([3]float64{p[0] + q[0], p[1] + q[1], p[2] + q[2]}, p, q)
			for _, s := range S[:j] {
				try(normal(p, q, s), p, q, s)
			}
		}
	}
	return c, r, by
}

// normal returns a vector x with <x, p> = <x, q> = <x, s>.
func normal(p, q, s Point) [3]float64 {
	u := [3]float64{p[0] - q[0], p[1] - q[1], p[2] - q[2]}
	v := [3]float64{p[0] - s[0], p[1] - s[1], p[2] - s[2]}
	return [3]float64{u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[1]*v[0] - u[0]*v[1]}
}
