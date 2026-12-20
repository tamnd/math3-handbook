// Package deletion makes random objects and repairs them, as in D4, Chapter 2: a coloring of the edges of K_n
// with no monochromatic K_k after the deletion of one vertex from each bad k-set, dominating sets by a random
// set and a repair step and by the greedy method, and the crossings of a drawing with straight edges.
package deletion

import (
	"math"
	"math/rand/v2"
)

// Graph is a simple graph on the vertices 0, ..., N-1, stored as an adjacency matrix and as lists.
type Graph struct {
	N   int
	adj [][]bool
	nbr [][]int
}

// NewGraph returns the graph on n vertices with no edges.
func NewGraph(n int) *Graph {
	g := &Graph{N: n, adj: make([][]bool, n), nbr: make([][]int, n)}
	for v := range g.adj {
		g.adj[v] = make([]bool, n)
	}
	return g
}

// AddEdge joins u and v. It ignores loops and edges that are there already.
func (g *Graph) AddEdge(u, v int) {
	if u == v || g.adj[u][v] {
		return
	}
	g.adj[u][v], g.adj[v][u] = true, true
	g.nbr[u] = append(g.nbr[u], v)
	g.nbr[v] = append(g.nbr[v], u)
}

// HasEdge reports whether u and v are adjacent.
func (g *Graph) HasEdge(u, v int) bool { return g.adj[u][v] }

// Neighbors returns the neighbors of v.
func (g *Graph) Neighbors(v int) []int { return g.nbr[v] }

// MinDegree returns the least degree of g.
func (g *Graph) MinDegree() int {
	d := g.N
	for v := 0; v < g.N; v++ {
		d = min(d, len(g.nbr[v]))
	}
	return d
}

// Random returns a graph of G(n, p), drawn with rng.
func Random(n int, p float64, rng *rand.Rand) *Graph {
	g := NewGraph(n)
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if rng.Float64() < p {
				g.AddEdge(u, v)
			}
		}
	}
	return g
}

// Grid returns the grid graph with r rows and c columns. The vertex in row i and column j is i*c + j.
func Grid(r, c int) *Graph {
	g := NewGraph(r * c)
	for i := 0; i < r; i++ {
		for j := 0; j < c; j++ {
			if j+1 < c {
				g.AddEdge(i*c+j, i*c+j+1)
			}
			if i+1 < r {
				g.AddEdge(i*c+j, (i+1)*c+j)
			}
		}
	}
	return g
}

// RandomColoring colors each edge of K_n with 0 or 1, each color with probability 1/2. The color of the edge
// uv is color[u][v] = color[v][u].
func RandomColoring(n int, rng *rand.Rand) [][]int {
	color := make([][]int, n)
	for u := range color {
		color[u] = make([]int, n)
	}
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			c := rng.IntN(2)
			color[u][v], color[v][u] = c, c
		}
	}
	return color
}

// subsets calls f with each k-subset of {0, ..., n-1}, in lexicographic order. The slice is reused.
func subsets(n, k int, f func(s []int)) {
	if k > n || k < 0 {
		return
	}
	s := make([]int, k)
	for i := range s {
		s[i] = i
	}
	for {
		f(s)
		i := k - 1
		for i >= 0 && s[i] == n-k+i {
			i--
		}
		if i < 0 {
			return
		}
		s[i]++
		for j := i + 1; j < k; j++ {
			s[j] = s[j-1] + 1
		}
	}
}

// Monochromatic reports whether all edges inside the set s have the same color.
func Monochromatic(color [][]int, s []int) bool {
	c := color[s[0]][s[1]]
	for i := 0; i < len(s); i++ {
		for j := i + 1; j < len(s); j++ {
			if color[s[i]][s[j]] != c {
				return false
			}
		}
	}
	return true
}

// RamseyRepair colors the edges of K_n at random and deletes the last vertex of each monochromatic k-set
// that has no deleted vertex yet. It returns the coloring, the vertices that are kept, and the number of
// monochromatic k-sets before the deletion.
func RamseyRepair(n, k int, rng *rand.Rand) (color [][]int, kept []int, bad int) {
	// region ramsey-repair
	color = RandomColoring(n, rng)
	deleted := make([]bool, n)
	subsets(n, k, func(s []int) {
		if !Monochromatic(color, s) {
			return
		}
		bad++
		for _, v := range s {
			if deleted[v] {
				return // this k-set has lost a vertex already
			}
		}
		deleted[s[k-1]] = true
	})
	for v := 0; v < n; v++ {
		if !deleted[v] {
			kept = append(kept, v)
		}
	}
	return color, kept, bad
	// endregion
}

