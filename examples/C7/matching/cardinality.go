package matching

import "slices"

// Work counts the steps of Largest: the phases, the directed edges that are looked at, and the vertices that are visited in
// shrinks and in paths.
type Work struct {
	Phases, Edges, Vertices int
}

// forest has the tables of one phase of the blossom algorithm.
type forest struct {
	mate   []int    // the partner, or −1
	parent []int    // for an inner vertex, also after it has become outer
	bridge [][2]int // the edge whose shrink made an inner vertex outer, its own side first
	base   []int
	root   []int // −1 outside the forest
	outer  []bool
	work   *Work
}

// Largest finds a matching with as many edges as possible. It is the blossom algorithm of D3 with a table for the bases
// of the blossoms. The result has the partner of each vertex, or −1.
func Largest(g Graph) (mate []int, w Work) {
	adj := make([][]int, g.N)
	for _, e := range g.Edges {
		adj[e.U], adj[e.V] = append(adj[e.U], e.V), append(adj[e.V], e.U)
	}
	mate = make([]int, g.N)
	for v := range mate {
		mate[v] = -1
	}
	for phase(adj, mate, &w) {
	}
	return mate, w
}

// phase grows a forest from all free vertices. It returns true if it has made the matching larger.
func phase(adj [][]int, mate []int, w *Work) bool {
	n := len(mate)
	f := forest{mate, make([]int, n), make([][2]int, n), make([]int, n), make([]int, n), make([]bool, n), w}
	w.Phases++
	var queue []int
	for v := range n {
		f.parent[v], f.bridge[v], f.base[v], f.root[v] = -1, [2]int{-1, -1}, v, -1
		if mate[v] < 0 {
			f.outer[v], f.root[v], queue = true, v, append(queue, v)
		}
	}
	for ; len(queue) > 0; queue = queue[1:] {
		u := queue[0]
		for _, v := range adj[u] {
			w.Edges++
			switch {
			case f.base[u] == f.base[v] || f.root[v] >= 0 && !f.outer[v]:
				// an edge inside a blossom, or an edge to an inner vertex
			case f.root[v] < 0: // grow
				m := mate[v]
				f.parent[v], f.root[v] = u, f.root[u]
				f.root[m], f.outer[m], queue = f.root[u], true, append(queue, m)
			case f.root[u] != f.root[v]: // augment
				for _, p := range [][]int{f.path(u, -1), f.path(v, -1)} {
					for i := 2; i < len(p); i += 2 {
						mate[p[i-1]], mate[p[i]] = p[i], p[i-1]
					}
				}
				mate[u], mate[v] = v, u
				return true
			default:
				queue = append(queue, f.shrink(u, v)...)
			}
		}
	}
	return false
}

// shrink makes one blossom of the cycle that the edge uv closes. It returns the new outer vertices.
func (f forest) shrink(u, v int) (fresh []int) {
	// region shrink
	b := f.meet(u, v)
	in := make([]bool, len(f.base)) // the bases on the cycle
	for _, side := range [][2]int{{u, v}, {v, u}} {
		for x := f.base[side[0]]; x != b; x = f.base[f.parent[f.mate[x]]] {
			z := f.mate[x] // an inner vertex; it becomes outer
			f.bridge[z], f.outer[z] = side, true
			in[x], in[z] = true, true
			fresh = append(fresh, z)
		}
	}
	for x := range f.base {
		if in[f.base[x]] {
			f.base[x] = b
		}
	}
	// endregion
	f.work.Vertices += 2*len(f.base) + 2*len(fresh) // the table in, the last loop, and the cycle
	return fresh
}

// meet returns the first base that is on both ways to the root.
func (f forest) meet(u, v int) int {
	seen := make([]bool, len(f.base))
	x := f.base[u]
	for seen[x] = true; f.mate[x] >= 0; seen[x] = true {
		x = f.base[f.parent[f.mate[x]]]
		f.work.Vertices++
	}
	for x = f.base[v]; !seen[x]; x = f.base[f.parent[f.mate[x]]] {
		f.work.Vertices++
	}
	return x
}

// path returns the alternating path from the outer vertex x to its root, or only the part up to the vertex stop.
func (f forest) path(x, stop int) (p []int) {
	// region path
	for {
		if q := f.bridge[x]; q[0] >= 0 { // x was inner: go back to the bridge and over it
			back := f.path(q[0], x)
			slices.Reverse(back)
			p, x = append(p, back...), q[1]
			continue
		}
		p = append(p, x)
		z := f.mate[x]
		if z < 0 {
			return p // x is the root
		}
		p = append(p, z)
		if z == stop {
			return p
		}
		x = f.parent[z]
	}
	// endregion
}
