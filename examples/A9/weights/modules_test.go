package weights

import (
	"fmt"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
)

var types = map[string]algebras.Cartan{"A2": algebras.CartanA2, "B2": algebras.CartanB2, "G2": algebras.CartanG2}

// TestOrbit checks the sizes of orbits, and that every point of an orbit gives the same orbit.
func TestOrbit(t *testing.T) {
	for name, sizes := range map[string][4]int{"A2": {6, 3, 3, 1}, "B2": {8, 4, 4, 1}, "G2": {12, 6, 6, 1}} {
		for i, p := range [][]int{{1, 1}, {1, 0}, {0, 1}, {0, 0}} {
			orbit := Orbit(types[name], p)
			if len(orbit) != sizes[i] || fmt.Sprint(orbit[0]) != fmt.Sprint(p) {
				t.Errorf("%s: orbit of %v is %v", name, p, orbit)
			}
			for _, q := range orbit {
				if again := Orbit(types[name], q); len(again) != len(orbit) || fmt.Sprint(again[0]) != fmt.Sprint(p) {
					t.Errorf("%s: orbit from %v is %v", name, q, again)
				}
			}
		}
	}
}

// TestDominant compares the lists with the ones in the text.
func TestDominant(t *testing.T) {
	for _, x := range []struct {
		name   string
		lambda []int
		want   string
	}{
		{"A2", []int{2, 2}, "[[2 2] [0 3] [3 0] [1 1] [0 0]]"},
		{"G2", []int{1, 0}, "[[1 0] [0 0]]"},
		{"B2", []int{0, 1}, "[[0 1]]"},
		{"B2", []int{1, 0}, "[[1 0] [0 0]]"},
		{"B2", []int{0, 2}, "[[0 2] [1 0] [0 0]]"},
		{"B2", []int{2, 0}, "[[2 0] [0 2] [1 0] [0 0]]"},
		{"B2", []int{1, 1}, "[[1 1] [0 1]]"},
	} {
		if got := fmt.Sprint(Dominant(types[x.name], x.lambda)); got != x.want {
			t.Errorf("%s %v: %s, want %s", x.name, x.lambda, got, x.want)
		}
	}
}

// TestMultiplicities checks the multiplicities of the text, their symmetry, and the set of the weights.
func TestMultiplicities(t *testing.T) {
	for _, x := range []struct {
		name   string
		lambda []int
		want   []int // at the dominant weights, in the order of Dominant
		dim    int
	}{
		{"A2", []int{1, 0}, []int{1}, 3},
		{"A2", []int{0, 1}, []int{1}, 3},
		{"A2", []int{1, 1}, []int{1, 2}, 8},
		{"A2", []int{2, 0}, []int{1, 1}, 6},
		{"A2", []int{2, 2}, []int{1, 1, 1, 2, 3}, 27},
		{"B2", []int{1, 0}, []int{1, 1}, 5},
		{"B2", []int{0, 1}, []int{1}, 4},
		{"B2", []int{0, 2}, []int{1, 1, 2}, 10},
		{"B2", []int{2, 0}, []int{1, 1, 1, 2}, 14},
		{"B2", []int{1, 1}, []int{1, 2}, 16},
		{"G2", []int{1, 0}, []int{1, 1}, 7},
		{"G2", []int{0, 1}, []int{1, 1, 2}, 14},
	} {
		c := types[x.name]
		dims, weights := Multiplicities(c, x.lambda), 0
		for i, mu := range Dominant(c, x.lambda) {
			orbit := Orbit(c, mu)
			weights += len(orbit)
			for _, nu := range orbit {
				if dims[fmt.Sprint(nu)] != x.want[i] {
					t.Errorf("%s %v: multiplicity %d at %v, want %d", x.name, x.lambda, dims[fmt.Sprint(nu)], nu, x.want[i])
				}
			}
		}
		if weights != len(dims) {
			t.Errorf("%s %v: %d weights in the orbits, %d in the module", x.name, x.lambda, weights, len(dims))
		}
		if got := Dimension(c, x.lambda); got != x.dim {
			t.Errorf("%s %v: dimension %d, want %d", x.name, x.lambda, got, x.dim)
		}
	}
	for a := 0; a <= 4; a++ { // the formula of Chapter 12 for A_2
		for b := 0; b <= 4; b++ {
			if got := Dimension(algebras.CartanA2, []int{a, b}); 2*got != (a+1)*(b+1)*(a+b+2) {
				t.Errorf("A2 (%d, %d): dimension %d", a, b, got)
			}
		}
	}
}
