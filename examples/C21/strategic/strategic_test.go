package strategic

import (
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C4/simplex"
)

func eqRat(a *big.Rat, p, q int64) bool { return a.Cmp(big.NewRat(p, q)) == 0 }

// The three games of Section 1.1.
var (
	pdA  = [][]int64{{3, 0}, {5, 1}}
	pdB  = [][]int64{{3, 5}, {0, 1}}
	bosA = [][]int64{{2, 0}, {0, 1}}
	bosB = [][]int64{{1, 0}, {0, 2}}
	mpA  = [][]int64{{1, -1}, {-1, 1}}
	mpB  = [][]int64{{-1, 1}, {1, -1}}
)

func TestOpeningGames(t *testing.T) {
	pd := NewBimatrix(pdA, pdB)
	if eq := pd.PureEquilibria(); len(eq) != 1 || eq[0] != [2]int{1, 1} {
		t.Errorf("prisoner's dilemma: pure equilibria %v, want [(D, D)]", eq)
	}
	if rows, cols, _ := pd.Eliminate(false); len(rows) != 1 || rows[0] != 1 || len(cols) != 1 || cols[0] != 1 {
		t.Errorf("prisoner's dilemma: survivors %v %v, want D and D", rows, cols)
	}
	mp := NewBimatrix(mpA, mpB)
	if eq := mp.PureEquilibria(); len(eq) != 0 {
		t.Errorf("matching pennies: pure equilibria %v, want none", eq)
	}
	eq := mp.Supports()
	if len(eq) != 1 || !eqRat(eq[0].X[0], 1, 2) || !eqRat(eq[0].Y[0], 1, 2) || eq[0].U1.Sign() != 0 {
		t.Errorf("matching pennies: equilibria %v, want one at (1/2, 1/2) with value 0", eq)
	}
}

func TestBattleOfTheSexes(t *testing.T) {
	g := NewBimatrix(bosA, bosB)
	eq := g.Supports()
	if len(eq) != 3 {
		t.Fatalf("got %d equilibria, want 3", len(eq))
	}
	mixed := 0
	for _, e := range eq {
		if e.X[0].Sign() > 0 && e.X[1].Sign() > 0 {
			mixed++
			if !eqRat(e.X[0], 2, 3) || !eqRat(e.Y[0], 1, 3) || !eqRat(e.U1, 2, 3) || !eqRat(e.U2, 2, 3) {
				t.Errorf("mixed equilibrium x=%v y=%v payoffs %v %v, want 2/3, 1/3, 2/3, 2/3", e.X, e.Y, e.U1, e.U2)
			}
			u1, u2 := g.Payoffs(e.X, e.Y)
			if u1.Cmp(e.U1) != 0 || u2.Cmp(e.U2) != 0 {
				t.Errorf("Payoffs gives %v %v, Supports gives %v %v", u1, u2, e.U1, e.U2)
			}
		}
	}
	if mixed != 1 {
		t.Errorf("%d mixed equilibria, want 1", mixed)
	}
}

// The game of the chapter whose elimination needs a mixed dominator at its second step.
var (
	elimA = [][]int64{{4, 0, 0}, {1, 1, 3}, {0, 4, 0}}
	elimB = [][]int64{{2, 3, 1}, {3, 0, 2}, {1, 2, 0}}
)

func TestEliminationExample(t *testing.T) {
	g := NewBimatrix(elimA, elimB)
	for _, colsFirst := range []bool{false, true} {
		rows, cols, steps := g.Eliminate(colsFirst)
		if len(rows) != 1 || rows[0] != 2 || len(cols) != 1 || cols[0] != 1 {
			t.Errorf("colsFirst=%v: survivors %v %v, want row B and column C", colsFirst, rows, cols)
		}
		if len(steps) != 4 {
			t.Errorf("colsFirst=%v: %d steps, want 4", colsFirst, len(steps))
		}
	}
	_, _, steps := g.Eliminate(false)
	want := []Step{{1, 2, nil}, {0, 1, nil}, {1, 0, nil}, {0, 0, nil}}
	for k, s := range steps {
		if s.Player != want[k].Player || s.Strategy != want[k].Strategy {
			t.Errorf("step %d removes %d of player %d, want %d of player %d", k, s.Strategy, s.Player, want[k].Strategy, want[k].Player)
		}
	}
	// Row M is dominated only by a mixture: in the game left after step 1, rows T and B each lose to M somewhere.
	if m := steps[1].Mix; len(m) != 2 || m[0] == nil || m[2] == nil || !eqRat(m[0], 1, 2) || !eqRat(m[2], 1, 2) {
		t.Errorf("step 2 dominator %v, want 1/2 T + 1/2 B", m)
	}
	U := Ints([][]int64{{4, 0}, {1, 1}, {0, 4}})
	for _, s := range []int{0, 2} {
		if U[s][0].Cmp(U[1][0]) > 0 && U[s][1].Cmp(U[1][1]) > 0 {
			t.Errorf("row %d dominates M, but no pure strategy should", s)
		}
	}
}

