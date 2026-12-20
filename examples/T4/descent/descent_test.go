package descent

import (
	"math/big"
	"slices"
	"testing"
)

// The descent map on y^2 = x^3 - 36x, as in the chapter.
func TestDeltaX3Minus36X(t *testing.T) {
	c := Congruent(6)
	want := []Pair{{1, 1}, {-1, -6}, {6, 2}, {-6, -3}}
	if got := c.Torsion(); !slices.Equal(got, want) {
		t.Fatalf("torsion images: got %v, want %v", got, want)
	}
	cases := []struct {
		x    *big.Rat
		want Pair
	}{
		{big.NewRat(-3, 1), Pair{-3, -1}}, // P = (-3, 9)
		{big.NewRat(25, 4), Pair{1, 1}},   // 2P
		{big.NewRat(12, 1), Pair{3, 6}},   // P + T1
	}
	for _, k := range cases {
		if got := c.Delta(k.x); got != k.want {
			t.Errorf("delta at x = %v: got %v, want %v", k.x, got, k.want)
		}
	}
	if n := len(c.Candidates()); n != 64 {
		t.Errorf("candidates: got %d, want 64", n)
	}
}

// Ranks of y^2 = x^3 - n^2 x: 0 for n = 1, 2, 3 and 1 for n = 5, 6, 7.
func TestRankCongruent(t *testing.T) {
	for _, k := range []struct{ n, r int64 }{{1, 0}, {2, 0}, {3, 0}, {5, 1}, {6, 1}, {7, 1}} {
		res := Congruent(k.n).Rank(40)
		if int64(res.Lower) != k.r || int64(res.Upper) != k.r {
			t.Errorf("n = %d: rank between %d and %d, want %d", k.n, res.Lower, res.Upper, k.r)
		}
	}
}

// The local tests of the chapter: on y^2 = x^3 - 4x the pair (1, 2) fails at
// 2, and the Selmer pairs of n = 6 are the eight images of the chapter.
func TestSelmerPairs(t *testing.T) {
	sel := Congruent(2).Selmer()
	if slices.Contains(sel, Pair{1, 2}) || len(sel) != 4 {
		t.Errorf("n = 2: Selmer pairs %v", sel)
	}
	got := Congruent(6).Selmer()
	want := []Pair{{1, 1}, {2, 3}, {3, 6}, {6, 2}, {-1, -6}, {-2, -2}, {-3, -1}, {-6, -3}}
	slices.SortFunc(got, cmpPair)
	slices.SortFunc(want, cmpPair)
	if !slices.Equal(got, want) {
		t.Errorf("n = 6: got %v, want %v", got, want)
	}
}

func cmpPair(a, b Pair) int {
	if a.D1 != b.D1 {
		return int(a.D1 - b.D1)
	}
	return int(a.D2 - b.D2)
}

// The table of the computer exercise: squarefree n <= 50 with search bound
// 100. The search leaves a gap exactly for n = 17, 23, 37 and 47.
func TestCongruentTable(t *testing.T) {
	upper := map[int64]int{5: 1, 6: 1, 7: 1, 13: 1, 14: 1, 15: 1, 17: 2, 21: 1, 22: 1, 23: 1, 29: 1,
		30: 1, 31: 1, 34: 2, 37: 1, 38: 1, 39: 1, 41: 2, 46: 1, 47: 1}
	var gaps []int64
	for n := int64(1); n <= 50; n++ {
		if squarefree(n) != n {
			continue
		}
		res := Congruent(n).Rank(100)
		if res.Upper != upper[n] {
			t.Errorf("n = %d: Selmer bound %d, want %d", n, res.Upper, upper[n])
		}
		if res.Lower != res.Upper {
			gaps = append(gaps, n)
		}
	}
	if want := []int64{17, 23, 37, 47}; !slices.Equal(gaps, want) {
		t.Errorf("gaps at %v, want %v", gaps, want)
	}
}

// y^2 = x^3 - 23^2 x: a larger search finds the missing point.
func TestSearch23(t *testing.T) {
	p, ok := Congruent(23).Search(Pair{1, 2}, 205)
	if !ok || p.X.Cmp(big.NewRat(42025, 289)) != 0 {
		t.Errorf("n = 23: got %v %v", p, ok)
	}
}
