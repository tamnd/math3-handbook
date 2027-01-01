// Package extensive has the programs of Chapter 5 of C21: finite game trees with chance moves and information
// sets, backward induction, the strategic form of a tree, the sequence form of a zero-sum game with perfect
// recall, Kuhn's poker, and the shares of Rubinstein's bargaining game. All numbers are exact rationals.
package extensive

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C21/zerosum"
)

// Node is a history of a finite game tree with two players. Player is 0 for chance, 1 or 2 for a player, and -1
// for a terminal history. Info is the index of the information set of the player who moves (-1 for chance and
// for leaves). Probs are the chance probabilities, and Pay holds the payoffs (u1, u2) at a leaf.
type Node struct {
	Player int
	Info   int
	Kids   []*Node
	Probs  []*big.Rat
	Pay    [2]*big.Rat
}

// Leaf returns a terminal history with the payoffs (u1, u2).
func Leaf(u1, u2 *big.Rat) *Node { return &Node{Player: -1, Info: -1, Pay: [2]*big.Rat{u1, u2}} }

// Move returns a history where player p moves at the information set info.
func Move(p, info int, kids ...*Node) *Node { return &Node{Player: p, Info: info, Kids: kids} }

// Chance returns a chance move with the given probabilities.
func Chance(probs []*big.Rat, kids ...*Node) *Node {
	return &Node{Player: 0, Info: -1, Kids: kids, Probs: probs}
}

// Game is a finite game tree. Moves[p][I] is the number of moves at the information set I of player p.
type Game struct {
	Root  *Node
	Moves [3][]int
}

// NewGame collects the information sets of the tree and checks that the number of moves is constant on each.
func NewGame(root *Node) (*Game, error) {
	g := &Game{Root: root}
	var walk func(n *Node) error
	walk = func(n *Node) error {
		if n.Player > 0 {
			p, I := n.Player, n.Info
			for len(g.Moves[p]) <= I {
				g.Moves[p] = append(g.Moves[p], 0)
			}
			if g.Moves[p][I] == 0 {
				g.Moves[p][I] = len(n.Kids)
			} else if g.Moves[p][I] != len(n.Kids) {
				return errors.New("extensive: different numbers of moves in one information set")
			}
		}
		for _, k := range n.Kids {
			if err := walk(k); err != nil {
				return err
			}
		}
		return nil
	}
	return g, walk(root)
}

// BackwardInduction returns the backward induction values of a tree with perfect information and the move chosen
// at each history of a player, with ties broken to the first move.
func BackwardInduction(n *Node, choice map[*Node]int) [2]*big.Rat {
	switch n.Player {
	case -1:
		return n.Pay
	case 0:
		v := [2]*big.Rat{new(big.Rat), new(big.Rat)}
		for a, k := range n.Kids {
			w := BackwardInduction(k, choice)
			for i := 0; i < 2; i++ {
				v[i].Add(v[i], new(big.Rat).Mul(n.Probs[a], w[i]))
			}
		}
		return v
	}
	best, arg := [2]*big.Rat{}, -1
	for a, k := range n.Kids {
		w := BackwardInduction(k, choice)
		if arg < 0 || w[n.Player-1].Cmp(best[n.Player-1]) > 0 {
			best, arg = w, a
		}
	}
	choice[n] = arg
	return best
}

// PureStrategies lists the pure strategies of player p, each as a move for every information set.
func (g *Game) PureStrategies(p int) [][]int {
	out := [][]int{{}}
	for _, m := range g.Moves[p] {
		var next [][]int
		for _, s := range out {
			for a := 0; a < m; a++ {
				next = append(next, append(append([]int{}, s...), a))
			}
		}
		out = next
	}
	return out
}

