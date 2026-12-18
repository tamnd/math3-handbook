// Package pidwork puts the structure theorem over a principal ideal domain to
// work, as in Chapter 4 of A6 Modules. It computes the Hermite normal form of
// an integer matrix, solves A x = b in integers with the Smith normal form of
// the package smith of A4, and finds the critical group of a graph from its
// Laplacian. It also lists the abelian groups of a given order, counts their
// elements of each order, and runs chip firing on a graph.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package pidwork

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

// Ints turns a matrix of int64 into a matrix of *big.Int.
func Ints(a [][]int64) [][]*big.Int { return smith.Ints(a) }

func identity(n int) [][]*big.Int {
	m := make([][]*big.Int, n)
	for i := range m {
		m[i] = make([]*big.Int, n)
		for j := range m[i] {
			m[i][j] = big.NewInt(0)
			if i == j {
				m[i][j].SetInt64(1)
			}
		}
	}
	return m
}

func cloneM(a [][]*big.Int) [][]*big.Int {
	m := make([][]*big.Int, len(a))
	for i := range a {
		m[i] = make([]*big.Int, len(a[i]))
		for j := range a[i] {
			m[i][j] = new(big.Int).Set(a[i][j])
		}
	}
	return m
}

// subRow sets row i of m to row i minus c times row t.
func subRow(m [][]*big.Int, i, t int, c *big.Int) {
	for j := range m[i] {
		m[i][j].Sub(m[i][j], new(big.Int).Mul(c, m[t][j]))
	}
}

// MatMul returns the product a b of integer matrices.
func MatMul(a, b [][]*big.Int) [][]*big.Int {
	return smith.MatMul[*big.Int](smith.Int{}, a, b)
}

// Det returns the determinant of a small square integer matrix.
func Det(a [][]*big.Int) *big.Int { return smith.Det[*big.Int](smith.Int{}, a) }

// HermiteResult is a Hermite normal form H = U A with U invertible over Z.
type HermiteResult struct {
	H, U [][]*big.Int
	Rank int
}

// Hermite returns the Hermite normal form H = U a of the integer matrix a.
// Column by column, Euclid's algorithm on the rows below the last pivot
// leaves one nonzero entry, which becomes the next pivot. It is made
// positive, and the entries above it are reduced into 0, ..., pivot - 1.
func Hermite(a [][]*big.Int) HermiteResult {
	m := len(a)
	n := 0
	if m > 0 {
		n = len(a[0])
	}
	h, u := cloneM(a), identity(m)
	swap := func(i, t int) {
		h[i], h[t] = h[t], h[i]
		u[i], u[t] = u[t], u[i]
	}
	r := 0 // the number of pivots so far
	for j := 0; j < n && r < m; j++ {
		for {
			// The row with the least nonzero |entry| in column j goes to row r.
			best := -1
			for i := r; i < m; i++ {
				if h[i][j].Sign() != 0 && (best < 0 || h[i][j].CmpAbs(h[best][j]) < 0) {
					best = i
				}
			}
			if best < 0 {
				break // column j has no pivot
			}
			swap(r, best)
			done := true
			for i := r + 1; i < m; i++ {
				if h[i][j].Sign() == 0 {
					continue
				}
				q := new(big.Int).Quo(h[i][j], h[r][j])
				subRow(h, i, r, q)
				subRow(u, i, r, q)
				if h[i][j].Sign() != 0 {
					done = false // a remainder smaller than the pivot
				}
			}
			if done {
				break
			}
		}
		if r == m || h[r][j].Sign() == 0 {
			continue
		}
		// region hermite
		if h[r][j].Sign() < 0 { // make the pivot positive
			for k := range h[r] {
				h[r][k].Neg(h[r][k])
			}
			for k := range u[r] {
				u[r][k].Neg(u[r][k])
			}
		}
		for i := 0; i < r; i++ {
			q := new(big.Int).Div(h[i][j], h[r][j]) // floor, as h[r][j] > 0
			subRow(h, i, r, q)
			subRow(u, i, r, q)
		}
		r++
		// endregion
	}
	return HermiteResult{H: h, U: u, Rank: r}
}

