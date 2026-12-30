// Package strategic has the programs of Chapter 1 of C21: bimatrix games with exact rational payoffs, mixed
// payoffs and pure equilibria, the value of a matrix game by a small simplex method, the test of strict dominance
// by a mixed strategy, iterated elimination of strictly dominated strategies, support enumeration, and congestion
// games with Rosenthal's potential and better-response dynamics.
package strategic

import "math/big"

// R returns the rational number p/q.
func R(p, q int64) *big.Rat { return big.NewRat(p, q) }

// Ints converts a matrix of integers to rationals.
func Ints(A [][]int64) [][]*big.Rat {
	M := make([][]*big.Rat, len(A))
	for i, row := range A {
		M[i] = make([]*big.Rat, len(row))
		for j, a := range row {
			M[i][j] = big.NewRat(a, 1)
		}
	}
	return M
}

// Bimatrix is a game of two players: the row player gets A[i][j] and the column player gets B[i][j] when the row
// player plays row i and the column player plays column j.
type Bimatrix struct{ A, B [][]*big.Rat }

// NewBimatrix builds a bimatrix game from integer payoffs.
func NewBimatrix(A, B [][]int64) Bimatrix { return Bimatrix{Ints(A), Ints(B)} }

// Payoffs returns the expected payoffs xᵀAy and xᵀBy of the mixed strategies x of the row player and y of the
// column player.
func (g Bimatrix) Payoffs(x, y []*big.Rat) (u1, u2 *big.Rat) {
	u1, u2 = new(big.Rat), new(big.Rat)
	t := new(big.Rat)
	for i := range x {
		for j := range y {
			p := new(big.Rat).Mul(x[i], y[j])
			u1.Add(u1, t.Mul(p, g.A[i][j]))
			u2.Add(u2, t.Mul(p, g.B[i][j]))
		}
	}
	return u1, u2
}

// PureEquilibria returns the pure profiles (i, j) where row i is a best response to column j and column j is a
// best response to row i.
func (g Bimatrix) PureEquilibria() [][2]int {
	var eq [][2]int
	for i := range g.A {
		for j := range g.A[i] {
			ok := true
			for k := range g.A {
				if g.A[k][j].Cmp(g.A[i][j]) > 0 {
					ok = false
				}
			}
			for l := range g.B[i] {
				if g.B[i][l].Cmp(g.B[i][j]) > 0 {
					ok = false
				}
			}
			if ok {
				eq = append(eq, [2]int{i, j})
			}
		}
	}
	return eq
}

// Value returns the value v of the matrix game P, in which the row player maximizes, and an optimal mixed
// strategy y of the row player. It solves the program "maximize Σu subject to (P + k)u ≤ 1, u ≥ 0" by the
// simplex method with Bland's rule, where k makes every entry of P + k at least 1, and it reads y from the
// reduced costs of the slack columns.
func Value(P [][]*big.Rat) (v *big.Rat, y []*big.Rat) {
	m, n := len(P), len(P[0])
	one := big.NewRat(1, 1)
	k := new(big.Rat)
	for _, row := range P {
		for _, p := range row {
			if d := new(big.Rat).Sub(one, p); d.Cmp(k) > 0 {
				k = d
			}
		}
	}
	T := make([][]*big.Rat, m+1) // the rows [P + k | I | 1], and last the row of reduced costs
	for i := 0; i <= m; i++ {
		T[i] = make([]*big.Rat, n+m+1)
		for j := range T[i] {
			T[i][j] = new(big.Rat)
		}
	}
	basis := make([]int, m)
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			T[i][j].Add(P[i][j], k)
		}
		T[i][n+i].SetInt64(1)
		T[i][n+m].SetInt64(1)
		basis[i] = n + i
	}
	for j := 0; j < n; j++ {
		T[m][j].SetInt64(-1)
	}
	for {
		s := -1 // Bland's rule: the first column with a negative reduced cost enters
		for j := 0; j < n+m && s < 0; j++ {
			if T[m][j].Sign() < 0 {
				s = j
			}
		}
		if s < 0 {
			break
		}
		r := -1 // the ratio test, with ties to the smallest basic index; P + k ≥ 1 keeps the program bounded
		var best *big.Rat
		for i := 0; i < m; i++ {
			if T[i][s].Sign() > 0 {
				q := new(big.Rat).Quo(T[i][n+m], T[i][s])
				if r < 0 || q.Cmp(best) < 0 || (q.Cmp(best) == 0 && basis[i] < basis[r]) {
					r, best = i, q
				}
			}
		}
		piv := new(big.Rat).Set(T[r][s])
		for j := range T[r] {
			T[r][j].Quo(T[r][j], piv)
		}
		for i := 0; i <= m; i++ {
			if i != r && T[i][s].Sign() != 0 {
				f := new(big.Rat).Set(T[i][s])
				for j := range T[i] {
					T[i][j].Sub(T[i][j], new(big.Rat).Mul(f, T[r][j]))
				}
			}
		}
		basis[r] = s
	}
	total := T[m][n+m] // Σu at the optimum, which is 1/(v + k)
	y = make([]*big.Rat, m)
	for i := range y {
		y[i] = new(big.Rat).Quo(T[m][n+i], total)
	}
	v = new(big.Rat).Sub(new(big.Rat).Inv(total), k)
	return v, y
}

