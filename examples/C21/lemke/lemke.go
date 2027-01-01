// Package lemke has the programs of Chapter 4 of C21: the Lemke-Howson algorithm with exact rational tableaux and
// the lexicographic ratio test, support enumeration, the 1/2 method, the sampling of Lipton, Markakis and Mehta,
// and an END-OF-LINE instance made from the doors of a Sperner labeling.
package lemke

import (
	"math"
	"math/big"
	"math/rand"
)

// Game is a bimatrix game: A holds the payoffs of the row player and B those of the column player, both m × n.
type Game struct {
	A, B [][]*big.Rat
}

// Ints makes a game from integer matrices.
func Ints(A, B [][]int64) Game {
	conv := func(M [][]int64) [][]*big.Rat {
		out := make([][]*big.Rat, len(M))
		for i, row := range M {
			out[i] = make([]*big.Rat, len(row))
			for j, a := range row {
				out[i][j] = big.NewRat(a, 1)
			}
		}
		return out
	}
	return Game{conv(A), conv(B)}
}

// Size returns m and n.
func (g Game) Size() (int, int) { return len(g.A), len(g.A[0]) }

// Equilibrium is a pair of mixed strategies.
type Equilibrium struct {
	X, Y []*big.Rat
}

// Key returns a string that is the same for equal equilibria.
func (e Equilibrium) Key() string {
	s := ""
	for _, v := range append(append([]*big.Rat{}, e.X...), e.Y...) {
		s += v.RatString() + ","
	}
	return s
}

// tableau is a system of equations in the variables 0..cols-1: row r says that the basic variable basis[r]
// equals rhs[r] minus the other terms; a[r][c] is the coefficient of variable c in row r. The last nrows
// variables are the slacks of the first basis, and their columns give the lexicographic order.
type tableau struct {
	a     [][]*big.Rat
	rhs   []*big.Rat
	basis []int
	slack int // the index of the first slack column
}

// newTableau makes the system M z + w = 1 with z ≥ 0, w ≥ 0, where M has the rows of the system.
func newTableau(M [][]*big.Rat) *tableau {
	rows, k := len(M), len(M[0])
	t := &tableau{slack: k}
	for r := 0; r < rows; r++ {
		row := make([]*big.Rat, k+rows)
		for c := range row {
			row[c] = new(big.Rat)
		}
		for c := 0; c < k; c++ {
			row[c].Set(M[r][c])
		}
		row[k+r].SetInt64(1)
		t.a = append(t.a, row)
		t.rhs = append(t.rhs, big.NewRat(1, 1))
		t.basis = append(t.basis, k+r)
	}
	return t
}

// region lexratio
// leaving returns the row that leaves when variable e enters: among the rows with a[r][e] > 0 it takes the
// lexicographic minimum of (rhs[r], a[r][slack], ..., a[r][slack+rows-1]) / a[r][e]. Two rows of the
// tableau are never proportional, so the minimum is unique.
func (t *tableau) leaving(e int) int {
	best := -1
	for r := range t.a {
		if t.a[r][e].Sign() <= 0 {
			continue
		}
		if best < 0 || t.less(r, best, e) {
			best = r
		}
	}
	return best
}

func (t *tableau) less(r, s, e int) bool {
	cmp := func(u, v *big.Rat) int {
		return new(big.Rat).Mul(u, t.a[s][e]).Cmp(new(big.Rat).Mul(v, t.a[r][e]))
	}
	if c := cmp(t.rhs[r], t.rhs[s]); c != 0 {
		return c < 0
	}
	for c := t.slack; c < len(t.a[r]); c++ {
		if d := cmp(t.a[r][c], t.a[s][c]); d != 0 {
			return d < 0
		}
	}
	return false
}

// endregion