// IsHermite reports whether h is in Hermite normal form: the nonzero rows
// come first, the first nonzero entry of each of them is positive and lies to
// the right of the one in the row above, and each entry above a pivot lies in
// 0, ..., pivot - 1.
func IsHermite(h [][]*big.Int) bool {
	last := -1
	zero := false
	for i := range h {
		p := -1
		for j := range h[i] {
			if h[i][j].Sign() != 0 {
				p = j
				break
			}
		}
		if p < 0 {
			zero = true
			continue
		}
		if zero || p <= last || h[i][p].Sign() <= 0 {
			return false
		}
		for k := 0; k < i; k++ {
			if h[k][p].Sign() < 0 || h[k][p].Cmp(h[i][p]) >= 0 {
				return false
			}
		}
		last = p
	}
	return true
}

// ErrNoSolution says that A x = b has no solution in integers.
var ErrNoSolution = errors.New("pidwork: no integer solution")

// Solution is the set x0 + Z k_1 + ... + Z k_s of all integer solutions of
// A x = b, where the k_i form a basis of the solutions of A x = 0.
type Solution struct {
	X0     []*big.Int
	Kernel [][]*big.Int
}

// Solve returns all integer solutions of a x = b. With P a Q = D in Smith
// normal form, put x = Q y. Then a x = b becomes D y = P b, one equation
// d_i y_i = c_i for each row. The columns of Q past the rank span the
// solutions of a x = 0.
func Solve(a [][]*big.Int, b []*big.Int) (Solution, error) {
	s := smith.Smith[*big.Int](smith.Int{}, a)
	k := len(s.Q)
	c := make([]*big.Int, len(b)) // c = P b
	for i := range s.P {
		c[i] = new(big.Int)
		for t := range b {
			c[i].Add(c[i], new(big.Int).Mul(s.P[i][t], b[t]))
		}
	}
	y := make([]*big.Int, k)
	for i := range y {
		y[i] = new(big.Int)
	}
	// region solve
	for i := range c {
		if i >= s.Rank {
			if c[i].Sign() != 0 {
				return Solution{}, ErrNoSolution // the row 0 = c_i
			}
			continue
		}
		q, r := new(big.Int).QuoRem(c[i], s.D[i][i], new(big.Int))
		if r.Sign() != 0 {
			return Solution{}, ErrNoSolution // d_i does not divide c_i
		}
		y[i] = q
	}
	// endregion
	sol := Solution{X0: make([]*big.Int, k)}
	for i := range sol.X0 { // x0 = Q y
		sol.X0[i] = new(big.Int)
		for t := range y {
			sol.X0[i].Add(sol.X0[i], new(big.Int).Mul(s.Q[i][t], y[t]))
		}
	}
	for t := s.Rank; t < k; t++ { // the columns t of Q with y_t free
		col := make([]*big.Int, k)
		for i := range col {
			col[i] = new(big.Int).Set(s.Q[i][t])
		}
		sol.Kernel = append(sol.Kernel, col)
	}
	return sol, nil
}

// Graph is a multigraph on the vertices 0, ..., N-1; each pair in Edges is
// one edge.
type Graph struct {
	N     int
	Edges [][2]int
}

// Laplacian returns L = D - A, with the degrees D on the diagonal and minus
// the number of edges between i and j off it.
func (g Graph) Laplacian() [][]int64 {
	l := make([][]int64, g.N)
	for i := range l {
		l[i] = make([]int64, g.N)
	}
	for _, e := range g.Edges {
		u, v := e[0], e[1]
		l[u][u]++
		l[v][v]++
		l[u][v]--
		l[v][u]--
	}
	return l
}

