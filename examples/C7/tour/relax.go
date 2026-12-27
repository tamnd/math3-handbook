package tour

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C7/flows"
	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

// Program is the subtour relaxation on some pairs of towns, with the inequalities that were added so far.
type Program struct {
	N     int
	Pairs [][2]int
	Sets  [][]bool // Sets[i] is the set U of the inequality x(δ(U)) ≥ 2 number i
}

// AllPairs returns the pairs 01, 02, ..., 12, ... of n towns.
func AllPairs(n int) [][2]int {
	var pairs [][2]int
	for u := range n {
		for v := u + 1; v < n; v++ {
			pairs = append(pairs, [2]int{u, v})
		}
	}
	return pairs
}

// cutRow returns the inequality x(δ(U)) ≥ 2 as −x(δ(U)) ≤ −2.
func (p *Program) cutRow(in []bool) polyhedra.Row {
	a := make([]int64, len(p.Pairs))
	for i, e := range p.Pairs {
		if in[e[0]] != in[e[1]] {
			a[i] = -1
		}
	}
	return polyhedra.R(-2, a...)
}

// Degrees returns the equations x(δ(v)) = 2, each as two inequalities: first ≥ 2, then ≤ 2.
func (p *Program) Degrees() []polyhedra.Row {
	var rows []polyhedra.Row
	for v := range p.N {
		in := make([]bool, p.N)
		in[v] = true
		low := p.cutRow(in)
		high := polyhedra.Row{B: big.NewRat(2, 1)}
		for _, a := range low.A {
			high.A = append(high.A, new(big.Rat).Neg(a))
		}
		rows = append(rows, low, high)
	}
	return rows
}

// Violated finds a smallest cut for the capacities x. It returns the inequality of its side U if the cut is below 2.
func (p *Program) Violated(x []*big.Rat) (polyhedra.Row, bool) {
	// region separation
	q := big.NewInt(1) // a common denominator
	for _, v := range x {
		q.Mul(q, new(big.Int).Div(v.Denom(), new(big.Int).GCD(nil, nil, q, v.Denom())))
	}
	var edges []flows.Edge
	for i, v := range x {
		if v.Sign() > 0 {
			c := new(big.Int).Mul(v.Num(), new(big.Int).Div(q, v.Denom()))
			edges = append(edges, flows.Edge{U: p.Pairs[i][0], V: p.Pairs[i][1], Cap: int(c.Int64())})
		}
	}
	value, side, _ := flows.StoerWagner(p.N, edges)
	if int64(value) >= 2*q.Int64() {
		return polyhedra.Row{}, false
	}
	p.Sets = append(p.Sets, side)
	return p.cutRow(side), true
	// endregion
}

// Relaxed is a solution of the relaxation with its dual solution.
type Relaxed struct {
	Pairs  [][2]int
	X      []*big.Rat // the number of each pair of Pairs
	Value  *big.Rat
	Rounds []polyhedra.Round
	Prices []*big.Rat // one number for each town, with any sign
	Sets   [][]bool   // the sets of the inequalities, and their numbers, which are not negative
	Widths []*big.Rat
}

// Relax solves the subtour relaxation for n ≥ 3 towns by the loop of Section 2.9. It starts with the pairs of each town
// with its eight nearest towns. If the dual solution does not fit another pair, then it adds this pair and starts again.
func Relax(d [][]int) (Relaxed, error) {
	pairs := near(d, 8, NearestNeighbor(d, 0))
	for {
		r, err := relax(d, pairs)
		if err != nil {
			return r, err
		}
		leaf := Node{Prices: r.Prices, Sets: r.Sets, Widths: r.Widths}
		more := missing(d, pairs, []Node{leaf})
		if len(more) == 0 {
			return r, nil
		}
		pairs = append(pairs, more...)
	}
}

func relax(d [][]int, pairs [][2]int) (Relaxed, error) {
	// region relax
	p := &Program{N: len(d), Pairs: pairs}
	c := make([]*big.Rat, len(pairs)) // the loop maximizes, so the costs get a minus sign
	for i, e := range pairs {
		c[i] = big.NewRat(int64(-d[e[0]][e[1]]), 1)
	}
	rounds, t, err := polyhedra.CuttingLoop(c, p.Degrees(), p.Violated)
	// endregion
	if err != nil {
		return Relaxed{}, err
	}
	r := Relaxed{Pairs: pairs, X: t.X(), Value: new(big.Rat).Neg(t.Z), Rounds: rounds, Sets: p.Sets}
	r.Prices, r.Widths = p.dual(t)
	return r, nil
}

// dual reads the dual solution from a tableau whose first rows are those of Degrees and whose other rows are Sets.
func (p *Program) dual(t *polyhedra.Tableau) (prices, widths []*big.Rat) {
	y := t.Y()
	for v := range p.N {
		prices = append(prices, new(big.Rat).Sub(y[2*v], y[2*v+1]))
	}
	return prices, y[2*p.N:]
}
