package winding

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func square(c Point, r float64) []Point {
	return []Point{{c.X + r, c.Y - r}, {c.X + r, c.Y + r}, {c.X - r, c.Y + r}, {c.X - r, c.Y - r}}
}

func both(t *testing.T, name string, v []Point, want int) {
	t.Helper()
	d1, sum, err := Steps(v)
	if err != nil {
		t.Fatalf("%s: %v", name, err)
	}
	d2, err := Crossings(v)
	if err != nil {
		t.Fatalf("%s: %v", name, err)
	}
	if d1 != want || d2 != want {
		t.Fatalf("%s: steps %d (sum %.6f), crossings %d, want %d", name, d1, sum, d2, want)
	}
	if math.Abs(sum-2*math.Pi*float64(want)) > 1e-9 {
		t.Fatalf("%s: the angle sum %.12f is not 2 pi times %d", name, sum, want)
	}
}

// The three tests of the plan.
func TestSquareAround(t *testing.T) { both(t, "square around 0", square(Point{0, 0}, 1), 1) }

func TestTwiceAround(t *testing.T) {
	s := square(Point{0, 0}, 1)
	both(t, "square twice", append(s, s...), 2)
}

func TestSquareOutside(t *testing.T) { both(t, "square outside", square(Point{3, 1}, 1), 0) }

func TestMore(t *testing.T) {
	s := square(Point{0.2, -0.1}, 1)
	rev := []Point{s[3], s[2], s[1], s[0]}
	both(t, "clockwise square", rev, -1)
	both(t, "pentagram", Star(5, 2), 2)
	both(t, "z^3 with 12 vertices", Power(3, 12), 3)
	both(t, "z^-2 with 9 vertices", Power(-2, 9), -2)
	// a square with a vertex on the positive x axis
	both(t, "diamond", []Point{{1, 0}, {0, 1}, {-1, 0}, {0, -1}}, 1)
	// the triangle of chk:fgrp-link-n2: steps pi/2, 3pi/4, 3pi/4
	tri := []Point{{1, 0}, {0, 1}, {-1, -1}}
	both(t, "triangle", tri, 1)
	for i, want := range []float64{math.Pi / 2, 3 * math.Pi / 4, 3 * math.Pi / 4} {
		if s := Step(tri[i], tri[(i+1)%3]); math.Abs(s-want) > 1e-12 {
			t.Fatalf("triangle edge %d turns by %v", i, s)
		}
	}
}

// The pentagram of the figure, turned by a right angle so that no vertex lies
// on the x axis: degree 2 both ways, with two upward crossings and none
// downward.
func TestPentagramFigure(t *testing.T) {
	v := Rotate(Star(5, 2), math.Pi/2)
	both(t, "turned pentagram", v, 2)
	up, down, err := Signs(v)
	if err != nil || up != 2 || down != 0 {
		t.Fatalf("signs %d %d %v", up, down, err)
	}
	// a loop that crosses the axis back and forth: degree 0, one crossing each way
	w := []Point{{2, -1}, {2, 1}, {3, 1}, {3, -1}}
	both(t, "square right of 0", w, 0)
	if up, down, _ := Signs(w); up != 1 || down != 1 {
		t.Fatalf("square right of 0: signs %d %d", up, down)
	}
}

// The polygons of exr:fgrp-compute-polygons, with their degrees and their
// upward and downward crossings.
func TestExercise(t *testing.T) {
	s := square(Point{0.2, -0.1}, 1)
	cases := []struct {
		name          string
		v             []Point
		deg, up, down int
	}{
		{"clockwise square", []Point{s[3], s[2], s[1], s[0]}, -1, 0, 1},
		{"pentagram", Rotate(Star(5, 2), math.Pi/2), 2, 2, 0},
		{"pentagram with a vertex at (1, 0)", Star(5, 2), 2, 2, 0},
		{"omega_3, 12 vertices", Power(3, 12), 3, 3, 0},
		{"omega_-2, 9 vertices", Power(-2, 9), -2, 0, 2},
		{"square right of 0", []Point{{2, -1}, {2, 1}, {3, 1}, {3, -1}}, 0, 1, 1},
	}
	for _, c := range cases {
		both(t, c.name, c.v, c.deg)
		up, down, err := Signs(c.v)
		if err != nil || up != c.up || down != c.down {
			t.Fatalf("%s: signs %d %d, want %d %d", c.name, up, down, c.up, c.down)
		}
	}
	// omega_n with m <= 2|n| vertices: omega_2 with 4 vertices has an edge through 0
	if _, _, err := Steps(Power(2, 4)); err != ErrOrigin {
		t.Fatalf("omega_2 with 4 vertices: %v", err)
	}
	// and omega_2 with 3 vertices runs the triangle backwards: degree -1
	both(t, "omega_2, 3 vertices", Power(2, 3), -1)
}