// pivot makes variable e basic in row r.
func (t *tableau) pivot(r, e int) {
	p := new(big.Rat).Set(t.a[r][e])
	for c := range t.a[r] {
		t.a[r][c].Quo(t.a[r][c], p)
	}
	t.rhs[r].Quo(t.rhs[r], p)
	for s := range t.a {
		if s == r || t.a[s][e].Sign() == 0 {
			continue
		}
		f := new(big.Rat).Set(t.a[s][e])
		for c := range t.a[s] {
			t.a[s][c].Sub(t.a[s][c], new(big.Rat).Mul(f, t.a[r][c]))
		}
		t.rhs[s].Sub(t.rhs[s], new(big.Rat).Mul(f, t.rhs[r]))
	}
	t.basis[r] = e
}

// value returns the values of the variables 0..k-1 in the basic solution.
func (t *tableau) value(k int) []*big.Rat {
	out := make([]*big.Rat, k)
	for c := range out {
		out[c] = new(big.Rat)
	}
	for r, b := range t.basis {
		if b < k {
			out[b].Set(t.rhs[r])
		}
	}
	return out
}

func normalize(z []*big.Rat) []*big.Rat {
	s := new(big.Rat)
	for _, v := range z {
		s.Add(s, v)
	}
	out := make([]*big.Rat, len(z))
	for i, v := range z {
		out[i] = new(big.Rat).Quo(v, s)
	}
	return out
}

// LemkeHowson runs the algorithm with the dropped label k in 1..m+n on a game with positive payoffs. It returns
// the equilibrium at the end of the path and the number of pivots, which is the length of the path in P × Q.
// Labels 1..m are the rows and m+1..m+n the columns. The P tableau has the variables x_1..x_m (labels 1..m) and
// the slacks of Bᵀx ≤ 1 (labels m+1..m+n); the Q tableau has y_1..y_n (labels m+1..m+n) and the slacks of
// Ay ≤ 1 (labels 1..m).
func LemkeHowson(g Game, k int) (Equilibrium, int) {
	m, n := g.Size()
	Bt := make([][]*big.Rat, n)
	for j := range Bt {
		Bt[j] = make([]*big.Rat, m)
		for i := range Bt[j] {
			Bt[j][i] = g.B[i][j]
		}
	}
	P, Q := newTableau(Bt), newTableau(g.A)
	// In P, variable c < m has label c+1 and variable m+j has label m+j+1. In Q, variable j < n has label
	// m+j+1 and variable n+i has label i+1.
	labelP := func(c int) int { return c + 1 }
	labelQ := func(c int) int {
		if c < n {
			return m + c + 1
		}
		return c - n + 1
	}
	varP := func(l int) int { return l - 1 }
	varQ := func(l int) int {
		if l > m {
			return l - m - 1
		}
		return n + l - 1
	}
	// region lh
	steps := 0
	inP := k <= m // the polytope where the next label is dropped
	drop := k
	for {
		var left int
		if inP {
			e := varP(drop)
			r := P.leaving(e)
			left = labelP(P.basis[r])
			P.pivot(r, e)
		} else {
			e := varQ(drop)
			r := Q.leaving(e)
			left = labelQ(Q.basis[r])
			Q.pivot(r, e)
		}
		steps++
		if left == k { // the missing label is picked up
			break
		}
		drop, inP = left, !inP // the duplicate label is dropped in the other polytope
	}
	// endregion
	return Equilibrium{normalize(P.value(m)), normalize(Q.value(n))}, steps
}

