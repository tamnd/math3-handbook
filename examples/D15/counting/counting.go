// Package counting has the programs of D15 Chapter 10. It counts the
// matchings of small graphs exactly, by the recursion on the lowest vertex
// and, for grids, by a transfer method over the rows. It draws exactly
// uniform matchings from these counts, runs the product estimator with exact
// samplers and with a chain sampler for colourings, runs the estimator of
// Karp and Luby for formulas in disjunctive normal form, and runs the sampler
// of Jerrum, Valiant and Vazirani that turns an approximate counter into a
// sampler.
package counting

import (
	"math/big"
	"math/bits"
	"math/rand/v2"
)

// Graph is a simple graph on the vertices 0, ..., N-1, with its edges in a
// fixed order.
type Graph struct {
	N     int
	Adj   [][]int
	Edges [][2]int
}

// NewGraph returns the graph on n vertices with the given edges, in the given
// order.
func NewGraph(n int, edges [][2]int) *Graph {
	g := &Graph{N: n, Adj: make([][]int, n)}
	for _, e := range edges {
		g.Adj[e[0]] = append(g.Adj[e[0]], e[1])
		g.Adj[e[1]] = append(g.Adj[e[1]], e[0])
		g.Edges = append(g.Edges, e)
	}
	return g
}

// Path returns the path with n vertices and the edges {i, i+1} in order.
func Path(n int) *Graph {
	var e [][2]int
	for i := 0; i+1 < n; i++ {
		e = append(e, [2]int{i, i + 1})
	}
	return NewGraph(n, e)
}

// Cycle returns the cycle C_n.
func Cycle(n int) *Graph {
	var e [][2]int
	for i := 0; i < n; i++ {
		e = append(e, [2]int{i, (i + 1) % n})
	}
	return NewGraph(n, e)
}

// Complete returns K_n.
func Complete(n int) *Graph {
	var e [][2]int
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			e = append(e, [2]int{i, j})
		}
	}
	return NewGraph(n, e)
}

// CompleteBipartite returns K_{a,b}, with the sides 0, ..., a-1 and a, ...,
// a+b-1.
func CompleteBipartite(a, b int) *Graph {
	var e [][2]int
	for i := 0; i < a; i++ {
		for j := 0; j < b; j++ {
			e = append(e, [2]int{i, a + j})
		}
	}
	return NewGraph(a+b, e)
}

// Grid returns the r by c grid, with the vertex (i, j) numbered i*c + j and
// the edges in the order of rows.
func Grid(r, c int) *Graph {
	var e [][2]int
	for i := 0; i < r; i++ {
		for j := 0; j < c; j++ {
			v := i*c + j
			if j+1 < c {
				e = append(e, [2]int{v, v + 1})
			}
			if i+1 < r {
				e = append(e, [2]int{v, v + c})
			}
		}
	}
	return NewGraph(r*c, e)
}

// Prefix returns the graph G_i with the same vertices and the first i edges
// of g.
func (g *Graph) Prefix(i int) *Graph { return NewGraph(g.N, g.Edges[:i]) }

// MaxDegree returns the largest degree of g.
func (g *Graph) MaxDegree() int {
	d := 0
	for _, a := range g.Adj {
		d = max(d, len(a))
	}
	return d
}

// Counter counts the matchings of the subgraphs of g induced by sets of
// vertices, given as bit masks. It uses m(H) = m(H - v) + sum over the
// neighbours u of v in H of m(H - v - u), with v the lowest vertex of H.
type Counter struct {
	g    *Graph
	nb   []uint64
	memo map[uint64]*big.Int
}

// NewCounter returns a counter for g, which must have at most 64 vertices.
func NewCounter(g *Graph) *Counter {
	if g.N > 64 {
		panic("too many vertices")
	}
	c := &Counter{g: g, nb: make([]uint64, g.N), memo: map[uint64]*big.Int{0: big.NewInt(1)}}
	for v, a := range g.Adj {
		for _, u := range a {
			c.nb[v] |= 1 << uint(u)
		}
	}
	return c
}

// All returns the mask of all vertices.
func (c *Counter) All() uint64 {
	if c.g.N == 64 {
		return ^uint64(0)
	}
	return 1<<uint(c.g.N) - 1
}

// Count returns the number of matchings of the subgraph induced by the mask
// s.
func (c *Counter) Count(s uint64) *big.Int {
	if r, ok := c.memo[s]; ok {
		return r
	}
	v := bits.TrailingZeros64(s)
	rest := s &^ (1 << uint(v))
	r := new(big.Int).Set(c.Count(rest))
	for t := c.nb[v] & rest; t != 0; t &= t - 1 {
		u := bits.TrailingZeros64(t)
		r.Add(r, c.Count(rest&^(1<<uint(u))))
	}
	c.memo[s] = r
	return r
}

// CountMatchings returns the number of matchings of g.
func CountMatchings(g *Graph) *big.Int {
	c := NewCounter(g)
	return c.Count(c.All())
}

