// Package kakeya has the programs of N13 Harmonic Analysis, Chapter 12: the
// exact area of a union of triangles, and the tree of Perron.
package kakeya

import (
	"math"
	"sort"
)

// Point is a point of the plane.
type Point struct{ X, Y float64 }

// Triangle has its vertices in counterclockwise order.
type Triangle [3]Point

// eps is the size below which a cross product counts as 0. The triangles of
// this package have sides of length about 1.
const eps = 1e-13

func sub(p, q Point) Point              { return Point{p.X - q.X, p.Y - q.Y} }
func cross(p, q Point) float64          { return p.X*q.Y - p.Y*q.X }
func along(p, d Point, t float64) Point { return Point{p.X + t*d.X, p.Y + t*d.Y} }

// Area returns the area of the triangle.
func (t Triangle) Area() float64 {
	return cross(sub(t[1], t[0]), sub(t[2], t[0])) / 2
}

// covered returns the interval of the s in [0, 1] for which p+s*d is in the
// triangle t. A side of t on the line of p and d with the same direction
// counts as inside only if first is true, so that a common side counts once.
func covered(p, d Point, t Triangle, first bool) (lo, hi float64) {
	lo, hi = 0, 1
	for i := 0; i < 3; i++ {
		e := sub(t[(i+1)%3], t[i])
		g0, g1 := cross(e, sub(p, t[i])), cross(e, d)
		switch {
		case math.Abs(g1) < eps && math.Abs(g0) < eps:
			if !first || e.X*d.X+e.Y*d.Y < 0 {
				return 0, 0
			}
		case math.Abs(g1) < eps:
			if g0 < 0 {
				return 0, 0
			}
		case g1 > 0:
			lo = math.Max(lo, -g0/g1)
		default:
			hi = math.Min(hi, -g0/g1)
		}
	}
	return lo, hi
}

// UnionArea returns the area of the union of the triangles. It adds the
// integral of (x*dy-y*dx)/2 over the parts of the sides that are not inside
// another triangle.
func UnionArea(ts []Triangle) float64 {
	area := 0.0
	cuts := make([][2]float64, 0, len(ts))
	for i, t := range ts {
		for v := 0; v < 3; v++ {
			p, d := t[v], sub(t[(v+1)%3], t[v])
			// region union
			cuts = cuts[:0]
			for j, other := range ts {
				if lo, hi := covered(p, d, other, j < i); j != i && lo < hi {
					cuts = append(cuts, [2]float64{lo, hi})
				}
			}
			sort.Slice(cuts, func(a, b int) bool { return cuts[a][0] < cuts[b][0] })
			end := 0.0
			for _, c := range append(cuts, [2]float64{1, 1}) {
				if c[0] > end { // the part from end to c[0] is on the boundary
					area += cross(along(p, d, end), along(p, d, c[0])) / 2
				}
				end = math.Max(end, c[1])
			}
			// endregion
		}
	}
	return area
}

// Tree returns the 2^k thin triangles of the tree of Perron of t with the
// base from t[0] to t[1], where k is the number of the ratios. Step i has the
// ratio ratios[i-1].
func Tree(t Triangle, ratios []float64) []Triangle {
	n := 1 << len(ratios)
	// region tree
	move := make([]float64, n) // in multiples of the base
	base := 1 / float64(n)     // length of the base of a heart
	for size, i := 1, 0; size < n; size, i = 2*size, i+1 {
		for left := 0; left < n; left += 2 * size {
			start := float64(left) / float64(n) // left end of the left heart
			right := float64(left+size) / float64(n)
			s := start + base - 2*(1-ratios[i])*base - right
			for j := left + size; j < left+2*size; j++ {
				move[j] += s
			}
		}
		base *= 2 * ratios[i]
	}
	// endregion
	u := sub(t[1], t[0])
	out := make([]Triangle, n)
	for j := range out {
		a := along(t[0], u, float64(j)/float64(n)+move[j])
		b := along(t[0], u, float64(j+1)/float64(n)+move[j])
		out[j] = Triangle{a, b, along(t[2], u, move[j])}
	}
	return out
}

// Bound returns the bound of the area of the tree in multiples of the area of
// the first triangle: the last heart and all ears.
func Bound(ratios []float64) float64 {
	heart, ears := 1.0, 0.0
	for _, a := range ratios {
		ears += 2 * (1 - a) * (1 - a) * heart
		heart *= a * a
	}
	return heart + ears
}

// Constant returns k times the ratio k^(-1/(2k-1)), which makes the bound
// a^(2k)+2(1-a) least.
func Constant(k int) []float64 {
	r := make([]float64, k)
	for i := range r {
		r[i] = math.Pow(float64(k), -1/float64(2*k-1))
	}
	return r
}

// Equal returns the k ratios for which all steps lower the size of the heart
// by the same length.
func Equal(k int) []float64 {
	r := make([]float64, k)
	for i := range r {
		r[i] = float64(k+1-i) / float64(k+2-i)
	}
	return r
}

// Search lowers the area of the tree of t by changes of one ratio at a time.
// It starts with the given ratios and stops when no change by step helps, for
// steps down to tol.
func Search(t Triangle, ratios []float64, tol float64) ([]float64, float64) {
	r := append([]float64(nil), ratios...)
	best := UnionArea(Tree(t, r))
	for step := 0.02; step >= tol; step /= 2 {
		for better := true; better; {
			better = false
			for i := range r {
				for _, d := range []float64{step, -step} {
					old := r[i]
					r[i] = math.Min(0.99, math.Max(0.5, old+d))
					if a := UnionArea(Tree(t, r)); a < best {
						best, better = a, true
					} else {
						r[i] = old
					}
				}
			}
		}
	}
	return r, best
}