// Dominated reports whether row s of U is strictly dominated by a mixture of the other rows. The rows of U are
// the strategies of one player, and the columns are the profiles of the others. If s is dominated, sigma is a
// dominating mixed strategy, with sigma[s] = 0.
func Dominated(U [][]*big.Rat, s int) (dominated bool, sigma []*big.Rat) {
	if len(U) < 2 {
		return false, nil
	}
	// region dominated
	var P [][]*big.Rat // the zero-sum game M(t, c) = U[t][c] - U[s][c] for t ≠ s
	var rows []int
	for t := range U {
		if t != s {
			row := make([]*big.Rat, len(U[t]))
			for c := range row {
				row[c] = new(big.Rat).Sub(U[t][c], U[s][c])
			}
			P, rows = append(P, row), append(rows, t)
		}
	}
	v, y := Value(P)
	if v.Sign() <= 0 {
		return false, nil // some belief makes s a best response
	}
	// endregion
	sigma = make([]*big.Rat, len(U))
	sigma[s] = new(big.Rat)
	for k, t := range rows {
		sigma[t] = y[k]
	}
	return true, sigma
}

// Step records one removal: the player (0 for rows, 1 for columns), the strategy, and the dominating mixed
// strategy over the strategies of that player that were alive at the step.
type Step struct {
	Player, Strategy int
	Mix              map[int]*big.Rat
}

// Eliminate removes strictly dominated strategies one at a time until none is left, and returns the surviving
// rows and columns and the steps. It looks at the rows first, or at the columns first if colsFirst is true.
func (g Bimatrix) Eliminate(colsFirst bool) (rows, cols []int, steps []Step) {
	for i := range g.A {
		rows = append(rows, i)
	}
	for j := range g.A[0] {
		cols = append(cols, j)
	}
	// region eliminate
	for {
		removed := false
		for pass := 0; pass < 2 && !removed; pass++ {
			player := pass
			if colsFirst {
				player = 1 - pass
			}
			own, other := rows, cols
			if player == 1 {
				own, other = cols, rows
			}
			U := make([][]*big.Rat, len(own)) // the payoffs of the player in the game that is left
			for a, s := range own {
				U[a] = make([]*big.Rat, len(other))
				for b, t := range other {
					if player == 0 {
						U[a][b] = g.A[s][t]
					} else {
						U[a][b] = g.B[t][s]
					}
				}
			}
			for a := range own {
				if d, sigma := Dominated(U, a); d {
					mix := map[int]*big.Rat{}
					for b, p := range sigma {
						if p.Sign() > 0 {
							mix[own[b]] = p
						}
					}
					steps = append(steps, Step{player, own[a], mix})
					own = append(append([]int{}, own[:a]...), own[a+1:]...)
					removed = true
					break
				}
			}
			if player == 0 {
				rows = own
			} else {
				cols = own
			}
		}
		if !removed {
			break
		}
	}
	// endregion
	return rows, cols, steps
}

