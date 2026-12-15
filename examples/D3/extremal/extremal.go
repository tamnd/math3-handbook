// Package extremal computes with the extremal graphs of D3 Chapter 8: the Turán graph and its edge count, Zykov
// symmetrization (alg:tur-symmetrization), the Caro-Wei random order (alg:tur-caro-wei), and the polarity graph of the
// projective plane over F_p.
package extremal

import "github.com/tamnd/math3-handbook/examples/D1/graphs"

func mustAdd(g *graphs.Graph, u, v int) {
	if err := g.AddEdge(u, v); err != nil {
		panic(err)
	}
}

// Turan returns the Turán graph T_r(n). Vertex v lies in the part v mod r, and two vertices are adjacent when their
// parts differ.
func Turan(n, r int) *graphs.Graph {
	g := graphs.New(n)
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if u%r != v%r {
				mustAdd(g, u, v)
			}
		}
	}
	return g
}

// TuranEdges returns t_r(n), the number of edges of T_r(n). With n = qr + s, the graph has s parts of size q + 1 and
// r - s parts of size q, and the edges are the pairs that do not lie in one part.
func TuranEdges(n, r int) int {
	q, s := n/r, n%r
	return n*(n-1)/2 - s*(q+1)*q/2 - (r-s)*q*(q-1)/2
}

// HasClique reports whether g has k pairwise adjacent vertices.
func HasClique(g *graphs.Graph, k int) bool {
	var grow func(clique []int, from int) bool
	grow = func(clique []int, from int) bool {
		if len(clique) == k {
			return true
		}
		for v := from; v < g.N(); v++ {
			ok := true
			for _, u := range clique {
				if !g.HasEdge(u, v) {
					ok = false
					break
				}
			}
			if ok && grow(append(clique, v), v+1) {
				return true
			}
		}
		return false
	}
	return grow(nil, 0)
}

// Symmetrize runs Zykov symmetrization on a graph g with no K_{r+1}. It returns the Turán graph T_r(n) that the steps
// reach, the part of each vertex, and the number of edges after each step. Each step keeps the graph free of K_{r+1}
// and adds at least one edge.
func Symmetrize(g *graphs.Graph, r int) (*graphs.Graph, []int, []int) {
	n := g.N()
	adj := make([][]bool, n)
	deg := make([]int, n)
	m := g.M()
	for v := range adj {
		adj[v] = make([]bool, n)
		for _, w := range g.Neighbors(v) {
			adj[v][w] = true
		}
		deg[v] = g.Degree(v)
	}
	// clone makes u a copy of v, for two different vertices u and v that are not adjacent.
	clone := func(u, v int) {
		for w := 0; w < n; w++ {
			if adj[u][w] {
				adj[u][w], adj[w][u] = false, false
				deg[u]--
				deg[w]--
				m--
			}
		}
		for w := 0; w < n; w++ {
			if adj[v][w] {
				adj[u][w], adj[w][u] = true, true
				deg[u]++
				deg[w]++
				m++
			}
		}
	}
	steps := []int{m}
	// region symmetrize
	for {
		x, y, z := triple(adj) // y is adjacent to neither x nor z, and x is adjacent to z
		if y < 0 {
			break
		}
		switch {
		case deg[y] < deg[x]:
			clone(y, x)
		case deg[y] < deg[z]:
			clone(y, z)
		default:
			clone(x, y)
			clone(z, y)
		}
		steps = append(steps, m)
	}
	// endregion
	// Now "not adjacent" is an equivalence relation, and its classes are the parts.
	part := make([]int, n)
	for v := range part {
		part[v] = -1
	}
	size := []int{}
	for v := 0; v < n; v++ {
		if part[v] < 0 {
			for w := v; w < n; w++ {
				if w == v || (part[w] < 0 && !adj[v][w]) {
					part[w] = len(size)
				}
			}
			size = append(size, 0)
		}
		size[part[v]]++
	}
	if len(size) > r {
		panic("extremal: the graph has a clique on r + 1 vertices")
	}
	// Balance the parts: split a part while there are fewer than r, and move a vertex from a part to one with at
	// least two vertices fewer. Each move adds edges.
	for {
		big, small := 0, 0
		for i := range size {
			if size[i] > size[big] {
				big = i
			}
			if size[i] < size[small] {
				small = i
			}
		}
		if len(size) < r && size[big] >= 2 {
			size = append(size, 0)
			small = len(size) - 1
		} else if size[big] < size[small]+2 {
			break
		}
		for v := range part {
			if part[v] == big {
				part[v] = small
				break
			}
		}
		size[big]--
		size[small]++
		m += size[big] - size[small] + 1
		steps = append(steps, m)
	}
	out := graphs.New(n)
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if part[u] != part[v] {
				mustAdd(out, u, v)
			}
		}
	}
	return out, part, steps
}

// triple returns x, y, z with y adjacent to neither x nor z and x adjacent to z, or -1, -1, -1 if there are none.
func triple(adj [][]bool) (int, int, int) {
	n := len(adj)
	for y := 0; y < n; y++ {
		for x := 0; x < n; x++ {
			if x == y || adj[x][y] {
				continue
			}
			for z := 0; z < n; z++ {
				if z != y && z != x && !adj[z][y] && adj[x][z] {
					return x, y, z
				}
			}
		}
	}
	return -1, -1, -1
}

// CaroWei returns the vertices of g that come before all their neighbours in the order (alg:tur-caro-wei). The order
// lists each vertex once.
func CaroWei(g *graphs.Graph, order []int) []int {
	pos := make([]int, g.N())
	for i, v := range order {
		pos[v] = i
	}
	// region carowei
	var s []int
	for _, v := range order {
		first := true
		for _, w := range g.Neighbors(v) {
			if pos[w] < pos[v] {
				first = false
				break
			}
		}
		if first {
			s = append(s, v)
		}
	}
	// endregion
	return s
}

// CaroWeiBound returns the sum of 1/(deg(v) + 1) over the vertices v of g.
func CaroWeiBound(g *graphs.Graph) float64 {
	b := 0.0
	for v := 0; v < g.N(); v++ {
		b += 1 / float64(g.Degree(v)+1)
	}
	return b
}

// Points returns the points of the projective plane over F_p for a prime p: one nonzero vector of F_p^3 on each line
// through 0, namely the vectors (1, y, z), (0, 1, z) and (0, 0, 1).
func Points(p int) [][3]int {
	var pts [][3]int
	for y := 0; y < p; y++ {
		for z := 0; z < p; z++ {
			pts = append(pts, [3]int{1, y, z})
		}
	}
	for z := 0; z < p; z++ {
		pts = append(pts, [3]int{0, 1, z})
	}
	return append(pts, [3]int{0, 0, 1})
}

// Polarity returns the polarity graph of the projective plane over F_p. Its vertices are the points, and two different
// points x and y are adjacent when x_1 y_1 + x_2 y_2 + x_3 y_3 = 0 in F_p.
func Polarity(p int) *graphs.Graph {
	pts := Points(p)
	g := graphs.New(len(pts))
	// region polarity
	for i, x := range pts {
		for j := i + 1; j < len(pts); j++ {
			y := pts[j]
			if (x[0]*y[0]+x[1]*y[1]+x[2]*y[2])%p == 0 {
				mustAdd(g, i, j)
			}
		}
	}
	// endregion
	return g
}
