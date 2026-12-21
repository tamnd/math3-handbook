// Package dependent finds rich sets of vertices by dependent random choice, as in D4, Chapter 6: the common
// neighborhood of a few random vertices, the deletion of one vertex from each r-set with few common neighbors,
// and the greedy embedding of a bipartite graph into a set whose small subsets have many common neighbors.
package dependent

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

// Edges returns the number of edges of g.
func (g *Graph) Edges() int {
	s := 0
	for v := 0; v < g.N; v++ {
		s += len(g.nbr[v])
	}
	return s / 2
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

// RandomBipartite returns a random bipartite graph on 2n vertices. The part X is 0, ..., n-1, the part Y is
// n, ..., 2n-1, and each pair x, y with x in X and y in Y is an edge with probability p, independently.
func RandomBipartite(n int, p float64, rng *rand.Rand) *Graph {
	g := NewGraph(2 * n)
	for x := 0; x < n; x++ {
		for y := n; y < 2*n; y++ {
			if rng.Float64() < p {
				g.AddEdge(x, y)
			}
		}
	}
	return g
}

// Hypercube returns the cube Q_d. Its vertices are the numbers 0, ..., 2^d - 1, and two of them are adjacent
// when they differ in one bit.
func Hypercube(d int) *Graph {
	g := NewGraph(1 << uint(d))
	for v := 0; v < g.N; v++ {
		for i := 0; i < d; i++ {
			g.AddEdge(v, v^(1<<uint(i)))
		}
	}
	return g
}

// CommonNeighbors returns the vertices adjacent to every vertex of s, in increasing order. For the empty set
// it returns all vertices.
func (g *Graph) CommonNeighbors(s []int) []int {
	var c []int
	for v := 0; v < g.N; v++ {
		all := true
		for _, u := range s {
			if !g.adj[u][v] {
				all = false
				break
			}
		}
		if all {
			c = append(c, v)
		}
	}
	return c
}

// Subsets calls fn on each r-subset of 0, ..., n-1, as a list in increasing order. It stops
// when fn returns false.
func Subsets(n, r int, fn func(pos []int) bool) {
	if r < 0 || r > n {
		return
	}
	pos := make([]int, r)
	for i := range pos {
		pos[i] = i
	}
	for {
		if !fn(pos) {
			return
		}
		i := r - 1
		for i >= 0 && pos[i] == n-r+i {
			i--
		}
		if i < 0 {
			return
		}
		pos[i]++
		for j := i + 1; j < r; j++ {
			pos[j] = pos[j-1] + 1
		}
	}
}

// Choose picks t vertices of pool uniformly at random, with repetition, and takes their common neighborhood A.
// Then it goes through the r-subsets of A in order. When an r-subset has fewer than m common neighbors and all
// its vertices are still in the set, it removes the last of them. It returns T, A and the set U that remains.
// It needs r >= 1, and a nonempty pool when t > 0.
func Choose(g *Graph, pool []int, t, r, m int, rng *rand.Rand) (tset, a, u []int) {
	// region choose
	tset = make([]int, t)
	for i := range tset {
		tset[i] = pool[rng.IntN(len(pool))]
	}
	a = g.CommonNeighbors(tset)
	gone := make([]bool, len(a))
	s := make([]int, r)
	Subsets(len(a), r, func(pos []int) bool {
		for i, p := range pos {
			if gone[p] {
				return true
			}
			s[i] = a[p]
		}
		if len(g.CommonNeighbors(s)) < m {
			gone[pos[r-1]] = true
		}
		return true
	})
	for i, v := range a {
		if !gone[i] {
			u = append(u, v)
		}
	}
	// endregion
	return tset, a, u
}

// Rich reports whether every r-subset of u has at least m common neighbors in g.
func Rich(g *Graph, u []int, r, m int) bool {
	ok := true
	s := make([]int, r)
	Subsets(len(u), r, func(pos []int) bool {
		for i, p := range pos {
			s[i] = u[p]
		}
		if len(g.CommonNeighbors(s)) < m {
			ok = false
		}
		return ok
	})
	return ok
}

// BadSets returns the number of r-subsets of u with fewer than m common neighbors in g.
func BadSets(g *Graph, u []int, r, m int) int {
	bad := 0
	s := make([]int, r)
	Subsets(len(u), r, func(pos []int) bool {
		for i, p := range pos {
			s[i] = u[p]
		}
		if len(g.CommonNeighbors(s)) < m {
			bad++
		}
		return true
	})
	return bad
}

// Embed maps a bipartite graph H into g. The part A of H is 0, ..., a-1, the part B is a, ..., a+b-1, and
// hb[j] lists the neighbors in A of the vertex a+j. Embed sends the vertex i of A to u[i]. Then it sends each
// vertex of B, in order, to the first unused common neighbor of the images of its neighbors. It returns the
// map f, with f[v] the image of the vertex v of H, and ok = false when some vertex of B finds no free vertex.
func Embed(g *Graph, u []int, a int, hb [][]int) (f []int, ok bool) {
	if len(u) < a {
		return nil, false
	}
	// region embed
	used := make([]bool, g.N)
	f = make([]int, a+len(hb))
	for i := 0; i < a; i++ {
		f[i] = u[i]
		used[u[i]] = true
	}
	s := []int{}
	for j, nb := range hb {
		s = s[:0]
		for _, i := range nb {
			s = append(s, f[i])
		}
		found := false
		for _, w := range g.CommonNeighbors(s) {
			if !used[w] {
				f[a+j], used[w], found = w, true, true
				break
			}
		}
		if !found {
			return nil, false
		}
	}
	// endregion
	return f, true
}

// IsEmbedding reports whether f is an injective map from H into g that sends each edge of H to an edge of g.
// H is given as in Embed.
func IsEmbedding(g *Graph, a int, hb [][]int, f []int) bool {
	if len(f) != a+len(hb) {
		return false
	}
	seen := make(map[int]bool)
	for _, w := range f {
		if w < 0 || w >= g.N || seen[w] {
			return false
		}
		seen[w] = true
	}
	for j, nb := range hb {
		for _, i := range nb {
			if !g.HasEdge(f[i], f[a+j]) {
				return false
			}
		}
	}
	return true
}

// CompleteBipartite returns K_{s,t} in the form of Embed: s vertices in A, and t vertices in B, each joined to
// all of A.
func CompleteBipartite(s, t int) (a int, hb [][]int) {
	all := make([]int, s)
	for i := range all {
		all[i] = i
	}
	for j := 0; j < t; j++ {
		hb = append(hb, all)
	}
	return s, hb
}

// CubeParts returns Q_d in the form of Embed. The part A holds the words with an even number of ones, the part
// B those with an odd number, and each vertex of B has d neighbors in A. It also returns the word of each vertex.
func CubeParts(d int) (a int, hb [][]int, word []int) {
	index := make(map[int]int)
	for v := 0; v < 1<<uint(d); v++ {
		if parity(v) == 0 {
			index[v] = len(word)
			word = append(word, v)
		}
	}
	a = len(word)
	for v := 0; v < 1<<uint(d); v++ {
		if parity(v) == 1 {
			var nb []int
			for i := 0; i < d; i++ {
				nb = append(nb, index[v^(1<<uint(i))])
			}
			hb = append(hb, nb)
			word = append(word, v)
		}
	}
	return a, hb, word
}

func parity(v int) int {
	p := 0
	for ; v > 0; v &= v - 1 {
		p ^= 1
	}
	return p
}

// Subdivision returns the 1-subdivision of K_k in the form of Embed: k branch vertices in A, and one vertex in B
// for each pair i < j, joined to i and j.
func Subdivision(k int) (a int, hb [][]int) {
	for i := 0; i < k; i++ {
		for j := i + 1; j < k; j++ {
			hb = append(hb, []int{i, j})
		}
	}
	return k, hb
}

// Binomial returns the binomial coefficient C(n, r) as a float64.
func Binomial(n, r int) float64 {
	if r < 0 || r > n {
		return 0
	}
	c := 1.0
	for i := 0; i < r; i++ {
		c = c * float64(n-i) / float64(i+1)
	}
	return c
}

// LemmaBound returns d^t/n^(t-1) - C(n, r) (m/n)^t, the quantity of the lemma of dependent random choice for a
// graph with n vertices and average degree d.
func LemmaBound(n int, d float64, r, m, t int) float64 {
	nf := float64(n)
	return nf*math.Pow(d/nf, float64(t)) - Binomial(n, r)*math.Pow(float64(m)/nf, float64(t))
}

// BipartiteBound returns n (e/n^2)^t - C(n, r) (m/n)^t, the same quantity for a bipartite graph with n vertices
// in each part and e edges, when T is chosen in the part Y and the r-sets lie in the part X.
func BipartiteBound(n, e, r, m, t int) float64 {
	nf := float64(n)
	return nf*math.Pow(float64(e)/(nf*nf), float64(t)) - Binomial(n, r)*math.Pow(float64(m)/nf, float64(t))
}
