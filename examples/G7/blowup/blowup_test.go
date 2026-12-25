package blowup

import (
	"math/big"
	"slices"
	"testing"
)

func poly(terms map[[2]int]int64) Poly {
	f := Poly{}
	for e, c := range terms {
		f.add(e[0], e[1], big.NewRat(c, 1))
	}
	return f
}

// mults returns the multiplicities of the tree, each point before the points
// over it.
func mults(n *Node) []int {
	ms := []int{n.Mult}
	for _, q := range n.Near {
		ms = append(ms, mults(q)...)
	}
	return ms
}

func TestResolve(t *testing.T) {
	tests := []struct {
		name  string
		f     map[[2]int]int64
		mults []int
		delta int
	}{
		{"line", map[[2]int]int64{{0, 1}: 1, {5, 0}: 1}, []int{1}, 0},
		{"node", map[[2]int]int64{{0, 2}: 1, {2, 0}: -1, {3, 0}: -1}, []int{2}, 1},
		{"cusp", map[[2]int]int64{{0, 2}: 1, {3, 0}: -1}, []int{2, 1}, 1},
		{"vertical cusp", map[[2]int]int64{{2, 0}: 1, {0, 3}: -1}, []int{2, 1}, 1},
		{"A_4", map[[2]int]int64{{0, 2}: 1, {5, 0}: -1}, []int{2, 2, 1}, 2},
		{"A_5", map[[2]int]int64{{0, 2}: 1, {6, 0}: -1}, []int{2, 2, 2}, 3},
		{"E_8", map[[2]int]int64{{0, 3}: 1, {5, 0}: -1}, []int{3, 2, 1}, 4},
		// (2y - x)^2 = x^3, with the root 1/2
		{"moved cusp", map[[2]int]int64{{0, 2}: 4, {1, 1}: -4, {2, 0}: 1, {3, 0}: -1}, []int{2, 1}, 1},
		// (y - x)^2 (y + x)^2 = x^5 + y^5, with two double roots; at y = -x the
		// right side vanishes to a higher order
		{"two tangents", map[[2]int]int64{{0, 4}: 1, {2, 2}: -2, {4, 0}: 1, {5, 0}: -1, {0, 5}: -1}, nil, 7},
	}
	for _, tt := range tests {
		n, err := Resolve(poly(tt.f))
		if err != nil {
			t.Fatalf("%s: %v", tt.name, err)
		}
		if got := mults(n); tt.mults != nil && !slices.Equal(got, tt.mults) {
			t.Errorf("%s: multiplicities %v, want %v", tt.name, got, tt.mults)
		}
		if n.Delta() != tt.delta {
			t.Errorf("%s: delta = %d, want %d", tt.name, n.Delta(), tt.delta)
		}
	}
}

func TestResolveNotRational(t *testing.T) {
	// (y^2 - 2x^2)^2 = x^5
	f := poly(map[[2]int]int64{{0, 4}: 1, {2, 2}: -4, {4, 0}: 4, {5, 0}: -1})
	if _, err := Resolve(f); err == nil {
		t.Error("a double root that is not rational gives no error")
	}
}

func TestGenus(t *testing.T) {
	tests := []struct {
		name string
		F    Form
		sing []Point
		want int
	}{
		{"y^2z^3 = x^5", Form{{0, 2, 3}: 1, {5, 0, 0}: -1}, []Point{{0, 0, 1}, {0, 1, 0}}, 0},
		{"y^2z^3 = x^5 - z^5", Form{{0, 2, 3}: 1, {5, 0, 0}: -1, {0, 0, 5}: 1}, []Point{{0, 1, 0}}, 2},
		{"three nodes", Form{{2, 2, 0}: 1, {0, 2, 2}: 1, {2, 0, 2}: 1}, []Point{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, 0},
		{"y^2z = x^3", Form{{0, 2, 1}: 1, {3, 0, 0}: -1}, []Point{{0, 0, 1}}, 0},
		// (y - z)^2 z = (x - 2z)^3 + (x - 2z)^2 z, a node at [2 : 1 : 1]
		{"moved node", Form{{0, 2, 1}: 1, {0, 1, 2}: -2, {0, 0, 3}: 1 + 8 - 4,
			{3, 0, 0}: -1, {2, 0, 1}: 6 - 1, {1, 0, 2}: -12 + 4}, []Point{{2, 1, 1}}, 0},
	}
	for _, tt := range tests {
		got, err := Genus(tt.F, tt.sing)
		if err != nil {
			t.Fatalf("%s: %v", tt.name, err)
		}
		if got != tt.want {
			t.Errorf("%s: genus %d, want %d", tt.name, got, tt.want)
		}
	}
}

// superelliptic returns the form of y^a = x^b + 1 and its singular points.
func superelliptic(a, b int) (Form, []Point) {
	d := max(a, b)
	F := Form{{0, a, d - a}: 1}
	F[[3]int{b, 0, d - b}] -= 1
	F[[3]int{0, 0, d}] -= 1
	switch {
	case b >= a+2:
		return F, []Point{{0, 1, 0}}
	case a >= b+2:
		return F, []Point{{1, 0, 0}}
	}
	return F, nil
}

func TestSuperelliptic(t *testing.T) {
	// The table in the solution of the exercise, for a, b = 2, ..., 7.
	table := [][]int{
		{0, 1, 1, 2, 2, 3},
		{1, 1, 3, 4, 4, 6},
		{1, 3, 3, 6, 7, 9},
		{2, 4, 6, 6, 10, 12},
		{2, 4, 7, 10, 10, 15},
		{3, 6, 9, 12, 15, 15},
	}
	for a := 1; a <= 7; a++ {
		for b := 1; b <= 7; b++ {
			g, err := Genus(superelliptic(a, b))
			if err != nil {
				t.Fatalf("a = %d, b = %d: %v", a, b, err)
			}
			e := new(big.Int).GCD(nil, nil, big.NewInt(int64(a)), big.NewInt(int64(b)))
			if want := ((a-1)*(b-1) + 1 - int(e.Int64())) / 2; g != want {
				t.Errorf("a = %d, b = %d: genus %d, formula %d", a, b, g, want)
			}
			if a > 1 && b > 1 && g != table[a-2][b-2] {
				t.Errorf("a = %d, b = %d: genus %d, table %d", a, b, g, table[a-2][b-2])
			}
		}
	}
}
