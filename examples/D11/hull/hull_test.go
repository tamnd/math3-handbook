package hull

import (
	"math"
	"math/rand"
	"sort"
	"testing"
)

// general is a random set of n points with coordinates below m in absolute value, no three on one line.
func general(n int, m int64, r *rand.Rand) []Point {
	var pts []Point
	for len(pts) < n {
		a := Point{r.Int63n(2*m+1) - m, r.Int63n(2*m+1) - m}
		ok := true
		for i := 0; i < len(pts) && ok; i++ {
			if pts[i] == a {
				ok = false
			}
			for j := i + 1; j < len(pts) && ok; j++ {
				if Cross(pts[i], pts[j], a) == 0 {
					ok = false
				}
			}
		}
		if ok {
			pts = append(pts, a)
		}
	}
	return pts
}

// inTriangle reports whether d lies strictly inside the triangle a, b, c.
func inTriangle(a, b, c, d Point) bool {
	s1, s2, s3 := Cross(a, b, d), Cross(b, c, d), Cross(c, a, d)
	return (s1 > 0 && s2 > 0 && s3 > 0) || (s1 < 0 && s2 < 0 && s3 < 0)
}

// TestHullCorners checks on random sets in general position that the corners found by Hull are exactly the
// points that lie in no triangle of three other points, and that every point lies on the left of every edge.
func TestHullCorners(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 300; trial++ {
		n := 3 + r.Intn(10)
		pts := general(n, 20, r)
		h := Hull(pts)
		corner := map[Point]bool{}
		for _, a := range h {
			corner[a] = true
		}
		for i, d := range pts {
			inside := false
			for a := 0; a < n; a++ {
				for b := a + 1; b < n; b++ {
					for c := b + 1; c < n; c++ {
						if a != i && b != i && c != i && inTriangle(pts[a], pts[b], pts[c], d) {
							inside = true
						}
					}
				}
			}
			if inside == corner[d] {
				t.Fatalf("point %v: inside a triangle %v, corner %v", d, inside, corner[d])
			}
		}
		for k := range h {
			a, b := h[k], h[(k+1)%len(h)]
			for _, d := range pts {
				if Cross(a, b, d) < 0 {
					t.Fatalf("point %v right of edge %v %v", d, a, b)
				}
			}
		}
	}
}

// TestHullSquare checks a small case with points inside edges: only the four corners of the square remain.
func TestHullSquare(t *testing.T) {
	var pts []Point
	for x := int64(0); x <= 3; x++ {
		for y := int64(0); y <= 3; y++ {
			pts = append(pts, Point{x, y})
		}
	}
	h := Hull(pts)
	want := []Point{{0, 0}, {3, 0}, {3, 3}, {0, 3}}
	if len(h) != 4 {
		t.Fatalf("hull %v", h)
	}
	for i := range want {
		if h[i] != want[i] {
			t.Fatalf("hull %v, want %v", h, want)
		}
	}
}

// startWith is a pivot and a direction angle for which exactly k points lie on the left of the line.
func startWith(pts []Point, k int, theta float64) int {
	nx, ny := -math.Sin(theta), math.Cos(theta)
	idx := make([]int, len(pts))
	for i := range idx {
		idx[i] = i
	}
	h := func(i int) float64 { return nx*float64(pts[i].X) + ny*float64(pts[i].Y) }
	sort.Slice(idx, func(a, b int) bool { return h(idx[a]) < h(idx[b]) })
	return idx[len(pts)-1-k]
}

// TestWindmill checks the solution of IMO 2011, Problem 2 on random sets: a line that starts with
// floor((n-1)/2) points on its left uses every point as a pivot within one full turn, and the number of points on
// the left never changes.
func TestWindmill(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 300; trial++ {
		n := 2 + r.Intn(14)
		pts := general(n, 1000, r)
		k := (n - 1) / 2
		theta := 0.123 + r.Float64()
		s := startWith(pts, k, theta)
		if Left(pts, s, theta) != k {
			t.Fatalf("start has %d on the left, want %d", Left(pts, s, theta), k)
		}
		piv := Windmill(pts, s, theta, 2*math.Pi+1e-9)
		used := make([]bool, n)
		for _, p := range piv {
			used[p] = true
		}
		for i, u := range used {
			if !u {
				t.Fatalf("n = %d: point %d never a pivot", n, i)
			}
		}
	}
}

// TestWindmillLeftCount follows the line between pivot changes and checks that the count on the left stays the
// same for every start.
func TestWindmillLeftCount(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 200; trial++ {
		n := 3 + r.Intn(10)
		pts := general(n, 1000, r)
		theta := 0.321 + r.Float64()
		s := r.Intn(n)
		k := Left(pts, s, theta)
		piv := Windmill(pts, s, theta, 4*math.Pi)
		// replay the run and test the count halfway between two events
		p, th := s, theta
		for _, q := range piv[1:] {
			phi := math.Atan2(float64(pts[q].Y-pts[p].Y), float64(pts[q].X-pts[p].X))
			d := math.Mod(th-phi, math.Pi)
			if d < 1e-12 {
				d += math.Pi
			}
			if c := Left(pts, p, th-d/2); c != k {
				t.Fatalf("left count %d, want %d", c, k)
			}
			th -= d
			p = q
			if c := Left(pts, p, th-1e-7); c != k {
				t.Fatalf("after pivot change: left count %d, want %d", c, k)
			}
		}
	}
}

// TestWindmillHull checks that a line with no point on its left uses exactly the corners of the hull.
func TestWindmillHull(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for trial := 0; trial < 200; trial++ {
		n := 3 + r.Intn(12)
		pts := general(n, 1000, r)
		theta := 0.5 + r.Float64()
		s := startWith(pts, 0, theta)
		piv := Windmill(pts, s, theta, 2*math.Pi+1e-9)
		got := map[Point]bool{}
		for _, p := range piv {
			got[pts[p]] = true
		}
		h := Hull(pts)
		if len(got) != len(h) {
			t.Fatalf("pivots %d, hull corners %d", len(got), len(h))
		}
		for _, a := range h {
			if !got[a] {
				t.Fatalf("corner %v not a pivot", a)
			}
		}
	}
}
