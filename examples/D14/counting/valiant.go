package counting

// Junction permits exactly one of two arcs. The first arc enters at vertex 1 and leaves at 4, the
// second enters at 4 and leaves at 1.
var Junction = [4][4]int64{{0, 1, -1, -1}, {1, -1, 1, 1}, {0, 1, 1, 2}, {0, 1, 3, 0}}

// ClauseArcs are the inner arcs of the gadget of a clause, with the vertices 0, 1, 2 and the
// centre 3. The outer arcs are 0 to 1, 1 to 2 and 2 to 0.
var ClauseArcs = [8][2]int{{0, 1}, {1, 0}, {0, 3}, {3, 0}, {1, 3}, {3, 1}, {2, 3}, {3, 2}}

// Clause has three literals: j for the variable j and -j for its negation, with j >= 1.
type Clause [3]int

// region valiant

// Valiant returns a matrix with the permanent 4^(3m) s, for a formula with n variables, m clauses
// and s satisfying assignments.
func Valiant(n int, formula []Clause) [][]int64 {
	places := make([][2][]int, n+1) // for each variable the junctions of x, and those of not x
	for i, clause := range formula {
		for k, lit := range clause {
			if lit > 0 {
				places[lit][0] = append(places[lit][0], 3*i+k)
			} else {
				places[-lit][1] = append(places[-lit][1], 3*i+k)
			}
		}
	}
	g := &graph{}
	first := g.add(12 * len(formula)) // four vertices for each junction
	for j := range 3 * len(formula) {
		for a, row := range Junction {
			for b, w := range row {
				g.arc(first+4*j+a, first+4*j+b, w)
			}
		}
	}
	for i := range formula {
		v := g.add(4)
		for _, a := range ClauseArcs {
			g.arc(v+a[0], v+a[1], 1)
		}
		for k := range 3 { // the outer arc k is the first arc of its junction
			j := first + 4*(3*i+k)
			g.arc(v+k, j, 1)
			g.arc(j+3, v+(k+1)%3, 1)
		}
	}
	for _, signs := range places[1:] {
		base := g.add(1)
		for _, list := range signs {
			g.cycle(base, first, list)
		}
	}
	return g.m
}

// cycle draws a cycle through base whose arcs are the second arcs of the junctions in the list.
// Its other vertices have loops. An empty list gives a loop at base.
func (g *graph) cycle(base, first int, list []int) {
	if len(list) == 0 {
		g.arc(base, base, 1)
	}
	from := base
	for i, j := range list {
		to := base
		if i < len(list)-1 {
			to = g.add(1)
			g.arc(to, to, 1)
		}
		g.arc(from, first+4*j+3, 1)
		g.arc(first+4*j, to, 1)
		from = to
	}
}

// endregion valiant

// A graph is a square matrix of weights that can grow.
type graph struct{ m [][]int64 }

// add gives the graph k new vertices and returns the first of them.
func (g *graph) add(k int) int {
	n := len(g.m)
	for i := range g.m {
		g.m[i] = append(g.m[i], make([]int64, k)...)
	}
	for range k {
		g.m = append(g.m, make([]int64, n+k))
	}
	return n
}

func (g *graph) arc(a, b int, w int64) { g.m[a][b] += w }

// ZeroOne returns a matrix with the entries 0 and 1 whose permanent is the one of m modulo 2^bits.
// Each entry w of m is taken modulo 2^bits. If it is more than 1, new vertices replace its arc.
func ZeroOne(m [][]int64, bits int) [][]int64 {
	g := &graph{}
	g.add(len(m))
	for u, row := range m {
		for v, w := range row {
			g.weight(u, v, uint64(w)&(1<<bits-1))
		}
	}
	return g.m
}

// region weight

// weight joins u to v with the weight w by arcs of the weight 1. The vertices a_k, ..., a_0 form a
// chain with two ways from a_i to a_(i-1), so there are 2^i ways from a_i to a_0.
func (g *graph) weight(u, v int, w uint64) {
	if w <= 1 {
		g.arc(u, v, int64(w))
		return
	}
	a := g.add(1) // a_0
	g.arc(a, a, 1)
	g.arc(a, v, 1)
	for ; w > 0; w >>= 1 {
		if w&1 == 1 {
			g.arc(u, a, 1)
		}
		if w > 1 {
			b := g.add(2) // the next vertex of the chain, and one for the second way
			g.arc(b, b, 1)
			g.arc(b+1, b+1, 1)
			g.arc(b, a, 1)
			g.arc(b, b+1, 1)
			g.arc(b+1, a, 1)
			a = b
		}
	}
}

// endregion weight
