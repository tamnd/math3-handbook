package ifs

import (
	"math"
	"math/rand"
	"testing"
)

// A point (x, y) of [0, 1)^2 lies in the right Sierpinski triangle exactly
// when the binary digits of x and y never both equal 1. The chaos game from
// the origin shifts one pair of digits (0, 0), (1, 0) or (0, 1) in at each
// step, so the first 20 digits of each point pass this test exactly.
func TestChaosGameSierpinski(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	pts := ChaosGame(Sierpinski(), Point{0, 0}, 1000, 30, rng)
	if len(pts) != 1000 {
		t.Fatalf("%d points", len(pts))
	}
	for _, p := range pts {
		x := int64(p[0] * (1 << 20))
		y := int64(p[1] * (1 << 20))
		if x&y != 0 {
			t.Fatalf("point %v is not in the triangle", p)
		}
	}
}

// From a start outside the attractor, the distance to it shrinks by the
// factor 1/2 at each step.
func TestChaosGameApproach(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	s := Sierpinski()
	x := Point{5, -3}
	for k := 1; k <= 12; k++ {
		x = s.Maps[s.pick(rng)].Apply(x)
		// The triangle with corners 0, e1, e2 contains the attractor.
		out := math.Max(math.Max(-x[0], -x[1]), x[0]+x[1]-1)
		if out > 6*math.Pow(0.5, float64(k)) {
			t.Fatalf("step %d: %v is too far out", k, x)
		}
	}
}

// On a grid of 2^k by 2^k pixels of the unit square, the map (x + v)/2 sends
// the centre of pixel (i, j) into pixel (i/2, j/2) + v 2^(k-1). From the full
// grid the iteration ends at the 3^k pixels (i, j) with i AND j = 0.
func TestSetIterationSierpinski(t *testing.T) {
	for _, k := range []int{3, 6, 8} {
		n := 1 << k
		g, steps := Sierpinski().Iterate(NewGrid(0, 0, 1, 1, n, n, true), 100)
		want := int(math.Pow(3, float64(k)))
		if g.Count() != want {
			t.Errorf("k=%d: %d pixels, want %d", k, g.Count(), want)
		}
		for j := 0; j < n; j++ {
			for i := 0; i < n; i++ {
				if g.On[j*n+i] != (i&j == 0) {
					t.Fatalf("k=%d: pixel (%d, %d) wrong", k, i, j)
				}
			}
		}
		t.Logf("k=%d: %d pixels after %d steps", k, g.Count(), steps)
	}
}

// One pixel grows to the same set.
func TestSetIterationFromOnePixel(t *testing.T) {
	g := NewGrid(0, 0, 1, 1, 64, 64, false)
	g.On[0] = true
	g, _ = Sierpinski().Iterate(g, 100)
	if g.Count() != 729 {
		t.Errorf("%d pixels, want 729", g.Count())
	}
}

func TestFern(t *testing.T) {
	s := Fern()
	if l := s.Lip(); l >= 1 || math.Abs(l-0.8509) > 1e-3 {
		t.Errorf("Lip = %v", l)
	}
	rng := rand.New(rand.NewSource(3))
	pts := ChaosGame(s, Point{0, 0}, 100000, 20, rng)
	for _, p := range pts {
		if p[0] < -2.2 || p[0] > 2.7 || p[1] < 0 || p[1] > 10 {
			t.Fatalf("point %v outside the box", p)
		}
	}
	g := NewGrid(-2.2, 0, 2.7, 10, 98, 200, false)
	for _, p := range pts {
		g.Mark(p)
	}
	h, steps := s.Iterate(g, 200)
	t.Logf("fern: %d pixels from the chaos game, %d after %d steps of the operator", g.Count(), h.Count(), steps)
}

func TestHausdorff(t *testing.T) {
	// The segment from (0, 0) to (1, 0) and the corners of the unit square.
	var seg []Point
	for i := 0; i <= 100; i++ {
		seg = append(seg, Point{float64(i) / 100, 0})
	}
	sq := []Point{{0, 0}, {1, 0}, {0, 1}, {1, 1}}
	if d := Hausdorff(seg, sq); math.Abs(d-1) > 1e-12 {
		t.Errorf("d = %v, want 1", d)
	}
	if d := Hausdorff(seg, seg); d != 0 {
		t.Errorf("d(A, A) = %v", d)
	}
}
