// Package repeated has the programs of Chapter 7 of C21: automata of repeated games with two players and their
// state values, the one-shot test of an automaton, the bounds of Friedman's theorem, and the repeated zero-sum
// game with incomplete information on one side, with u, cav u and the values v_n. The programs for automata and
// for u and cav u work with exact rationals. The values v_n come from a linear program in floating point, and
// each one is then bracketed exactly by best responses to the computed strategies.
package repeated

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C21/zerosum"
)

// R returns the rational number p/q.
func R(p, q int64) *big.Rat { return big.NewRat(p, q) }

// Game is a stage game with two players: U[i][a1][a2] is the payoff of player i + 1.
type Game struct {
	U [2][][]*big.Rat
}

// NewGame builds a stage game from integer payoff matrices of the two players.
func NewGame(A, B [][]int64) Game { return Game{[2][][]*big.Rat{zerosum.Ints(A), zerosum.Ints(B)}} }

// PD is the prisoner's dilemma of the chapter, with the actions C = 0 and D = 1.
func PD() Game {
	return NewGame([][]int64{{3, 0}, {5, 1}}, [][]int64{{3, 5}, {0, 1}})
}

// Pay returns the payoff of player i (0 or 1) at the profile (a1, a2).
func (g Game) Pay(i, a1, a2 int) *big.Rat { return g.U[i][a1][a2] }

// Actions returns the number of actions of player i (0 or 1).
func (g Game) Actions(i int) int {
	if i == 0 {
		return len(g.U[0])
	}
	return len(g.U[0][0])
}

// Automaton is an automaton with pure outputs and no public device: in the state q the players play Out[q], and
// after the profile (a1, a2) the state becomes Next[q][a1][a2]. The initial state is 0.
type Automaton struct {
	Out  [][2]int
	Next [][][]int
}

// StateValues returns the normalized payoffs V[q] of both players when the automaton starts in q. It solves the
// linear system V(q) = (1 - δ) u(Out[q]) + δ V(Next[q][Out[q]]) by Gaussian elimination in exact arithmetic.
func StateValues(g Game, au Automaton, delta *big.Rat) [][2]*big.Rat {
	n := len(au.Out)
	one := R(1, 1)
	oneMinus := new(big.Rat).Sub(one, delta)
	V := make([][2]*big.Rat, n)
	for i := 0; i < 2; i++ {
		M := make([][]*big.Rat, n)
		for q := range M {
			M[q] = make([]*big.Rat, n+1)
			for c := range M[q] {
				M[q][c] = new(big.Rat)
			}
			a := au.Out[q]
			M[q][q].Add(M[q][q], one)
			nx := au.Next[q][a[0]][a[1]]
			M[q][nx].Sub(M[q][nx], delta)
			M[q][n].Mul(oneMinus, g.Pay(i, a[0], a[1]))
		}
		x := gauss(M)
		for q := range x {
			V[q][i] = x[q]
		}
	}
	return V
}

