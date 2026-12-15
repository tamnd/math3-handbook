// Package coloring colors the vertices of graphs, as in D3, Chapter 5: the order of least degrees, Brooks's
// theorem in the proof of Lovász, the girth, the chromatic polynomial by deletion and contraction, and the
// perfect elimination orders of chordal graphs by lexicographic breadth-first search. The greedy coloring and the
// exact chromatic number come from examples/D1/coloring.
package coloring

import (
	"math/big"
	"slices"

	d1col "github.com/tamnd/math3-handbook/examples/D1/coloring"
	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// Degeneracy returns the least d such that every subgraph of g has a vertex of degree at most d, and an order
// of the vertices in which each vertex has at most d neighbours before it. Greedy in this order uses at most
// d + 1 colors. It removes a vertex of least degree again and again, and puts it last among those left.
func Degeneracy(g *graphs.Graph) (order []int, d int) {
	// region degeneracy
	n := g.N()
	deg := g.Degrees()
	gone := make([]bool, n)
	order = make([]int, n)
	for i := n - 1; i >= 0; i-- {
		v := -1 // a vertex of least degree among those left
		for u := 0; u < n; u++ {
			if !gone[u] && (v < 0 || deg[u] < deg[v]) {
				v = u
			}
		}
		d = max(d, deg[v])
		gone[v] = true
		order[i] = v
		for _, w := range g.Neighbors(v) {
			if !gone[w] {
				deg[w]--
			}
		}
	}
	return order, d
	// endregion
}

// MaxDegree returns the largest degree of g.
func MaxDegree(g *graphs.Graph) int {
	d := 0
	for v := 0; v < g.N(); v++ {
		d = max(d, g.Degree(v))
	}
	return d
}

// connectedWithout reports whether g minus the vertices in gone is connected (and not empty).
func connectedWithout(g *graphs.Graph, gone ...int) bool {
	n := g.N()
	seen := make([]bool, n)
	left := n
	for _, v := range gone {
		if v >= 0 && !seen[v] {
			seen[v] = true
			left--
		}
	}
	if left == 0 {
		return false
	}
	return len(farFirst(g, -1, seen)) == left
}

// farFirst runs a breadth-first search from r in g minus the vertices marked in gone (from the first vertex left
// when r < 0) and returns the vertices it reaches in the reverse order: farther vertices first, r last. Each
// vertex other than r has a neighbour after it, its parent in the search tree. The slice gone is changed.
func farFirst(g *graphs.Graph, r int, gone []bool) []int {
	if r < 0 {
		r = slices.Index(gone, false)
	}
	gone[r] = true
	queue := []int{r}
	for i := 0; i < len(queue); i++ {
		for _, w := range g.Neighbors(queue[i]) {
			if !gone[w] {
				gone[w] = true
				queue = append(queue, w)
			}
		}
	}
	slices.Reverse(queue)
	return queue
}

// Brooks colors a connected graph g with at most maxdeg colors, by greedy in the orders of Lovász's proof. It
// returns nil when g is not connected, complete or an odd cycle.
func Brooks(g *graphs.Graph) []int {
	n := g.N()
	if n == 0 || !connectedWithout(g) || g.M() == n*(n-1)/2 {
		return nil
	}
	delta := MaxDegree(g)
	if delta <= 2 { // a path or a cycle
		c, ok := d1col.TwoColor(g)
		if !ok {
			return nil
		}
		return c
	}
	// region brooks
	for r := 0; r < n; r++ {
		if g.Degree(r) < delta { // not regular: color r last
			return d1col.Greedy(g, farFirst(g, r, make([]bool, n)))
		}
	}
	for v := 0; v < n; v++ {
		if !connectedWithout(g, v) { // a cut vertex
			return byCutVertex(g, v)
		}
	}
	for x := 0; x < n; x++ { // 2-connected and regular
		nb := g.Neighbors(x)
		for i, y := range nb {
			for _, z := range nb[i+1:] {
				if !g.HasEdge(y, z) && connectedWithout(g, y, z) {
					gone := make([]bool, n)
					gone[y], gone[z] = true, true
					order := append([]int{y, z}, farFirst(g, x, gone)...)
					return d1col.Greedy(g, order) // y and z get color 0
				}
			}
		}
	}
	// endregion
	return nil // not reached: Lovász's proof shows that x, y, z exist
}

// byCutVertex colors g, which has the cut vertex v, part by part. Each part is a component of g - v with v
// added; v has degree less than maxdeg there, so v can come last. The colors of each part are then renamed so
// that v gets the color 0 in all parts.
func byCutVertex(g *graphs.Graph, v int) []int {
	n := g.N()
	c := make([]int, n)
	gone := make([]bool, n)
	gone[v] = true
	for s := 0; s < n; s++ {
		if gone[s] {
			continue
		}
		part := append(farFirst(g, s, gone), v)
		h := g.Induced(part) // the vertex i of h is part[i]
		hc := d1col.Greedy(h, farFirst(h, len(part)-1, make([]bool, len(part))))
		cv := hc[len(part)-1]
		for i, u := range part {
			switch hc[i] {
			case cv:
				c[u] = 0
			case 0:
				c[u] = cv
			default:
				c[u] = hc[i]
			}
		}
	}
	return c
}

// Girth returns the length of a shortest cycle of g, or 0 when g has no cycle. A breadth-first search from s
// meets an edge vw outside its tree; then dist(v) + dist(w) + 1 bounds the girth, with equality for some s on a
// shortest cycle.
func Girth(g *graphs.Graph) int {
	n := g.N()
	best := 0
	for s := 0; s < n; s++ {
		dist := make([]int, n)
		parent := make([]int, n)
		for v := range dist {
			dist[v] = -1
		}
		dist[s], parent[s] = 0, -1
		queue := []int{s}
		for i := 0; i < len(queue); i++ {
			v := queue[i]
			for _, w := range g.Neighbors(v) {
				switch {
				case dist[w] < 0:
					dist[w], parent[w] = dist[v]+1, v
					queue = append(queue, w)
				case w != parent[v]:
					if l := dist[v] + dist[w] + 1; best == 0 || l < best {
						best = l
					}
				}
			}
		}
	}
	return best
}

// ChromaticPolynomial returns the coefficients of the chromatic polynomial P(G, k) of g: p[i] is the
// coefficient of k^i. It uses deletion and contraction, so the time grows like 2^m; it suits small graphs.
func ChromaticPolynomial(g *graphs.Graph) []*big.Int {
	return chrom(g.N(), g.Edges())
}

func chrom(n int, edges [][2]int) []*big.Int {
	// region chrompoly
	p := make([]*big.Int, n+1)
	for i := range p {
		p[i] = new(big.Int)
	}
	if len(edges) == 0 { // n vertices and no edge: k^n
		p[n].SetInt64(1)
		return p
	}
	u, v := edges[0][0], edges[0][1]
	rest := edges[1:]
	// G / e: v merges into u, and the last vertex n-1 takes the number v
	merged := [][2]int{}
	seen := map[[2]int]bool{}
	for _, e := range rest {
		a, b := e[0], e[1]
		if a == v {
			a = u
		}
		if b == v {
			b = u
		}
		if a == n-1 {
			a = v
		}
		if b == n-1 {
			b = v
		}
		f := [2]int{min(a, b), max(a, b)}
		if !seen[f] { // two edges to the same vertex become one
			seen[f] = true
			merged = append(merged, f)
		}
	}
	del, con := chrom(n, rest), chrom(n-1, merged)
	for i := range del {
		p[i].Set(del[i])
		if i < len(con) {
			p[i].Sub(p[i], con[i]) // P(G) = P(G - e) - P(G / e)
		}
	}
	return p
	// endregion
}

// Eval returns the value of the polynomial with the coefficients p at k.
func Eval(p []*big.Int, k int64) *big.Int {
	s := new(big.Int)
	for i := len(p) - 1; i >= 0; i-- { // Horner's rule
		s.Mul(s, big.NewInt(k))
		s.Add(s, p[i])
	}
	return s
}

// LexBFS returns the vertices in the order of a lexicographic breadth-first search. Each vertex gets the list
// of the numbers n, n-1, ... of its neighbours that were chosen before it, and the next vertex is one with the
// largest list. For a chordal graph, the reverse of this order is a perfect elimination order. This simple
// version takes time proportional to n^2 times the length of a list.
func LexBFS(g *graphs.Graph) []int {
	// region lexbfs
	n := g.N()
	label := make([][]int, n)
	done := make([]bool, n)
	order := make([]int, 0, n)
	for i := n; i > 0; i-- {
		best := -1 // a vertex left with the largest label
		for v := 0; v < n; v++ {
			if !done[v] && (best < 0 || slices.Compare(label[v], label[best]) > 0) {
				best = v
			}
		}
		done[best] = true
		order = append(order, best)
		for _, w := range g.Neighbors(best) {
			if !done[w] {
				label[w] = append(label[w], i)
			}
		}
	}
	return order
	// endregion
}

// IsPEO reports whether order is a perfect elimination order of g: for each vertex, its neighbours that come
// later in the order form a clique.
func IsPEO(g *graphs.Graph, order []int) bool {
	pos := make([]int, g.N())
	for i, v := range order {
		pos[v] = i
	}
	for _, v := range order {
		var later []int
		for _, w := range g.Neighbors(v) {
			if pos[w] > pos[v] {
				later = append(later, w)
			}
		}
		for i, a := range later {
			for _, b := range later[i+1:] {
				if !g.HasEdge(a, b) {
					return false
				}
			}
		}
	}
	return true
}

// Chordal reports whether g is chordal, by the reverse of LexBFS.
func Chordal(g *graphs.Graph) bool {
	order := LexBFS(g)
	slices.Reverse(order)
	return IsPEO(g, order)
}

// ChordalColor colors a chordal graph with omega(g) colors: greedy in the LexBFS order, the reverse of a
// perfect elimination order, sees a clique of colored neighbours at each vertex.
func ChordalColor(g *graphs.Graph) []int {
	return d1col.Greedy(g, LexBFS(g))
}
