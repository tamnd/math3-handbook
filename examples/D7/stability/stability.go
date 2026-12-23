// Package stability has the programs of D7 Chapter 1. It runs the partition of alg:tstb-partition on a graph, counts
// complete subgraphs, and finds the exact number of edges that must be deleted to make a small graph bipartite. It also
// lists the triangle-free graphs with few vertices, one from each isomorphism class.
package stability

import (
	"math/bits"
	"sort"
)

// Graph is a graph on the vertices 0, ..., n-1 with n at most 32. Bit u of g[v] is 1 when u and v are adjacent.
type Graph []uint32

// New returns the graph with n vertices and no edge.
func New(n int) Graph { return make(Graph, n) }

// FromEdges returns the graph with n vertices and the given edges.
func FromEdges(n int, edges [][2]int) Graph {
	g := New(n)
	for _, e := range edges {
		g.AddEdge(e[0], e[1])
	}
	return g
}

// AddEdge joins u and v. The two vertices must be different.
func (g Graph) AddEdge(u, v int) {
	if u == v {
		panic("stability: a loop is not an edge")
	}
	g[u] |= 1 << v
	g[v] |= 1 << u
}

// Edges returns the number of edges.
func (g Graph) Edges() int {
	sum := 0
	for _, nb := range g {
		sum += bits.OnesCount32(nb)
	}
	return sum / 2
}

// MinDegree returns the smallest degree of a graph with a vertex.
func (g Graph) MinDegree() int {
	d := len(g)
	for _, nb := range g {
		d = min(d, bits.OnesCount32(nb))
	}
	return d
}

// maxDegree returns the largest degree.
func (g Graph) maxDegree() int {
	d := 0
	for _, nb := range g {
		d = max(d, bits.OnesCount32(nb))
	}
	return d
}

// all returns the set of all vertices.
func (g Graph) all() uint32 { return uint32(1)<<len(g) - 1 }

// Inside returns the number of edges with both ends in the set s.
func (g Graph) Inside(s uint32) int {
	sum := 0
	for t := s; t != 0; t &= t - 1 {
		sum += bits.OnesCount32(g[bits.TrailingZeros32(t)] & s)
	}
	return sum / 2
}

// Cliques returns k_s(G), the number of complete subgraphs on s vertices, for s at least 1.
func (g Graph) Cliques(s int) int {
	var count func(cand uint32, s int) int
	count = func(cand uint32, s int) int {
		if s == 1 {
			return bits.OnesCount32(cand)
		}
		sum := 0
		for t := cand; t != 0; t &= t - 1 {
			v := bits.TrailingZeros32(t)
			sum += count(cand&g[v]&(^uint32(0)<<v<<1), s-1)
		}
		return sum
	}
	return count(g.all(), s)
}

// Turan returns T_r(n). Vertex v lies in the part v mod r.
func Turan(n, r int) Graph {
	g := New(n)
	for u := range n {
		for v := u + 1; v < n; v++ {
			if u%r != v%r {
				g.AddEdge(u, v)
			}
		}
	}
	return g
}

// TuranEdges returns t_r(n).
func TuranEdges(n, r int) int {
	q, s := n/r, n%r
	return n*(n-1)/2 - s*(q+1)*q/2 - (r-s)*q*(q-1)/2
}

// PentagonBlowup returns the graph in which the vertices of a 5-cycle are replaced by independent sets of a vertices.
func PentagonBlowup(a int) Graph {
	g := New(5 * a)
	for u := range 5 * a {
		for v := range 5 * a {
			if (u/a+1)%5 == v/a {
				g.AddEdge(u, v)
			}
		}
	}
	return g
}

// Partition returns the parts of alg:tstb-partition. For a graph with no K_{r+1} there are at most r parts.
func Partition(g Graph) []uint32 {
	var parts []uint32
	// region partition
	for u := g.all(); u != 0; {
		best, x := -1, 0
		for t := u; t != 0; t &= t - 1 {
			v := bits.TrailingZeros32(t)
			if d := bits.OnesCount32(g[v] & u); d > best {
				best, x = d, v
			}
		}
		parts = append(parts, u&^g[x])
		u &= g[x]
	}
	// endregion
	return parts
}

// InnerEdges returns the number of edges of g with both ends in one part.
func InnerEdges(g Graph, parts []uint32) int {
	sum := 0
	for _, p := range parts {
		sum += g.Inside(p)
	}
	return sum
}

