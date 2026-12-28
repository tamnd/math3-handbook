package finitespace

import (
	"maps"
	"slices"
	"testing"
)

// The spaces S_n of the exercises have the cohomology of a sphere.
func TestSphere(t *testing.T) {
	for _, p := range []int{2, 3, 5} {
		for n := 1; n <= 3; n++ {
			want := make([]int, n+3)
			want[0], want[n] = 1, 1
			if got := Constant(Sphere(n), p).Cohomology(n + 2); !slices.Equal(got, want) {
				t.Errorf("S_%d over F_%d: got %v, want %v", n, p, got, want)
			}
		}
	}
	if got := Constant(Sphere(0), 2).Cohomology(2); !slices.Equal(got, []int{2, 0, 0}) {
		t.Errorf("S_0: got %v", got)
	}
}

// An irreducible space of dimension 1: the open point 0 and r closed points.
func star(r int) [][]int {
	opens := [][]int{{0}}
	for x := 1; x <= r; x++ {
		opens = append(opens, []int{0, x})
	}
	return opens
}

// On an irreducible space a constant sheaf has no cohomology in positive degrees. The extension by zero from the
// complement of the r closed points has dim H^1 = r - 1.
func TestIrreducible(t *testing.T) {
	for r := 1; r <= 5; r++ {
		s := Constant(star(r), 3)
		if got := s.Cohomology(3); !slices.Equal(got, []int{1, 0, 0, 0}) {
			t.Errorf("r = %d: constant sheaf %v", r, got)
		}
		if got := s.ExtensionByZero([]int{0}).Cohomology(3); !slices.Equal(got, []int{0, r - 1, 0, 0}) {
			t.Errorf("r = %d: extension by zero %v", r, got)
		}
	}
}

// Two irreducible curves with two common points: the points are P, Q, the generic points are 0 and 1.
func TestTwoCurves(t *testing.T) {
	opens := [][]int{{0}, {1}, {0, 1, 2}, {0, 1, 3}, {0, 4}, {1, 5}}
	if got := Constant(opens, 2).Cohomology(2); !slices.Equal(got, []int{1, 1, 0}) {
		t.Errorf("got %v", got)
	}
}

func TestCount(t *testing.T) {
	got := Count()
	want := map[[2]int]int{}
	// The sheaf is a matrix M with dim F_a + dim F_b rows and dim F_c + dim F_d columns, and H^0 and H^1 are its kernel
	// and its cokernel.
	binom := []int{1, 2, 1}
	for r := range 3 {
		for c := range 3 {
			for m := range 1 << (r * c) {
				rows := zero(r, c)
				for i := range r * c {
					rows[i/c][i%c] = m >> i & 1
				}
				k := rank(rows, 2)
				want[[2]int{c - k, r - k}] += binom[r] * binom[c]
			}
		}
	}
	if !maps.Equal(got, want) {
		t.Errorf("got %v, want %v", got, want)
	}
	total := 0
	for _, n := range got {
		total += n
	}
	if total != 47 {
		t.Errorf("total %d", total)
	}
	t.Log(got)
}
