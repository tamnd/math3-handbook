package chaincover

import (
	"math/bits"
	"math/rand/v2"
	"testing"
)

// check verifies the certificate of ChainCover: the chains are chains and split P, the antichain is an antichain,
// and the two sizes agree.
func check(t *testing.T, p *Poset) int {
	t.Helper()
	chains, anti := p.ChainCover()
	seen := NewSet(p.N)
	for _, c := range chains {
		for k := 1; k < len(c); k++ {
			if !p.Less(c[k-1], c[k]) {
				t.Fatalf("%d and %d are next to each other in a chain but %d < %d is false", c[k-1], c[k], c[k-1], c[k])
			}
		}
		for _, x := range c {
			if seen.Has(x) {
				t.Fatalf("element %d is in two chains", x)
			}
			seen.Add(x)
		}
	}
	if seen.Len() != p.N {
		t.Fatalf("the chains cover %d of %d elements", seen.Len(), p.N)
	}
	if !p.IsAntichain(anti) {
		t.Fatalf("%v is not an antichain", anti)
	}
	if len(chains) != len(anti) {
		t.Fatalf("%d chains but an antichain of %d elements", len(chains), len(anti))
	}
	return len(chains)
}

func TestTen(t *testing.T) {
	p := Divisibility(10)
	if w := check(t, p); w != 5 {
		t.Errorf("1 to 10: %d chains, want 5", w)
	}
	lv := p.Levels()
	want := [][]int{{1}, {2, 3, 5, 7}, {4, 6, 9, 10}, {8}}
	if len(lv) != 4 {
		t.Fatalf("1 to 10: %d levels, want 4", len(lv))
	}
	for k, l := range lv {
		for i, x := range l {
			if x+1 != want[k][i] {
				t.Errorf("level %d of 1 to 10 is %v, want %v", k+1, l, want[k])
				break
			}
		}
	}
}

func TestHundred(t *testing.T) {
	p := Divisibility(100)
	if w := check(t, p); w != 50 {
		t.Errorf("1 to 100: %d chains, want 50", w)
	}
	if h := p.Height(); h != 7 {
		t.Errorf("1 to 100: height %d, want 7", h)
	}
	for n := 1; n <= 30; n++ {
		if w := check(t, Divisibility(2*n)); w != n {
			t.Errorf("1 to %d: %d chains, want %d", 2*n, w, n)
		}
	}
}

func TestSubsets(t *testing.T) {
	binom := []int{1, 1, 2, 3, 6, 10, 20}
	for k := 0; k <= 6; k++ {
		p := Subsets(k)
		lv := p.Levels()
		if len(lv) != k+1 {
			t.Fatalf("k=%d: %d levels", k, len(lv))
		}
		for j, l := range lv {
			for _, s := range l {
				if bits.OnesCount(uint(s)) != j {
					t.Errorf("k=%d: the set %b is in level %d", k, s, j+1)
				}
			}
		}
		if w := check(t, p); w != binom[k] {
			t.Errorf("k=%d: width %d, want %d", k, w, binom[k])
		}
	}
}

func TestBorderCases(t *testing.T) {
	empty, _ := New(0, func(i, j int) bool { return false })
	if w := check(t, empty); w != 0 || empty.Height() != 0 {
		t.Errorf("the empty poset has width %d and height %d", w, empty.Height())
	}
	chain, _ := New(7, func(i, j int) bool { return i < j })
	if w := check(t, chain); w != 1 || chain.Height() != 7 {
		t.Errorf("a chain with 7 elements has width %d and height %d", w, chain.Height())
	}
	anti, _ := New(7, func(i, j int) bool { return false })
	if w := check(t, anti); w != 7 || anti.Height() != 1 {
		t.Errorf("an antichain with 7 elements has width %d and height %d", w, anti.Height())
	}
	// two chains with 3 and 4 elements side by side
	two, _ := New(7, func(i, j int) bool { return (i < 3) == (j < 3) && i < j })
	if w := check(t, two); w != 2 || two.Height() != 4 {
		t.Errorf("3 + 4 has width %d and height %d", w, two.Height())
	}
	if _, err := New(3, func(i, j int) bool { return j == i+1 }); err == nil {
		t.Error("New accepted a relation that is not transitive")
	}
	if _, err := New(2, func(i, j int) bool { return true }); err == nil {
		t.Error("New accepted a relation that is not irreflexive")
	}
}

// random returns a random poset with n elements: a random relation between smaller and larger numbers, closed
// under transitivity.
func random(r *rand.Rand, n int, q float64) *Poset {
	lt := make([][]bool, n)
	for i := range lt {
		lt[i] = make([]bool, n)
		for j := i + 1; j < n; j++ {
			lt[i][j] = r.Float64() < q
		}
	}
	for j := range n {
		for i := range n {
			for k := range n {
				if lt[i][j] && lt[j][k] {
					lt[i][k] = true
				}
			}
		}
	}
	perm := r.Perm(n)
	p, err := New(n, func(i, j int) bool { return lt[perm[i]][perm[j]] })
	if err != nil {
		panic(err)
	}
	return p
}

// widthByHand returns the width by a search over all antichains.
func widthByHand(p *Poset) int {
	best := 0
	var rec func(i int, cur []int)
	rec = func(i int, cur []int) {
		if i == p.N {
			best = max(best, len(cur))
			return
		}
		rec(i+1, cur)
		for _, c := range cur {
			if p.Comparable(c, i) {
				return
			}
		}
		rec(i+1, append(cur, i))
	}
	rec(0, nil)
	return best
}

func TestRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 13))
	for trial := range 1000 {
		n := r.IntN(15)
		p := random(r, n, r.Float64())
		w := check(t, p)
		if hand := widthByHand(p); hand != w {
			t.Fatalf("trial %d: ChainCover gives %d, the search gives %d", trial, w, hand)
		}
		lv := p.Levels()
		total := 0
		for _, l := range lv {
			if !p.IsAntichain(l) {
				t.Fatalf("trial %d: the level %v is not an antichain", trial, l)
			}
			total += len(l)
		}
		if total != n {
			t.Fatalf("trial %d: the levels have %d of %d elements", trial, total, n)
		}
		// a chain with one element in each level, found from the top down, shows that the height is right
		if len(lv) > 0 {
			x := lv[len(lv)-1][0]
			for k := len(lv) - 2; k >= 0; k-- {
				found := false
				for _, y := range lv[k] {
					if p.Less(y, x) {
						x, found = y, true
						break
					}
				}
				if !found {
					t.Fatalf("trial %d: no element of level %d is below %d", trial, k+1, x)
				}
			}
		}
	}
}
