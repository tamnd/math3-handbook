package smallcases

import "math"

type point struct{ x, y float64 }

// cross returns the point where the chords pq and rs meet inside the circle, and whether they meet there. The
// chords meet inside exactly when r and s lie on different sides of the line pq and p and q lie on different sides
// of the line rs.
func cross(p, q, r, s point) (point, bool) {
	side := func(a, b, c point) float64 { return (b.x-a.x)*(c.y-a.y) - (b.y-a.y)*(c.x-a.x) }
	d1, d2 := side(p, q, r), side(p, q, s)
	d3, d4 := side(r, s, p), side(r, s, q)
	if d1*d2 >= 0 || d3*d4 >= 0 {
		return point{}, false
	}
	t := d1 / (d1 - d2) // r + t(s - r) lies on the line pq
	return point{r.x + t*(s.x-r.x), r.y + t*(s.y-r.y)}, true
}

// CircleRegions counts the regions into which the chords between n points of the unit circle, at the given
// angles in radians, cut the disc. The angles must be distinct modulo 2 pi. The program finds the points where
// chords meet inside the disc, gives each chord as many edges as it has such points plus one, adds the n arcs of
// the circle, and uses Euler's formula V - E + F = 2 for the plane graph. One face lies outside the circle.
func CircleRegions(angles []float64) int {
	// region regions
	n := len(angles)
	pts := make([]point, n)
	for i, a := range angles {
		pts[i] = point{math.Cos(a), math.Sin(a)}
	}
	type chord struct{ p, q point }
	var chords []chord
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			chords = append(chords, chord{pts[i], pts[j]})
		}
	}
	var inner []point                       // the distinct points where chords meet inside the disc
	on := make([]map[int]bool, len(chords)) // on[c] holds the inner points on chord c
	for c := range chords {
		on[c] = map[int]bool{}
	}
	find := func(x point) int { // the index of x in inner, added if it is new
		for k, y := range inner {
			if math.Hypot(x.x-y.x, x.y-y.y) < 1e-9 {
				return k
			}
		}
		inner = append(inner, x)
		return len(inner) - 1
	}
	for a := range chords {
		for b := a + 1; b < len(chords); b++ {
			if x, ok := cross(chords[a].p, chords[a].q, chords[b].p, chords[b].q); ok {
				k := find(x)
				on[a][k], on[b][k] = true, true
			}
		}
	}
	v := n + len(inner)
	e := n // the arcs of the circle between neighbouring points
	for c := range chords {
		e += len(on[c]) + 1
	}
	return e - v + 2 - 1 // the faces F = E - V + 2, less the face outside the circle
	// endregion
}

// Binomial returns n choose k for small n.
func Binomial(n, k int) int {
	if k < 0 || k > n {
		return 0
	}
	b := 1
	for i := 1; i <= k; i++ {
		b = b * (n - k + i) / i
	}
	return b
}
