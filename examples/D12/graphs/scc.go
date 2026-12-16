package graphs

// Kosaraju returns the strong component comp[v] of each vertex v and the number
// k of components. It numbers the components in a topological order of the
// component graph: each arc between two components goes to a larger number.
// region kosaraju
func (g *Digraph) Kosaraju() (comp []int, k int) {
	order := g.DFS().Order // the first pass: decreasing finish times
	r := g.Reverse()
	comp = make([]int, g.N())
	for v := range comp {
		comp[v] = -1
	}
	var visit func(u int)
	visit = func(u int) {
		comp[u] = k
		for _, a := range r.Out[u] {
			if comp[a.To] < 0 {
				visit(a.To)
			}
		}
	}
	for _, u := range order { // the second pass, on the reverse digraph
		if comp[u] < 0 {
			visit(u)
			k++
		}
	}
	return comp, k
}

// endregion kosaraju

// TarjanSCC returns the strong components by one depth-first search with low
// links. It numbers the components in the reverse of a topological order: each
// arc between two components goes to a smaller number.
// region tarjan-scc
func (g *Digraph) TarjanSCC() (comp []int, k int) {
	n := g.N()
	index, low, comp := make([]int, n), make([]int, n), make([]int, n)
	onStack := make([]bool, n)
	var stack []int
	t := 0
	var visit func(u int)
	visit = func(u int) {
		t++
		index[u], low[u] = t, t
		stack = append(stack, u)
		onStack[u] = true
		for _, a := range g.Out[u] {
			if v := a.To; index[v] == 0 {
				visit(v)
				low[u] = min(low[u], low[v])
			} else if onStack[v] {
				low[u] = min(low[u], index[v])
			}
		}
		if low[u] == index[u] { // u is the first vertex of its component
			for {
				v := stack[len(stack)-1]
				stack = stack[:len(stack)-1]
				onStack[v] = false
				comp[v] = k
				if v == u {
					break
				}
			}
			k++
		}
	}
	for u := range n {
		if index[u] == 0 {
			visit(u)
		}
	}
	return comp, k
}

// endregion tarjan-scc

// Condense returns the component graph: one vertex for each of the k components
// in comp, and one arc (comp[u], comp[v]) of weight 0 for each pair of
// different components joined by at least one arc.
func (g *Digraph) Condense(comp []int, k int) *Digraph {
	c := New(k)
	seen := map[[2]int]bool{}
	for u, out := range g.Out {
		for _, a := range out {
			e := [2]int{comp[u], comp[a.To]}
			if e[0] != e[1] && !seen[e] {
				seen[e] = true
				c.AddArc(e[0], e[1], 0)
			}
		}
	}
	return c
}

// TwoSAT decides a conjunction of clauses (a or b) over the variables
// 0, ..., n-1. The literal 2i is the variable i and 2i+1 is its negation. It
// returns a satisfying assignment, or false if there is none.
func TwoSAT(n int, clauses [][2]int) ([]bool, bool) {
	g := New(2 * n) // the clause (a or b) gives the arcs (not a, b) and (not b, a)
	for _, c := range clauses {
		g.AddArc(c[0]^1, c[1], 0)
		g.AddArc(c[1]^1, c[0], 0)
	}
	comp, _ := g.Kosaraju()
	x := make([]bool, n)
	for i := range n {
		if comp[2*i] == comp[2*i+1] {
			return nil, false
		}
		x[i] = comp[2*i] > comp[2*i+1] // the later component in topological order is true
	}
	return x, true
}
