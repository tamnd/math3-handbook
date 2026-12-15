// Package surfacearea computes the areas of parametrized surfaces, as in
// N2 Chapter 14: the integral of the length of r_u x r_v over the parameter
// domain by the midpoint rule, and the area of the Schwarz lantern, a
// polyhedron inscribed in a cylinder.
package surfacearea

import "math"

// Patch is a parametrized surface: it maps the parameters (u, v) to a point
// of space.
type Patch func(u, v float64) [3]float64

// h is the step of the central differences for r_u and r_v.
const h = 1e-5

func sub(p, q [3]float64) [3]float64 {
	return [3]float64{p[0] - q[0], p[1] - q[1], p[2] - q[2]}
}

func cross(p, q [3]float64) [3]float64 {
	return [3]float64{
		p[1]*q[2] - p[2]*q[1],
		p[2]*q[0] - p[0]*q[2],
		p[0]*q[1] - p[1]*q[0],
	}
}

func norm(p [3]float64) float64 {
	return math.Sqrt(p[0]*p[0] + p[1]*p[1] + p[2]*p[2])
}

// Area returns an approximation of the area of the patch r on the rectangle
// [a, b] x [c, d]: the midpoint rule with m x n cells for the integral of
// the length of r_u x r_v. The partial derivatives are central differences.
func Area(r Patch, a, b, c, d float64, m, n int) float64 {
	// region area
	du, dv := (b-a)/float64(m), (d-c)/float64(n)
	sum := 0.0
	for i := 0; i < m; i++ {
		u := a + (float64(i)+0.5)*du
		for j := 0; j < n; j++ {
			v := c + (float64(j)+0.5)*dv
			ru := sub(r(u+h, v), r(u-h, v)) // 2h times r_u
			rv := sub(r(u, v+h), r(u, v-h)) // 2h times r_v
			sum += norm(cross(ru, rv)) / (4 * h * h)
		}
	}
	return sum * du * dv
	// endregion
}

// Lantern returns the area of the Schwarz lantern L(m, n) inscribed in the
// cylinder of radius 1 and height 1: n bands, each made of 2m congruent
// triangles, with m points on each of the n + 1 circles.
func Lantern(m, n int) float64 {
	t := math.Pi / float64(m)
	k := float64(n) * (1 - math.Cos(t))
	return 2 * float64(m) * math.Sin(t) * math.Sqrt(1+k*k)
}

// LanternFaces returns the area of L(m, n) as the sum of the areas of its
// 2mn triangles, computed from their corners by cross products. It checks
// Lantern.
func LanternFaces(m, n int) float64 {
	pt := func(i, k int) [3]float64 {
		a := (2*float64(i) + float64(k%2)) * math.Pi / float64(m)
		return [3]float64{math.Cos(a), math.Sin(a), float64(k) / float64(n)}
	}
	sum := 0.0
	for k := 0; k < n; k++ {
		for i := 0; i < m; i++ {
			// a triangle with its base on circle k and its apex on circle k+1,
			// and a triangle with its base on circle k+1 and its apex on circle k
			var p, q, s, p2, q2, s2 [3]float64
			if k%2 == 0 {
				p, q, s = pt(i, k), pt(i+1, k), pt(i, k+1)
				p2, q2, s2 = pt(i, k+1), pt(i+1, k+1), pt(i+1, k)
			} else {
				p, q, s = pt(i, k), pt(i+1, k), pt(i+1, k+1)
				p2, q2, s2 = pt(i, k+1), pt(i+1, k+1), pt(i, k)
			}
			sum += norm(cross(sub(q, p), sub(s, p)))/2 + norm(cross(sub(q2, p2), sub(s2, p2)))/2
		}
	}
	return sum
}