// solve returns the solution of the square system Mz = b by Gauss-Jordan elimination, or false if M is singular.
func solve(M [][]*big.Rat, b []*big.Rat) ([]*big.Rat, bool) {
	n := len(M)
	T := make([][]*big.Rat, n)
	for i := range T {
		T[i] = make([]*big.Rat, n+1)
		for j := 0; j < n; j++ {
			T[i][j] = new(big.Rat).Set(M[i][j])
		}
		T[i][n] = new(big.Rat).Set(b[i])
	}
	for c := 0; c < n; c++ {
		p := -1
		for i := c; i < n && p < 0; i++ {
			if T[i][c].Sign() != 0 {
				p = i
			}
		}
		if p < 0 {
			return nil, false
		}
		T[c], T[p] = T[p], T[c]
		piv := new(big.Rat).Set(T[c][c])
		for j := range T[c] {
			T[c][j].Quo(T[c][j], piv)
		}
		for i := 0; i < n; i++ {
			if i != c && T[i][c].Sign() != 0 {
				f := new(big.Rat).Set(T[i][c])
				for j := range T[i] {
					T[i][j].Sub(T[i][j], new(big.Rat).Mul(f, T[c][j]))
				}
			}
		}
	}
	z := make([]*big.Rat, n)
	for i := range z {
		z[i] = T[i][n]
	}
	return z, true
}

// Equilibrium is a mixed profile (x, y) of a bimatrix game with its payoffs.
type Equilibrium struct {
	X, Y   []*big.Rat
	U1, U2 *big.Rat
}

// indifferent finds the mixed strategy z on the support J that makes the other player indifferent between the
// strategies of I, with the payoff w; pay(i, j) is the payoff of the other player. It needs |I| = |J|.
func indifferent(I, J []int, size int, pay func(i, j int) *big.Rat) ([]*big.Rat, *big.Rat, bool) {
	k := len(J)
	M := make([][]*big.Rat, k+1) // unknowns z_J and w: Σ_j pay(i, j) z_j - w = 0 for i in I, Σ_j z_j = 1
	b := make([]*big.Rat, k+1)
	for r := 0; r <= k; r++ {
		M[r] = make([]*big.Rat, k+1)
		b[r] = new(big.Rat)
		for c := 0; c < k; c++ {
			if r < k {
				M[r][c] = pay(I[r], J[c])
			} else {
				M[r][c] = big.NewRat(1, 1)
			}
		}
		M[r][k] = big.NewRat(-1, 1)
		if r == k {
			M[r][k] = new(big.Rat)
			b[r].SetInt64(1)
		}
	}
	sol, ok := solve(M, b)
	if !ok {
		return nil, nil, false
	}
	z := make([]*big.Rat, size)
	for i := range z {
		z[i] = new(big.Rat)
	}
	for c, j := range J {
		if sol[c].Sign() <= 0 {
			return nil, nil, false
		}
		z[j] = sol[c]
	}
	return z, sol[k], true
}

// Supports returns the equilibria of a nondegenerate bimatrix game by support enumeration: for each pair of
// supports I and J of the same size it makes each player indifferent on the support of the other and keeps the
// pair if no strategy outside a support does better.
func (g Bimatrix) Supports() []Equilibrium {
	m, n := len(g.A), len(g.A[0])
	var eq []Equilibrium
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
			// region support
			y, v, ok1 := indifferent(I, J, n, func(i, j int) *big.Rat { return g.A[i][j] })
			x, w, ok2 := indifferent(J, I, m, func(j, i int) *big.Rat { return g.B[i][j] })
			if !ok1 || !ok2 {
				continue
			}
			best := true // no pure strategy outside the supports may do better
			for i := 0; i < m; i++ {
				ai := new(big.Rat)
				for j := 0; j < n; j++ {
					ai.Add(ai, new(big.Rat).Mul(g.A[i][j], y[j]))
				}
				best = best && ai.Cmp(v) <= 0
			}
			for j := 0; j < n; j++ {
				bj := new(big.Rat)
				for i := 0; i < m; i++ {
					bj.Add(bj, new(big.Rat).Mul(g.B[i][j], x[i]))
				}
				best = best && bj.Cmp(w) <= 0
			}
			// endregion
			if best {
				eq = append(eq, Equilibrium{x, y, v, w})
			}
		}
	}
	return eq
}

// Congestion is a congestion game: Cost[r][k-1] is the cost c_r(k) of resource r when k players use it, and
// Routes[i] lists the routes that player i may choose, each route a set of resources.
type Congestion struct {
	Cost   [][]*big.Rat
	Routes [][][]int
}

// Loads returns the number of players on each resource in the profile s, where s[i] is the index of the route of
// player i.
func (g Congestion) Loads(s []int) []int {
	n := make([]int, len(g.Cost))
	for i, a := range s {
		for _, r := range g.Routes[i][a] {
			n[r]++
		}
	}
	return n
}

