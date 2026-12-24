// Package flags computes with the flag algebras of D7 Chapter 10: lists of flags, densities, averages of products, and
// the exact check of a certificate. All numbers are rational.
package flags

import (
	"errors"
	"math/big"
)

// Graph is a graph on the vertices 0, ..., N-1 with N <= 8. In a flag the first vertices are the roots, in their order.
type Graph struct {
	N   int
	Adj [8]uint8
}

// New returns the graph on n vertices with the given edges.
func New(n int, edges ...[2]int) Graph {
	g := Graph{N: n}
	for _, e := range edges {
		g.Adj[e[0]] |= 1 << e[1]
		g.Adj[e[1]] |= 1 << e[0]
	}
	return g
}

// Has reports whether ij is an edge.
func (g Graph) Has(i, j int) bool { return g.Adj[i]>>j&1 == 1 }

// Edges returns the number of edges.
func (g Graph) Edges() int {
	s := 0
	for i := range g.N {
		for j := range i {
			if g.Has(i, j) {
				s++
			}
		}
	}
	return s
}

// Induced returns the graph on 0, ..., len(v)-1 in which i and j are adjacent when v[i] and v[j] are.
func (g Graph) Induced(v []int) Graph {
	h := Graph{N: len(v)}
	for i, x := range v {
		for j, y := range v {
			if g.Has(x, y) {
				h.Adj[i] |= 1 << j
			}
		}
	}
	return h
}

// TriangleFree reports whether g has no triangle.
func TriangleFree(g Graph) bool {
	for i := range g.N {
		for j := range i {
			if g.Has(i, j) && g.Adj[i]&g.Adj[j] != 0 {
				return false
			}
		}
	}
	return true
}

// All is the class of all graphs.
func All(Graph) bool { return true }

// Permute calls f with each permutation of the slice p that fixes the first k places.
func Permute(p []int, k int, f func([]int)) {
	if k >= len(p) {
		f(p)
		return
	}
	for i := k; i < len(p); i++ {
		p[k], p[i] = p[i], p[k]
		Permute(p, k+1, f)
		p[k], p[i] = p[i], p[k]
	}
}

func identity(n int) []int {
	p := make([]int, n)
	for i := range p {
		p[i] = i
	}
	return p
}

// code writes the pairs of vertices as the bits of a number.
func (g Graph) code() uint64 {
	c := uint64(1) << (g.N * (g.N - 1) / 2)
	b := 0
	for j := range g.N {
		for i := range j {
			if g.Has(i, j) {
				c |= 1 << b
			}
			b++
		}
	}
	return c
}

// key names a graph and the number of its roots.
type key struct {
	g Graph
	k int
}

// Lister finds isomorphism classes and remembers them.
type Lister struct{ least map[key]uint64 }

// NewLister returns an empty Lister.
func NewLister() *Lister { return &Lister{map[key]uint64{}} }

// Class returns a number for the flag g with k roots. Two flags on the same number of vertices have the same number
// exactly when they are isomorphic.
func (s *Lister) Class(g Graph, k int) uint64 {
	if c, ok := s.least[key{g, k}]; ok {
		return c
	}
	best := ^uint64(0)
	Permute(identity(g.N), k, func(p []int) { best = min(best, g.Induced(p).code()) })
	s.least[key{g, k}] = best
	return best
}

// Flags lists the flags of type sigma with l vertices whose graph lies in the class ok.
func (s *Lister) Flags(sigma Graph, l int, ok func(Graph) bool) []Graph {
	// region flags
	k := sigma.N
	list := []Graph{sigma}
	for n := k; n < l; n++ { // add the vertex n in all ways
		var next []Graph
		seen := map[uint64]bool{}
		for _, f := range list {
			for nb := range 1 << n {
				g := f
				g.N = n + 1
				g.Adj[n] = uint8(nb)
				for i := range n {
					g.Adj[i] |= uint8(nb >> i & 1 << n)
				}
				if c := s.Class(g, k); ok(g) && !seen[c] {
					seen[c] = true
					next = append(next, g)
				}
			}
		}
		list = next
	}
	// endregion
	return list
}

// Index maps the class of each flag to its place in the list.
func (s *Lister) Index(list []Graph, k int) map[uint64]int {
	at := map[uint64]int{}
	for i, f := range list {
		at[s.Class(f, k)] = i
	}
	return at
}

// Pairs returns the averages of the products of the flags in the list, which have type sigma and l vertices, in the
// graph g. The entry (a, b) is the probability that a random choice of roots and of two disjoint sets gives list[a] and
// list[b].
func (s *Lister) Pairs(g, sigma Graph, l int, list []Graph) [][]*big.Rat {
	k := sigma.N
	at := s.Index(list, k)
	// region pairs
	count := make([][]int64, len(list))
	for a := range count {
		count[a] = make([]int64, len(list))
	}
	all := int64(0)
	Permute(identity(g.N), 0, func(p []int) {
		all++
		roots, first, second := p[:k:k], p[k:l], p[l:2*l-k]
		if g.Induced(roots) != sigma {
			return
		}
		a := at[s.Class(g.Induced(append(roots, first...)), k)]
		b := at[s.Class(g.Induced(append(roots, second...)), k)]
		count[a][b]++
	})
	// endregion
	out := make([][]*big.Rat, len(list))
	for a := range out {
		out[a] = make([]*big.Rat, len(list))
		for b := range out[a] {
			out[a][b] = big.NewRat(count[a][b], all)
		}
	}
	return out
}

