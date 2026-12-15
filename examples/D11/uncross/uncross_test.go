package uncross

import (
	"math/rand"
	"testing"
)

// general reports whether no three of the points lie on a line.
func general(pts []Point) bool {
	for a := range pts {
		for b := a + 1; b < len(pts); b++ {
			for c := b + 1; c < len(pts); c++ {
				if side(pts[a], pts[b], pts[c]) == 0 {
					return false
				}
			}
		}
	}
	return true
}

// randomPoints draws n red and n blue points with coordinates from 0 to 99, no three on a line.
func randomPoints(r *rand.Rand, n int) ([]Point, []Point) {
	for {
		pts := make([]Point, 2*n)
		for i := range pts {
			pts[i] = Point{r.Intn(100), r.Intn(100)}
		}
		if general(pts) {
			return pts[:n], pts[n:]
		}
	}
}

// TestUncross runs the process from a random matching on random points, and checks that every swap lowers the
// total length and that the last matching has no crossing.
func TestUncross(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 300; trial++ {
		n := 2 + r.Intn(9)
		red, blue := randomPoints(r, n)
		m := r.Perm(n)
		steps := Uncross(red, blue, m)
		for k := 1; k < len(steps); k++ {
			if Length(red, blue, steps[k]) >= Length(red, blue, steps[k-1]) {
				t.Fatalf("trial %d: step %d does not lower the length", trial, k)
			}
		}
		if c := Crossings(red, blue, steps[len(steps)-1]); c != 0 {
			t.Fatalf("trial %d: %d crossings at the end", trial, c)
		}
	}
}

// TestLeast checks, for random points with n up to 6, that a matching of least total length has no crossing.
func TestLeast(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.Intn(6)
		red, blue := randomPoints(r, n)
		if c := Crossings(red, blue, Least(red, blue)); c != 0 {
			t.Fatalf("trial %d: the least matching has %d crossings", trial, c)
		}
	}
}

// TestFigure checks the five red and five blue points of fig:xtr-matching, scaled by 10: the run from the
// matching in reverse order takes 5 swaps and ends at a matching that is not the least.
func TestFigure(t *testing.T) {
	red := []Point{{0, 0}, {10, 20}, {25, 6}, {36, 24}, {46, 2}}
	blue := []Point{{5, 16}, {18, 1}, {22, 25}, {34, 9}, {48, 19}}
	steps := Uncross(red, blue, []int{4, 3, 2, 1, 0})
	last := steps[len(steps)-1]
	if len(steps) != 6 || Crossings(red, blue, last) != 0 {
		t.Fatalf("got %v", steps)
	}
	least := Least(red, blue)
	want := []int{1, 0, 3, 2, 4}
	for i := range want {
		if least[i] != want[i] {
			t.Fatalf("least = %v, want %v", least, want)
		}
	}
	if Length(red, blue, least) >= Length(red, blue, last) {
		t.Fatalf("the run ends at the least matching")
	}
}
