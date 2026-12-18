package quintic

import (
	"math/big"
	"testing"
)

func r(a int64) *big.Rat { return big.NewRat(a, 1) }

// The real roots of the quintics of the chapter (prop:quin-real-roots and
// the exercises).
func TestRealRoots(t *testing.T) {
	cases := []struct {
		name string
		c    []int64
		want int
	}{
		{"x^5 - 4x + 2", []int64{2, -4, 0, 0, 0, 1}, 3},
		{"x^5 - 6x + 3", []int64{3, -6, 0, 0, 0, 1}, 3},
		{"x^5 - x - 1", []int64{-1, -1, 0, 0, 0, 1}, 1},
		{"x^5 - 2", []int64{-2, 0, 0, 0, 0, 1}, 1},
		{"x^5 - 5x + 12", []int64{12, -5, 0, 0, 0, 1}, 1},
		{"x^5 + x^4 - 4x^3 - 3x^2 + 3x + 1", []int64{1, 3, -3, -4, 1, 1}, 5},
		{"x^5 - 2x^3 - 8x - 2", []int64{-2, -8, 0, -2, 0, 1}, 3},
		{"x^7 - 18x^5 + 24x^3 + 128x - 2", []int64{-2, 128, 0, 24, 0, -18, 0, 1}, 5},
		{"degree 11", []int64{-2, 294912, 0, 42496, 0, -43744, 0, 4128, 0, -118, 0, 1}, 9},
		{"(x - 1)^2 (x + 2)", []int64{2, -3, 0, 1}, 2},
	}
	for _, tc := range cases {
		if got := RealRoots(FromInts(tc.c...)); got != tc.want {
			t.Errorf("%s: %d real roots, want %d", tc.name, got, tc.want)
		}
	}
}

// The three real roots of x^5 - 4x + 2 lie in (-2, -1], (0, 1] and (1, 2].
func TestIntervals(t *testing.T) {
	f := FromInts(2, -4, 0, 0, 0, 1)
	for _, iv := range [][2]int64{{-2, -1}, {0, 1}, {1, 2}} {
		if got := CountRoots(f, r(iv[0]), r(iv[1])); got != 1 {
			t.Errorf("(%d, %d]: %d roots, want 1", iv[0], iv[1], got)
		}
	}
	if got := CountRoots(f, r(-1), r(0)); got != 0 {
		t.Errorf("(-1, 0]: %d roots, want 0", got)
	}
	// p_2 = (16/5)x - 2 and p_3 = 13259/4096.
	seq := Sturm(f)
	if len(seq) != 4 || seq[2][1].Cmp(big.NewRat(16, 5)) != 0 || seq[2][0].Cmp(r(-2)) != 0 ||
		seq[3][0].Cmp(big.NewRat(13259, 4096)) != 0 {
		t.Errorf("Sturm sequence %v", seq)
	}
}

func TestEisenstein(t *testing.T) {
	cases := []struct {
		c    []int64
		want int64
	}{
		{[]int64{2, -4, 0, 0, 0, 1}, 2},
		{[]int64{3, -6, 0, 0, 0, 1}, 3},
		{[]int64{12, -5, 0, 0, 0, 1}, 0},
		{[]int64{-10, 75, -80, 40, -10, 1}, 5}, // x^5 - 5x + 12 at x - 2
		{[]int64{-2, 128, 0, 24, 0, -18, 0, 1}, 2},
	}
	for _, tc := range cases {
		if got := Eisenstein(tc.c); got != tc.want {
			t.Errorf("Eisenstein(%v) = %d, want %d", tc.c, got, tc.want)
		}
	}
}

// The search of exr:quin-compute-search.
func TestSearch(t *testing.T) {
	s := Search(20)
	if len(s) != 96 {
		t.Errorf("%d quintics, want 96", len(s))
	}
	found := false
	for _, q := range s {
		if q.A == -4 && q.B == 2 && q.Q == 2 {
			found = true
		}
	}
	if !found {
		t.Error("x^5 - 4x + 2 is missing")
	}
	// Without the Eisenstein condition: three distinct real roots.
	all := 0
	for a := int64(-20); a <= 20; a++ {
		for b := int64(-20); b <= 20; b++ {
			if RealRoots(FromInts(b, a, 0, 0, 0, 1)) == 3 {
				all++
			}
		}
	}
	if all != 422 {
		t.Errorf("%d trinomials with three real roots, want 422", all)
	}
}

func TestGroupOrder(t *testing.T) {
	cases := []struct {
		n    int
		gens []string
		want int64
	}{
		{5, []string{"(1 2 3 4 5)", "(1 2)"}, 120},
		{5, []string{"(1 2 3 4 5)", "(1 3)"}, 120},
		{4, []string{"(1 2 3 4)", "(1 3)"}, 8},
		{4, []string{"(1 2 3 4)", "(1 2)"}, 24},
		{6, []string{"(1 2 3 4 5 6)", "(1 4)"}, 24},
		{7, []string{"(1 2 3 4 5 6 7)", "(3 6)"}, 5040},
	}
	for _, tc := range cases {
		if got := GroupOrder(tc.n, tc.gens...); got.Cmp(big.NewInt(tc.want)) != 0 {
			t.Errorf("%v: order %v, want %d", tc.gens, got, tc.want)
		}
	}
	// A 5-cycle and any of the ten transpositions generate S_5.
	for i := 1; i <= 5; i++ {
		for j := i + 1; j <= 5; j++ {
			tr := "(" + string(rune('0'+i)) + " " + string(rune('0'+j)) + ")"
			if got := GroupOrder(5, "(1 2 3 4 5)", tr); got.Int64() != 120 {
				t.Errorf("(1 2 3 4 5) and %s: order %v", tr, got)
			}
		}
	}
}

// thm:quin-transitive-s5 and prop:quin-f20-solvable.
func TestTransitive(t *testing.T) {
	order := map[string]int64{"C5": 5, "D5": 10, "F20": 20, "A5": 60, "S5": 120}
	solvable := map[string]bool{"C5": true, "D5": true, "F20": true, "A5": false, "S5": false}
	for _, h := range S5Transitive {
		if got := GroupOrder(5, h.Gens...); got.Int64() != order[h.Name] {
			t.Errorf("%s: order %v, want %d", h.Name, got, order[h.Name])
		}
		if got := Solvable(5, h.Gens...); got != solvable[h.Name] {
			t.Errorf("%s: solvable %v, want %v", h.Name, got, solvable[h.Name])
		}
	}
}
