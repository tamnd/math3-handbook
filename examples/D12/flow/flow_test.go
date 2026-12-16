package flow

import (
	"math/rand"
	"testing"
)

type arc struct{ u, v, c int }

func randArcs(r *rand.Rand, n int, p float64, cmax int) []arc {
	var a []arc
	for u := range n {
		for v := range n {
			if u != v && v != 0 && u != n-1 && r.Float64() < p {
				a = append(a, arc{u, v, 1 + r.Intn(cmax)})
			}
		}
	}
	return a
}

func build(n int, a []arc) *Network {
	g := New(n)
	for _, x := range a {
		g.AddArc(x.u, x.v, x.c)
	}
	return g
}

// bruteCut returns the least capacity of a cut (S, V \ S) with 0 in S and n-1 not in S.
func bruteCut(n int, a []arc) int {
	best := -1
	for mask := 0; mask < 1<<n; mask++ {
		if mask&1 == 0 || mask>>(n-1)&1 == 1 {
			continue
		}
		c := 0
		for _, x := range a {
			if mask>>x.u&1 == 1 && mask>>x.v&1 == 0 {
				c += x.c
			}
		}
		if best < 0 || c < best {
			best = c
		}
	}
	return best
}

// isFlow checks the capacities and the conservation at each vertex other than s and t.
func isFlow(t *testing.T, g *Network, s, tt int) {
	t.Helper()
	net := make([]int, g.N())
	for i := 0; i < len(g.Arcs); i += 2 {
		a := g.Arcs[i]
		if a.Flow < 0 || a.Flow > a.Cap || g.Arcs[i+1].Flow != -a.Flow {
			t.Fatalf("arc %d: flow %d, capacity %d", i, a.Flow, a.Cap)
		}
		net[a.From] += a.Flow
		net[a.To] -= a.Flow
	}
	for v, x := range net {
		if v != s && v != tt && x != 0 {
			t.Fatalf("vertex %d has net flow %d", v, x)
		}
	}
}

// TestMaxFlowMinCut compares the three algorithms with the least cut over all subsets,
// and checks that the cut found from the residual network has the capacity of the flow.
func TestMaxFlowMinCut(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 500; trial++ {
		n := 2 + r.Intn(9)
		a := randArcs(r, n, 0.2+0.5*r.Float64(), 1+r.Intn(20))
		want := bruteCut(n, a)
		s, tt := 0, n-1
		g := build(n, a)
		v1, _ := FordFulkerson(g, s, tt)
		isFlow(t, g, s, tt)
		g.Reset()
		v2, aug := EdmondsKarp(g, s, tt)
		isFlow(t, g, s, tt)
		if c := CutCapacity(g, MinCut(g, s)); c != v2 || MinCut(g, s)[tt] {
			t.Fatalf("cut %d, flow %d", c, v2)
		}
		if aug > len(a)*n {
			t.Fatalf("%d augmentations, m = %d, n = %d", aug, len(a), n)
		}
		g.Reset()
		v3, phases, _ := Dinitz(g, s, tt)
		isFlow(t, g, s, tt)
		if v1 != want || v2 != want || v3 != want || g.Value(s) != want {
			t.Fatalf("values %d %d %d, least cut %d", v1, v2, v3, want)
		}
		if phases > n-1 {
			t.Fatalf("%d phases for n = %d", phases, n)
		}
	}
}

// TestDistancesGrow checks lem:flw-distances: during Edmonds-Karp the distance from s to
// each vertex in the residual network never decreases (an unreachable vertex has distance infinity).
func TestDistancesGrow(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	inf := func(d int) int {
		if d < 0 {
			return 1 << 30
		}
		return d
	}
	for trial := 0; trial < 300; trial++ {
		n := 2 + r.Intn(15)
		g := build(n, randArcs(r, n, 0.3, 10))
		old := g.Distances(0)
		for ShortestAugment(g, 0, n-1) > 0 {
			d := g.Distances(0)
			for v := range d {
				if inf(d[v]) < inf(old[v]) {
					t.Fatalf("distance of %d fell from %d to %d", v, old[v], d[v])
				}
			}
			old = d
		}
	}
}

// TestSlowNetwork runs the network of fig:flw-slow: shortest paths need 2 augmentations.
func TestSlowNetwork(t *testing.T) {
	const c = 1000
	g := New(4)
	g.AddArc(0, 1, c)
	g.AddArc(0, 2, c)
	g.AddArc(1, 2, 1)
	g.AddArc(1, 3, c)
	g.AddArc(2, 3, c)
	if v, aug := EdmondsKarp(g, 0, 3); v != 2*c || aug != 2 {
		t.Fatalf("value %d after %d augmentations", v, aug)
	}
}

func bruteMatching(edges [][2]int) int {
	best := 0
	for mask := 0; mask < 1<<len(edges); mask++ {
		l, rr, k, ok := map[int]bool{}, map[int]bool{}, 0, true
		for i, e := range edges {
			if mask>>i&1 == 1 {
				if l[e[0]] || rr[e[1]] {
					ok = false
					break
				}
				l[e[0]], rr[e[1]] = true, true
				k++
			}
		}
		if ok && k > best {
			best = k
		}
	}
	return best
}

// TestBipartiteMatching compares the matching by flows with all sets of edges.
func TestBipartiteMatching(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 300; trial++ {
		nl, nr := 1+r.Intn(6), 1+r.Intn(6)
		var edges [][2]int
		for u := range nl {
			for v := range nr {
				if r.Float64() < 0.35 && len(edges) < 14 {
					edges = append(edges, [2]int{u, v})
				}
			}
		}
		m := BipartiteMatching(nl, nr, edges)
		l, rr := map[int]bool{}, map[int]bool{}
		for _, e := range m {
			if l[e[0]] || rr[e[1]] {
				t.Fatalf("not a matching: %v", m)
			}
			l[e[0]], rr[e[1]] = true, true
		}
		if want := bruteMatching(edges); len(m) != want {
			t.Fatalf("matching of size %d, largest %d", len(m), want)
		}
	}
}