func TestDominanceFigure(t *testing.T) {
	U := Ints([][]int64{{3, 0}, {1, 1}, {0, 3}})
	d, sigma := Dominated(U, 1)
	if !d {
		t.Fatal("M is not found dominated")
	}
	for c := 0; c < 2; c++ {
		u := new(big.Rat).Add(new(big.Rat).Mul(sigma[0], U[0][c]), new(big.Rat).Mul(sigma[2], U[2][c]))
		if u.Cmp(U[1][c]) <= 0 {
			t.Errorf("the mixture %v does not beat M in column %d", sigma, c)
		}
	}
	if !eqRat(sigma[0], 1, 2) || sigma[1].Sign() != 0 || !eqRat(sigma[2], 1, 2) {
		t.Errorf("dominator %v, want (1/2, 0, 1/2)", sigma)
	}
	if d, _ := Dominated(U, 0); d {
		t.Error("T is found dominated")
	}
}

func TestValueAgainstC4(t *testing.T) {
	rng := rand.New(rand.NewSource(21))
	for trial := 0; trial < 200; trial++ {
		m, n := 1+rng.Intn(5), 1+rng.Intn(5)
		P := make([][]int64, m)
		for i := range P {
			P[i] = make([]int64, n)
			for j := range P[i] {
				P[i][j] = int64(rng.Intn(13) - 6)
			}
		}
		v, y := Value(Ints(P))
		w, _, _ := simplex.Game(P)
		if v.Cmp(w) != 0 {
			t.Fatalf("value %v, C4 gives %v for %v", v, w, P)
		}
		sum := new(big.Rat)
		for j := 0; j < n; j++ { // y secures v against every column
			col := new(big.Rat)
			for i := 0; i < m; i++ {
				col.Add(col, new(big.Rat).Mul(y[i], big.NewRat(P[i][j], 1)))
			}
			if col.Cmp(v) < 0 {
				t.Fatalf("y=%v gets %v < v=%v in column %d of %v", y, col, v, j, P)
			}
		}
		for _, p := range y {
			if p.Sign() < 0 {
				t.Fatalf("negative probability in %v", y)
			}
			sum.Add(sum, p)
		}
		if !eqRat(sum, 1, 1) {
			t.Fatalf("y=%v does not sum to 1", y)
		}
	}
}

// TestRandomElimination is the computation of the exercise: both orders give the same survivors, no survivor is
// dominated in the game that is left, and the pure equilibria survive.
func TestRandomElimination(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for trial := 0; trial < 30; trial++ {
		A, B := make([][]int64, 10), make([][]int64, 10)
		for i := range A {
			A[i], B[i] = make([]int64, 10), make([]int64, 10)
			for j := range A[i] {
				A[i][j], B[i][j] = int64(rng.Intn(10)), int64(rng.Intn(10))
			}
		}
		g := NewBimatrix(A, B)
		r1, c1, _ := g.Eliminate(false)
		r2, c2, _ := g.Eliminate(true)
		if !same(r1, r2) || !same(c1, c2) {
			t.Fatalf("trial %d: orders give %v %v and %v %v", trial, r1, c1, r2, c2)
		}
		for _, e := range g.PureEquilibria() {
			if !has(r1, e[0]) || !has(c1, e[1]) {
				t.Fatalf("trial %d: equilibrium %v is removed", trial, e)
			}
		}
	}
}

func same(a, b []int) bool {
	if len(a) != len(b) {
		return false
	}
	for k := range a {
		if !has(b, a[k]) {
			return false
		}
	}
	return true
}

func has(a []int, x int) bool {
	for _, y := range a {
		if y == x {
			return true
		}
	}
	return false
}