// Reduced returns the Laplacian with the row and the column of the vertex q
// deleted.
func (g Graph) Reduced(q int) [][]int64 {
	l := g.Laplacian()
	var r [][]int64
	for i := range l {
		if i == q {
			continue
		}
		var row []int64
		for j := range l[i] {
			if j != q {
				row = append(row, l[i][j])
			}
		}
		r = append(r, row)
	}
	return r
}

// Critical returns the invariant factors d_1 | d_2 | ... (all > 1) of the
// critical group of a connected graph, the cokernel of its reduced
// Laplacian, and the order of the group, which is their product.
func Critical(g Graph) ([]*big.Int, *big.Int) {
	// region critical
	st := smith.StructureOf(g.Reduced(g.N - 1))
	order := big.NewInt(1)
	for _, d := range st.Invariant {
		order.Mul(order, d)
	}
	return st.Invariant, order
	// endregion
}

// Cycle returns the cycle C_n.
func Cycle(n int) Graph {
	g := Graph{N: n}
	for i := 0; i < n; i++ {
		g.Edges = append(g.Edges, [2]int{i, (i + 1) % n})
	}
	return g
}

// Complete returns the complete graph K_n.
func Complete(n int) Graph {
	g := Graph{N: n}
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			g.Edges = append(g.Edges, [2]int{i, j})
		}
	}
	return g
}

// Wheel returns the wheel W_n: the cycle C_n on 0, ..., n-1 and a hub n
// joined to each of them.
func Wheel(n int) Graph {
	g := Cycle(n)
	g.N = n + 1
	for i := 0; i < n; i++ {
		g.Edges = append(g.Edges, [2]int{i, n})
	}
	return g
}

// Fire fires the vertex v: v sends one chip along each of its edges.
func (g Graph) Fire(chips []int64, v int) {
	for _, e := range g.Edges {
		if e[0] == v {
			chips[v]--
			chips[e[1]]++
		} else if e[1] == v {
			chips[v]--
			chips[e[0]]++
		}
	}
}

// Stabilize fires vertices other than the sink q, as long as one of them
// holds at least as many chips as its degree. It returns the number of times
// each vertex fired. On a connected graph it stops, and the result does not
// depend on the order of the firings.
func (g Graph) Stabilize(chips []int64, q int) []int64 {
	deg := make([]int64, g.N)
	for _, e := range g.Edges {
		deg[e[0]]++
		deg[e[1]]++
	}
	fired := make([]int64, g.N)
	for {
		moved := false
		for v := 0; v < g.N; v++ {
			if v != q && chips[v] >= deg[v] {
				g.Fire(chips, v)
				fired[v]++
				moved = true
			}
		}
		if !moved {
			return fired
		}
	}
}

// Recurrent applies Dhar's burning test to a stable configuration: add to
// each vertex the number of its edges to the sink q, and stabilize. The
// configuration is recurrent exactly when every vertex other than q fires
// once.
func (g Graph) Recurrent(chips []int64, q int) bool {
	c := append([]int64(nil), chips...)
	for _, e := range g.Edges {
		if e[0] == q {
			c[e[1]]++
		} else if e[1] == q {
			c[e[0]]++
		}
	}
	fired := g.Stabilize(c, q)
	for v := range fired {
		if v != q && fired[v] != 1 {
			return false
		}
	}
	return true
}

// CountRecurrent counts the recurrent configurations of g with the sink q.
func (g Graph) CountRecurrent(q int) int {
	deg := make([]int64, g.N)
	for _, e := range g.Edges {
		deg[e[0]]++
		deg[e[1]]++
	}
	chips := make([]int64, g.N)
	count := 0
	var walk func(v int)
	walk = func(v int) {
		if v == g.N {
			if g.Recurrent(chips, q) {
				count++
			}
			return
		}
		if v == q {
			walk(v + 1)
			return
		}
		for c := int64(0); c < deg[v]; c++ {
			chips[v] = c
			walk(v + 1)
		}
		chips[v] = 0
	}
	walk(0)
	return count
}