// gauss solves the system with the augmented matrix M, which must have a unique solution.
func gauss(M [][]*big.Rat) []*big.Rat {
	n := len(M)
	for c := 0; c < n; c++ {
		p := c
		for M[p][c].Sign() == 0 {
			p++
		}
		M[c], M[p] = M[p], M[c]
		for r := 0; r < n; r++ {
			if r == c || M[r][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Quo(M[r][c], M[c][c])
			for k := c; k <= n; k++ {
				M[r][k].Sub(M[r][k], new(big.Rat).Mul(f, M[c][k]))
			}
		}
	}
	x := make([]*big.Rat, n)
	for r := range x {
		x[r] = new(big.Rat).Quo(M[r][n], M[r][r])
	}
	return x
}

// Reachable returns the states that some sequence of profiles reaches from the state 0.
func Reachable(au Automaton) []int {
	seen := map[int]bool{0: true}
	list := []int{0}
	for k := 0; k < len(list); k++ {
		q := list[k]
		for _, row := range au.Next[q] {
			for _, nx := range row {
				if !seen[nx] {
					seen[nx] = true
					list = append(list, nx)
				}
			}
		}
	}
	return list
}

// Deviation is a one-shot deviation that gains: in the state Q, player Player + 1 plays Action, and Gain is the
// gain in normalized payoff.
type Deviation struct {
	Q, Player, Action int
	Gain              *big.Rat
}

// Gain returns the gain of the one-shot deviation of player i to the action b in the state q, that is, the right
// side minus the left side of the test of the corollary on automata.
func Gain(g Game, au Automaton, V [][2]*big.Rat, delta *big.Rat, q, i, b int) *big.Rat {
	oneMinus := new(big.Rat).Sub(R(1, 1), delta)
	a := au.Out[q]
	d := a
	d[i] = b
	val := func(p [2]int) *big.Rat {
		x := new(big.Rat).Mul(oneMinus, g.Pay(i, p[0], p[1]))
		return x.Add(x, new(big.Rat).Mul(delta, V[au.Next[q][p[0]][p[1]]][i]))
	}
	return new(big.Rat).Sub(val(d), val(a))
}

// OneShot returns the one-shot deviations that gain, at the reachable states. The profile of the automaton is a
// subgame perfect equilibrium exactly when the list is empty.
func OneShot(g Game, au Automaton, delta *big.Rat) []Deviation {
	V := StateValues(g, au, delta)
	var out []Deviation
	for _, q := range Reachable(au) {
		for i := 0; i < 2; i++ {
			for b := 0; b < g.Actions(i); b++ {
				if gain := Gain(g, au, V, delta, q, i, b); gain.Sign() > 0 {
					out = append(out, Deviation{q, i, b, gain})
				}
			}
		}
	}
	return out
}

// Grim is grim trigger in a game with two actions, C = 0 and D = 1: the state 0 plays (C, C) and the state 1
// plays (D, D) forever after any other profile.
func Grim() Automaton {
	return Automaton{
		Out:  [][2]int{{0, 0}, {1, 1}},
		Next: [][][]int{{{0, 1}, {1, 1}}, {{1, 1}, {1, 1}}},
	}
}

// TitForTat is tit for tat against tit for tat, with the last profile as the state: the states 0, 1, 2, 3 are
// CC, CD, DC, DD, where the first letter is the action of player 1. In the state xy player 1 plays y and player
// 2 plays x.
func TitForTat() Automaton {
	idx := func(a1, a2 int) int { return 2*a1 + a2 }
	au := Automaton{}
	for q := 0; q < 4; q++ {
		x, y := q/2, q%2
		au.Out = append(au.Out, [2]int{y, x})
		au.Next = append(au.Next, [][]int{{idx(0, 0), idx(0, 1)}, {idx(1, 0), idx(1, 1)}})
	}
	return au
}

// spread returns the largest minus the smallest payoff of player i in g.
func spread(g Game, i int) *big.Rat {
	hi, lo := g.U[i][0][0], g.U[i][0][0]
	for _, row := range g.U[i] {
		for _, x := range row {
			if x.Cmp(hi) > 0 {
				hi = x
			}
			if x.Cmp(lo) < 0 {
				lo = x
			}
		}
	}
	return new(big.Rat).Sub(hi, lo)
}

// FriedmanBound returns the bound max_i (ū_i - u̲_i)/(ū_i - u̲_i + v_i - e_i) of Friedman's theorem. It needs
// v_i > e_i for both players.
func FriedmanBound(g Game, v, e [2]*big.Rat) *big.Rat {
	best := new(big.Rat)
	for i := 0; i < 2; i++ {
		s := spread(g, i)
		den := new(big.Rat).Add(s, new(big.Rat).Sub(v[i], e[i]))
		if b := new(big.Rat).Quo(s, den); b.Cmp(best) > 0 {
			best = b
		}
	}
	return best
}

// Lottery is a public lottery over pure profiles: the profile Profiles[k] comes with the probability Weights[k].
type Lottery struct {
	Profiles [][2]int
	Weights  []*big.Rat
}

// Payoff returns the expected payoff vector of the lottery.
func (l Lottery) Payoff(g Game) [2]*big.Rat {
	v := [2]*big.Rat{new(big.Rat), new(big.Rat)}
	for k, a := range l.Profiles {
		for i := 0; i < 2; i++ {
			v[i].Add(v[i], new(big.Rat).Mul(l.Weights[k], g.Pay(i, a[0], a[1])))
		}
	}
	return v
}

// FriedmanExact returns the least δ for which the profile of the proof of Friedman's theorem (play the lottery,
// and the stage equilibrium with the payoff e forever after a deviation) is a subgame perfect equilibrium. For
// each drawn profile a and player i with the best reply payoff d_i, the test is δ ≥ (d_i - u_i(a))/(d_i - u_i(a)
// + v_i - e_i).
func FriedmanExact(g Game, l Lottery, e [2]*big.Rat) *big.Rat {
	v := l.Payoff(g)
	best := new(big.Rat)
	for _, a := range l.Profiles {
		for i := 0; i < 2; i++ {
			d := g.Pay(i, a[0], a[1])
			for b := 0; b < g.Actions(i); b++ {
				p := a
				p[i] = b
				if x := g.Pay(i, p[0], p[1]); x.Cmp(d) > 0 {
					d = x
				}
			}
			gain := new(big.Rat).Sub(d, g.Pay(i, a[0], a[1]))
			den := new(big.Rat).Add(gain, new(big.Rat).Sub(v[i], e[i]))
			if b := new(big.Rat).Quo(gain, den); b.Cmp(best) > 0 {
				best = b
			}
		}
	}
	return best
}

// Punish is the profile with a punishment of L periods in a game with two actions, C = 0 and D = 1: the state 0
// plays (C, C), and any other profile leads to the states 1, ..., L, which play (D, D). After the state L the play
// goes back to the state 0, and a profile other than (D, D) in a state of punishment leads to the state 1 again.
func Punish(L int) Automaton {
	au := Automaton{Out: [][2]int{{0, 0}}, Next: [][][]int{{{0, 1}, {1, 1}}}}
	for k := 1; k <= L; k++ {
		nx := k + 1
		if k == L {
			nx = 0
		}
		au.Out = append(au.Out, [2]int{1, 1})
		au.Next = append(au.Next, [][]int{{1, 1}, {1, nx}})
	}
	return au
}
