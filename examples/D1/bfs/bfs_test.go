package bfs

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

func random(r *rand.Rand, n int, p float64) *graphs.Graph {
	g := graphs.New(n)
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if r.Float64() < p {
				_ = g.AddEdge(u, v)
			}
		}
	}
	return g
}

// floyd returns all distances by the Floyd-Warshall recurrence, with -1 for no path.
func floyd(g *graphs.Graph) [][]int {
	n := g.N()
	const inf = 1 << 30
	d := make([][]int, n)
	for u := range d {
		d[u] = make([]int, n)
		for v := range d[u] {
			d[u][v] = inf
		}
		d[u][u] = 0
		for _, v := range g.Neighbors(u) {
			d[u][v] = 1
		}
	}
	for w := 0; w < n; w++ {
		for u := 0; u < n; u++ {
			for v := 0; v < n; v++ {
				d[u][v] = min(d[u][v], d[u][w]+d[w][v])
			}
		}
	}
	for u := range d {
		for v := range d[u] {
			if d[u][v] == inf {
				d[u][v] = -1
			}
		}
	}
	return d
}

func TestDistances(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.Intn(14)
		g := random(r, n, r.Float64()*0.5)
		all := floyd(g)
		for s := 0; s < n; s++ {
			dist, _ := Search(g, s)
			for v := 0; v < n; v++ {
				if dist[v] != all[s][v] {
					t.Fatalf("n=%d s=%d v=%d: bfs %d, floyd %d", n, s, v, dist[v], all[s][v])
				}
				p := Path(g, s, v)
				if (p == nil) != (dist[v] < 0) || (p != nil && (len(p) != dist[v]+1 || p[0] != s || p[len(p)-1] != v)) {
					t.Fatalf("bad path %v from %d to %d", p, s, v)
				}
				for i := 1; i < len(p); i++ {
					if !g.HasEdge(p[i-1], p[i]) {
						t.Fatalf("path %v uses a non-edge", p)
					}
				}
			}
		}
		comp, k := Components(g)
		seen := map[int]bool{}
		for u := 0; u < n; u++ {
			seen[comp[u]] = true
			for v := 0; v < n; v++ {
				if (comp[u] == comp[v]) != (all[u][v] >= 0) {
					t.Fatalf("components wrong at %d %d", u, v)
				}
			}
		}
		if len(seen) != k {
			t.Fatalf("%d components, %d numbers", k, len(seen))
		}
	}
}

func bipartiteBrute(g *graphs.Graph) bool {
	n := g.N()
	for mask := 0; mask < 1<<n; mask++ {
		ok := true
		for _, e := range g.Edges() {
			if (mask>>e[0])&1 == (mask>>e[1])&1 {
				ok = false
				break
			}
		}
		if ok {
			return true
		}
	}
	return false
}

func TestTwoColour(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 2000; trial++ {
		n := 1 + r.Intn(10)
		g := random(r, n, r.Float64()*0.4)
		colour, odd := TwoColour(g)
		if (colour != nil) != bipartiteBrute(g) || (colour == nil) == (odd == nil) {
			t.Fatalf("wrong answer on %v", g.Edges())
		}
		for _, e := range g.Edges() {
			if colour != nil && colour[e[0]] == colour[e[1]] {
				t.Fatalf("edge %v has one colour", e)
			}
		}
		if odd != nil {
			seen := map[int]bool{}
			for i, v := range odd {
				if seen[v] || !g.HasEdge(v, odd[(i+1)%len(odd)]) {
					t.Fatalf("not a cycle: %v", odd)
				}
				seen[v] = true
			}
			if len(odd)%2 == 0 || len(odd) < 3 {
				t.Fatalf("not odd: %v", odd)
			}
		}
	}
	if c, _ := TwoColour(graphs.Petersen()); c != nil {
		t.Fatal("the Petersen graph has 5-cycles")
	}
	if c, _ := TwoColour(graphs.Hypercube(4)); c == nil {
		t.Fatal("Q_4 is bipartite")
	}
}

func TestMaze(t *testing.T) {
	g, w := Maze([]string{
		"S.#",
		"#..",
		"#.E",
	})
	if w != 3 || g.M() != 6 {
		t.Fatalf("w=%d m=%d", w, g.M())
	}
	if p := Path(g, 0, 8); len(p) != 5 {
		t.Fatalf("path %v", p)
	}
}
