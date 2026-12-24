// Package space has three algorithms that save memory (D14, Chapter 3): the recursion of Savitch, the inductive
// counting of Immerman and Szelepcsényi, and the register method of Cook and Mertz for the values in a tree.
package space

import "math/bits"

// Graph is a directed graph on the vertices 0, 1, ..., len(g)-1. The entry g[u][v] says if there is an edge.
type Graph [][]bool

// NewGraph is the graph with n vertices and the given edges.
func NewGraph(n int, edges ...[2]int) Graph {
	g := make(Graph, n)
	for v := range g {
		g[v] = make([]bool, n)
	}
	for _, e := range edges {
		g[e[0]][e[1]] = true
	}
	return g
}

// Meter counts the calls of Reach and the largest number of bits in the memory.
type Meter struct{ Calls, Bits, MaxBits int }

// region reach

// Reach says if g has a path from u to v with at most 2^i edges. The meter counts
// the bits of u, v and w at each level that has not ended.
func (g Graph) Reach(u, v, i int, m *Meter) bool {
	m.Calls++
	if i == 0 {
		return u == v || g[u][v]
	}
	size := 3 * bits.Len(uint(len(g)-1))
	m.Bits += size
	m.MaxBits = max(m.MaxBits, m.Bits)
	defer func() { m.Bits -= size }()
	for w := range g {
		if g.Reach(u, w, i-1, m) && g.Reach(w, v, i-1, m) {
			return true
		}
	}
	return false
}

// endregion reach

// Guess gives a guessed path from the start s to u with at most i edges, or nil for the guess that there is none. It
// may be wrong.
type Guess func(u, i int) []int

// goodPath says if p is a path from s to u with at most i edges.
func (g Graph) goodPath(p []int, s, u, i int) bool {
	if len(p) > i+1 || p[0] != s || p[len(p)-1] != u {
		return false
	}
	for j := 1; j < len(p); j++ {
		if !g[p[j-1]][p[j]] {
			return false
		}
	}
	return true
}

// region count

// Next computes the number of vertices at distance at most i+1 from s, if r is
// this number for i. It returns false if it gives up.
func (g Graph) Next(s, i, r int, guess Guess) (int, bool) {
	next := 0
	for v := range g {
		seen, found := 0, false
		for u := range g {
			p := guess(u, i)
			if p == nil {
				continue
			}
			if !g.goodPath(p, s, u, i) {
				return 0, false
			}
			seen++
			found = found || u == v || g[u][v]
		}
		if seen != r {
			return 0, false
		}
		if found {
			next++
		}
	}
	return next, true
}

// endregion count

// Tree is a binary tree with one bit at each vertex. A leaf has no children, and its bit is Bit. At another vertex
// Table[x][y] is the value for the values x and y of the two children.
type Tree struct {
	Bit         int
	Table       [2][2]int
	Left, Right *Tree
}

// Value is the value of the root, computed in the usual way.
func (t *Tree) Value() int {
	if t.Left == nil {
		return t.Bit
	}
	return t.Table[t.Left.Value()][t.Right.Value()]
}

// Registers is a memory of three numbers modulo P. The field Calls counts the calls of Add.
type Registers struct {
	P     int
	R     [3]int
	Calls int
}

// region add

// Add adds s times the value of t to the register z, modulo P. The other two
// registers x and y are in use. At the end they have their old values.
func (m *Registers) Add(t *Tree, s, x, y, z int) {
	m.Calls++
	if t.Left == nil {
		m.R[z] = m.mod(m.R[z] + s*t.Bit)
		return
	}
	oldX, oldY := m.R[x], m.R[y] // for a check only, the method does not use them
	for l := 1; l < m.P; l++ {
		m.R[x], m.R[y] = m.mod(l*m.R[x]), m.mod(l*m.R[y])
		m.Add(t.Left, 1, y, z, x)
		m.Add(t.Right, 1, x, z, y)
		m.R[z] = m.mod(m.R[z] - s*t.poly(m.R[x], m.R[y]))
		m.Add(t.Right, -1, x, z, y)
		m.Add(t.Left, -1, y, z, x)
		m.R[x], m.R[y] = m.mod(m.inverse(l)*m.R[x]), m.mod(m.inverse(l)*m.R[y])
	}
	if m.R[x] != oldX || m.R[y] != oldY {
		panic("a register does not have its old value")
	}
}

// endregion add

// poly is the polynomial of degree at most 1 in each variable that has the values of the table on the bits.
func (t *Tree) poly(x, y int) int {
	f := t.Table
	return f[0][0]*(1-x)*(1-y) + f[0][1]*(1-x)*y + f[1][0]*x*(1-y) + f[1][1]*x*y
}

func (m *Registers) mod(a int) int { return ((a % m.P) + m.P) % m.P }

func (m *Registers) inverse(a int) int {
	for b := 1; ; b++ {
		if m.mod(a*b) == 1 {
			return b
		}
	}
}

// Primes is the number of primes up to n, by trial division.
func Primes(n int) int {
	count := 0
	for q := 2; q <= n; q++ {
		prime := true
		for d := 2; d*d <= q && prime; d++ {
			prime = q%d != 0
		}
		if prime {
			count++
		}
	}
	return count
}
