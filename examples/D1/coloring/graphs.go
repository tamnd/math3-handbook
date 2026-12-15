package coloring

import "github.com/tamnd/math3-handbook/examples/D1/graphs"

// FromEdges builds a graph on n vertices from a list of edges. It panics on a loop or a repeated edge.
func FromEdges(n int, edges [][2]int) *graphs.Graph {
	g := graphs.New(n)
	for _, e := range edges {
		if err := g.AddEdge(e[0], e[1]); err != nil {
			panic(err)
		}
	}
	return g
}

// Wheel returns the cycle C_n on 0, ..., n-1 with a hub n joined to all of them.
func Wheel(n int) *graphs.Graph {
	var es [][2]int
	for i := 0; i < n; i++ {
		es = append(es, [2]int{i, (i + 1) % n}, [2]int{i, n})
	}
	return FromEdges(n+1, es)
}

// Crown returns the crown graph on 2m vertices: a_i = i and b_i = m + i, with a_i b_j an edge when i != j.
// Greedy in the order a_0, b_0, a_1, b_1, ... uses m colors, though two colors suffice.
func Crown(m int) *graphs.Graph {
	var es [][2]int
	for i := 0; i < m; i++ {
		for j := 0; j < m; j++ {
			if i != j {
				es = append(es, [2]int{i, m + j})
			}
		}
	}
	return FromEdges(2*m, es)
}

// Mycielski returns the Mycielski graph of g: the vertices v, the copies v' = n + v, and a hub w = 2n, with uv',
// u'v for each edge uv, and v'w for each v.
func Mycielski(g *graphs.Graph) *graphs.Graph {
	n := g.N()
	var es [][2]int
	for _, e := range g.Edges() {
		u, v := e[0], e[1]
		es = append(es, [2]int{u, v}, [2]int{u, n + v}, [2]int{n + u, v})
	}
	for u := 0; u < n; u++ {
		es = append(es, [2]int{n + u, 2 * n})
	}
	return FromEdges(2*n+1, es)
}
