// Package mixed checks the numbers of G26 Chapter 6, on mixed volumes and
// Steiner's formula.
//
// MixedArea computes the mixed area of two convex polygons by the alternating
// sum, and EdgeMixedArea computes twice the mixed area by the edge formula.
// ZonotopeVolume adds the absolute determinants of all n-subsets of the
// generators. MeanWidth computes the mean width of a polytope in space from
// its corners by a quadrature rule on the sphere. MeanShadow computes the
// mean area of the shadows of a polytope in space from its facets, by the
// same rule. Zeros finds the common zeros in (C*)^2 of two polynomials in two
// variables by Newton's method from a grid of starting points.
package mixed

import (
	"math"
	"math/cmplx"
	"sort"
)

// Point is a point or a vector of the plane.
type Point struct{ X, Y float64 }

// Add returns p + q.
func (p Point) Add(q Point) Point { return Point{p.X + q.X, p.Y + q.Y} }

// Sub returns p - q.
func (p Point) Sub(q Point) Point { return Point{p.X - q.X, p.Y - q.Y} }

// Cross returns the third coordinate of the cross product of p and q.
func (p Point) Cross(q Point) float64 { return p.X*q.Y - p.Y*q.X }

// Hull returns the corners of the convex hull of pts in counterclockwise
// order, by the monotone chain method.
func Hull(pts []Point) []Point {
	P := append([]Point(nil), pts...)
	sort.Slice(P, func(i, j int) bool {
		if P[i].X != P[j].X {
			return P[i].X < P[j].X
		}
		return P[i].Y < P[j].Y
	})
	if len(P) < 3 {
		return P
	}
	half := func(P []Point) []Point {
		var out []Point
		for _, p := range P {
			for len(out) >= 2 && out[len(out)-1].Sub(out[len(out)-2]).Cross(p.Sub(out[len(out)-2])) <= 1e-12 {
				out = out[:len(out)-1]
			}
			out = append(out, p)
		}
		return out
	}
	lo := half(P)
	for i, j := 0, len(P)-1; i < j; i, j = i+1, j-1 {
		P[i], P[j] = P[j], P[i]
	}
	up := half(P)
	return append(lo[:len(lo)-1], up[:len(up)-1]...)
}

// Area returns the area of a convex polygon with corners in counterclockwise
// order, by the shoelace formula.
func Area(P []Point) float64 {
	s := 0.0
	for i := range P {
		s += P[i].Cross(P[(i+1)%len(P)])
	}
	return s / 2
}

// Sum returns the Minkowski sum P + Q: the hull of the sums of the corners.
func Sum(P, Q []Point) []Point {
	var s []Point
	for _, p := range P {
		for _, q := range Q {
			s = append(s, p.Add(q))
		}
	}
	return Hull(s)
}

// region mixedarea
// MixedArea returns V(P, Q) = (area(P + Q) - area(P) - area(Q)) / 2.
func MixedArea(P, Q []Point) float64 {
	return (Area(Sum(P, Q)) - Area(Hull(P)) - Area(Hull(Q))) / 2
}

// EdgeMixedArea returns 2V(P, Q) as the sum of h_Q(u) times the length of
// the edge of P with the outer unit normal u.
func EdgeMixedArea(P, Q []Point) float64 {
	P = Hull(P)
	s := 0.0
	for i := range P {
		e := P[(i+1)%len(P)].Sub(P[i])
		l := math.Hypot(e.X, e.Y)
		u := Point{e.Y / l, -e.X / l} // outer normal of a counterclockwise edge
		h := math.Inf(-1)
		for _, q := range Q {
			h = math.Max(h, q.X*u.X+q.Y*u.Y)
		}
		s += h * l
	}
	return s
}

// endregion

// Det returns the determinant of a square matrix by Gaussian elimination.
func Det(a [][]float64) float64 {
	n := len(a)
	m := make([][]float64, n)
	for i := range a {
		m[i] = append([]float64(nil), a[i]...)
	}
	d := 1.0
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(m[r][c]) > math.Abs(m[p][c]) {
				p = r
			}
		}
		if m[p][c] == 0 {
			return 0
		}
		if p != c {
			m[p], m[c] = m[c], m[p]
			d = -d
		}
		d *= m[c][c]
		for r := c + 1; r < n; r++ {
			f := m[r][c] / m[c][c]
			for k := c; k < n; k++ {
				m[r][k] -= f * m[c][k]
			}
		}
	}
	return d
}

// ZonotopeVolume returns the volume of [0, v_1] + ... + [0, v_m] in R^n as
// the sum of |det| over all n-subsets of the generators.
func ZonotopeVolume(v [][]float64) float64 {
	n := len(v[0])
	sum := 0.0
	var rec func(start int, chosen [][]float64)
	rec = func(start int, chosen [][]float64) {
		if len(chosen) == n {
			sum += math.Abs(Det(chosen))
			return
		}
		for i := start; i < len(v); i++ {
			rec(i+1, append(chosen, v[i]))
		}
	}
	rec(0, nil)
	return sum
}