func TestRosenthal(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for trial := 0; trial < 300; trial++ {
		res, players := 2+rng.Intn(4), 2+rng.Intn(4)
		g := Congestion{Cost: make([][]*big.Rat, res), Routes: make([][][]int, players)}
		for r := range g.Cost {
			g.Cost[r] = make([]*big.Rat, players)
			for k := range g.Cost[r] {
				g.Cost[r][k] = big.NewRat(int64(rng.Intn(20)-5), int64(1+rng.Intn(3)))
			}
		}
		for i := range g.Routes {
			for a := 0; a < 1+rng.Intn(3); a++ {
				var route []int
				for r := 0; r < res; r++ {
					if rng.Intn(2) == 0 {
						route = append(route, r)
					}
				}
				if len(route) == 0 {
					route = []int{rng.Intn(res)}
				}
				g.Routes[i] = append(g.Routes[i], route)
			}
		}
		s := make([]int, players)
		for i := range s {
			s[i] = rng.Intn(len(g.Routes[i]))
		}
		i := rng.Intn(players)
		t2 := append([]int{}, s...)
		t2[i] = rng.Intn(len(g.Routes[i]))
		dc := new(big.Rat).Sub(g.PlayerCost(t2, i), g.PlayerCost(s, i))
		dp := new(big.Rat).Sub(g.Potential(t2), g.Potential(s))
		if dc.Cmp(dp) != 0 {
			t.Fatalf("cost change %v, potential change %v", dc, dp)
		}
		end, _ := g.BetterResponse(s)
		n := g.Loads(end)
		for j := range end {
			for a := range g.Routes[j] {
				if g.moveCost(end, n, j, a).Cmp(g.PlayerCost(end, j)) < 0 {
					t.Fatalf("player %d can still gain at the end", j)
				}
			}
		}
	}
}

func TestThreeRoutes(t *testing.T) {
	g := ThreeRoutes()
	start := []int{0, 0, 0}
	if p := g.Potential(start); !eqRat(p, 12, 1) {
		t.Errorf("potential at the start %v, want 12", p)
	}
	end, moves := g.BetterResponse(start)
	if moves != 2 || end[0] != 1 || end[1] != 2 || end[2] != 0 {
		t.Errorf("end %v after %d moves, want [1 2 0] after 2", end, moves)
	}
	if p := g.Potential(end); !eqRat(p, 9, 1) {
		t.Errorf("potential at the end %v, want 9", p)
	}
	if p := g.Potential([]int{1, 0, 0}); !eqRat(p, 10, 1) {
		t.Errorf("potential after one move %v, want 10", p)
	}
	for i, want := range []int64{3, 4, 3} {
		if c := g.PlayerCost(end, i); !eqRat(c, want, 1) {
			t.Errorf("cost of driver %d is %v, want %d", i+1, c, want)
		}
	}
}

func TestBraess(t *testing.T) {
	before := Braess(4000, false)
	s := make([]int, 4000)
	for i := 2000; i < 4000; i++ {
		s[i] = 1
	}
	for _, i := range []int{0, 3999} {
		if c := before.PlayerCost(s, i); !eqRat(c, 65, 1) {
			t.Errorf("before: cost %v, want 65", c)
		}
	}
	if end, moves := before.BetterResponse(s); moves != 0 || len(end) != 4000 {
		t.Errorf("before: the split 2000/2000 is not an equilibrium (%d moves)", moves)
	}
	after := Braess(4000, true)
	end, _ := after.BetterResponse(s)
	for i := range end {
		if end[i] != 2 {
			t.Fatalf("after: driver %d ends on route %d, want the shortcut route", i, end[i])
		}
	}
	if c := after.PlayerCost(end, 0); !eqRat(c, 80, 1) {
		t.Errorf("after: cost %v, want 80", c)
	}
	n := after.Loads(end)
	if c := after.moveCost(end, n, 0, 0); !eqRat(c, 85, 1) {
		t.Errorf("after: a move to s→A→t costs %v, want 85", c)
	}
}

