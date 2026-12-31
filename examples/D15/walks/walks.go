// Package walks has the programs of D15 Chapter 5. It computes hitting times, commute times, Green functions,
// voltages and effective resistances of small graphs exactly, by linear systems over the rationals, and cover times
// exactly, by one system for each set of visited vertices. It lists the graphs on at most 8 vertices up to
// isomorphism. It runs the walks for 2-SAT and for the algorithm of Schöning, and it draws uniform spanning trees by
// the algorithms of Aldous and Broder and of Wilson.
package walks

import (
	"math/big"
	"math/rand/v2"
	"sort"
)

// Graph is a finite simple graph on the vertices 0, ..., N-1, stored by lists of neighbours.
type Graph struct {
	N   int
	Adj [][]int
}

// NewGraph returns the graph on n vertices with the given edges.
func NewGraph(n int, edges [][2]int) *Graph {
	g := &Graph{N: n, Adj: make([][]int, n)}
	for _, e := range edges {
		g.AddEdge(e[0], e[1])
	}
	return g
}

// AddEdge adds the edge uv. It ignores loops and edges that are already there.
func (g *Graph) AddEdge(u, v int) {
	if u == v || g.HasEdge(u, v) {
		return
	}
	g.Adj[u] = append(g.Adj[u], v)
	g.Adj[v] = append(g.Adj[v], u)
}

// HasEdge reports whether u and v are neighbours.
func (g *Graph) HasEdge(u, v int) bool {
	for _, w := range g.Adj[u] {
		if w == v {
			return true
		}
	}
	return false
}

// Deg returns the degree d(v), the number of neighbours of v.
func (g *Graph) Deg(v int) int { return len(g.Adj[v]) }

// M returns the number of edges.
func (g *Graph) M() int {
	s := 0
	for v := range g.Adj {
		s += len(g.Adj[v])
	}
	return s / 2
}

// Edges returns the edges as pairs u < v, in increasing order.
func (g *Graph) Edges() [][2]int {
	var es [][2]int
	for u := 0; u < g.N; u++ {
		for _, v := range g.Adj[u] {
			if u < v {
				es = append(es, [2]int{u, v})
			}
		}
	}
	sort.Slice(es, func(i, j int) bool {
		if es[i][0] != es[j][0] {
			return es[i][0] < es[j][0]
		}
		return es[i][1] < es[j][1]
	})
	return es
}

// Connected reports whether the graph is connected.
func (g *Graph) Connected() bool {
	if g.N == 0 {
		return true
	}
	seen := make([]bool, g.N)
	stack := []int{0}
	seen[0] = true
	k := 1
	for len(stack) > 0 {
		u := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, v := range g.Adj[u] {
			if !seen[v] {
				seen[v] = true
				k++
				stack = append(stack, v)
			}
		}
	}
	return k == g.N
}

// Without returns a copy of g without the edge uv.
func (g *Graph) Without(u, v int) *Graph {
	h := &Graph{N: g.N, Adj: make([][]int, g.N)}
	for _, e := range g.Edges() {
		if (e[0] == u && e[1] == v) || (e[0] == v && e[1] == u) {
			continue
		}
		h.AddEdge(e[0], e[1])
	}
	return h
}

// Path returns the path 0 - 1 - ... - (n-1).
func Path(n int) *Graph {
	g := NewGraph(n, nil)
	for i := 0; i+1 < n; i++ {
		g.AddEdge(i, i+1)
	}
	return g
}

// Cycle returns the cycle C_n on 0, ..., n-1.
func Cycle(n int) *Graph {
	g := Path(n)
	g.AddEdge(n-1, 0)
	return g
}

// Complete returns K_n.
func Complete(n int) *Graph {
	g := NewGraph(n, nil)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			g.AddEdge(i, j)
		}
	}
	return g
}

// Star returns the star with the centre 0 and the leaves 1, ..., leaves.
func Star(leaves int) *Graph {
	g := NewGraph(leaves+1, nil)
	for i := 1; i <= leaves; i++ {
		g.AddEdge(0, i)
	}
	return g
}