// region meanwidth
// MeanWidth returns the mean width (1/(4 pi)) * integral of h(u) + h(-u)
// over the unit sphere, for the polytope with the given corners in space.
// The rule uses k layers of equal area in z = cos(theta) and 2k angles phi.
func MeanWidth(corners [][3]float64, k int) float64 {
	h := func(u [3]float64) float64 {
		m := math.Inf(-1)
		for _, c := range corners {
			m = math.Max(m, c[0]*u[0]+c[1]*u[1]+c[2]*u[2])
		}
		return m
	}
	sum := 0.0
	for i := 0; i < k; i++ {
		z := -1 + (float64(i)+0.5)*2/float64(k)
		r := math.Sqrt(1 - z*z)
		for j := 0; j < 2*k; j++ {
			phi := (float64(j) + 0.5) * math.Pi / float64(k)
			u := [3]float64{r * math.Cos(phi), r * math.Sin(phi), z}
			v := [3]float64{-u[0], -u[1], -u[2]}
			sum += h(u) + h(v)
		}
	}
	// Each point carries the area 4 pi / (2 k^2), and the mean divides by 4 pi.
	return sum / (2 * float64(k) * float64(k))
}

// endregion

// Facet is a facet of a polytope in space: its area and its outer unit normal.
type Facet struct {
	Area   float64
	Normal [3]float64
}

// region meanshadow
// MeanShadow returns the mean over the unit sphere of the area of the shadow
// of the polytope on the plane orthogonal to u. By the formula of Cauchy in
// Section 6.8, this area is (1/2) * sum of A_F |<u, n_F>| over the facets F.
// The rule is the rule of MeanWidth, with k layers and 2k angles.
func MeanShadow(facets []Facet, k int) float64 {
	sum := 0.0
	for i := 0; i < k; i++ {
		z := -1 + (float64(i)+0.5)*2/float64(k)
		r := math.Sqrt(1 - z*z)
		for j := 0; j < 2*k; j++ {
			phi := (float64(j) + 0.5) * math.Pi / float64(k)
			u := [3]float64{r * math.Cos(phi), r * math.Sin(phi), z}
			for _, f := range facets {
				n := f.Normal
				sum += 0.5 * f.Area * math.Abs(u[0]*n[0]+u[1]*n[1]+u[2]*n[2])
			}
		}
	}
	return sum / (2 * float64(k) * float64(k))
}

// endregion

// Term is the monomial C x^I y^J.
type Term struct {
	C    complex128
	I, J int
}

// Poly is a polynomial in x and y, a sum of terms.
type Poly []Term

// eval returns p(x, y) and the two partial derivatives of p at (x, y).
func (p Poly) eval(x, y complex128) (v, dx, dy complex128) {
	for _, t := range p {
		m := t.C * cmplx.Pow(x, complex(float64(t.I), 0)) * cmplx.Pow(y, complex(float64(t.J), 0))
		v += m
		if t.I > 0 {
			dx += complex(float64(t.I), 0) * m / x
		}
		if t.J > 0 {
			dy += complex(float64(t.J), 0) * m / y
		}
	}
	return v, dx, dy
}

// region zeros
// Zeros returns the common zeros of p and q with x != 0 and y != 0. It runs
// Newton's method from each pair of starting points on a grid of radii and
// angles, keeps the limits where |p| and |q| are below 1e-12, and removes
// copies. A grid can miss a zero, so the result is a lower bound for the
// number of zeros; the tests compare it with the bound of Bernstein.
func Zeros(p, q Poly) [][2]complex128 {
	var grid []complex128
	for _, r := range []float64{0.3, 1, 3} {
		for a := 0; a < 12; a++ {
			grid = append(grid, cmplx.Rect(r, (float64(a)+0.25)*math.Pi/6))
		}
	}
	var out [][2]complex128
	for _, x0 := range grid {
		for _, y0 := range grid {
			x, y := x0, y0
			for it := 0; it < 60; it++ {
				f, fx, fy := p.eval(x, y)
				g, gx, gy := q.eval(x, y)
				d := fx*gy - fy*gx
				if d == 0 {
					break
				}
				// Newton step: solve J (dx, dy) = -(f, g) by Cramer's rule.
				x -= (f*gy - fy*g) / d
				y -= (fx*g - f*gx) / d
				if x == 0 || y == 0 || cmplx.IsNaN(x) || cmplx.IsNaN(y) || cmplx.Abs(x) > 1e6 || cmplx.Abs(y) > 1e6 {
					break
				}
			}
			if x == 0 || y == 0 || cmplx.IsNaN(x) || cmplx.IsNaN(y) || cmplx.Abs(x) < 1e-6 || cmplx.Abs(y) < 1e-6 {
				continue
			}
			f, _, _ := p.eval(x, y)
			g, _, _ := q.eval(x, y)
			if cmplx.Abs(f) > 1e-12 || cmplx.Abs(g) > 1e-12 {
				continue
			}
			seen := false
			for _, z := range out {
				if cmplx.Abs(z[0]-x) < 1e-8 && cmplx.Abs(z[1]-y) < 1e-8 {
					seen = true
					break
				}
			}
			if !seen {
				out = append(out, [2]complex128{x, y})
			}
		}
	}
	return out
}

// endregion
