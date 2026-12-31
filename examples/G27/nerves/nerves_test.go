package nerves

import (
	"fmt"
	"math"
	"math/rand/v2"
	"testing"
)

func groups(h []Group) string { return fmt.Sprint(h) }

// The four intervals of ex:pcpt-interval-canonical, moved to (-1, 1), (0, 2), (1, 3), (2, 4) on the line: the nerve
// is a path with three edges, and it has the homology of a point.
func TestIntervalNerve(t *testing.T) {
	s := Space{{Period: 0}}
	cover := []Box{{[]int{-1}, []int{1}}, {[]int{0}, []int{2}}, {[]int{1}, []int{3}}, {[]int{2}, []int{4}}}
	n, err := Nerve(s, cover)
	if err != nil {
		t.Fatal(err)
	}
	if got, want := fmt.Sprint(n), "[[0] [1] [2] [3] [0 1] [1 2] [2 3]]"; got != want {
		t.Errorf("nerve %s, want %s", got, want)
	}
	if got, want := groups(Homology(n)), "[Z^1 Z^0]"; got != want {
		t.Errorf("homology %s, want %s", got, want)
	}
}

// Three arcs as in ex:pcpt-circle-nerve, here (0, 2), (2, 4), (4, 6) widened by one on the circle R/6Z: the nerve is
// the boundary of a triangle. Two arcs give one edge.
func TestCircleThreeArcs(t *testing.T) {
	s := Space{{Period: 6}}
	three := []Box{{[]int{0}, []int{3}}, {[]int{2}, []int{5}}, {[]int{4}, []int{7}}}
	n, _ := Nerve(s, three)
	if got, want := fmt.Sprint(FVector(n)), "[3 3]"; got != want {
		t.Errorf("three arcs: f-vector %s, want %s", got, want)
	}
	if got, want := groups(Homology(n)), "[Z^1 Z^1]"; got != want {
		t.Errorf("three arcs: homology %s, want %s", got, want)
	}
	two := []Box{{[]int{0}, []int{4}}, {[]int{3}, []int{7}}}
	n, _ = Nerve(s, two)
	if got, want := groups(Homology(n)), "[Z^1 Z^0]"; got != want {
		t.Errorf("two arcs: homology %s, want %s", got, want)
	}
}

// A fine cover of the circle R/60Z by the 60 arcs (k, k + 3): each point lies in three arcs, the nerve has 60
// vertices, 120 edges and 60 triangles, and it has the homology of the circle.
func TestFineCircle(t *testing.T) {
	s, cover := CircleArcs(60, 3)
	n, err := Nerve(s, cover)
	if err != nil {
		t.Fatal(err)
	}
	if got, want := fmt.Sprint(FVector(n)), "[60 120 60]"; got != want {
		t.Errorf("f-vector %s, want %s", got, want)
	}
	if got, want := groups(Homology(n)), "[Z^1 Z^1 Z^0]"; got != want {
		t.Errorf("homology %s, want %s", got, want)
	}
}

// The cover of the torus (R/4Z)^2 by the 16 squares (i, i + 2) x (j, j + 2) of exr:pcpt-torus-nerve: the nerve has
// the f-vector (16, 64, 64, 16) and the homology Z, Z^2, Z, 0 of the torus.
func TestTorusSquares(t *testing.T) {
	s, cover := TorusSquares(4, 2)
	n, err := Nerve(s, cover)
	if err != nil {
		t.Fatal(err)
	}
	if got, want := fmt.Sprint(FVector(n)), "[16 64 64 16]"; got != want {
		t.Errorf("f-vector %s, want %s", got, want)
	}
	if got, want := groups(Homology(n)), "[Z^1 Z^2 Z^1 Z^0]"; got != want {
		t.Errorf("homology %s, want %s", got, want)
	}
	// The torus (R/3Z)^2 by the 9 squares (i, i + 2) x (j, j + 2): the same homology from fewer sets.
	s, cover = TorusSquares(3, 2)
	n, _ = Nerve(s, cover)
	if got, want := fmt.Sprint(FVector(n)), "[9 36 36 9]"; got != want {
		t.Errorf("3 by 3: f-vector %s, want %s", got, want)
	}
	if got, want := groups(Homology(n)), "[Z^1 Z^2 Z^1 Z^0]"; got != want {
		t.Errorf("3 by 3: homology %s, want %s", got, want)
	}
}

// The six-vertex projective plane: H_1 = Z/2 tests the torsion part of the Smith normal form.
func TestProjectivePlane(t *testing.T) {
	top := [][]int{{0, 1, 2}, {0, 2, 3}, {0, 3, 4}, {0, 4, 5}, {0, 1, 5}, {1, 2, 4}, {2, 3, 5}, {1, 3, 4}, {2, 4, 5}, {1, 3, 5}}
	k := Closure(top)
	if got, want := fmt.Sprint(FVector(k)), "[6 15 10]"; got != want {
		t.Errorf("f-vector %s, want %s", got, want)
	}
	if got, want := groups(Homology(k)), "[Z^1 Z^0 + Z/2 Z^0]"; got != want {
		t.Errorf("homology %s, want %s", got, want)
	}
}

func TestSmithDiagonal(t *testing.T) {
	m := [][]int64{{2, 4}, {6, 8}}
	if got, want := fmt.Sprint(SmithDiagonal(m)), "[2 4]"; got != want {
		t.Errorf("diag %s, want %s", got, want)
	}
	m = [][]int64{{2, 0}, {0, 3}}
	if got, want := fmt.Sprint(SmithDiagonal(m)), "[1 6]"; got != want {
		t.Errorf("diag %s, want %s", got, want)
	}
}

// The canonical map (thm:pcpt-nerve-map): at each point the coordinates are positive exactly on the members that
// contain the point, they sum to 1, and their carrier is a simplex of the nerve. So the image lies in the closed
// simplex of that carrier, inside the closed star of each vertex of a member that contains the point.
func TestCanonicalMap(t *testing.T) {
	s, cover := TorusSquares(4, 2)
	n, _ := Nerve(s, cover)
	simplex := map[string]bool{}
	for _, x := range n {
		simplex[fmt.Sprint(x)] = true
	}
	r := rand.New(rand.NewPCG(2, 27))
	for trial := 0; trial < 2000; trial++ {
		x := []float64{4 * r.Float64(), 4 * r.Float64()}
		w := Canonical(s, cover, x)
		sum := 0.0
		var carrier []int
		for j := range cover {
			c, ok := w[j]
			if ok != s.Contains(cover[j], x) {
				t.Fatalf("point %v, member %d: coordinate %v, contains %v", x, j, c, s.Contains(cover[j], x))
			}
			if ok {
				carrier = append(carrier, j)
				sum += c
			}
		}
		if math.Abs(sum-1) > 1e-12 {
			t.Fatalf("point %v: sum %v", x, sum)
		}
		if !simplex[fmt.Sprint(carrier)] {
			t.Fatalf("point %v: carrier %v is not a simplex", x, carrier)
		}
	}
}