// Distance returns the least number of edges whose deletion makes g bipartite, and one side of a best partition.
func Distance(g Graph) (least int, side uint32) {
	if len(g) == 0 {
		return 0, 0
	}
	// region distance
	inner, s := g.Edges(), uint32(0)
	least, side = inner, s
	for i := uint32(1); i < 1<<(len(g)-1); i++ {
		v := bits.TrailingZeros32(i)
		same := g[v] & s
		if s>>v&1 == 0 {
			same = g[v] &^ s
		}
		inner += bits.OnesCount32(g[v]) - 2*bits.OnesCount32(same)
		s ^= 1 << v
		if inner < least {
			least, side = inner, s
		}
	}
	// endregion
	return least, side
}

// TriangleFree returns the triangle-free graphs with n vertices, one from each isomorphism class, for n at most 11. It
// adds the vertices one at a time, and each new vertex has the largest degree. All graphs appear, since each graph
// comes from a smaller one when a vertex of largest degree is added last.
func TriangleFree(n int) []Graph {
	list := []Graph{{}}
	for k := 1; k <= n; k++ {
		seen := map[uint64]bool{}
		var next []Graph
		for _, g := range list {
			for s := uint32(0); s < 1<<(k-1); s++ {
				if g.Inside(s) != 0 {
					continue
				}
				h := New(k)
				copy(h, g)
				for t := s; t != 0; t &= t - 1 {
					h.AddEdge(k-1, bits.TrailingZeros32(t))
				}
				if h.maxDegree() > bits.OnesCount32(s) {
					continue
				}
				if key := canon(h); !seen[key] {
					seen[key] = true
					next = append(next, h)
				}
			}
		}
		list = next
	}
	return list
}

// canon returns a number that is equal for two graphs with the same number of vertices exactly when they are
// isomorphic. It refines an ordered partition of the vertices by the numbers of neighbors in the cells, fixes a vertex
// of the first cell with more than one vertex, and takes the smallest code that the search finds. Two vertices of a
// cell with the same neighborhood give the same codes, so one of them is enough.
func canon(g Graph) uint64 {
	best := ^uint64(0)
	var search func(cells []uint32)
	search = func(cells []uint32) {
		cells = refine(g, cells)
		target := -1
		for i, c := range cells {
			if c&(c-1) != 0 {
				target = i
				break
			}
		}
		if target < 0 {
			var code uint64
			for i, c := range cells {
				nb := g[bits.TrailingZeros32(c)]
				for _, d := range cells[:i] {
					code <<= 1
					if nb&d != 0 {
						code |= 1
					}
				}
			}
			best = min(best, code)
			return
		}
		tried := map[uint32]bool{}
		for t := cells[target]; t != 0; t &= t - 1 {
			v := bits.TrailingZeros32(t)
			if tried[g[v]] {
				continue
			}
			tried[g[v]] = true
			split := append([]uint32{}, cells[:target]...)
			split = append(split, 1<<v, cells[target]&^(1<<v))
			search(append(split, cells[target+1:]...))
		}
	}
	search([]uint32{g.all()})
	return best
}

// refine splits the cells until all vertices of a cell have the same number of neighbors in each cell.
func refine(g Graph, cells []uint32) []uint32 {
	for again := true; again; {
		again = false
		for _, by := range cells {
			var out []uint32
			for _, c := range cells {
				var class [33]uint32
				for t := c; t != 0; t &= t - 1 {
					v := bits.TrailingZeros32(t)
					class[bits.OnesCount32(g[v]&by)] |= 1 << v
				}
				for _, s := range class {
					if s != 0 {
						out = append(out, s)
					}
				}
			}
			if len(out) > len(cells) {
				cells, again = out, true
				break
			}
		}
	}
	return cells
}

// Row is a line of the table of distances: among the triangle-free graphs with M edges on the given number of vertices,
// Max is the largest number of edges that must be deleted.
type Row struct{ M, Max int }

// Table returns the largest distance to a bipartite graph for each number of edges of a triangle-free graph with n
// vertices.
func Table(n int) []Row {
	best := map[int]int{}
	for _, g := range TriangleFree(n) {
		d, _ := Distance(g)
		m := g.Edges()
		if old, ok := best[m]; !ok || d > old {
			best[m] = d
		}
	}
	var rows []Row
	for m, d := range best {
		rows = append(rows, Row{m, d})
	}
	sort.Slice(rows, func(i, j int) bool { return rows[i].M < rows[j].M })
	return rows
}