// IsEquilibrium checks the support condition exactly.
func IsEquilibrium(g Game, e Equilibrium) bool {
	m, n := g.Size()
	Ay, Bx := make([]*big.Rat, m), make([]*big.Rat, n)
	for i := 0; i < m; i++ {
		Ay[i] = new(big.Rat)
		for j := 0; j < n; j++ {
			Ay[i].Add(Ay[i], new(big.Rat).Mul(g.A[i][j], e.Y[j]))
		}
	}
	for j := 0; j < n; j++ {
		Bx[j] = new(big.Rat)
		for i := 0; i < m; i++ {
			Bx[j].Add(Bx[j], new(big.Rat).Mul(g.B[i][j], e.X[i]))
		}
	}
	ok := func(p, v []*big.Rat) bool {
		mx := v[0]
		for _, w := range v {
			if w.Cmp(mx) > 0 {
				mx = w
			}
		}
		s := new(big.Rat)
		for i := range p {
			if p[i].Sign() < 0 || (p[i].Sign() > 0 && v[i].Cmp(mx) != 0) {
				return false
			}
			s.Add(s, p[i])
		}
		return s.Cmp(big.NewRat(1, 1)) == 0
	}
	return ok(e.X, Ay) && ok(e.Y, Bx)
}

// solve returns the solution of the square system M z = b, or false if M is singular.
func solve(M [][]*big.Rat, b []*big.Rat) ([]*big.Rat, bool) {
	k := len(M)
	a := make([][]*big.Rat, k)
	for r := range a {
		a[r] = make([]*big.Rat, k+1)
		for c := 0; c < k; c++ {
			a[r][c] = new(big.Rat).Set(M[r][c])
		}
		a[r][k] = new(big.Rat).Set(b[r])
	}
	for c := 0; c < k; c++ {
		p := -1
		for r := c; r < k; r++ {
			if a[r][c].Sign() != 0 {
				p = r
				break
			}
		}
		if p < 0 {
			return nil, false
		}
		a[c], a[p] = a[p], a[c]
		for r := 0; r < k; r++ {
			if r != c && a[r][c].Sign() != 0 {
				f := new(big.Rat).Quo(a[r][c], a[c][c])
				for q := c; q <= k; q++ {
					a[r][q].Sub(a[r][q], new(big.Rat).Mul(f, a[c][q]))
				}
			}
		}
	}
	z := make([]*big.Rat, k)
	for r := range z {
		z[r] = new(big.Rat).Quo(a[r][k], a[r][r])
	}
	return z, true
}

// mix finds the strategy p with support S that makes the opponent, with payoffs opp(s, t), indifferent on the
// support T: sum_s p_s opp(s, t) = v for t in T and sum_s p_s = 1, with p_s > 0 for s in S.
func mix(S, T []int, opp func(s, t int) *big.Rat) ([]*big.Rat, bool) {
	k := len(S)
	M := make([][]*big.Rat, k+1)
	b := make([]*big.Rat, k+1)
	for r, t := range T {
		M[r] = make([]*big.Rat, k+1)
		for c, s := range S {
			M[r][c] = new(big.Rat).Set(opp(s, t))
		}
		M[r][k] = big.NewRat(-1, 1)
		b[r] = new(big.Rat)
	}
	M[k] = make([]*big.Rat, k+1)
	for c := 0; c < k; c++ {
		M[k][c] = big.NewRat(1, 1)
	}
	M[k][k] = new(big.Rat)
	b[k] = big.NewRat(1, 1)
	z, ok := solve(M, b)
	if !ok {
		return nil, false
	}
	for c := 0; c < k; c++ {
		if z[c].Sign() <= 0 {
			return nil, false
		}
	}
	return z[:k], true
}

