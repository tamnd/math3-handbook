// Package approx has the programs of Chapter 10 of C7: linear programs and their corners in exact fractions, vertex
// covers and set covers with weights, coins for satisfiability, the growing moats for Steiner forests and shortest
// paths, places for stores, and jobs on unrelated machines. Each function that returns a solution also returns the
// dual solution or the program that bounds the optimal value.
package approx

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C7/matching"
	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

// Graph is a graph without loops. Its edges have the costs Cost, which the functions on vertex covers do not use.
type Graph = matching.Graph

func rat(a int) *big.Rat { return big.NewRat(int64(a), 1) }

// minimize returns an optimal corner x of: minimize cx subject to ax ≥ b for each row, and x ≥ 0. It returns the dual
// solution y and the value too.
func minimize(c []*big.Rat, rows [][]*big.Rat, b []*big.Rat) (x, y []*big.Rat, value *big.Rat, err error) {
	neg := func(v []*big.Rat) []*big.Rat {
		w := make([]*big.Rat, len(v))
		for i := range v {
			w[i] = new(big.Rat).Neg(v[i])
		}
		return w
	}
	var le []polyhedra.Row
	for i, a := range rows {
		le = append(le, polyhedra.Row{A: neg(a), B: new(big.Rat).Neg(b[i])})
	}
	t, err := polyhedra.Solve(neg(c), le)
	if err != nil {
		return nil, nil, nil, err
	}
	return t.X(), t.Y(), new(big.Rat).Neg(t.Z), nil
}

// CoverProgram returns an optimal corner of the vertex cover program: minimize wx subject to x_u + x_v ≥ 1 for each
// edge uv, and x ≥ 0.
func CoverProgram(g Graph, w []int) (x []*big.Rat, value *big.Rat) {
	s := SetCover{N: len(g.Edges), Sets: make([][]int, g.N), Cost: w}
	for i, e := range g.Edges {
		s.Sets[e.U] = append(s.Sets[e.U], i)
		s.Sets[e.V] = append(s.Sets[e.V], i)
	}
	x, _, value = s.Program()
	return x, value
}

// PriceCover is the primal-dual algorithm for a vertex cover with weights w ≥ 0. It returns the vertices in the order
// in which they were paid, and the dual value y of each edge.
func PriceCover(g Graph, w []int) (cover, y []int) {
	y = make([]int, len(g.Edges))
	in := make([]bool, g.N)
	// region price
	open := append([]int(nil), w...) // what is still to be paid for each vertex
	for i, e := range g.Edges {
		if in[e.U] || in[e.V] {
			continue
		}
		y[i] = min(open[e.U], open[e.V])
		for _, v := range []int{e.U, e.V} {
			open[v] -= y[i]
			if open[v] == 0 {
				in[v] = true
				cover = append(cover, v)
			}
		}
	}
	// endregion price
	return cover, y
}

// Prune goes through a cover from the last vertex to the first, and takes out each vertex that is not needed.
func Prune(g Graph, cover []int) []int {
	in := make([]bool, g.N)
	for _, v := range cover {
		in[v] = true
	}
	for i := len(cover) - 1; i >= 0; i-- {
		v := cover[i]
		in[v] = false
		for _, e := range g.Edges {
			if !in[e.U] && !in[e.V] {
				in[v] = true
				break
			}
		}
	}
	var out []int
	for _, v := range cover {
		if in[v] {
			out = append(out, v)
		}
	}
	return out
}

// Weight returns the sum of the weights w[v] of the elements of X.
func Weight(w, X []int) int {
	sum := 0
	for _, v := range X {
		sum += w[v]
	}
	return sum
}

func total(v []int) int {
	sum := 0
	for _, a := range v {
		sum += a
	}
	return sum
}
