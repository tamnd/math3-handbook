package zorn

import (
	"math/rand"
	"testing"
)

// bruteCount counts the permutations of p's points that extend p.
func bruteCount(p Poset) int {
	perm := make([]int, p.N)
	for i := range perm {
		perm[i] = i
	}
	count := 0
	var rec func(k int)
	rec = func(k int) {
		if k == p.N {
			if IsExtension(p, perm) {
				count++
			}
			return
		}
		for i := k; i < p.N; i++ {
			perm[k], perm[i] = perm[i], perm[k]
			rec(k + 1)
			perm[k], perm[i] = perm[i], perm[k]
		}
	}
	rec(0)
	return count
}

// randomPoset returns a random partial order on n points, from pairs x < y
// of the usual order of the integers.
func randomPoset(r *rand.Rand, n int) Poset {
	var pairs [][2]int
	for x := 0; x < n; x++ {
		for y := x + 1; y < n; y++ {
			if r.Intn(3) == 0 {
				pairs = append(pairs, [2]int{x, y})
			}
		}
	}
	perm := r.Perm(n) // rename the points, so the usual order is hidden
	for i := range pairs {
		pairs[i] = [2]int{perm[pairs[i][0]], perm[pairs[i][1]]}
	}
	p, err := FromPairs(n, pairs)
	if err != nil {
		panic(err)
	}
	return p
}

func TestKnownCounts(t *testing.T) {
	anti, _ := FromPairs(4, nil)
	if got := CountExtensions(anti); got != 24 {
		t.Errorf("antichain of 4: got %d, want 24", got)
	}
	line, _ := FromPairs(5, [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 4}})
	if got := CountExtensions(line); got != 1 {
		t.Errorf("chain of 5: got %d, want 1", got)
	}
	// Two disjoint chains of 2 and 3 points: C(5, 2) = 10 extensions.
	two, _ := FromPairs(5, [][2]int{{0, 1}, {2, 3}, {3, 4}})
	if got := CountExtensions(two); got != 10 {
		t.Errorf("chains 2 and 3: got %d, want 10", got)
	}
	// The divisors of 12 under divisibility.
	div, _ := FromPairs(6, [][2]int{{0, 1}, {0, 2}, {1, 3}, {2, 4}, {1, 4}, {3, 5}, {4, 5}})
	if got := CountExtensions(div); got != 5 {
		t.Errorf("divisors of 12: got %d, want 5", got)
	}
}

func TestCycle(t *testing.T) {
	if _, err := FromPairs(3, [][2]int{{0, 1}, {1, 2}, {2, 0}}); err != ErrCycle {
		t.Errorf("cycle: got %v, want ErrCycle", err)
	}
}

func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.Intn(7)
		p := randomPoset(r, n)
		if ext := LinearExtension(p); !IsExtension(p, ext) {
			t.Fatalf("%v is not a linear extension", ext)
		}
		if got, want := CountExtensions(p), bruteCount(p); got != want {
			t.Fatalf("count: got %d, brute force %d", got, want)
		}
		if c := MaximalChain(p); !IsMaximalChain(p, c) {
			t.Fatalf("%v is not a maximal chain", c)
		}
	}
}