// Lollipop returns the lollipop graph with a clique on 0, ..., k-1 and a path k-1, k, ..., k+l-1 of l more vertices.
// The clique meets the path at the vertex k-1, and the far end of the path is k+l-1.
func Lollipop(k, l int) *Graph {
	g := Complete(k + l)
	h := NewGraph(k+l, nil)
	for _, e := range g.Edges() {
		if e[1] < k {
			h.AddEdge(e[0], e[1])
		}
	}
	for i := k - 1; i+1 < k+l; i++ {
		h.AddEdge(i, i+1)
	}
	return h
}

// Grid returns the a by b grid; the vertex in row i and column j is i*b + j.
func Grid(a, b int) *Graph {
	g := NewGraph(a*b, nil)
	for i := 0; i < a; i++ {
		for j := 0; j < b; j++ {
			if j+1 < b {
				g.AddEdge(i*b+j, i*b+j+1)
			}
			if i+1 < a {
				g.AddEdge(i*b+j, (i+1)*b+j)
			}
		}
	}
	return g
}

// Cube returns the cube {0, 1}^d; two words are neighbours when they differ in one bit.
func Cube(d int) *Graph {
	g := NewGraph(1<<d, nil)
	for x := 0; x < 1<<d; x++ {
		for i := 0; i < d; i++ {
			g.AddEdge(x, x^(1<<i))
		}
	}
	return g
}

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