// Payoff returns the expected payoffs of the pure profile (s1, s2), as in @eq:exgm-expected-payoff.
func Payoff(n *Node, s1, s2 []int) [2]*big.Rat {
	switch n.Player {
	case -1:
		return n.Pay
	case 0:
		v := [2]*big.Rat{new(big.Rat), new(big.Rat)}
		for a, k := range n.Kids {
			w := Payoff(k, s1, s2)
			for i := 0; i < 2; i++ {
				v[i].Add(v[i], new(big.Rat).Mul(n.Probs[a], w[i]))
			}
		}
		return v
	case 1:
		return Payoff(n.Kids[s1[n.Info]], s1, s2)
	}
	return Payoff(n.Kids[s2[n.Info]], s1, s2)
}

// StrategicForm returns the payoff matrix of player 1 over the pure strategies of both players.
func (g *Game) StrategicForm() [][]*big.Rat {
	S1, S2 := g.PureStrategies(1), g.PureStrategies(2)
	M := make([][]*big.Rat, len(S1))
	for i, s1 := range S1 {
		M[i] = make([]*big.Rat, len(S2))
		for j, s2 := range S2 {
			M[i][j] = Payoff(g.Root, s1, s2)[0]
		}
	}
	return M
}

// Sequences describes the sequences of one player: sequence 0 is the empty one, and the move a at the
// information set I is the sequence Off[I] + a. Par[I] is the sequence that leads to I, and Order lists the
// information sets so that each comes after the information set of its parent sequence.
type Sequences struct {
	Off, Par, Order []int
	N               int
}

// SequenceForm is the sequence form of a zero-sum game: the payoff matrix A over pairs of sequences, built from
// the payoffs of player 1 plus Shift, and the sequences of both players.
type SequenceForm struct {
	A     [][]*big.Rat
	Seq   [3]Sequences
	Shift *big.Rat
}

// NewSequenceForm builds the sequence form. It returns an error if a player does not have perfect recall, that
// is, if two histories of one information set follow different sequences of that player. Shift is chosen so
// that every shifted payoff is at least 1, and chance moves of probability 0 are skipped.
func (g *Game) NewSequenceForm() (*SequenceForm, error) {
	sf := &SequenceForm{Shift: new(big.Rat)}
	one := big.NewRat(1, 1)
	var low func(n *Node)
	low = func(n *Node) {
		if n.Player == -1 {
			if d := new(big.Rat).Sub(one, n.Pay[0]); d.Cmp(sf.Shift) > 0 {
				sf.Shift = d
			}
		}
		for _, k := range n.Kids {
			low(k)
		}
	}
	low(g.Root)
	for p := 1; p <= 2; p++ {
		s := &sf.Seq[p]
		s.N = 1
		for _, m := range g.Moves[p] {
			s.Off = append(s.Off, s.N)
			s.Par = append(s.Par, -1)
			s.N += m
		}
	}
	sf.A = make([][]*big.Rat, sf.Seq[1].N)
	for i := range sf.A {
		sf.A[i] = make([]*big.Rat, sf.Seq[2].N)
		for j := range sf.A[i] {
			sf.A[i][j] = new(big.Rat)
		}
	}
	var err error
	var walk func(n *Node, pc *big.Rat, cur [3]int)
	walk = func(n *Node, pc *big.Rat, cur [3]int) {
		switch n.Player {
		case -1:
			u := new(big.Rat).Add(n.Pay[0], sf.Shift)
			sf.A[cur[1]][cur[2]].Add(sf.A[cur[1]][cur[2]], u.Mul(u, pc))
			return
		case 0:
			for a, k := range n.Kids {
				if n.Probs[a].Sign() > 0 {
					walk(k, new(big.Rat).Mul(pc, n.Probs[a]), cur)
				}
			}
			return
		}
		s := &sf.Seq[n.Player]
		if s.Par[n.Info] < 0 {
			s.Par[n.Info] = cur[n.Player]
			s.Order = append(s.Order, n.Info)
		} else if s.Par[n.Info] != cur[n.Player] {
			err = errors.New("extensive: a player does not have perfect recall")
		}
		for a, k := range n.Kids {
			next := cur
			next[n.Player] = s.Off[n.Info] + a
			walk(k, pc, next)
		}
	}
	walk(g.Root, big.NewRat(1, 1), [3]int{})
	return sf, err
}