// The pentagram turns by 4 pi/5 at each of its 5 edges.
func TestPentagramSteps(t *testing.T) {
	v := Star(5, 2)
	for i := range v {
		if s := Step(v[i], v[(i+1)%5]); math.Abs(s-4*math.Pi/5) > 1e-12 {
			t.Fatalf("edge %d turns by %v", i, s)
		}
	}
}

func TestOrigin(t *testing.T) {
	v := []Point{{-1, 0}, {1, 0}, {0, 1}}
	if _, _, err := Steps(v); err != ErrOrigin {
		t.Fatalf("Steps: got %v", err)
	}
	if _, err := Crossings(v); err != ErrOrigin {
		t.Fatalf("Crossings: got %v", err)
	}
}

// A vertex at the origin: both edges at it pass through the origin.
func TestVertexAtOrigin(t *testing.T) {
	v := []Point{{0, 0}, {1, -1}, {1, 1}}
	if _, _, err := Steps(v); err != ErrOrigin {
		t.Fatalf("Steps: got %v", err)
	}
	if _, err := Crossings(v); err != ErrOrigin {
		t.Fatalf("Crossings: got %v", err)
	}
}

// A vertex on the positive x axis where the loop touches the axis and turns
// back. From below, the edge in counts up and the edge out counts down; from
// above, neither edge counts.
func TestAxisTouch(t *testing.T) {
	both(t, "touch from below", []Point{{1, -1}, {2, 0}, {3, -1}}, 0)
	both(t, "touch from above", []Point{{1, 1}, {2, 0}, {3, 1}}, 0)
	v := []Point{{-1, -1}, {1, -1}, {2, 0}, {1.6, -0.8}, {1, 1}, {-1, 1}}
	both(t, "touch from below on a loop round 0", v, 1)
	up, down, err := Signs(v)
	if err != nil || up != 2 || down != 1 {
		t.Fatalf("touch from below: up %d, down %d, err %v; want 2, 1", up, down, err)
	}
}

// Random polygons: the two counts agree, and the angle sum is a multiple of 2 pi.
func TestRandomAgree(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	count := map[int]int{}
	for n := 0; n < 1000; n++ {
		m := 3 + r.Intn(10)
		v := make([]Point, m)
		for i := range v {
			v[i] = Point{2*r.Float64() - 1, 2*r.Float64() - 1}
		}
		d1, sum, err := Steps(v)
		if err != nil {
			continue
		}
		d2, _ := Crossings(v)
		if d1 != d2 || math.Abs(sum-2*math.Pi*float64(d1)) > 1e-9 {
			t.Fatalf("polygon %v: steps %d (sum %v), crossings %d", v, d1, sum, d2)
		}
		count[d1]++
	}
	total := 0
	for _, c := range count {
		total += c
	}
	if total != 1000 {
		t.Fatalf("only %d polygons miss the origin", total)
	}
	t.Logf("degrees of 1000 random polygons: %v", count)
}

// The image of the circle |z| = r under g(z) = z^3 + z/2, with 64 vertices.
// It has degree 1 for r = 1/2 and degree 3 for r = 1, the numbers of zeros
// of g in the two discs: only 0 in the small one, 0 and the two points
// i/sqrt 2 and -i/sqrt 2 in the large one.
func TestCubicImage(t *testing.T) {
	image := func(r float64) []Point {
		v := make([]Point, 64)
		for k := range v {
			z := complex(r, 0) * cmplx.Exp(complex(0, 2*math.Pi*float64(k)/64))
			w := z*z*z + z/2
			v[k] = Point{real(w), imag(w)}
		}
		return v
	}
	both(t, "g on |z| = 1/2", image(0.5), 1)
	both(t, "g on |z| = 1", image(1), 3)
}
