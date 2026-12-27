// Package hulls works with holomorphically convex hulls of compact sets
// in Reinhardt domains of two variables. It looks for monomials that are
// larger at a point than on a compact set, and it has the ellipsoid and
// the plane analytic polyhedron of the text.
// It belongs to N15, Chapter 3.
package hulls

import (
	"math"
	"math/cmplx"
)

// Radii holds the numbers |z| and |w| of a torus or of a point.
type Radii [2]float64

func monomial(r Radii, j, k int) float64 {
	return math.Pow(r[0], float64(j)) * math.Pow(r[1], float64(k))
}

// region separate
// Separate looks for a monomial z^j w^k with 1 <= j+k <= deg that is
// larger at the point a than on each of the tori in K.
func Separate(K []Radii, a Radii, deg int) (j, k int, ok bool) {
	for d := 1; d <= deg; d++ {
		for k := 0; k <= d; k++ {
			top := 0.0
			for _, r := range K {
				top = math.Max(top, monomial(r, d-k, k))
			}
			if monomial(a, d-k, k) > top {
				return d - k, k, true
			}
		}
	}
	return 0, 0, false
}

// endregion

// InLogHull says if some point s of the convex hull of the logarithms of
// the tori in K satisfies |a_i| <= exp(s_i) for i = 1, 2. In the plane it
// is enough to look at the segments between two of the tori.
func InLogHull(K []Radii, a Radii) bool {
	for _, p := range K {
		for _, q := range K {
			lo, hi := 0.0, 1.0
			for i := range a {
				if a[i] == 0 {
					continue
				}
				x, u, v := math.Log(a[i]), math.Log(p[i]), math.Log(q[i])
				// We need u + t(v-u) >= x.
				switch {
				case v > u:
					lo = math.Max(lo, (x-u)/(v-u))
				case v < u:
					hi = math.Min(hi, (x-u)/(v-u))
				case u < x:
					hi = -1
				}
			}
			if lo <= hi {
				return true
			}
		}
	}
	return false
}

// SupEllipsoid returns the supremum of |z^j w^k| for |z|^2 + |w|^4 < 1.
func SupEllipsoid(j, k int) float64 {
	if j+k == 0 {
		return 1
	}
	d := float64(2*j + k)
	return math.Pow(float64(2*j)/d, float64(j)/2) * math.Pow(float64(k)/d, float64(k)/4)
}

// LargestTerm returns the largest |z^j w^k| / SupEllipsoid(j, k)
// with j + k = d.
func LargestTerm(r Radii, d int) float64 {
	best := 0.0
	for j := 0; j <= d; j++ {
		best = math.Max(best, monomial(r, j, d-j)/SupEllipsoid(j, d-j))
	}
	return best
}

// InPolyhedron says if |z| < 1.4 and |z^2 - 1| < bound.
func InPolyhedron(z complex128, bound float64) bool {
	return cmplx.Abs(z) < 1.4 && cmplx.Abs(z*z-1) < bound
}

// Components counts the pieces of the polyhedron on a square grid with
// the mesh width 1/n. Two grid points are joined if they are neighbors.
func Components(bound float64, n int) int {
	type cell [2]int
	m := 3 * n / 2
	at := func(c cell) complex128 {
		return complex(float64(c[0])/float64(n), float64(c[1])/float64(n))
	}
	seen := map[cell]bool{}
	count := 0
	for a := -m; a <= m; a++ {
		for b := -m; b <= m; b++ {
			start := cell{a, b}
			if seen[start] || !InPolyhedron(at(start), bound) {
				continue
			}
			count++
			seen[start] = true
			stack := []cell{start}
			for len(stack) > 0 {
				c := stack[len(stack)-1]
				stack = stack[:len(stack)-1]
				for _, e := range []cell{{1, 0}, {-1, 0}, {0, 1}, {0, -1}} {
					d := cell{c[0] + e[0], c[1] + e[1]}
					if !seen[d] && InPolyhedron(at(d), bound) {
						seen[d] = true
						stack = append(stack, d)
					}
				}
			}
		}
	}
	return count
}