// constraints returns the matrix of the relaxed plan constraints of a player: row 0 is the empty sequence, and
// row 1 + I says Σ_a z(I, a) - z(Par[I]). Information sets that the play never reaches give zero rows.
func (s Sequences) constraints(moves []int) [][]*big.Rat {
	E := make([][]*big.Rat, 1+len(moves))
	for r := range E {
		E[r] = make([]*big.Rat, s.N)
		for c := range E[r] {
			E[r][c] = new(big.Rat)
		}
	}
	E[0][0].SetInt64(1)
	for I, m := range moves {
		if s.Par[I] < 0 {
			continue
		}
		E[1+I][s.Par[I]].SetInt64(-1)
		for a := 0; a < m; a++ {
			E[1+I][s.Off[I]+a].SetInt64(1)
		}
	}
	return E
}

// Solution holds optimal realization plans, the behavior strategies that they give, and the value for player 1.
type Solution struct {
	Value      *big.Rat
	X, Y       []*big.Rat
	Beh1, Beh2 [][]*big.Rat
}

// Solve solves the zero-sum game by its sequence form. With the shifted payoffs A ≥ 0, the relaxed plans
// Ex ≤ e and Fy ≥ f (with e = f = (1, 0, ..., 0)) have the same max-min and min-max as the plans, and the
// programs
//
//	(P) maximize fᵀq subject to Fᵀq ≤ Aᵀx, Ex ≤ e, x, q ≥ 0,
//	(D) minimize eᵀp subject to Eᵀp ≥ Ay, Fy ≥ f, y, p ≥ 0
//
// are dual to each other. Their joint constraints with fᵀq ≥ eᵀp form a system Kw ≤ h, w ≥ 0, whose solutions
// are the pairs of optimal solutions; this set is bounded and not empty. The matrix game [K | -h] then has a
// value at most 0, and the column part (w, t) of an optimal strategy of the column player has t > 0, so w/t
// solves the system. The relaxed plans are then completed or scaled down to plans, which keeps them optimal.
func (g *Game) Solve() (*Solution, error) {
	sf, err := g.NewSequenceForm()
	if err != nil {
		return nil, err
	}
	S1, S2 := sf.Seq[1], sf.Seq[2]
	E, F := S1.constraints(g.Moves[1]), S2.constraints(g.Moves[2])
	n1, n2, r1, r2 := S1.N, S2.N, len(E), len(F)
	// columns: x (n1), q (r2), y (n2), p (r1), t
	cx, cq, cy, cp, ct := 0, n1, n1+r2, n1+r2+n2, n1+r2+n2+r1
	cols := ct + 1
	var C [][]*big.Rat
	row := func() []*big.Rat {
		r := make([]*big.Rat, cols)
		for i := range r {
			r[i] = new(big.Rat)
		}
		C = append(C, r)
		return r
	}
	for j := 0; j < n2; j++ { // (Fᵀq)_j - (Aᵀx)_j ≤ 0
		r := row()
		for k := 0; k < r2; k++ {
			r[cq+k].Set(F[k][j])
		}
		for i := 0; i < n1; i++ {
			r[cx+i].Neg(sf.A[i][j])
		}
	}
	for k := 0; k < r1; k++ { // (Ex)_k - e_k t ≤ 0
		r := row()
		for i := 0; i < n1; i++ {
			r[cx+i].Set(E[k][i])
		}
		if k == 0 {
			r[ct].SetInt64(-1)
		}
	}
	for i := 0; i < n1; i++ { // (Ay)_i - (Eᵀp)_i ≤ 0
		r := row()
		for j := 0; j < n2; j++ {
			r[cy+j].Set(sf.A[i][j])
		}
		for k := 0; k < r1; k++ {
			r[cp+k].Neg(E[k][i])
		}
	}
	for k := 0; k < r2; k++ { // f_k t - (Fy)_k ≤ 0
		r := row()
		for j := 0; j < n2; j++ {
			r[cy+j].Neg(F[k][j])
		}
		if k == 0 {
			r[ct].SetInt64(1)
		}
	}
	r := row() // eᵀp - fᵀq ≤ 0
	r[cp].SetInt64(1)
	r[cq].SetInt64(-1)
	// An information set that the play never reaches (it lies below a chance move of probability 0) has a zero
	// row in E or F; its variables play no part, so they are set to 0, which keeps the solution set bounded.
	zero := func(c int) { row()[c].SetInt64(1) }
	for I, m := range g.Moves[1] {
		if S1.Par[I] < 0 {
			for a := 0; a < m; a++ {
				zero(cx + S1.Off[I] + a)
			}
			zero(cp + 1 + I)
		}
	}
	for J, m := range g.Moves[2] {
		if S2.Par[J] < 0 {
			for a := 0; a < m; a++ {
				zero(cy + S2.Off[J] + a)
			}
			zero(cq + 1 + J)
		}
	}
	_, _, w := zerosum.Solve(C)
	t := w[ct]
	if t.Sign() <= 0 {
		return nil, errors.New("extensive: no solution with t > 0")
	}
	scale := func(z *big.Rat) *big.Rat { return new(big.Rat).Quo(z, t) }
	sol := &Solution{X: make([]*big.Rat, n1), Y: make([]*big.Rat, n2)}
	sol.X[0], sol.Y[0] = big.NewRat(1, 1), big.NewRat(1, 1)
	for _, I := range S1.Order { // complete x: put the missing mass on the first move
		sum := new(big.Rat)
		for a := 0; a < g.Moves[1][I]; a++ {
			sol.X[S1.Off[I]+a] = scale(w[cx+S1.Off[I]+a])
			sum.Add(sum, sol.X[S1.Off[I]+a])
		}
		d := new(big.Rat).Sub(sol.X[S1.Par[I]], sum)
		sol.X[S1.Off[I]].Add(sol.X[S1.Off[I]], d)
	}
	for _, J := range S2.Order { // scale y down to a plan
		sum := new(big.Rat)
		for a := 0; a < g.Moves[2][J]; a++ {
			sum.Add(sum, w[cy+S2.Off[J]+a])
		}
		for a := 0; a < g.Moves[2][J]; a++ {
			sol.Y[S2.Off[J]+a] = new(big.Rat)
			if sum.Sign() > 0 {
				sol.Y[S2.Off[J]+a].Mul(w[cy+S2.Off[J]+a], sol.Y[S2.Par[J]])
				sol.Y[S2.Off[J]+a].Quo(sol.Y[S2.Off[J]+a], sum)
			}
		}
	}
	fill(sol.X, S1, g.Moves[1])
	fill(sol.Y, S2, g.Moves[2])
	sol.Value = new(big.Rat).Sub(scale(w[cq]), sf.Shift)
	sol.Beh1, sol.Beh2 = behavior(sol.X, S1, g.Moves[1]), behavior(sol.Y, S2, g.Moves[2])
	return sol, nil
}

