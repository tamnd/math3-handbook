package dijkstra

import (
	"math/rand/v2"
	"slices"
	"testing"
)

// The graph of the chapter, with s, a, b, c, d, t as 0, ..., 5.
func example() Graph {
	g := make(Graph, 6)
	for _, e := range [][3]int{{0, 1, 4}, {0, 2, 1}, {2, 1, 2}, {1, 3, 5}, {2, 3, 8}, {2, 4, 10}, {3, 4, 2},
		{3, 5, 6}, {4, 5, 3}} {
		g.AddEdge(e[0], e[1], e[2])
	}
	return g
}

func TestExample(t *testing.T) {
	dist, prev, order := ShortestPaths(example(), 0)
	if !slices.Equal(dist, []int{0, 3, 1, 8, 10, 13}) {
		t.Errorf("dist = %v", dist)
	}
	if !slices.Equal(order, []int{0, 2, 1, 3, 4, 5}) {
		t.Errorf("order = %v", order)
	}
	if p := Path(prev, 0, 5); !slices.Equal(p, []int{0, 2, 1, 3, 4, 5}) {
		t.Errorf("path to t = %v", p)
	}
}

// floyd returns all distances by the algorithm of Floyd and Warshall, as a check.
func floyd(g Graph) [][]int {
	n := len(g)
	d := make([][]int, n)
	for i := range d {
		d[i] = make([]int, n)
		for j := range d[i] {
			d[i][j] = Inf
		}
		d[i][i] = 0
		for _, e := range g[i] {
			d[i][e.To] = min(d[i][e.To], e.W)
		}
	}
	for k := range n {
		for i := range n {
			for j := range n {
				if d[i][k] != Inf && d[k][j] != Inf && d[i][k]+d[k][j] < d[i][j] {
					d[i][j] = d[i][k] + d[k][j]
				}
			}
		}
	}
	return d
}

func TestRandomGraphs(t *testing.T) {
	rng := rand.New(rand.NewPCG(16, 6))
	for trial := 0; trial < 200; trial++ {
		n := 1 + rng.IntN(12)
		g := make(Graph, n)
		for u := range n {
			for v := u + 1; v < n; v++ {
				if rng.IntN(3) == 0 {
					g.AddEdge(u, v, rng.IntN(10))
				}
			}
		}
		want := floyd(g)
		for s := range n {
			dist, prev, _ := ShortestPaths(g, s)
			if !slices.Equal(dist, want[s]) {
				t.Fatalf("trial %d, s = %d: dist = %v, want %v", trial, s, dist, want[s])
			}
			for v := range n {
				p := Path(prev, s, v)
				if (p == nil) != (dist[v] == Inf) {
					t.Fatalf("trial %d: path %v for distance %d", trial, p, dist[v])
				}
				// The path has the length dist[v].
				length := 0
				for i := 1; i < len(p); i++ {
					w := Inf
					for _, e := range g[p[i-1]] {
						if e.To == p[i] {
							w = min(w, e.W)
						}
					}
					length += w
				}
				if p != nil && length != dist[v] {
					t.Fatalf("trial %d: path %v has length %d, want %d", trial, p, length, dist[v])
				}
			}
		}
	}
}
