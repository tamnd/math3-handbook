package sat

import (
	"github.com/tamnd/math3-handbook/examples/D12/graphs"
	"github.com/tamnd/math3-handbook/examples/D12/np"
)

// ToIndependentSet maps a 3-CNF formula with m clauses to a graph and k = m. The
// graph has a vertex for each literal of each clause, a triangle for each clause,
// and an edge between each two opposite literals.
func ToIndependentSet(f CNF) (np.Graph, int) {
	// region three-sat-to-independent-set
	m := len(f.Clauses)
	g := np.NewGraph(3*m, nil) // the vertex 3j+t is the literal t of the clause j
	join := func(u, v int) { g[u][v], g[v][u] = true, true }
	for j := range m {
		join(3*j, 3*j+1)
		join(3*j, 3*j+2)
		join(3*j+1, 3*j+2)
	}
	for u := range 3 * m {
		for v := range 3 * m {
			if f.Clauses[u/3][u%3] == f.Clauses[v/3][v%3]^1 {
				join(u, v) // opposite literals
			}
		}
	}
	return g, m
	// endregion three-sat-to-independent-set
}

// ToColouring maps a 3-CNF formula to a graph that has a proper colouring with
// three colours exactly when the formula is satisfiable.
func ToColouring(f CNF) np.Graph {
	// region three-sat-to-colouring
	const T, F, B = 0, 1, 2 // the palette triangle: true, false, base
	n, m := f.N, len(f.Clauses)
	g := np.NewGraph(3+2*n+6*m, nil)
	join := func(u, v int) { g[u][v], g[v][u] = true, true }
	lit := func(l int) int { return 3 + l } // the vertex of the literal l
	join(T, F)
	join(T, B)
	join(F, B)
	for i := range n {
		join(lit(Pos(i)), lit(Neg(i)))
		join(lit(Pos(i)), B)
		join(lit(Neg(i)), B)
	}
	// or joins a and b to two corners of a new triangle and returns its third corner
	next := 3 + 2*n
	or := func(a, b int) int {
		p, q, r := next, next+1, next+2
		next += 3
		join(p, q)
		join(p, r)
		join(q, r)
		join(a, p)
		join(b, q)
		return r
	}
	for _, c := range f.Clauses {
		out := or(or(lit(c[0]), lit(c[1])), lit(c[2]))
		join(out, F)
		join(out, B) // so out must have the colour of T
	}
	return g
	// endregion three-sat-to-colouring
}

// Colourable reports whether g has a proper colouring with k colours, by backtracking.
func Colourable(g np.Graph, k int) bool {
	col := make([]int, len(g))
	for i := range col {
		col[i] = -1
	}
	var try func(v int) bool
	try = func(v int) bool {
		if v == len(g) {
			return true
		}
		for c := range k {
			ok := true
			for u := range v {
				if g[u][v] && col[u] == c {
					ok = false
					break
				}
			}
			if ok {
				col[v] = c
				if try(v + 1) {
					return true
				}
			}
		}
		col[v] = -1
		return false
	}
	return try(0)
}

// ToHamiltonian maps a 3-CNF formula with n variables and m clauses to a directed
// graph that has a Hamiltonian cycle exactly when the formula is satisfiable.
func ToHamiltonian(f CNF) *graphs.Digraph {
	// region three-sat-to-hamiltonian
	n, m := f.N, len(f.Clauses)
	L := 3*m + 3 // the row: an end, a buffer, then per clause two nodes and a buffer, an end
	row := func(i, k int) int { return i*L + k }
	s, t := n*L, n*L+1 // the start and the end of the chain of rows
	clause := func(j int) int { return n*L + 2 + j }
	g := graphs.New(n*L + 2 + m)
	arc := func(u, v int) { g.AddArc(u, v, 0) }
	for i := range n {
		for k := 0; k+1 < L; k++ {
			arc(row(i, k), row(i, k+1)) // to the right: x_i is true
			arc(row(i, k+1), row(i, k)) // to the left: x_i is false
		}
		ends := []int{row(i, 0), row(i, L-1)}
		for _, e := range ends {
			if i == 0 {
				arc(s, e)
			}
			if i+1 < n {
				arc(e, row(i+1, 0))
				arc(e, row(i+1, L-1))
			} else {
				arc(e, t)
			}
		}
	}
	arc(t, s)
	for j, c := range f.Clauses {
		for _, l := range c {
			a, b := row(l>>1, 3*j+2), row(l>>1, 3*j+3)
			if l&1 == 1 {
				a, b = b, a // a negated literal is visited while going left
			}
			arc(a, clause(j))
			arc(clause(j), b)
		}
	}
	return g
	// endregion three-sat-to-hamiltonian
}

// Undirect replaces each vertex v of g by a path in(v), mid(v), out(v), and each
// arc (u, v) by the edge out(u) in(v).
func Undirect(g *graphs.Digraph) np.Graph {
	// region directed-to-undirected
	n := g.N()
	h := np.NewGraph(3*n, nil) // in(v) = 3v, mid(v) = 3v+1, out(v) = 3v+2
	join := func(u, v int) { h[u][v], h[v][u] = true, true }
	for v := range n {
		join(3*v, 3*v+1)
		join(3*v+1, 3*v+2)
		for _, a := range g.Out[v] {
			if a.To != v {
				join(3*v+2, 3*a.To)
			}
		}
	}
	return h
	// endregion directed-to-undirected
}

// HasDirectedHamiltonianCycle reports by backtracking whether g has a directed
// cycle through all its vertices.
func HasDirectedHamiltonianCycle(g *graphs.Digraph) bool {
	n := g.N()
	if n == 0 {
		return false
	}
	used := make([]bool, n)
	used[0] = true
	var try func(u, k int) bool
	try = func(u, k int) bool {
		for _, a := range g.Out[u] {
			if k == n && a.To == 0 {
				return true
			}
			if !used[a.To] {
				used[a.To] = true
				if try(a.To, k+1) {
					return true
				}
				used[a.To] = false
			}
		}
		return false
	}
	return try(0, 1)
}

// ToSubsetSum maps a 3-CNF formula to numbers and a target in base 10. It needs
// n + m <= 18, so that the numbers fit in an int64.
func ToSubsetSum(f CNF) ([]int64, int64) {
	// region three-sat-to-subset-sum
	n, m := f.N, len(f.Clauses)
	pow := make([]int64, n+m) // the clause j has the digit j, the variable i the digit m+i
	pow[0] = 1
	for d := 1; d < n+m; d++ {
		pow[d] = 10 * pow[d-1]
	}
	var nums []int64
	var target int64
	for i := range n {
		yes, no := pow[m+i], pow[m+i] // x_i true, x_i false
		for j, c := range f.Clauses {
			for _, l := range c {
				if l == Pos(i) {
					yes += pow[j]
				}
				if l == Neg(i) {
					no += pow[j]
				}
			}
		}
		nums = append(nums, yes, no)
		target += pow[m+i]
	}
	for j := range m {
		nums = append(nums, pow[j], pow[j]) // two slack numbers for each clause
		target += 3 * pow[j]
	}
	return nums, target
	// endregion three-sat-to-subset-sum
}

// HasSubsetSum reports by brute force whether some subset of a sums to t.
func HasSubsetSum(a []int64, t int64) bool {
	for mask := 0; mask < 1<<len(a); mask++ {
		var s int64
		for i, x := range a {
			if mask>>i&1 == 1 {
				s += x
			}
		}
		if s == t {
			return true
		}
	}
	return false
}