// CountMonochromatic returns the number of monochromatic k-subsets of the vertex set vs.
func CountMonochromatic(color [][]int, vs []int, k int) int {
	count := 0
	t := make([]int, k)
	subsets(len(vs), k, func(s []int) {
		for i, j := range s {
			t[i] = vs[j]
		}
		if Monochromatic(color, t) {
			count++
		}
	})
	return count
}

// IsDominating reports whether every vertex of g is in d or has a neighbor in d.
func IsDominating(g *Graph, d []int) bool {
	seen := make([]bool, g.N)
	for _, v := range d {
		seen[v] = true
		for _, w := range g.Neighbors(v) {
			seen[w] = true
		}
	}
	for _, s := range seen {
		if !s {
			return false
		}
	}
	return true
}

// DominatingBound returns n(1 + ln(delta + 1))/(delta + 1), the bound of the theorem for g.
func DominatingBound(g *Graph) float64 {
	d := float64(g.MinDegree() + 1)
	return float64(g.N) * (1 + math.Log(d)) / d
}

// RandomDominating puts each vertex into a set X with probability p, and then adds each vertex that is not in
// X and has no neighbor in X. It returns X and the set Y of added vertices. Together they dominate g.
func RandomDominating(g *Graph, p float64, rng *rand.Rand) (x, y []int) {
	// region dominating
	in := make([]bool, g.N)
	for v := 0; v < g.N; v++ {
		if rng.Float64() < p {
			in[v] = true
			x = append(x, v)
		}
	}
	for v := 0; v < g.N; v++ {
		if in[v] {
			continue
		}
		covered := false
		for _, w := range g.Neighbors(v) {
			if in[w] {
				covered = true
				break
			}
		}
		if !covered {
			y = append(y, v)
		}
	}
	return x, y
	// endregion
}

// GreedyDominating adds, again and again, a vertex that dominates the most vertices that are not dominated
// yet, the first such vertex on a tie, until all vertices are dominated.
func GreedyDominating(g *Graph) []int {
	// region greedy-dominating
	dominated := make([]bool, g.N)
	left := g.N
	var d []int
	for left > 0 {
		best, gain := -1, -1
		for v := 0; v < g.N; v++ {
			c := 0
			if !dominated[v] {
				c++
			}
			for _, w := range g.Neighbors(v) {
				if !dominated[w] {
					c++
				}
			}
			if c > gain {
				best, gain = v, c
			}
		}
		d = append(d, best)
		for _, w := range append([]int{best}, g.Neighbors(best)...) {
			if !dominated[w] {
				dominated[w] = true
				left--
			}
		}
	}
	return d
	// endregion
}

// Point is a point of the plane.
type Point struct{ X, Y float64 }

// orient returns the sign of the turn from a to b to c: 1 to the left, -1 to the right, 0 on a line.
func orient(a, b, c Point) int {
	t := (b.X-a.X)*(c.Y-a.Y) - (b.Y-a.Y)*(c.X-a.X)
	switch {
	case t > 1e-12:
		return 1
	case t < -1e-12:
		return -1
	}
	return 0
}

// Crossings returns the number of pairs of edges that cross in the drawing with the vertices at pts and
// straight edges. Two edges cross when they have no common end and each separates the ends of the other.
func Crossings(pts []Point, edges [][2]int) int {
	// region crossings
	count := 0
	for i, e := range edges {
		for _, f := range edges[i+1:] {
			if e[0] == f[0] || e[0] == f[1] || e[1] == f[0] || e[1] == f[1] {
				continue // edges with a common end do not cross
			}
			a, b, c, d := pts[e[0]], pts[e[1]], pts[f[0]], pts[f[1]]
			if orient(a, b, c)*orient(a, b, d) < 0 && orient(c, d, a)*orient(c, d, b) < 0 {
				count++
			}
		}
	}
	return count
	// endregion
}

// CompleteEdges returns the edges of K_n.
func CompleteEdges(n int) [][2]int {
	var edges [][2]int
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			edges = append(edges, [2]int{u, v})
		}
	}
	return edges
}

// RegularPolygon returns the corners of a regular polygon with n corners on the unit circle.
func RegularPolygon(n int) []Point {
	pts := make([]Point, n)
	for i := range pts {
		t := 2 * math.Pi * float64(i) / float64(n)
		pts[i] = Point{math.Cos(t), math.Sin(t)}
	}
	return pts
}