// fill sets the entries of unreached information sets to 0.
func fill(z []*big.Rat, s Sequences, moves []int) {
	for I, m := range moves {
		for a := 0; a < m; a++ {
			if z[s.Off[I]+a] == nil {
				z[s.Off[I]+a] = new(big.Rat)
			}
		}
	}
}

// behavior turns a realization plan into a behavior strategy: β(a | I) = z(I, a)/z(Par[I]), and the first move
// with probability 1 where z(Par[I]) = 0.
func behavior(z []*big.Rat, s Sequences, moves []int) [][]*big.Rat {
	B := make([][]*big.Rat, len(moves))
	for I, m := range moves {
		B[I] = make([]*big.Rat, m)
		for a := range B[I] {
			B[I][a] = new(big.Rat)
		}
		if s.Par[I] >= 0 && z[s.Par[I]].Sign() > 0 {
			for a := 0; a < m; a++ {
				B[I][a].Quo(z[s.Off[I]+a], z[s.Par[I]])
			}
		} else {
			B[I][0].SetInt64(1)
		}
	}
	return B
}

// BestResponse returns the best payoff of player p against the behavior strategy beh of the other player in a
// zero-sum game with perfect recall: the largest payoff of player 1 if p = 1, the smallest if p = 2. It works on
// the sequences of p: the value of a sequence is the payoff of the leaves where it is the last sequence of p,
// weighted by chance and by the other player, plus, for each information set of p that follows it, the best
// value of a move there.
func BestResponse(root *Node, p int, beh [][]*big.Rat) *big.Rat {
	type key struct{ I, a int }
	direct := map[key]*big.Rat{} // weighted payoff of the leaves whose last sequence of p is (I, a)
	kids := map[key][]int{}      // information sets of p that follow the sequence (I, a)
	seen := map[int]bool{}
	moves := map[int]int{}
	add := func(k key, v *big.Rat) {
		if direct[k] == nil {
			direct[k] = new(big.Rat)
		}
		direct[k].Add(direct[k], v)
	}
	var walk func(n *Node, w *big.Rat, cur key)
	walk = func(n *Node, w *big.Rat, cur key) {
		switch {
		case n.Player == -1:
			add(cur, new(big.Rat).Mul(w, n.Pay[0]))
		case n.Player == 0:
			for a, k := range n.Kids {
				walk(k, new(big.Rat).Mul(w, n.Probs[a]), cur)
			}
		case n.Player == p:
			if !seen[n.Info] {
				seen[n.Info] = true
				moves[n.Info] = len(n.Kids)
				kids[cur] = append(kids[cur], n.Info)
			}
			for a, k := range n.Kids {
				walk(k, w, key{n.Info, a})
			}
		default:
			for a, k := range n.Kids {
				if b := beh[n.Info][a]; b.Sign() > 0 {
					walk(k, new(big.Rat).Mul(w, b), cur)
				}
			}
		}
	}
	walk(root, big.NewRat(1, 1), key{-1, 0})
	var value func(k key) *big.Rat
	value = func(k key) *big.Rat {
		v := new(big.Rat)
		if direct[k] != nil {
			v.Set(direct[k])
		}
		for _, I := range kids[k] {
			var best *big.Rat
			for a := 0; a < moves[I]; a++ {
				x := value(key{I, a})
				if best == nil || (p == 1 && x.Cmp(best) > 0) || (p == 2 && x.Cmp(best) < 0) {
					best = x
				}
			}
			v.Add(v, best)
		}
		return v
	}
	return value(key{-1, 0})
}