// partitions returns the partitions of e into positive parts, largest first.
func partitions(e, max int) [][]int {
	if e == 0 {
		return [][]int{nil}
	}
	var out [][]int
	for p := min(e, max); p >= 1; p-- {
		for _, rest := range partitions(e-p, p) {
			out = append(out, append([]int{p}, rest...))
		}
	}
	return out
}

// AbelianGroups lists the abelian groups of order n, each by its invariant
// factors d_1 | d_2 | ... | d_t with d_1 > 1. There is one group for each
// choice of a partition of the exponent of each prime in n.
func AbelianGroups(n int64) [][]int64 {
	var primes []int64
	var exps []int
	m := n
	for p := int64(2); p*p <= m; p++ {
		e := 0
		for m%p == 0 {
			m /= p
			e++
		}
		if e > 0 {
			primes = append(primes, p)
			exps = append(exps, e)
		}
	}
	if m > 1 {
		primes = append(primes, m)
		exps = append(exps, 1)
	}
	out := [][]int64{nil}
	for i, p := range primes {
		var next [][]int64
		for _, g := range out {
			for _, lam := range partitions(exps[i], exps[i]) {
				// The largest part of each prime goes to the last factor.
				t := max(len(g), len(lam))
				h := make([]int64, t)
				for k := range h {
					h[k] = 1
				}
				copy(h[t-len(g):], g)
				for k, part := range lam {
					for range part {
						h[t-1-k] *= p
					}
				}
				next = append(next, h)
			}
		}
		out = next
	}
	return out
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// OrderCounts returns, for the group Z/d_1 + ... + Z/d_t, the number of its
// elements of each order. The cyclic group Z/d has gcd(k, d) elements killed
// by k, so the group has prod_i gcd(k, d_i) of them, and Moebius inversion
// over the divisors of k gives the number of elements of order k.
func OrderCounts(d []int64) map[int64]int64 {
	n := int64(1)
	for _, x := range d {
		n *= x
	}
	killed := map[int64]int64{}
	for k := int64(1); k <= n; k++ {
		if n%k != 0 {
			continue
		}
		c := int64(1)
		for _, x := range d {
			c *= gcd(k, x)
		}
		killed[k] = c
	}
	counts := map[int64]int64{}
	for k := int64(1); k <= n; k++ {
		if n%k != 0 {
			continue
		}
		c := killed[k]
		for j := int64(1); j < k; j++ {
			if k%j == 0 {
				c -= counts[j]
			}
		}
		counts[k] = c
	}
	return counts
}

// Sublattices returns the subgroups of index n in Z^2, each by the rows
// (a, b) and (0, d) of its Hermite normal form, with a d = n and 0 <= b < d.
func Sublattices(n int64) [][2][2]int64 {
	var out [][2][2]int64
	for a := n; a >= 1; a-- {
		if n%a != 0 {
			continue
		}
		d := n / a
		for b := int64(0); b < d; b++ {
			out = append(out, [2][2]int64{{a, b}, {0, d}})
		}
	}
	return out
}

// Recurrence returns a_0, ..., a_{N-1} for a_{n+k} = c_{k-1} a_{n+k-1} +
// ... + c_0 a_n with the initial values init = a_0, ..., a_{k-1}.
func Recurrence(c, init []int64, N int) []*big.Int {
	a := make([]*big.Int, 0, N)
	for _, x := range init {
		a = append(a, big.NewInt(x))
	}
	k := len(c)
	for len(a) < N {
		s := new(big.Int)
		n := len(a) - k
		for i := range c {
			s.Add(s, new(big.Int).Mul(big.NewInt(c[i]), a[n+i]))
		}
		a = append(a, s)
	}
	return a[:N]
}