// Density returns the density of the flag f in the flag g, both with k roots.
func (s *Lister) Density(f, g Graph, k int) *big.Rat {
	want, hit, all := s.Class(f, k), int64(0), int64(0)
	Permute(identity(g.N), k, func(p []int) {
		all++
		if s.Class(g.Induced(p[:f.N]), k) == want {
			hit++
		}
	})
	return big.NewRat(hit, all)
}

// Semidefinite reports whether the symmetric matrix q is positive semidefinite.
func Semidefinite(q [][]*big.Rat) bool {
	a := make([][]*big.Rat, len(q))
	for i := range q {
		for _, x := range q[i] {
			a[i] = append(a[i], new(big.Rat).Set(x))
		}
	}
	// region psd
	for i := range a {
		if a[i][i].Sign() < 0 {
			return false
		}
		for j := i + 1; j < len(a); j++ {
			if a[i][i].Sign() == 0 {
				if a[i][j].Sign() != 0 {
					return false
				}
				continue
			}
			f := new(big.Rat).Quo(a[i][j], a[i][i])
			for l := i; l < len(a); l++ {
				a[j][l].Sub(a[j][l], new(big.Rat).Mul(f, a[i][l]))
			}
		}
	}
	return true
	// endregion
}

// Block is one type of a certificate: the type, the size of its flags and a matrix with a row for each flag.
type Block struct {
	Sigma Graph
	L     int
	Flags []Graph
	Q     [][]*big.Rat
}

// Squares returns the block of the sum of the squares c_i (v_i[0] F_0 + v_i[1] F_1 + ...)^2.
func Squares(sigma Graph, l int, list []Graph, c []*big.Rat, v [][]int64) Block {
	q := make([][]*big.Rat, len(list))
	for a := range q {
		q[a] = make([]*big.Rat, len(list))
		for b := range q[a] {
			q[a][b] = new(big.Rat)
			for i := range c {
				q[a][b].Add(q[a][b], new(big.Rat).Mul(c[i], big.NewRat(v[i][a]*v[i][b], 1)))
			}
		}
	}
	return Block{sigma, l, list, q}
}

// Value returns the sum of the entries of the matrix q times the averages of the products in the graph g.
func (s *Lister) Value(g Graph, b Block) *big.Rat {
	sum := new(big.Rat)
	p := s.Pairs(g, b.Sigma, b.L, b.Flags)
	for i := range p {
		for j := range p[i] {
			sum.Add(sum, new(big.Rat).Mul(b.Q[i][j], p[i][j]))
		}
	}
	return sum
}

// Certificate is a proof of an upper bound for the density of a target in the graphs of a class.
type Certificate struct {
	M      int                  // the number of vertices of the graphs in the list
	Class  func(Graph) bool     // closed under induced subgraphs
	Target func(Graph) *big.Rat // the density of the target in a graph with M vertices
	Blocks []Block
}

// Check returns the bound of the certificate, and the value of each graph with M vertices.
func (s *Lister) Check(c Certificate) (*big.Rat, []*big.Rat, error) {
	var bound *big.Rat
	var values []*big.Rat
	// region check
	for _, b := range c.Blocks {
		if !Semidefinite(b.Q) || 2*b.L-b.Sigma.N > c.M {
			return nil, nil, errors.New("not a certificate")
		}
	}
	for _, g := range s.Flags(Graph{}, c.M, c.Class) {
		v := new(big.Rat).Set(c.Target(g))
		for _, b := range c.Blocks {
			v.Add(v, s.Value(g, b))
		}
		if bound == nil || v.Cmp(bound) > 0 {
			bound = v
		}
		values = append(values, v)
	}
	// endregion
	return bound, values, nil
}

// Limit returns the limit of the density of f in the blow-ups of the graph g with equal parts.
func (s *Lister) Limit(f, g Graph) *big.Rat {
	want, hit, all := s.Class(f, 0), int64(0), int64(0)
	place := make([]int, f.N)
	var choose func(i int)
	choose = func(i int) {
		if i == len(place) {
			all++
			if s.Class(g.Induced(place), 0) == want {
				hit++
			}
			return
		}
		for x := range g.N {
			place[i] = x
			choose(i + 1)
		}
	}
	choose(0)
	return big.NewRat(hit, all)
}

// OneColor returns the number of triangles in the graph with the given code on n vertices and in its complement.
func OneColor(n int, code uint32) int {
	var adj [8]uint32
	b := 0
	for j := range n {
		for i := range j {
			if code>>b&1 == 1 {
				adj[i] |= 1 << j
				adj[j] |= 1 << i
			}
			b++
		}
	}
	mixed := 0 // twice the number of the other triangles: pairs of an edge and a missing edge at a vertex
	for i := range n {
		d := 0
		for x := adj[i]; x != 0; x &= x - 1 {
			d++
		}
		mixed += d * (n - 1 - d)
	}
	return n*(n-1)*(n-2)/6 - mixed/2
}
