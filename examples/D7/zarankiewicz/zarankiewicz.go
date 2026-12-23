// Package zarankiewicz has the constructions and the searches of D7, Chapter 3: the best matrix of zeros and ones
// without a rectangle, the norm graph, the graph of points and lines of Wenger, and the paths between the two parts of
// a cycle with a chord.
package zarankiewicz

import "math/bits"

// rest returns the largest sum of r whole numbers from 0 to top whose sum of c(c-1)/2 is at most pairs.
func rest(r, pairs, top int) int {
	// region rest
	sum := 0
	for c := 1; c <= top; c++ {
		// a row with c-1 ones gets one more and uses c-1 new pairs of columns
		k := r
		if c > 1 && pairs/(c-1) < k {
			k = pairs / (c - 1)
		}
		sum += k
		pairs -= k * (c - 1)
		if k < r {
			break
		}
	}
	return sum
	// endregion
}

// Search finds the best m by n matrix without a rectangle.
type Search struct {
	M, N  int
	Best  []uint32 // the rows of the best matrix, one bit for each column
	Ones  int
	Nodes int
	rows  []uint32
}

// Run fills the fields Best, Ones and Nodes.
func (s *Search) Run() {
	s.Ones, s.Nodes, s.rows = -1, 0, nil
	s.place(0, s.N, s.N*(s.N-1)/2, []int{0, s.N})
}

// place puts the next row below the rows of s. The number ones counts the ones so far, top is the weight of the last
// row, pairs is the number of pairs of columns that no row uses, and cut has the ends of the classes of equal columns.
func (s *Search) place(ones, top, pairs int, cut []int) {
	// region search
	s.Nodes++
	r := s.M - len(s.rows)
	if r == 0 {
		s.Ones, s.Best = ones, append([]uint32(nil), s.rows...)
		return
	}
	s.eachRow(cut, func(row uint32, next []int) {
		c := bits.OnesCount32(row)
		p := pairs - c*(c-1)/2
		if c <= top && p >= 0 && ones+c+rest(r-1, p, c) > s.Ones {
			s.rows = append(s.rows, row)
			s.place(ones+c, c, p, next)
			s.rows = s.rows[:len(s.rows)-1]
		}
	})
	// endregion
}

// fits says if the row shares at most one column of ones with each earlier row.
func (s *Search) fits(row uint32) bool {
	for _, old := range s.rows {
		if bits.OnesCount32(row&old) > 1 {
			return false
		}
	}
	return true
}

// eachRow calls f for each row that fits and takes a first piece of each class, the longest pieces first, together with
// the ends of the finer classes.
func (s *Search) eachRow(cut []int, f func(row uint32, next []int)) {
	var rec func(i int, row uint32, next []int)
	rec = func(i int, row uint32, next []int) {
		if i+1 == len(cut) {
			f(row, append([]int(nil), next...))
			return
		}
		a, b := cut[i], cut[i+1]
		for k := b - a; k >= 0; k-- {
			piece := uint32(1<<uint(k)-1) << uint(a)
			if !s.fits(row | piece) {
				continue
			}
			n := next
			if 0 < k && k < b-a {
				n = append(append([]int(nil), next...), a+k)
			}
			rec(i+1, row|piece, append(append([]int(nil), n...), b))
		}
	}
	rec(0, 0, []int{0})
}

// Graph is a simple graph with a set of bits for each neighborhood.
type Graph struct {
	N   int
	Adj [][]uint64
}

// NewGraph returns the graph with n vertices and no edge.
func NewGraph(n int) *Graph {
	g := &Graph{N: n, Adj: make([][]uint64, n)}
	for v := range g.Adj {
		g.Adj[v] = make([]uint64, (n+63)/64)
	}
	return g
}

// Join adds the edge uv. It ignores loops.
func (g *Graph) Join(u, v int) {
	if u != v {
		g.Adj[u][v/64] |= 1 << uint(v%64)
		g.Adj[v][u/64] |= 1 << uint(u%64)
	}
}

// Has says if uv is an edge.
func (g *Graph) Has(u, v int) bool { return g.Adj[u][v/64]>>uint(v%64)&1 == 1 }

// Degree returns the degree of v.
func (g *Graph) Degree(v int) int {
	d := 0
	for _, w := range g.Adj[v] {
		d += bits.OnesCount64(w)
	}
	return d
}

// Edges returns the number of edges.
func (g *Graph) Edges() int {
	sum := 0
	for v := 0; v < g.N; v++ {
		sum += g.Degree(v)
	}
	return sum / 2
}

