package containers

import (
	"maps"
	"math/bits"
	"math/rand/v2"
	"testing"
)

// Each independent set lies in the union of its fingerprint and its rest, for all graphs on 6 vertices and all limits.
// Two sets with the same fingerprint have the same rest.
func TestSplit(t *testing.T) {
	graphs(6, func(g Graph) {
		sets := g.IndependentSets()
		for r := range 6 {
			rest := map[uint32]uint32{}
			for _, in := range sets {
				s, a := g.Split(in, r)
				if s&^in != 0 || s&a != 0 || in&^(s|a) != 0 || bits.OnesCount32(a) > r {
					t.Fatal(g, r, in, s, a)
				}
				if old, ok := rest[s]; ok && old != a {
					t.Fatal("two rests for one fingerprint", g, r, s)
				}
				rest[s] = a
				if s2, a2 := g.Split(s, r); s2 != s || a2 != a {
					t.Fatal("the fingerprint itself has another run", g, r, s)
				}
			}
		}
	})
}

func TestCycle(t *testing.T) {
	g := Cycle(8)
	sets := g.IndependentSets()
	if len(sets) != 47 {
		t.Error(len(sets))
	}
	groups, rest := map[uint32]int{}, map[uint32]uint32{}
	for _, in := range sets {
		s, a := g.Split(in, 4)
		groups[s]++
		rest[s] = a
	}
	for s := uint32(0); s < 256; s++ {
		if groups[s] > 0 {
			t.Logf("%08b rest %08b sets %d", s, rest[s], groups[s])
		}
	}
	s, a := g.Split(0b00101010, 4)
	t.Logf("%08b %08b", s, a)
	p := Path(7)
	groups, rest = map[uint32]int{}, map[uint32]uint32{}
	for _, in := range p.IndependentSets() {
		s, a := p.Split(in, 3)
		groups[s]++
		rest[s] = a
	}
	for s := uint32(0); s < 128; s++ {
		if groups[s] > 0 {
			t.Logf("path %07b rest %07b sets %d", s, rest[s], groups[s])
		}
	}
	if n := len(Path(5).IndependentSets()); n != 13 {
		t.Error("path with 5 vertices", n)
	}
}

func TestCounts(t *testing.T) {
	free := []int{1, 2, 7, 41, 388, 5789, 133501}
	bipartite := []int{1, 2, 7, 41, 376, 5177, 103237}
	for n := 1; n <= 7; n++ {
		if f, b := CountGraphs(n); f != free[n-1] || b != bipartite[n-1] {
			t.Error(n, f, b)
		}
	}
	if got := MaximalTriangleFree(5); !maps.Equal(got, map[int]int{4: 5, 5: 12, 6: 10}) {
		t.Error(got)
	}
	if got := MaximalTriangleFree(4); !maps.Equal(got, map[int]int{3: 4, 4: 3}) {
		t.Error(got)
	}
}

func TestSumFree(t *testing.T) {
	for n := 0; n <= 24; n++ {
		t.Log(n, SumFree(n))
	}
	if SumFree(3) != 6 || SumFree(4) != 9 {
		t.Error("small cases")
	}
}

// check tests all claims of the proof of the container lemma for one hypergraph and one choice of b and r.
func check(t *testing.T, h Hypergraph, b, r int) {
	e, n, k := len(h.Edges), h.N, h.K
	rest := map[uint32]uint32{}
	for in := uint32(0); in < 1<<n; in++ {
		if !h.Independent(in) {
			continue
		}
		s, f, rounds := h.Container(in, b, r)
		if s&^in != 0 || in&^f != 0 || bits.OnesCount32(s) > (k-1)*b || rounds > k {
			t.Fatal("container", h, b, r, in, s, f, rounds)
		}
		if (n-bits.OnesCount32(f))*pow(2, k*(k+1)) < r {
			t.Fatal("size of the container", h, b, r, in, s, f)
		}
		if old, ok := rest[s]; ok && old != f {
			t.Fatal("two containers for one fingerprint", h, b, r, s)
		}
		rest[s] = f
		if s2, f2, _ := h.Container(s, b, r); s2 != s || f2 != f {
			t.Fatal("the fingerprint itself has another run", h, b, r, s)
		}
		c := min(b, n)
		for _, q := range h.Rounds(in, c, r) {
			i := q.Before.K
			j := k - i // the bound for l vertices is 2^j (c/n)^(j+l-1) e/r
			for l := 1; l <= i; l++ {
				if q.Before.MaxDegree(l)*r*pow(n, j+l-1) > pow(2, j)*pow(c, j+l-1)*e {
					t.Fatal("degree", h, b, r, in, i, l)
				}
			}
			if !q.After.Independent(in) || bits.OnesCount32(q.In) > c || q.In&^in != 0 || q.Out&in != 0 {
				t.Fatal("round", h, b, r, in, i)
			}
			// e(G) <= 2^i (n/c) e(G') + |W| 2^j (c/n)^j e/r, times c n^j r
			left := len(q.Before.Edges) * c * pow(n, j) * r
			right := pow(2, i)*n*len(q.After.Edges)*pow(n, j)*r + bits.OnesCount32(q.Out)*pow(2, j)*pow(c, j+1)*e
			if left > right {
				t.Fatal("count of edges", h, b, r, in, i)
			}
		}
	}
}

func TestContainerLemma(t *testing.T) {
	rnd := rand.New(rand.NewPCG(12, 7))
	runs := 0
	for _, k := range []int{2, 3} {
		for range 60 {
			n := k + rnd.IntN(9-k)
			h := Hypergraph{N: n, K: k}
			p := rnd.Float64()
			for e := uint32(0); e < 1<<n; e++ {
				if bits.OnesCount32(e) == k && rnd.Float64() < p {
					h.Edges = append(h.Edges, e)
				}
			}
			if len(h.Edges) == 0 {
				continue
			}
			for b := 1; b <= n+1; b++ {
				r := 0
				for h.Fits(b, r+1) { // the largest r for this b
					r++
				}
				if r >= 1 {
					runs++
					check(t, h, b, r)
				}
			}
		}
	}
	t.Log("runs", runs)
	if runs < 100 {
		t.Error("too few runs", runs)
	}
}