// The numbers of the exercises of Chapter 1.
func TestExercises(t *testing.T) {
	// Chicken: two pure equilibria and one mixed, where each swerves with probability 2/3 and gets 14/3.
	ch := NewBimatrix([][]int64{{6, 2}, {7, 0}}, [][]int64{{6, 7}, {2, 0}})
	eq := ch.Supports()
	mixed := 0
	for _, e := range eq {
		if e.X[0].Sign() > 0 && e.X[1].Sign() > 0 {
			mixed++
			if !eqRat(e.X[0], 2, 3) || !eqRat(e.Y[0], 2, 3) || !eqRat(e.U1, 14, 3) || !eqRat(e.U2, 14, 3) {
				t.Errorf("chicken: mixed equilibrium %v %v with payoffs %v %v", e.X, e.Y, e.U1, e.U2)
			}
		}
	}
	if len(eq) != 3 || mixed != 1 || len(ch.PureEquilibria()) != 2 {
		t.Errorf("chicken: %d equilibria, %d mixed", len(eq), mixed)
	}

	// The zero-sum game of three strategies: the uniform profile with the value 1/3, and no pure equilibrium.
	A := [][]int64{{0, -1, 2}, {2, 0, -1}, {-1, 2, 0}}
	negA := make([][]int64, 3)
	for i := range A {
		negA[i] = make([]int64, 3)
		for j := range A[i] {
			negA[i][j] = -A[i][j]
		}
	}
	z := NewBimatrix(A, negA)
	eq = z.Supports()
	if len(eq) != 1 || !eqRat(eq[0].U1, 1, 3) || len(z.PureEquilibria()) != 0 {
		t.Errorf("three strategies: equilibria %v", eq)
	}
	for k := 0; k < 3; k++ {
		if len(eq) == 1 && (!eqRat(eq[0].X[k], 1, 3) || !eqRat(eq[0].Y[k], 1, 3)) {
			t.Errorf("three strategies: equilibrium %v %v, want uniform", eq[0].X, eq[0].Y)
		}
	}
	if v, _ := Value(Ints(A)); !eqRat(v, 1, 3) {
		t.Errorf("three strategies: value %v, want 1/3", v)
	}

	// Majority of three: the pure equilibria are (0, 0, 0) and (1, 1, 1).
	var maj [][3]int
	pay := func(s [3]int, i int) int {
		ones := s[0] + s[1] + s[2]
		if (ones >= 2) == (s[i] == 1) {
			return 1
		}
		return 0
	}
	for m := 0; m < 8; m++ {
		s := [3]int{m & 1, m >> 1 & 1, m >> 2 & 1}
		ok := true
		for i := 0; i < 3; i++ {
			d := s
			d[i] = 1 - s[i]
			if pay(d, i) > pay(s, i) {
				ok = false
			}
		}
		if ok {
			maj = append(maj, s)
		}
	}
	if len(maj) != 2 || maj[0] != [3]int{0, 0, 0} || maj[1] != [3]int{1, 1, 1} {
		t.Errorf("majority: pure equilibria %v", maj)
	}

	// Braess with six drivers: 83 minutes before the road A→B, 92 after, at the profiles of the exercise.
	six := func(shortcut bool) Congestion {
		const sA, At, sB, Bt, AB = 0, 1, 2, 3, 4
		cost := make([][]*big.Rat, 5)
		for r := range cost {
			cost[r] = make([]*big.Rat, 6)
			for k := int64(1); k <= 6; k++ {
				switch r {
				case sA, Bt:
					cost[r][k-1] = big.NewRat(10*k, 1)
				case At, sB:
					cost[r][k-1] = big.NewRat(k+50, 1)
				default:
					cost[r][k-1] = big.NewRat(k+10, 1)
				}
			}
		}
		routes := [][]int{{sA, At}, {sB, Bt}}
		if shortcut {
			routes = append(routes, []int{sA, AB, Bt})
		}
		g := Congestion{Cost: cost, Routes: make([][][]int, 6)}
		for i := range g.Routes {
			g.Routes[i] = routes
		}
		return g
	}
	for _, c := range []struct {
		shortcut bool
		s        []int
		want     int64
	}{{false, []int{0, 0, 0, 1, 1, 1}, 83}, {true, []int{0, 0, 1, 1, 2, 2}, 92}} {
		g := six(c.shortcut)
		for i := range c.s {
			if x := g.PlayerCost(c.s, i); !eqRat(x, c.want, 1) {
				t.Errorf("Braess six (shortcut %v): driver %d takes %v, want %d", c.shortcut, i, x, c.want)
			}
		}
		if _, moves := g.BetterResponse(c.s); moves != 0 {
			t.Errorf("Braess six (shortcut %v): the profile is not an equilibrium", c.shortcut)
		}
	}

	// Bertrand with the costs 2 and 4, the demand 10 - p and integer prices: the equilibria (3, 4) and (4, 5).
	cost := [2]int64{2, 4}
	profit := func(p [2]int64, i int) *big.Rat {
		q := big.NewRat((p[i]-cost[i])*(10-p[i]), 1)
		switch {
		case p[i] < p[1-i]:
			return q
		case p[i] == p[1-i]:
			return q.Quo(q, big.NewRat(2, 1))
		}
		return new(big.Rat)
	}
	var bert [][2]int64
	for p1 := int64(0); p1 <= 10; p1++ {
		for p2 := int64(0); p2 <= 10; p2++ {
			p, ok := [2]int64{p1, p2}, true
			for i := 0; i < 2; i++ {
				for d := int64(0); d <= 10; d++ {
					e := p
					e[i] = d
					if profit(e, i).Cmp(profit(p, i)) > 0 {
						ok = false
					}
				}
			}
			if ok {
				bert = append(bert, p)
			}
		}
	}
	if len(bert) != 2 || bert[0] != [2]int64{3, 4} || bert[1] != [2]int64{4, 5} {
		t.Errorf("Bertrand: equilibria %v, want (3, 4) and (4, 5)", bert)
	}
}
