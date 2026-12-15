package tournament

import (
	"math/rand"
	"testing"
)

// TestPath checks on random tournaments that Path visits every vertex once and follows the edges.
func TestPath(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 2000; trial++ {
		n := r.Intn(40)
		tm := Random(n, r)
		p := tm.Path()
		if len(p) != n {
			t.Fatalf("path of length %d for n = %d", len(p), n)
		}
		seen := make([]bool, n)
		for i, v := range p {
			if seen[v] {
				t.Fatalf("vertex %d twice", v)
			}
			seen[v] = true
			if i > 0 && !tm.Beats[p[i-1]][v] {
				t.Fatalf("%d does not beat %d", p[i-1], v)
			}
		}
	}
}

// TestKing checks on random tournaments that a vertex of largest out-degree is a king.
func TestKing(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 2000; trial++ {
		n := 1 + r.Intn(30)
		tm := Random(n, r)
		if k := tm.King(); !tm.IsKing(k) {
			t.Fatalf("vertex %d of largest out-degree is not a king", k)
		}
	}
}

// TestPathCountOdd checks Rédei's stronger statement on all tournaments with at most 5 vertices: the number of
// paths through all vertices is odd.
func TestPathCountOdd(t *testing.T) {
	for n := 1; n <= 5; n++ {
		var pairs [][2]int
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				pairs = append(pairs, [2]int{u, v})
			}
		}
		for mask := 0; mask < 1<<len(pairs); mask++ {
			b := make([][]bool, n)
			for i := range b {
				b[i] = make([]bool, n)
			}
			for i, e := range pairs {
				if mask>>i&1 == 1 {
					b[e[0]][e[1]] = true
				} else {
					b[e[1]][e[0]] = true
				}
			}
			if c := countPaths(b); c%2 != 1 {
				t.Fatalf("n = %d, mask %d: %d paths", n, mask, c)
			}
		}
	}
}

func countPaths(b [][]bool) int {
	n := len(b)
	used := make([]bool, n)
	var rec func(last, k int) int
	rec = func(last, k int) int {
		if k == n {
			return 1
		}
		c := 0
		for v := 0; v < n; v++ {
			if !used[v] && (last < 0 || b[last][v]) {
				used[v] = true
				c += rec(v, k+1)
				used[v] = false
			}
		}
		return c
	}
	return rec(-1, 0)
}
