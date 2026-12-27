package matchpoly

import (
	"math/big"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

// Round is one round of the loop: the point x, its cost, and the number of the cuts that the round adds.
type Round struct {
	X    []*big.Rat
	Cost *big.Rat
	Cuts int
}

// Cheapest minimizes cx over the perfect matching polytope of g. It starts with x ≥ 0 and the equations of the vertices,
// and it adds violated odd cuts. The costs must be nonnegative, and g must have a perfect matching. The last x is the
// incidence vector of a cheapest perfect matching.
func Cheapest(g Graph, cost []int64) (rounds []Round, pivots int, err error) {
	// region loop
	c := polyhedra.Vec(cost...)
	minus := make([]*big.Rat, len(c)) // the simplex method maximizes −cx
	for i := range c {
		minus[i] = new(big.Rat).Neg(c[i])
	}
	var rows []polyhedra.Row
	for v := range g.N {
		rows = append(rows, g.Star(v)...)
	}
	t := polyhedra.New(minus, rows) // no entry of −c is positive, so the dual method can start
	for {
		if err = t.Dual(); err != nil {
			return rounds, t.Pivots, err
		}
		x := t.X()
		cuts := Violated(g, x)
		rounds = append(rounds, Round{x, polyhedra.Dot(c, x), len(cuts)})
		if len(cuts) == 0 {
			return rounds, t.Pivots, nil
		}
		for _, r := range cuts {
			t.Add(r)
		}
	}
	// endregion
}

// Halves returns the number of edges with 0 < x_e < 1.
func Halves(x []*big.Rat) (k int) {
	for _, a := range x {
		if a.Sign() > 0 && !a.IsInt() {
			k++
		}
	}
	return k
}

// Points returns n random points of the square with the side 1000 and the costs of the edges of the complete graph:
// the distances, rounded up.
func Points(n int, seed uint64) ([][2]int64, []int64) {
	rng := rand.New(rand.NewPCG(6, seed))
	p := make([][2]int64, n)
	for i := range p {
		p[i] = [2]int64{rng.Int64N(1000), rng.Int64N(1000)}
	}
	var cost []int64
	for _, e := range Complete(n).Edges {
		dx, dy := p[e[0]][0]-p[e[1]][0], p[e[0]][1]-p[e[1]][1]
		s := dx*dx + dy*dy
		r := new(big.Int).Sqrt(big.NewInt(s)).Int64()
		if r*r < s {
			r++
		}
		cost = append(cost, r)
	}
	return p, cost
}
