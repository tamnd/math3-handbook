// Package blossom finds a maximum matching of any graph by Edmonds' blossom algorithm (D3 Chapter 2,
// alg:gmat-blossom), and the Gallai-Edmonds sets D, A and C of the graph from a maximum matching
// (alg:gmat-gallai-edmonds). The set A is a barrier: it certifies that the matching is maximum. The graphs are those
// of package graphs (D1 Chapter 9).
package blossom

import "github.com/tamnd/math3-handbook/examples/D1/graphs"

// search holds one alternating forest, grown from all free vertices at once. For a vertex v, mate[v] is its
// partner or -1, root[v] is the root of its tree, and parent[v] is the vertex from which the path to the root
// leaves v along an edge outside the matching. base[v] is the base of the blossom that contains v (v itself when v
// lies in no blossom). The even vertices wait in the queue to scan their edges.
type search struct {
	g      *graphs.Graph
	mate   []int
	parent []int
	base   []int
	root   []int
	even   []bool
	queue  []int
}

func newSearch(g *graphs.Graph, mate []int) *search {
	n := g.N()
	s := &search{g: g, mate: mate, parent: make([]int, n), base: make([]int, n), root: make([]int, n),
		even: make([]bool, n)}
	for v := range s.parent {
		s.parent[v], s.base[v], s.root[v] = -1, v, -1
		if mate[v] == -1 { // every free vertex is the root of a tree
			s.even[v], s.root[v] = true, v
			s.queue = append(s.queue, v)
		}
	}
	return s
}

// meet returns the base of the blossom that the edge uv closes: the first common base on the two paths up to the
// root. Both u and v are even and lie in one tree.
func (s *search) meet(u, v int) int {
	seen := make([]bool, len(s.base))
	for {
		u = s.base[u]
		seen[u] = true
		if s.mate[u] == -1 {
			break // the root
		}
		u = s.parent[s.mate[u]]
	}
	for {
		v = s.base[v]
		if seen[v] {
			return v
		}
		v = s.parent[s.mate[v]]
	}
}

// mark walks from v up to the base b of the new blossom. It records on the way the parent pointers that lead
// around the blossom the other way, and flags the bases of the old blossoms it passes.
func (s *search) mark(v, b, child int, inB []bool) {
	for s.base[v] != b {
		inB[s.base[v]], inB[s.base[s.mate[v]]] = true, true
		s.parent[v] = child
		child = s.mate[v]
		v = s.parent[s.mate[v]]
	}
}

// shrink makes the blossom closed by the edge uv one vertex with the base b: every vertex of it gets the base b,
// and each one that was odd becomes even and joins the queue.
func (s *search) shrink(u, v int) {
	b := s.meet(u, v)
	inB := make([]bool, len(s.base))
	s.mark(u, b, v, inB)
	s.mark(v, b, u, inB)
	for x := range s.base {
		if inB[s.base[x]] {
			s.base[x] = b
			if !s.even[x] {
				s.even[x] = true
				s.queue = append(s.queue, x)
			}
		}
	}
}

// grow runs the search. An even vertex u scans its edges uv: an unreached v becomes odd and its partner even; an
// even v in the same tree closes a blossom; an even v in another tree gives an augmenting path, and grow returns
// the edge uv. When the queue is empty, grow returns -1, -1.
func (s *search) grow() (int, int) {
	// region search
	for len(s.queue) > 0 {
		u := s.queue[0]
		s.queue = s.queue[1:]
		for _, v := range s.g.Neighbors(u) {
			switch {
			case s.base[u] == s.base[v] || s.mate[u] == v:
				continue
			case s.even[v] && s.root[v] != s.root[u]:
				return u, v
			case s.even[v]:
				s.shrink(u, v)
			case s.root[v] == -1: // v is not in the forest yet, so it is matched
				w := s.mate[v]
				s.parent[v], s.root[v], s.root[w], s.even[w] = u, s.root[u], s.root[u], true
				s.queue = append(s.queue, w)
			}
		}
	}
	// endregion
	return -1, -1
}

// flip switches the matching along the path from x up to its root: x takes the vertex parent[x] as its partner,
// the old partner of parent[x] goes on in the same way, and the root ends the walk.
func (s *search) flip(x int) {
	for x != -1 {
		p := s.parent[x]
		next := s.mate[p]
		s.mate[p], s.mate[x] = x, p
		x = next
	}
}

// Max returns a maximum matching of g as the array mate, with mate[v] the partner of v or -1, and its size. Each
// round grows a forest from all free vertices; an edge between two trees gives an augmenting path, and the switch
// along it adds one edge to the matching.
func Max(g *graphs.Graph) (mate []int, size int) {
	mate = make([]int, g.N())
	for v := range mate {
		mate[v] = -1
	}
	for {
		s := newSearch(g, mate)
		u, v := s.grow()
		if u == -1 {
			return mate, size
		}
		pu, pv := mate[u], mate[v]
		mate[u], mate[v] = v, u
		s.flip(pu)
		s.flip(pv)
		size++
	}
}

// GallaiEdmonds returns the sets D, A and C of g from a maximum matching mate. It runs one search from all free
// vertices at once. As the matching is maximum, the search finds no augmenting path, and its even vertices form D,
// its odd vertices form A, and the vertices it does not reach form C.
func GallaiEdmonds(g *graphs.Graph, mate []int) (d, a, c []int) {
	s := newSearch(g, append([]int(nil), mate...))
	if u, _ := s.grow(); u != -1 {
		panic("blossom: the matching is not maximum")
	}
	for v := range mate {
		switch {
		case s.even[v]:
			d = append(d, v)
		case s.root[v] != -1:
			a = append(a, v)
		default:
			c = append(c, v)
		}
	}
	return d, a, c
}

// Odd returns the number of components with an odd number of vertices of g minus the set S.
func Odd(g *graphs.Graph, S []int) int {
	n := g.N()
	gone := make([]bool, n)
	for _, v := range S {
		gone[v] = true
	}
	odd := 0
	for v := 0; v < n; v++ {
		if gone[v] {
			continue
		}
		size, stack := 0, []int{v}
		gone[v] = true
		for len(stack) > 0 {
			u := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			size++
			for _, w := range g.Neighbors(u) {
				if !gone[w] {
					gone[w] = true
					stack = append(stack, w)
				}
			}
		}
		odd += size % 2
	}
	return odd
}
