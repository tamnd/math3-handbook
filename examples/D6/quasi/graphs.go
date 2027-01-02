package quasi

// A Graph is a simple graph on the vertices 0, ..., N-1.
type Graph struct {
	N     int
	Edges [][2]int
}

// Chromatic returns X_G from the proper colorings: the coefficient of M_α is
// the number of proper colorings in which the color i is used α_i times.
func (g Graph) Chromatic() QSym {
	return byWeight(g.N, func(v []int) bool {
		for _, e := range g.Edges {
			if v[e[0]] == v[e[1]] {
				return false
			}
		}
		return true
	})
}

// AcyclicOrientations lists the orientations of G without a directed cycle.
// An orientation is a list of arcs (u, v), one arc u → v for each edge.
func (g Graph) AcyclicOrientations() [][][2]int {
	var out [][][2]int
	m := len(g.Edges)
	for mask := 0; mask < 1<<m; mask++ {
		arcs := make([][2]int, m)
		for i, e := range g.Edges {
			if mask&(1<<i) == 0 {
				arcs[i] = e
			} else {
				arcs[i] = [2]int{e[1], e[0]}
			}
		}
		if acyclic(g.N, arcs) {
			out = append(out, arcs)
		}
	}
	return out
}

// acyclic removes sources one at a time and reports whether all vertices go.
func acyclic(n int, arcs [][2]int) bool {
	indeg := make([]int, n)
	for _, a := range arcs {
		indeg[a[1]]++
	}
	var stack []int
	for v := 0; v < n; v++ {
		if indeg[v] == 0 {
			stack = append(stack, v)
		}
	}
	seen := 0
	for len(stack) > 0 {
		v := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		seen++
		for _, a := range arcs {
			if a[0] == v {
				indeg[a[1]]--
				if indeg[a[1]] == 0 {
					stack = append(stack, a[1])
				}
			}
		}
	}
	return seen == n
}

// OrientationPoset returns the poset of an acyclic orientation: u < v if
// there is a directed path from u to v.
func OrientationPoset(n int, arcs [][2]int) Poset {
	less := make([][]bool, n)
	for i := range less {
		less[i] = make([]bool, n)
	}
	for _, a := range arcs {
		less[a[0]][a[1]] = true
	}
	for k := 0; k < n; k++ {
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				if less[i][k] && less[k][j] {
					less[i][j] = true
				}
			}
		}
	}
	return Poset{N: n, Less: less}
}

// ByOrientations returns Σ K_{P_o,θ_o} over the acyclic orientations o, where
// θ_o reverses one linear extension of P_o, so that every relation is strict.
// Each term is expanded with the fundamental lemma.
func (g Graph) ByOrientations() QSym {
	r := QSym{}
	for _, arcs := range g.AcyclicOrientations() {
		// region orientations
		p := OrientationPoset(g.N, arcs)
		ext := p.LinearExtensions()[0]
		theta := make([]int, g.N)
		for j, t := range ext {
			theta[t] = g.N - j
		}
		r = r.Add(p.ByLinearExtensions(theta), 1)
		// endregion
	}
	return r
}