// Neighbors lists the neighbors of v.
func (g *Graph) Neighbors(v int) []int {
	var out []int
	for u := 0; u < g.N; u++ {
		if g.Has(v, u) {
			out = append(out, u)
		}
	}
	return out
}

// Nonresidue returns the least positive number that is not a square modulo the odd prime p.
func Nonresidue(p int) int {
	square := make([]bool, p)
	for x := 0; x < p; x++ {
		square[x*x%p] = true
	}
	d := 1
	for square[d] {
		d++
	}
	return d
}

// Norm returns the norm x^2 - d y^2 of x + y sqrt(d) modulo p.
func Norm(x, y, d, p int) int {
	return ((x*x-d*y*y)%p + p) % p
}

// NormGraph returns the norm graph for the odd prime p. The vertex (x + y sqrt(d), a) has the number
// (x*p + y)*(p-1) + a - 1.
func NormGraph(p int) *Graph {
	d := Nonresidue(p)
	g := NewGraph(p * p * (p - 1))
	// region norm
	for u := 0; u < g.N; u++ {
		A, a := u/(p-1), u%(p-1)+1
		for v := u + 1; v < g.N; v++ {
			B, b := v/(p-1), v%(p-1)+1
			x, y := A/p+B/p, A%p+B%p
			if Norm(x, y, d, p) == a*b%p {
				g.Join(u, v)
			}
		}
	}
	// endregion
	return g
}

// Triples counts the sets of three vertices by the number of their common neighbors.
func Triples(g *Graph) map[int]int {
	count := map[int]int{}
	// region triples
	both := make([]uint64, len(g.Adj[0]))
	for u := 0; u < g.N; u++ {
		for v := u + 1; v < g.N; v++ {
			for i := range both {
				both[i] = g.Adj[u][i] & g.Adj[v][i]
			}
			for w := v + 1; w < g.N; w++ {
				c := 0
				for i, x := range both {
					c += bits.OnesCount64(x & g.Adj[w][i])
				}
				count[c]++
			}
		}
	}
	// endregion
	return count
}

// Lines returns the graph of the points of F_p^k and the lines with a direction (1, z, ..., z^(k-1)). The points are
// the vertices 0, ..., p^k - 1, with the digits of the number as coordinates.
func Lines(k, p int) *Graph {
	q := 1
	for i := 0; i < k; i++ {
		q *= p
	}
	g := NewGraph(2 * q)
	// region lines
	next := q
	for z := 0; z < p; z++ {
		seen := make([]bool, q)
		for start := 0; start < q; start++ {
			if seen[start] {
				continue
			}
			for x := start; !seen[x]; x = step(x, z, k, p) {
				seen[x] = true
				g.Join(x, next)
			}
			next++
		}
	}
	// endregion
	return g
}

// step adds the direction (1, z, ..., z^(k-1)) to the point x.
func step(x, z, k, p int) int {
	y, place, power := 0, 1, 1
	for i := 0; i < k; i++ {
		y += (x%p + power) % p * place
		x, place, power = x/p, place*p, power*z%p
	}
	return y
}

// Cycle returns a cycle with the given length at least 3, or nil if there is none.
func Cycle(g *Graph, length int) []int {
	adj := make([][]int, g.N)
	for v := range adj {
		adj[v] = g.Neighbors(v)
	}
	path := make([]int, 0, length)
	used := make([]bool, g.N)
	var walk func(v int) bool
	walk = func(v int) bool {
		path, used[v] = append(path, v), true
		if len(path) == length {
			if g.Has(v, path[0]) {
				return true
			}
		} else {
			for _, w := range adj[v] {
				if w > path[0] && !used[w] && walk(w) {
					return true
				}
			}
		}
		path, used[v] = path[:len(path)-1], false
		return false
	}
	for v := 0; v < g.N; v++ {
		if walk(v) {
			return path
		}
	}
	return nil
}

// PathLengths returns the set of the lengths of the paths of g with one end in the set a and the other end outside,
// as bits.
func PathLengths(g *Graph, a uint32) uint32 {
	var out uint32
	var walk func(start, v, length int, used uint32)
	walk = func(start, v, length int, used uint32) {
		if a>>uint(start)&1 != a>>uint(v)&1 {
			out |= 1 << uint(length)
		}
		for w := 0; w < g.N; w++ {
			if g.Has(v, w) && used>>uint(w)&1 == 0 {
				walk(start, w, length+1, used|1<<uint(w))
			}
		}
	}
	for v := 0; v < g.N; v++ {
		walk(v, v, 0, 1<<uint(v))
	}
	return out
}
