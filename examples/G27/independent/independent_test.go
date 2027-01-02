package independent

import (
	"fmt"
	"testing"
)

// The number of pairs with F a subset of {0, ..., n-1} is the sum over k of C(n, k) 2^(2^k): 2, 6, 26, 318.
func TestPairsCount(t *testing.T) {
	var got []int
	for n := 0; n <= 3; n++ {
		got = append(got, len(Pairs(n)))
	}
	if g, want := fmt.Sprint(got), "[2 6 26 318]"; g != want {
		t.Errorf("numbers of pairs %s, want %s", g, want)
	}
}

// The sets X_A for the 2^n subsets A of {0, ..., n-1}, on the pairs with F a subset of {0, ..., n-1}, realize all
// 2^(2^n) patterns: 2, 4, 16, 256. The case n = 3 is the one that Section 3.5 reports.
func TestPatternsAllSubsets(t *testing.T) {
	var got []int
	for n := 0; n <= 3; n++ {
		sets := subsets(1<<uint(n) - 1)
		got = append(got, Patterns(sets, Pairs(n)))
	}
	if g, want := fmt.Sprint(got), "[2 4 16 256]"; g != want {
		t.Errorf("numbers of patterns %s, want %s", g, want)
	}
}

// For each three distinct subsets of {0, ..., 5} and each of the 8 sign patterns, Witness finds a pair with F a
// subset of {0, ..., 5}. So the family of the X_A, A a subset of {0, ..., 5}, restricted to these pairs, is
// independent on each three of its sets. The test counts the cases: C(64, 3) * 8 = 333312.
func TestWitnessTriples(t *testing.T) {
	cases := 0
	for a := uint64(0); a < 64; a++ {
		for b := a + 1; b < 64; b++ {
			for c := b + 1; c < 64; c++ {
				sets := []uint64{a, b, c}
				for pat := 0; pat < 8; pat++ {
					var in, out []uint64
					for i, s := range sets {
						if pat>>uint(i)&1 == 1 {
							in = append(in, s)
						} else {
							out = append(out, s)
						}
					}
					p, ok := Witness(in, out)
					if !ok || p.F&^63 != 0 {
						t.Fatalf("no witness for in %v out %v: %v", in, out, p)
					}
					cases++
				}
			}
		}
	}
	if cases != 333312 {
		t.Errorf("%d cases, want 333312", cases)
	}
}

// Eight distinct subsets of {0, ..., 5} and all 256 sign patterns: Witness finds a pair each time, and the 256 pairs
// realize 256 patterns.
func TestWitnessEight(t *testing.T) {
	sets := []uint64{0, 1, 6, 9, 20, 33, 47, 63}
	var pairs []Pair
	for pat := 0; pat < 256; pat++ {
		var in, out []uint64
		for i, s := range sets {
			if pat>>uint(i)&1 == 1 {
				in = append(in, s)
			} else {
				out = append(out, s)
			}
		}
		p, ok := Witness(in, out)
		if !ok {
			t.Fatalf("no witness for pattern %d", pat)
		}
		pairs = append(pairs, p)
	}
	if got := Patterns(sets, pairs); got != 256 {
		t.Errorf("%d patterns, want 256", got)
	}
}

// A set that is in both lists has no witness, and two equal sets give no independent family.
func TestNoWitness(t *testing.T) {
	if _, ok := Witness([]uint64{5}, []uint64{5}); ok {
		t.Error("a witness for A in and A out")
	}
	if got := Patterns([]uint64{3, 3}, Pairs(2)); got != 2 {
		t.Errorf("%d patterns for two equal sets, want 2", got)
	}
}
