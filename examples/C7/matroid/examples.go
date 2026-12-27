package matroid

import "math/rand/v2"

// graph makes a graph with the vertices 1, ..., n from a list of pairs. In the program they are 0, ..., n-1.
func graph(n int, pairs ...[2]int) Graphic {
	g := Graphic{N: n}
	for _, p := range pairs {
		g.Edges = append(g.Edges, Edge{U: p[0] - 1, V: p[1] - 1})
	}
	return g
}

// Opening returns the graph of Section 8.1 with the edges a, ..., i and their colors 1, ..., 5.
func Opening() (Graphic, []int) {
	g := graph(6, [2]int{1, 2}, [2]int{1, 4}, [2]int{1, 5}, [2]int{2, 3}, [2]int{2, 5}, [2]int{3, 5}, [2]int{3, 6}, [2]int{4, 5}, [2]int{5, 6})
	return g, []int{1, 2, 3, 4, 2, 1, 4, 5, 4}
}

// Repainted returns the same graph after the edge f has got the color 4.
func Repainted() (Graphic, []int) {
	g, color := Opening()
	color[5] = 4
	return g, color
}

// Shortcut returns a graph with five edges x0, y1, x1, y2, x2 and their colors, where x1 and x2 are parallel.
func Shortcut() (Graphic, []int) {
	return graph(4, [2]int{3, 4}, [2]int{1, 2}, [2]int{1, 3}, [2]int{2, 3}, [2]int{1, 3}), []int{1, 1, 2, 2, 3}
}

// Five returns the graph of Section 8.8 with the edges a, ..., e, their colors and their weights.
func Five() (Graphic, []int, []int) {
	return graph(4, [2]int{1, 2}, [2]int{1, 3}, [2]int{2, 3}, [2]int{2, 4}, [2]int{3, 4}), []int{3, 1, 2, 2, 1}, []int{1, 6, 2, 1, 2}
}

// Complete returns the complete graph.
func Complete(n int) Graphic {
	g := Graphic{N: n}
	for v := range n {
		for u := range v {
			g.Edges = append(g.Edges, Edge{U: u, V: v})
		}
	}
	return g
}

// Petersen returns the graph of Petersen: a cycle 1, ..., 5, a star 6, ..., 10, and the edges between them.
func Petersen() Graphic {
	g := Graphic{N: 10}
	for i := range 5 {
		g.Edges = append(g.Edges, Edge{U: i, V: (i + 1) % 5}, Edge{U: i, V: i + 5}, Edge{U: 5 + i, V: 5 + (i+2)%5})
	}
	return g
}

// Random returns a graph with m different edges on n vertices, and a random one of n-1 colors for each edge.
func Random(n, m int, rng *rand.Rand) (Graphic, []int) {
	all := Complete(n)
	g := Graphic{N: n}
	color := make([]int, m)
	for i, e := range rng.Perm(len(all.Edges))[:m] {
		g.Edges = append(g.Edges, all.Edges[e])
		color[i] = rng.IntN(n - 1)
	}
	return g, color
}

// Cost is a row of the table of Section 8.9: sums over some random graphs.
type Cost struct {
	N, M, Graphs          int
	Size, Rounds, Longest int // sizes of the solutions, searches, and the largest number of elements of a path
	Asked, Bound          int // questions to both matroids, and the bound 2 (r+1)^2 |E|
}

// Measure runs the algorithm on random graphs.
func Measure(n, m, graphs int, seed uint64) Cost {
	rng := rand.New(rand.NewPCG(8, seed))
	c := Cost{N: n, M: m, Graphs: graphs}
	for range graphs {
		g, color := Random(n, m, rng)
		m1, m2 := &Counter{M: g}, &Counter{M: Colors(color)}
		I, _, rounds := Intersect(m1, m2)
		c.Size += len(I)
		c.Rounds += len(rounds)
		c.Asked += m1.Asked + m2.Asked
		c.Bound += 2 * (len(I) + 1) * (len(I) + 1) * m
		for _, r := range rounds {
			c.Longest = max(c.Longest, len(r.Path))
		}
	}
	return c
}

// Trial is a row of the table of the exercise on random graphs.
type Trial struct{ M, Possible, Trees, Greedy int }

// Try makes random graphs with n vertices and m edges. It counts those that are connected and have all n-1 colors, those
// with a spanning tree of all colors, and those where one greedy pass finds such a tree.
func Try(n, m, graphs int, seed uint64) Trial {
	rng := rand.New(rand.NewPCG(8, seed))
	t := Trial{M: m}
	for range graphs {
		g, color := Random(n, m, rng)
		c := Colors(color)
		if Rank(g, All(m)) < n-1 || Rank(c, All(m)) < n-1 {
			continue
		}
		t.Possible++
		start := Greedy(g, c, All(m))
		if len(start) == n-1 {
			t.Greedy++
		}
		if I, _, _ := IntersectFrom(g, c, start); len(I) == n-1 {
			t.Trees++
		}
	}
	return t
}
