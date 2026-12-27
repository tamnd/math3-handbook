package matching

// Work counts the steps of Largest: the phases, the directed edges that are looked at, and the vertices that are visited in
// shrinks and in paths.
type Work struct {
	Phases, Edges, Vertices int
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
	for found := true; found; {
		found = false
		w.Phases++
		parent, base, outer := make([]int, g.N), make([]int, g.N), make([]bool, g.N)
		root, queue := make([]int, g.N), []int{}
		for v := range g.N {
			parent[v], base[v], root[v] = -1, v, -1
			if mate[v] < 0 {
				outer[v], root[v], queue = true, v, append(queue, v)
			}
		}
		flip := func(v int) { // exchange the edges on the path from v to its root
			for v >= 0 {
				u := parent[v]
				next := mate[u]
				mate[u], mate[v], v = v, u, next
				w.Vertices += 2
			}
		}
	search:
		for ; len(queue) > 0; queue = queue[1:] {
			u := queue[0]
			for _, v := range adj[u] {
				w.Edges++
				switch {
				case base[u] == base[v] || root[v] >= 0 && !outer[v]:
					// an edge inside a blossom, or an edge to an inner vertex
				case root[v] < 0: // grow
					m := mate[v]
					parent[v], root[v] = u, root[u]
					root[m], outer[m], queue = root[u], true, append(queue, m)
				case root[u] != root[v]: // augment
					next := mate[u]
					mate[u] = v
					flip(next)
					next = mate[v]
					mate[v] = u
					flip(next)
					found = true
					break search
				default: // shrink
					// region shrink
					b, steps := meet(base, mate, parent, u, v)
					in := make([]bool, g.N) // the bases on the cycle
					mark := func(x, y int) {
						for ; base[x] != b; x = parent[mate[x]] {
							in[base[x]], in[base[mate[x]]] = true, true
							parent[x] = y // the way out of the blossom over the new edge
							y = mate[x]
							steps++
						}
					}
					mark(u, v)
					mark(v, u)
					for x := range g.N {
						if in[base[x]] {
							base[x] = b
							if !outer[x] {
								outer[x], queue = true, append(queue, x)
							}
						}
					}
					// endregion
					w.Vertices += 3*g.N + steps // two new tables and the loop over x
				}
			}
		}
	}
	return mate, w
}

// meet returns the base of the first blossom that is on both paths to the root, and the number of steps.
func meet(base, mate, parent []int, u, v int) (int, int) {
	seen, steps := make([]bool, len(base)), 0
	for x := base[u]; ; x = base[parent[mate[x]]] {
		seen[x] = true
		steps++
		if mate[x] < 0 {
			break
		}
	}
	x := base[v]
	for ; !seen[x]; x = base[parent[mate[x]]] {
		steps++
	}
	return x, steps
}
