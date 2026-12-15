package matching

import (
	"math/bits"
	"math/rand"
	"testing"
)

// brute returns the size of a largest matching by trying all subsets of edges.
func brute(g Graph) int {
	var es [][2]int
	for u, a := range g.Adj {
		for _, v := range a {
			es = append(es, [2]int{u, v})
		}
	}
	best := 0
	for s := 0; s < 1<<len(es); s++ {
		usedL, usedR := 0, 0
		ok := true
		for i, e := range es {
			if s>>i&1 == 1 {
				if usedL>>e[0]&1 == 1 || usedR>>e[1]&1 == 1 {
					ok = false
					break
				}
				usedL |= 1 << e[0]
				usedR |= 1 << e[1]
			}
		}
		if ok && bits.OnesCount(uint(s)) > best {
			best = bits.OnesCount(uint(s))
		}
	}
	return best
}

func random(r *rand.Rand, l, rr int, p float64) Graph {
	g := Graph{L: l, R: rr, Adj: make([][]int, l)}
	for u := 0; u < l; u++ {
		for v := 0; v < rr; v++ {
			if r.Float64() < p {
				g.Adj[u] = append(g.Adj[u], v)
			}
		}
	}
	return g
}

func TestMaxAndCover(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for k := 0; k < 300; k++ {
		g := random(r, 1+r.Intn(5), 1+r.Intn(5), 0.4)
		mL, mR, size := Max(g)
		count := 0
		for u, v := range mL {
			if v >= 0 {
				count++
				if mR[v] != u {
					t.Fatal("partners disagree")
				}
				found := false
				for _, w := range g.Adj[u] {
					found = found || w == v
				}
				if !found {
					t.Fatal("not an edge")
				}
			}
		}
		if count != size {
			t.Fatal("size")
		}
		if b := brute(g); b != size {
			t.Fatalf("size %d, brute %d", size, b)
		}
		left, right := Cover(g, mL, mR)
		if len(left)+len(right) != size {
			t.Fatalf("cover %d, matching %d", len(left)+len(right), size)
		}
		inL := map[int]bool{}
		inR := map[int]bool{}
		for _, u := range left {
			inL[u] = true
		}
		for _, v := range right {
			inR[v] = true
		}
		for u, a := range g.Adj {
			for _, v := range a {
				if !inL[u] && !inR[v] {
					t.Fatal("edge not covered")
				}
			}
		}
	}
}

func TestPerfectRegular(t *testing.T) {
	// the 3-regular bipartite graph of a cyclic Latin square has a perfect matching
	n := 9
	g := Graph{L: n, R: n, Adj: make([][]int, n)}
	for u := 0; u < n; u++ {
		g.Adj[u] = []int{u, (u + 1) % n, (u + 3) % n}
	}
	if _, _, s := Max(g); s != n {
		t.Fatal(s)
	}
}