// SupportEnumeration returns the equilibria of a nondegenerate game, trying every pair of supports of equal size.
// It also returns the number of pairs it tried.
func SupportEnumeration(g Game) ([]Equilibrium, int) {
	m, n := g.Size()
	var out []Equilibrium
	tried := 0
	for mi := 1; mi < 1<<m; mi++ {
		for nj := 1; nj < 1<<n; nj++ {
			var I, J []int
			for i := 0; i < m; i++ {
				if mi>>i&1 == 1 {
					I = append(I, i)
				}
			}
			for j := 0; j < n; j++ {
				if nj>>j&1 == 1 {
					J = append(J, j)
				}
			}
			if len(I) != len(J) {
				continue
			}
			tried++
			// region support
			xI, ok1 := mix(I, J, func(i, j int) *big.Rat { return g.B[i][j] })
			yJ, ok2 := mix(J, I, func(j, i int) *big.Rat { return g.A[i][j] })
			if !ok1 || !ok2 {
				continue
			}
			e := Equilibrium{make([]*big.Rat, m), make([]*big.Rat, n)}
			for i := range e.X {
				e.X[i] = new(big.Rat)
			}
			for j := range e.Y {
				e.Y[j] = new(big.Rat)
			}
			for c, i := range I {
				e.X[i].Set(xI[c])
			}
			for c, j := range J {
				e.Y[j].Set(yJ[c])
			}
			if IsEquilibrium(g, e) { // no strategy outside the supports does better
				out = append(out, e)
			}
			// endregion
		}
	}
	return out, tried
}

// Regret returns the largest gain of a player from a change to a pure strategy, the ε of an ε-equilibrium.
func Regret(A, B [][]float64, x, y []float64) float64 {
	m, n := len(A), len(A[0])
	var u1, u2 float64
	best1, best2 := math.Inf(-1), math.Inf(-1)
	for i := 0; i < m; i++ {
		var r float64
		for j := 0; j < n; j++ {
			r += A[i][j] * y[j]
			u2 += x[i] * B[i][j] * y[j]
		}
		u1 += x[i] * r
		best1 = math.Max(best1, r)
	}
	for j := 0; j < n; j++ {
		var c float64
		for i := 0; i < m; i++ {
			c += x[i] * B[i][j]
		}
		best2 = math.Max(best2, c)
	}
	return math.Max(best1-u1, best2-u2)
}

// region half
// Half is the 1/2 method: from the row i it takes a best response j of the column player and a best response
// k of the row player to j, and returns x = (e_i + e_k)/2 and y = e_j. With payoffs in [0, 1] this is a
// 1/2-equilibrium.
func Half(A, B [][]float64, i int) ([]float64, []float64) {
	m, n := len(A), len(A[0])
	j := 0
	for c := 1; c < n; c++ {
		if B[i][c] > B[i][j] {
			j = c
		}
	}
	k := 0
	for r := 1; r < m; r++ {
		if A[r][j] > A[k][j] {
			k = r
		}
	}
	x, y := make([]float64, m), make([]float64, n)
	x[i] += 0.5
	x[k] += 0.5
	y[j] = 1
	return x, y
}

// endregion

// region lmm
// SampleSize is the k = ⌈12 ln n / ε²⌉ of the theorem of Lipton, Markakis and Mehta.
func SampleSize(n int, eps float64) int {
	return int(math.Ceil(12 * math.Log(float64(n)) / (eps * eps)))
}

// Sample draws k pure strategies from the mixed strategy p and returns the uniform strategy on this multiset.
func Sample(rng *rand.Rand, p []float64, k int) []float64 {
	out := make([]float64, len(p))
	for t := 0; t < k; t++ {
		u, i := rng.Float64(), 0
		for i < len(p)-1 && u >= p[i] {
			u -= p[i]
			i++
		}
		out[i] += 1 / float64(k)
	}
	return out
}

// endregion

// A Sperner instance on the triangle grid of side k: the points (a, b, c) with a + b + c = k, a Sperner label
// in the support of each point, and the k² small triangles as cells. The doors are the sides with labels 0
// and 1. The cells with doors form an END-OF-LINE graph: the source is the outside, joined to the one door on
// the side c = 0, and a door is crossed in the direction that has the point with label 0 on the left.
type Sperner struct {
	K     int
	Label map[[3]int]int
}

// Cell is a small triangle, given by its three points in counterclockwise order.
type Cell [3][3]int