// MatchingsBySize returns the numbers of matchings of g with 0, 1, 2, ...
// edges.
func MatchingsBySize(g *Graph) []int64 {
	var rec func(s uint64) []int64
	nb := NewCounter(g).nb
	memo := map[uint64][]int64{}
	rec = func(s uint64) []int64 {
		if s == 0 {
			return []int64{1}
		}
		if r, ok := memo[s]; ok {
			return r
		}
		v := bits.TrailingZeros64(s)
		rest := s &^ (1 << uint(v))
		r := append([]int64(nil), rec(rest)...)
		for t := nb[v] & rest; t != 0; t &= t - 1 {
			u := bits.TrailingZeros64(t)
			p := rec(rest &^ (1 << uint(u)))
			for len(r) < len(p)+1 {
				r = append(r, 0)
			}
			for k, x := range p {
				r[k+1] += x
			}
		}
		memo[s] = r
		return r
	}
	return rec(NewCounter(g).All())
}

// GridMatchings returns the number of matchings of the r by c grid. It goes
// through the cells row by row and keeps, for each column, whether the next
// cell of that column is already covered by an edge from above.
func GridMatchings(r, c int) *big.Int {
	cur := map[uint64]*big.Int{0: big.NewInt(1)}
	add := func(m map[uint64]*big.Int, k uint64, x *big.Int) {
		if y, ok := m[k]; ok {
			y.Add(y, x)
		} else {
			m[k] = new(big.Int).Set(x)
		}
	}
	for i := 0; i < r; i++ {
		for j := 0; j < c; j++ {
			nxt := map[uint64]*big.Int{}
			bj := uint64(1) << uint(j)
			for s, x := range cur {
				if s&bj != 0 {
					add(nxt, s&^bj, x)
					continue
				}
				add(nxt, s, x)
				if i+1 < r {
					add(nxt, s|bj, x)
				}
				if j+1 < c && s&(bj<<1) == 0 {
					add(nxt, s|bj<<1, x)
				}
			}
			cur = nxt
		}
	}
	return cur[0]
}

// Matching is a set of edges, each with its smaller end first.
type Matching [][2]int

// Has reports whether m contains the edge e.
func (m Matching) Has(e [2]int) bool {
	a, b := min(e[0], e[1]), max(e[0], e[1])
	for _, f := range m {
		if f[0] == a && f[1] == b {
			return true
		}
	}
	return false
}

// Sample draws a uniform matching of the subgraph induced by s. It walks down
// the tree of the recursion: the lowest vertex v stays single, or is matched
// to a neighbour u, with the chances m(H - v)/m(H) and m(H - v - u)/m(H).
// This is the sampler of Section 10.6 with an exact counter.
func (c *Counter) Sample(s uint64, rng *rand.Rand) Matching {
	var m Matching
	for s != 0 {
		total := c.Count(s)
		if !total.IsInt64() {
			panic("count too large for the sampler")
		}
		x := rng.Int64N(total.Int64())
		v := bits.TrailingZeros64(s)
		rest := s &^ (1 << uint(v))
		x -= c.Count(rest).Int64()
		if x < 0 {
			s = rest
			continue
		}
		for t := c.nb[v] & rest; t != 0; t &= t - 1 {
			u := bits.TrailingZeros64(t)
			x -= c.Count(rest &^ (1 << uint(u))).Int64()
			if x < 0 {
				m = append(m, [2]int{v, u})
				s = rest &^ (1 << uint(u))
				break
			}
		}
	}
	return m
}

// MatchingRatios returns the ratios rho_i = m(G_{i-1})/m(G_i) for i = 1, ...,
// m, with G_i the first i edges.
func MatchingRatios(g *Graph) []*big.Rat {
	var r []*big.Rat
	prev := big.NewInt(1)
	for i := 1; i <= len(g.Edges); i++ {
		cur := CountMatchings(g.Prefix(i))
		r = append(r, new(big.Rat).SetFrac(prev, cur))
		prev = cur
	}
	return r
}

// region product
// ProductMatchings runs the product estimator for the number of matchings of
// g once, with s exact samples for each ratio. It returns the estimate 1/Y
// and the product Y of the sample means.
func ProductMatchings(g *Graph, s int, rng *rand.Rand) (float64, float64) {
	y := 1.0
	for i := 1; i <= len(g.Edges); i++ {
		gi := NewCounter(g.Prefix(i))
		e := g.Edges[i-1]
		hit := 0
		for k := 0; k < s; k++ {
			if !gi.Sample(gi.All(), rng).Has(e) {
				hit++
			}
		}
		y *= float64(hit) / float64(s)
	}
	if y == 0 {
		return 0, 0
	}
	return 1 / y, y
}

// endregion

// RelVar returns the exact value of Var Y/(E Y)^2 for the product estimator
// with exact samplers and s samples for each ratio: the product of 1 + (1 -
// rho_i)/(s rho_i), minus 1.
func RelVar(rho []*big.Rat, s int) *big.Rat {
	p := big.NewRat(1, 1)
	one := big.NewRat(1, 1)
	for _, r := range rho {
		t := new(big.Rat).Sub(one, r)
		t.Quo(t, new(big.Rat).Mul(r, big.NewRat(int64(s), 1)))
		t.Add(t, one)
		p.Mul(p, t)
	}
	return p.Sub(p, one)
}
