package weights

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
)

// count finds p(g) by a search over all families of multiplicities.
func count(positive [][]int, g []int) int64 {
	if len(positive) == 0 {
		for _, a := range g {
			if a != 0 {
				return 0
			}
		}
		return 1
	}
	n := int64(0)
	for ok := true; ok; g, ok = sub(g, positive[0]) {
		n += count(positive[1:], g)
	}
	return n
}

func TestVermaDims(t *testing.T) {
	a3 := algebras.Cartan{{2, -1, 0}, {-1, 2, -1}, {0, -1, 2}}
	for _, tc := range []struct {
		c algebras.Cartan
		m []int
	}{
		{algebras.CartanA2, []int{6, 6}},
		{algebras.CartanB2, []int{4, 6}},
		{algebras.CartanG2, []int{6, 5}},
		{a3, []int{3, 3, 3}},
	} {
		p := VermaDims(tc.c.PositiveRoots(), tc.m)
		_, box := newTable(tc.m)
		for _, g := range box {
			if want := count(tc.c.PositiveRoots(), g); p.At(g...).Cmp(big.NewInt(want)) != 0 {
				t.Errorf("p%v = %v, want %d", g, p.At(g...), want)
			}
		}
	}
}

func TestA2(t *testing.T) {
	const m = 12
	p := VermaDims(algebras.CartanA2.PositiveRoots(), []int{m, m})
	if p.At(1, 1).Int64() != 2 || p.At(2, 2).Int64() != 3 || p.At(4, 2).Int64() != 3 {
		t.Error("the values at (1, 1), (2, 2) and (4, 2) are wrong")
	}
	depth := make([]int64, 5) // the sums over the weights of depth 0, ..., 4
	for a := 0; a <= m; a++ {
		for b := 0; b <= m; b++ {
			if p.At(a, b).Int64() != int64(min(a, b)+1) {
				t.Errorf("p(%d, %d) = %v", a, b, p.At(a, b))
			}
			if a+b < len(depth) {
				depth[a+b] += p.At(a, b).Int64()
			}
			// The multiplicities of L(0), from the six Verma modules inside M(0).
			s := new(big.Int)
			for _, w := range [][3]int{{0, 0, 1}, {1, 0, -1}, {0, 1, -1}, {2, 1, 1}, {1, 2, 1}, {2, 2, -1}} {
				s.Add(s, new(big.Int).Mul(big.NewInt(int64(w[2])), p.At(a-w[0], b-w[1])))
			}
			if want := a == 0 && b == 0; (s.Int64() == 1) != want || !want && s.Sign() != 0 {
				t.Errorf("the alternating sum at (%d, %d) is %v", a, b, s)
			}
		}
	}
	for k, want := range []int64{1, 2, 4, 6, 9} {
		if depth[k] != want {
			t.Errorf("depth %d has dimension %d, want %d", k, depth[k], want)
		}
	}
}

// TestB2 checks the table of the text and the depth sums of the exercise. The first simple root is the long one.
func TestB2(t *testing.T) {
	p := VermaDims(algebras.CartanB2.PositiveRoots(), []int{4, 6})
	for a, row := range [][]int64{{1, 1, 1, 1, 1, 1, 1}, {1, 2, 3, 3, 3, 3, 3}, {1, 2, 4, 5, 6, 6, 6}, {1, 2, 4, 6, 8, 9, 10}} {
		for b, want := range row {
			if p.At(a, b).Int64() != want {
				t.Errorf("p(%d, %d) = %v, want %d", a, b, p.At(a, b), want)
			}
		}
	}
	for k, want := range []int64{1, 2, 4, 7, 11} {
		s := int64(0)
		for a := 0; a <= k; a++ {
			s += p.At(a, k-a).Int64()
		}
		if s != want {
			t.Errorf("depth %d has dimension %d, want %d", k, s, want)
		}
	}
}

func rats(v ...int64) []*big.Rat {
	r := make([]*big.Rat, len(v))
	for i, a := range v {
		r[i] = big.NewRat(a, 1)
	}
	return r
}

// TestBelow finds the highest weights of the Verma modules inside M(lambda).
func TestBelow(t *testing.T) {
	a2 := algebras.CartanA2
	// The values on the two coroots of 0, -a1, -a2, -2a1 - a2, -a1 - 2a2 and -2a1 - 2a2.
	want := map[string]bool{"0 0 ": true, "-2 1 ": true, "1 -2 ": true, "-3 0 ": true, "0 -3 ": true, "-2 -2 ": true}
	got := Below(a2, rats(0, 0))
	for _, mu := range got {
		if !want[key(mu)] {
			t.Errorf("unexpected weight %v", mu)
		}
	}
	if len(got) != len(want) {
		t.Errorf("%d weights, want %d", len(got), len(want))
	}
	if n := len(Below(algebras.CartanB2, rats(0, 0))); n != 8 {
		t.Errorf("B_2 gives %d weights, want 8", n)
	}
	half := []*big.Rat{big.NewRat(-1, 2), big.NewRat(-1, 2)}
	if got := Below(a2, half); len(got) != 2 || key(got[1]) != "-3/2 -3/2 " {
		t.Errorf("below (-1/2, -1/2): %v", got)
	}
	for m := int64(-4); m <= 4; m++ {
		got := Below(algebras.Cartan{{2}}, rats(m))
		if (len(got) == 2) != (m >= 0) || len(got) == 2 && got[1][0].Cmp(big.NewRat(-m-2, 1)) != 0 {
			t.Errorf("sl_2, m = %d: %v", m, got)
		}
	}
}