// Cells lists the k² small triangles.
func (s Sperner) Cells() []Cell {
	var out []Cell
	k := s.K
	for c := 0; c < k; c++ {
		for b := 0; b+c < k; b++ {
			a := k - b - c
			out = append(out, Cell{{a, b, c}, {a - 1, b + 1, c}, {a - 1, b, c + 1}})
			if b+c+1 < k {
				out = append(out, Cell{{a - 1, b + 1, c}, {a - 2, b + 1, c + 1}, {a - 1, b, c + 1}})
			}
		}
	}
	return out
}

// plane maps a grid point to the plane with the side c = 0 at the bottom, left to right from (k, 0, 0).
func plane(p [3]int) (int, int) { return 2*p[1] + p[2], p[2] }

// ccw is twice the signed area of the triangle pqr in the plane coordinates.
func ccw(p, q, r [3]int) int {
	px, py := plane(p)
	qx, qy := plane(q)
	rx, ry := plane(r)
	return (qx-px)*(ry-py) - (qy-py)*(rx-px)
}

// exit returns the side of the cell through which the walk leaves: the door uv, taken counterclockwise, whose
// point with label 0 is on the left of a walker going out. Going out through the side u→v of a counterclockwise
// cell, the left hand points to v. So the exit is the door u→v with Label[v] = 0.
func (s Sperner) exit(c Cell) (int, bool) {
	for t := 0; t < 3; t++ {
		u, v := c[t], c[(t+1)%3]
		if s.Label[u] == 1 && s.Label[v] == 0 {
			return t, true
		}
	}
	return 0, false
}

// entry returns the door u→v with Label[u] = 0: going in through it, the left hand points to u.
func (s Sperner) entry(c Cell) (int, bool) {
	for t := 0; t < 3; t++ {
		u, v := c[t], c[(t+1)%3]
		if s.Label[u] == 0 && s.Label[v] == 1 {
			return t, true
		}
	}
	return 0, false
}

// FullyLabeled says whether the cell has the labels 0, 1 and 2.
func (s Sperner) FullyLabeled(c Cell) bool {
	seen := [3]bool{}
	for _, p := range c {
		seen[s.Label[p]] = true
	}
	return seen[0] && seen[1] && seen[2]
}

func key(u, v [3]int) [6]int {
	if u[0] < v[0] || (u[0] == v[0] && u[1] < v[1]) {
		u, v = v, u
	}
	return [6]int{u[0], u[1], u[2], v[0], v[1], v[2]}
}

// Graph returns the successor and predecessor maps of the END-OF-LINE graph on the nodes 0 (the outside) and
// 1..k² (the cells). A node without a successor or predecessor maps to itself, as in the definition.
func (s Sperner) Graph() (cells []Cell, S, P []int) {
	cells = s.Cells()
	N := len(cells) + 1
	S, P = make([]int, N), make([]int, N)
	for v := range S {
		S[v], P[v] = v, v
	}
	side := map[[6]int][]int{}
	for i, c := range cells {
		for t := 0; t < 3; t++ {
			kk := key(c[t], c[(t+1)%3])
			side[kk] = append(side[kk], i+1)
		}
	}
	other := func(i int, c Cell, t int) int {
		for _, j := range side[key(c[t], c[(t+1)%3])] {
			if j != i {
				return j
			}
		}
		return 0 // the outside
	}
	for i, c := range cells {
		if t, ok := s.exit(c); ok {
			j := other(i+1, c, t)
			S[i+1] = j
			if j == 0 {
				P[0] = i + 1
			}
		}
		if t, ok := s.entry(c); ok {
			j := other(i+1, c, t)
			P[i+1] = j
			if j == 0 {
				S[0] = i + 1
			}
		}
	}
	return cells, S, P
}

// Walk follows the successors from the source 0 until it reaches a node x with P(S(x)) ≠ x.
func Walk(S, P []int) (int, int) {
	x, steps := 0, 0
	for P[S[x]] == x && S[x] != x {
		x = S[x]
		steps++
	}
	return x, steps
}