// KuhnPoker returns Kuhn's poker with the cards J < Q < K (0, 1, 2) and an ante of 1 from each player. Player 1
// has the information sets c (first move, with her card c) and 3 + c (after check and bet); player 2 has c
// (after a check, with his card c) and 3 + c (after a bet). Move 0 is check or fold, move 1 is bet or call.
func KuhnPoker() *Game {
	r := zerosum.R
	var deals []*Node
	var probs []*big.Rat
	for c1 := 0; c1 < 3; c1++ {
		for c2 := 0; c2 < 3; c2++ {
			if c1 == c2 {
				continue
			}
			w := int64(1)
			if c1 < c2 {
				w = -1
			}
			pay := func(k int64) *Node { return Leaf(r(k, 1), r(-k, 1)) }
			afterCheck := Move(2, c2, pay(w), Move(1, 3+c1, pay(-1), pay(2*w)))
			afterBet := Move(2, 3+c2, pay(1), pay(2*w))
			deals = append(deals, Move(1, c1, afterCheck, afterBet))
			probs = append(probs, r(1, 6))
		}
	}
	g, _ := NewGame(Chance(probs, deals...))
	return g
}

// Shares returns the shares (x, 1 - x) of Rubinstein's game when player 1 proposes first:
// x = (1 - δ2)/(1 - δ1 δ2).
func Shares(d1, d2 *big.Rat) (x1, x2 *big.Rat) {
	one := big.NewRat(1, 1)
	num := new(big.Rat).Sub(one, d2)
	den := new(big.Rat).Sub(one, new(big.Rat).Mul(d1, d2))
	x1 = new(big.Rat).Quo(num, den)
	return x1, new(big.Rat).Sub(one, x1)
}