// PlayerCost returns the cost of player i in the profile s.
func (g Congestion) PlayerCost(s []int, i int) *big.Rat {
	n := g.Loads(s)
	c := new(big.Rat)
	for _, r := range g.Routes[i][s[i]] {
		c.Add(c, g.Cost[r][n[r]-1])
	}
	return c
}

// Potential returns Rosenthal's potential Φ(s) = Σ_r Σ_{k=1}^{n_r(s)} c_r(k).
func (g Congestion) Potential(s []int) *big.Rat {
	// region potential
	n := g.Loads(s)
	phi := new(big.Rat)
	for r := range g.Cost {
		for k := 1; k <= n[r]; k++ {
			phi.Add(phi, g.Cost[r][k-1])
		}
	}
	// endregion
	return phi
}

// moveCost returns the cost of player i if she moves to route a and the others stay, from the loads n of s.
func (g Congestion) moveCost(s, n []int, i, a int) *big.Rat {
	old := map[int]bool{}
	for _, r := range g.Routes[i][s[i]] {
		old[r] = true
	}
	c := new(big.Rat)
	for _, r := range g.Routes[i][a] {
		k := n[r]
		if !old[r] {
			k++
		}
		c.Add(c, g.Cost[r][k-1])
	}
	return c
}

// BetterResponse runs better-response dynamics from s. The players are visited in turn, starting after the last
// one that moved; a player whose cheapest route is strictly cheaper than her own moves to it, with ties to the
// smallest index. It stops at a pure equilibrium and returns it with the number of moves.
func (g Congestion) BetterResponse(start []int) (s []int, moves int) {
	s = append([]int{}, start...)
	n := g.Loads(s)
	p := len(s)
	// region better
	for idle, i := 0, 0; idle < p; i = (i + 1) % p {
		own := g.moveCost(s, n, i, s[i])
		bestA, best := s[i], own
		for a := range g.Routes[i] {
			if c := g.moveCost(s, n, i, a); c.Cmp(best) < 0 {
				bestA, best = a, c
			}
		}
		if bestA == s[i] {
			idle++ // player i cannot gain; after p idle players in a row, s is an equilibrium
			continue
		}
		for _, r := range g.Routes[i][s[i]] {
			n[r]--
		}
		for _, r := range g.Routes[i][bestA] {
			n[r]++
		}
		s[i], idle, moves = bestA, 0, moves+1
	}
	// endregion
	return s, moves
}

// Braess builds the network of Braess's paradox for the given number of drivers. The roads s→A and B→t take T/100
// minutes for T drivers, the roads A→t and s→B take 45 minutes, and the shortcut A→B, if present, takes 0 minutes.
// The routes are s→A→t, s→B→t and, with the shortcut, s→A→B→t.
func Braess(drivers int, shortcut bool) Congestion {
	const sA, At, sB, Bt, AB = 0, 1, 2, 3, 4
	cost := make([][]*big.Rat, 5)
	for r := range cost {
		cost[r] = make([]*big.Rat, drivers)
		for k := 1; k <= drivers; k++ {
			switch r {
			case sA, Bt:
				cost[r][k-1] = big.NewRat(int64(k), 100)
			case At, sB:
				cost[r][k-1] = big.NewRat(45, 1)
			default:
				cost[r][k-1] = new(big.Rat)
			}
		}
	}
	routes := [][]int{{sA, At}, {sB, Bt}}
	if shortcut {
		routes = append(routes, []int{sA, AB, Bt})
	}
	g := Congestion{Cost: cost, Routes: make([][][]int, drivers)}
	for i := range g.Routes {
		g.Routes[i] = routes
	}
	return g
}

// ThreeRoutes builds the network of three routes of the chapter for three drivers: the routes {a, b}, {a, c} and
// {d}, with c_a(k) = c_b(k) = c_c(k) = k and c_d(k) = 3 + k.
func ThreeRoutes() Congestion {
	cost := make([][]*big.Rat, 4)
	for r := range cost {
		cost[r] = make([]*big.Rat, 3)
		for k := 1; k <= 3; k++ {
			cost[r][k-1] = big.NewRat(int64(k), 1)
			if r == 3 {
				cost[r][k-1] = big.NewRat(int64(3+k), 1)
			}
		}
	}
	routes := [][]int{{0, 1}, {0, 2}, {3}}
	return Congestion{Cost: cost, Routes: [][][]int{routes, routes, routes}}
}