// solve solves a x = b over the rationals by Gaussian elimination. The matrix a must be square and nonsingular.
// It changes a and b.
func solve(a [][]*big.Rat, b []*big.Rat) []*big.Rat {
	n := len(b)
	t := new(big.Rat)
	for c := 0; c < n; c++ {
		p := c
		for p < n && a[p][c].Sign() == 0 {
			p++
		}
		if p == n {
			panic("walks: singular system")
		}
		a[c], a[p] = a[p], a[c]
		b[c], b[p] = b[p], b[c]
		for r := 0; r < n; r++ {
			if r == c || a[r][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Quo(a[r][c], a[c][c])
			for k := c; k < n; k++ {
				a[r][k].Sub(a[r][k], t.Mul(f, a[c][k]))
			}
			b[r].Sub(b[r], t.Mul(f, b[c]))
		}
	}
	x := make([]*big.Rat, n)
	for i := range x {
		x[i] = new(big.Rat).Quo(b[i], a[i][i])
	}
	return x
}

// region first-step
// FirstStep solves the equations of first-step analysis. On the set free it returns the solution of
// f(x) = c(x) + (1/d(x)) * (sum of f(y) over the neighbours y of x), and off free it returns fixed(x).
// The system has one solution when every vertex of free has a path to a vertex outside free.
func FirstStep(g *Graph, free []bool, c, fixed []*big.Rat) []*big.Rat {
	idx := make([]int, g.N)
	var vs []int
	for x := 0; x < g.N; x++ {
		idx[x] = -1
		if free[x] {
			idx[x] = len(vs)
			vs = append(vs, x)
		}
	}
	a := make([][]*big.Rat, len(vs))
	b := make([]*big.Rat, len(vs))
	for i, x := range vs {
		a[i] = make([]*big.Rat, len(vs))
		for j := range a[i] {
			a[i][j] = new(big.Rat)
		}
		d := int64(g.Deg(x))
		a[i][i].SetInt64(d) // d(x) f(x) - sum f(y) = d(x) c(x)
		b[i] = new(big.Rat).Mul(c[x], rat(d, 1))
		for _, y := range g.Adj[x] {
			if free[y] {
				a[i][idx[y]].Sub(a[i][idx[y]], rat(1, 1))
			} else {
				b[i].Add(b[i], fixed[y])
			}
		}
	}
	sol := solve(a, b)
	f := make([]*big.Rat, g.N)
	for x := 0; x < g.N; x++ {
		if free[x] {
			f[x] = sol[idx[x]]
		} else {
			f[x] = new(big.Rat).Set(fixed[x])
		}
	}
	return f
}

// endregion

func ratVec(n int, v *big.Rat) []*big.Rat {
	r := make([]*big.Rat, n)
	for i := range r {
		r[i] = new(big.Rat).Set(v)
	}
	return r
}

// HittingTimes returns the vector of H(x, v) = E_x[tau_v] over all x.
func HittingTimes(g *Graph, v int) []*big.Rat {
	free := make([]bool, g.N)
	for x := range free {
		free[x] = x != v
	}
	return FirstStep(g, free, ratVec(g.N, rat(1, 1)), ratVec(g.N, new(big.Rat)))
}

// Hitting returns H(u, v).
func Hitting(g *Graph, u, v int) *big.Rat { return HittingTimes(g, v)[u] }

// Commute returns the commute time C(u, v) = H(u, v) + H(v, u).
func Commute(g *Graph, u, v int) *big.Rat {
	return new(big.Rat).Add(Hitting(g, u, v), Hitting(g, v, u))
}

// Green returns G_v(u, u), the mean number of visits to u before tau_v for the walk from u; the visit at time 0
// counts.
func Green(g *Graph, u, v int) *big.Rat {
	free := make([]bool, g.N)
	c := ratVec(g.N, new(big.Rat))
	for x := range free {
		free[x] = x != v
	}
	c[u].SetInt64(1)
	return FirstStep(g, free, c, ratVec(g.N, new(big.Rat)))[u]
}

// HitFirst returns P_x(tau_u < tau_v) for all x.
func HitFirst(g *Graph, u, v int) []*big.Rat {
	free := make([]bool, g.N)
	fixed := ratVec(g.N, new(big.Rat))
	for x := range free {
		free[x] = x != u && x != v
	}
	fixed[u].SetInt64(1)
	return FirstStep(g, free, ratVec(g.N, new(big.Rat)), fixed)
}

// region resistance
// Voltages returns the voltages of the unit current flow from u to v, for unit resistances, with the voltage 0 at v.
// It solves L_v phi = e_u, where L_v is the Laplacian L = D - A without the row and the column of v.
// The effective resistance R(u, v) is phi[u].
func Voltages(g *Graph, u, v int) []*big.Rat {
	free := make([]bool, g.N)
	c := ratVec(g.N, new(big.Rat))
	for x := range free {
		free[x] = x != v
	}
	c[u].SetFrac64(1, int64(g.Deg(u))) // d(u) phi(u) - sum phi(y) = 1
	return FirstStep(g, free, c, ratVec(g.N, new(big.Rat)))
}

// Resistance returns the effective resistance R(u, v) for unit resistances.
func Resistance(g *Graph, u, v int) *big.Rat { return Voltages(g, u, v)[u] }

// endregion

// Laplacian returns L = D - A.
func Laplacian(g *Graph) [][]*big.Rat {
	l := make([][]*big.Rat, g.N)
	for i := range l {
		l[i] = ratVec(g.N, new(big.Rat))
		l[i][i].SetInt64(int64(g.Deg(i)))
		for _, j := range g.Adj[i] {
			l[i][j].SetInt64(-1)
		}
	}
	return l
}

// Det returns the determinant of a square rational matrix, by elimination; it does not change a.
func Det(a [][]*big.Rat) *big.Rat {
	n := len(a)
	m := make([][]*big.Rat, n)
	for i := range a {
		m[i] = make([]*big.Rat, n)
		for j := range a[i] {
			m[i][j] = new(big.Rat).Set(a[i][j])
		}
	}
	det := rat(1, 1)
	t := new(big.Rat)
	for c := 0; c < n; c++ {
		p := c
		for p < n && m[p][c].Sign() == 0 {
			p++
		}
		if p == n {
			return new(big.Rat)
		}
		if p != c {
			m[c], m[p] = m[p], m[c]
			det.Neg(det)
		}
		det.Mul(det, m[c][c])
		for r := c + 1; r < n; r++ {
			if m[r][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Quo(m[r][c], m[c][c])
			for k := c; k < n; k++ {
				m[r][k].Sub(m[r][k], t.Mul(f, m[c][k]))
			}
		}
	}
	return det
}

// TreeCount returns the number of spanning trees, det L_v with v = N-1 (the matrix-tree theorem).
func TreeCount(g *Graph) *big.Int {
	l := Laplacian(g)
	n := g.N - 1
	m := make([][]*big.Rat, n)
	for i := 0; i < n; i++ {
		m[i] = l[i][:n]
	}
	d := Det(m)
	if !d.IsInt() {
		panic("walks: the tree count is not an integer")
	}
	return new(big.Int).Set(d.Num())
}

// TreesWith returns the number of spanning trees that contain the edge uv: all trees minus the trees of g - uv.
func TreesWith(g *Graph, u, v int) *big.Int {
	return new(big.Int).Sub(TreeCount(g), TreeCount(g.Without(u, v)))
}

// region cover
// CoverTime returns the mean time for the walk from start to visit every vertex. For each set S of visited vertices,
// from the largest sets down, it solves E_S(x) = 1 + (1/d(x)) * sum over neighbours y of E_S(y) if y is in S, and of
// E_{S+y}(y) if not, with E_V = 0. It takes time 2^N times a polynomial, so N must be small.
func CoverTime(g *Graph, start int) *big.Rat {
	n := g.N
	full := 1<<n - 1
	e := make([][]*big.Rat, 1<<n)
	e[full] = ratVec(n, new(big.Rat))
	for s := full - 1; s >= 1; s-- {
		if s&(1<<start) == 0 {
			continue // every set of visited vertices contains the start
		}
		free := make([]bool, n)
		c := ratVec(n, new(big.Rat))
		for x := 0; x < n; x++ {
			if s&(1<<x) == 0 {
				continue
			}
			free[x] = true
			out := new(big.Rat) // the neighbours outside S, which end the stage
			for _, y := range g.Adj[x] {
				if s&(1<<y) == 0 {
					out.Add(out, e[s|1<<y][y])
				}
			}
			c[x].Add(rat(1, 1), out.Quo(out, rat(int64(g.Deg(x)), 1)))
		}
		// On S the neighbours outside are fixed at 0 here, since their values are already in c.
		e[s] = FirstStep(g, free, c, ratVec(n, new(big.Rat)))
	}
	return e[1<<start][start]
}

// endregion

// Harmonic returns H_n = 1 + 1/2 + ... + 1/n.
func Harmonic(n int) *big.Rat {
	h := new(big.Rat)
	for i := 1; i <= n; i++ {
		h.Add(h, rat(1, int64(i)))
	}
	return h
}

// LollipopHitting returns (k - 1) + l k (k - 1) + l^2, the hitting time from a vertex of the clique other than k-1
// to the far end of the path, in Lollipop(k, l).
func LollipopHitting(k, l int) int { return (k - 1) + l*k*(k-1) + l*l }

// BestLollipop returns the largest value of LollipopHitting(k, n - k) over 1 <= k <= n, and the sizes k that give it.
func BestLollipop(n int) (int, []int) {
	best, ks := -1, []int(nil)
	for k := 1; k <= n; k++ {
		h := LollipopHitting(k, n-k)
		if h > best {
			best, ks = h, []int{k}
		} else if h == best {
			ks = append(ks, k)
		}
	}
	return best, ks
}

// HittingFloat returns the matrix of hitting times H(u, v) in floating point, by one solve for each target.
func HittingFloat(g *Graph) [][]float64 {
	n := g.N
	h := make([][]float64, n)
	for u := range h {
		h[u] = make([]float64, n)
	}
	for v := 0; v < n; v++ {
		idx := make([]int, n)
		var vs []int
		for x := 0; x < n; x++ {
			idx[x] = -1
			if x != v {
				idx[x] = len(vs)
				vs = append(vs, x)
			}
		}
		k := len(vs)
		a := make([][]float64, k)
		b := make([]float64, k)
		for i, x := range vs {
			a[i] = make([]float64, k)
			a[i][i] = float64(g.Deg(x))
			b[i] = float64(g.Deg(x))
			for _, y := range g.Adj[x] {
				if y != v {
					a[i][idx[y]]--
				}
			}
		}
		for c := 0; c < k; c++ {
			p := c
			for r := c + 1; r < k; r++ {
				if abs(a[r][c]) > abs(a[p][c]) {
					p = r
				}
			}
			a[c], a[p] = a[p], a[c]
			b[c], b[p] = b[p], b[c]
			for r := 0; r < k; r++ {
				if r == c {
					continue
				}
				f := a[r][c] / a[c][c]
				for j := c; j < k; j++ {
					a[r][j] -= f * a[c][j]
				}
				b[r] -= f * b[c]
			}
		}
		for i, x := range vs {
			h[x][v] = b[i] / a[i][i]
		}
	}
	return h
}

func abs(x float64) float64 {
	if x < 0 {
		return -x
	}
	return x
}

// Clause is a clause of a formula in conjunctive normal form. The literal +i is the variable i and -i is its
// negation, for i = 1, ..., n.
type Clause []int

func litTrue(l int, a []bool) bool {
	if l > 0 {
		return a[l-1]
	}
	return !a[-l-1]
}

// FirstFalse returns the index of the first clause that the assignment a makes false, or -1.
func FirstFalse(f []Clause, a []bool) int {
	for i, c := range f {
		sat := false
		for _, l := range c {
			if litTrue(l, a) {
				sat = true
				break
			}
		}
		if !sat {
			return i
		}
	}
	return -1
}

// region walksat
// WalkSAT runs the walk from the assignment a, which it changes, for at most maxSteps steps. While some clause is
// false, it takes the first false clause and flips the variable of one of its literals, chosen uniformly. It returns
// the number of steps and whether a satisfies f at the end.
func WalkSAT(f []Clause, a []bool, maxSteps int, r *rand.Rand) (int, bool) {
	for t := 0; t < maxSteps; t++ {
		i := FirstFalse(f, a)
		if i < 0 {
			return t, true
		}
		l := f[i][r.IntN(len(f[i]))]
		if l < 0 {
			l = -l
		}
		a[l-1] = !a[l-1]
	}
	return maxSteps, FirstFalse(f, a) < 0
}

// Schoening runs at most rounds rounds. Each round draws a uniform assignment of the n variables and runs WalkSAT
// for 3n steps. It returns a satisfying assignment and the number of the round, or nil and 0.
func Schoening(f []Clause, n, rounds int, r *rand.Rand) ([]bool, int) {
	for round := 1; round <= rounds; round++ {
		a := make([]bool, n)
		for i := range a {
			a[i] = r.IntN(2) == 1
		}
		if _, ok := WalkSAT(f, a, 3*n, r); ok {
			return a, round
		}
	}
	return nil, 0
}

// endregion

// SchoeningBase returns 2(k - 1)/k, the base of the running time of Schöning's algorithm for k-SAT.
func SchoeningBase(k int) *big.Rat { return rat(int64(2*(k-1)), int64(k)) }

// region aldous-broder
// AldousBroder walks from start until it has seen every vertex. For each other vertex v it keeps the vertex
// parent[v] from which the walk entered v for the first time; parent[start] = -1. It returns parent and the number
// of steps.
func AldousBroder(g *Graph, start int, r *rand.Rand) ([]int, int) {
	parent := make([]int, g.N)
	seen := make([]bool, g.N)
	seen[start], parent[start] = true, -1
	left, x, steps := g.N-1, start, 0
	for left > 0 {
		y := g.Adj[x][r.IntN(len(g.Adj[x]))]
		steps++
		if !seen[y] {
			seen[y], parent[y] = true, x
			left--
		}
		x = y
	}
	return parent, steps
}

// endregion

// region wilson
// Wilson returns a uniform spanning tree as pointers next[x] toward root, with next[root] = -1, and the number of
// steps of the walks. From each vertex i = 0, 1, ... not yet in the tree it walks until it hits the tree and records
// the last exit from each vertex in next; the path that next gives from i is the loop-erasure of the walk.
func Wilson(g *Graph, root int, r *rand.Rand) ([]int, int) {
	inTree := make([]bool, g.N)
	next := make([]int, g.N)
	inTree[root], next[root] = true, -1
	steps := 0
	for i := 0; i < g.N; i++ {
		for u := i; !inTree[u]; u = next[u] {
			next[u] = g.Adj[u][r.IntN(len(g.Adj[u]))]
			steps++
		}
		for u := i; !inTree[u]; u = next[u] {
			inTree[u] = true
		}
	}
	return next, steps
}

// endregion

// region loop-erase
// LoopErase returns the loop-erasure of the walk w: it follows w and, each time the walk comes back to a vertex of
// the path kept so far, it erases the loop that the walk has just closed.
func LoopErase(w []int) []int {
	var path []int
	pos := map[int]int{}
	for _, x := range w {
		if i, ok := pos[x]; ok {
			for _, y := range path[i+1:] {
				delete(pos, y)
			}
			path = path[:i+1]
			continue
		}
		pos[x] = len(path)
		path = append(path, x)
	}
	return path
}

// endregion

// WilsonTrace runs Wilson's algorithm as Wilson does, with the same use of r, and returns for each walk the
// vertices that it visits and its loop-erasure, together with the tree.
func WilsonTrace(g *Graph, root int, r *rand.Rand) (walks, erased [][]int, next []int) {
	inTree := make([]bool, g.N)
	next = make([]int, g.N)
	inTree[root], next[root] = true, -1
	for i := 0; i < g.N; i++ {
		if inTree[i] {
			continue
		}
		w := []int{i}
		for u := i; !inTree[u]; u = next[u] {
			next[u] = g.Adj[u][r.IntN(len(g.Adj[u]))]
			w = append(w, next[u])
		}
		for u := i; !inTree[u]; u = next[u] {
			inTree[u] = true
		}
		walks = append(walks, w)
		erased = append(erased, LoopErase(w))
	}
	return walks, erased, next
}

// TreeKey returns the edges of the tree given by parent pointers, as sorted pairs, for use as a map key.
func TreeKey(parent []int) [16][2]int8 {
	var es [][2]int8
	for v, p := range parent {
		if p < 0 {
			continue
		}
		a, b := int8(v), int8(p)
		if a > b {
			a, b = b, a
		}
		es = append(es, [2]int8{a, b})
	}
	sort.Slice(es, func(i, j int) bool {
		if es[i][0] != es[j][0] {
			return es[i][0] < es[j][0]
		}
		return es[i][1] < es[j][1]
	})
	var k [16][2]int8
	for i := range k {
		k[i] = [2]int8{-1, -1}
	}
	copy(k[:], es)
	return k
}

// AldousBroderLaw returns the exact law of the tree of AldousBroder from start, keyed by TreeKey. The walk stays in
// the set S of seen vertices until it leaves S along some edge xw; the law of that edge solves a system of
// first-step analysis on S, and the recursion goes over the sets S. The graph must be small.
func AldousBroderLaw(g *Graph, start int) map[[16][2]int8]*big.Rat {
	law := map[[16][2]int8]*big.Rat{}
	parent := make([]int, g.N)
	for i := range parent {
		parent[i] = -2
	}
	parent[start] = -1
	var rec func(s int, x int, p *big.Rat)
	rec = func(s int, x int, p *big.Rat) {
		if s == 1<<g.N-1 {
			k := TreeKey(parent)
			if law[k] == nil {
				law[k] = new(big.Rat)
			}
			law[k].Add(law[k], p)
			return
		}
		free := make([]bool, g.N)
		for y := 0; y < g.N; y++ {
			free[y] = s&(1<<y) != 0
		}
		for a := 0; a < g.N; a++ {
			if !free[a] {
				continue
			}
			for _, w := range g.Adj[a] {
				if free[w] {
					continue
				}
				// f(y) = P_y(the walk leaves S first along the edge from a to w)
				c := ratVec(g.N, new(big.Rat))
				c[a].SetFrac64(1, int64(g.Deg(a)))
				f := FirstStep(g, free, c, ratVec(g.N, new(big.Rat)))
				q := new(big.Rat).Mul(p, f[x])
				if q.Sign() == 0 {
					continue
				}
				parent[w] = a
				rec(s|1<<w, w, q)
				parent[w] = -2
			}
		}
	}
	rec(1<<start, start, rat(1, 1))
	return law
}
