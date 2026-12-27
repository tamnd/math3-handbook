package maxcut

import (
	"math"
	"math/big"
)

// Certificate returns numbers y_i whose sum is at least the largest cut, as fractions with the denominator q, and the
// sum. The first try comes from the vectors v. Then all numbers grow until the exact test says yes.
func Certificate(n int, edges []Edge, v [][]float64, q int64) (y []*big.Rat, bound *big.Rat) {
	// region certificate
	degree := make([]float64, n)
	for _, e := range edges {
		degree[e.U] += float64(e.Cost)
		degree[e.V] += float64(e.Cost)
	}
	s := Pull(edges, v)
	for i := range n {
		first := (degree[i] + math.Sqrt(Dot(s[i], s[i]))) / 4
		y = append(y, big.NewRat(int64(math.Ceil(first*float64(q))), q))
	}
	for step := big.NewRat(1, q); !Dominates(n, edges, y); step.Add(step, step) {
		for i := range y {
			y[i].Add(y[i], step)
		}
	}
	// endregion certificate
	bound = new(big.Rat)
	for i := range y {
		bound.Add(bound, y[i])
	}
	return y, bound
}

// Dominates tells if the matrix with the diagonal 4y minus the Laplacian of the graph is positive definite. It
// computes the pivots with exact fractions.
func Dominates(n int, edges []Edge, y []*big.Rat) bool {
	m := make([][]*big.Rat, n)
	for i := range m {
		m[i] = make([]*big.Rat, n)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
		m[i][i].Mul(y[i], big.NewRat(4, 1))
	}
	for _, e := range edges {
		w := big.NewRat(int64(e.Cost), 1)
		m[e.U][e.U].Sub(m[e.U][e.U], w)
		m[e.V][e.V].Sub(m[e.V][e.V], w)
		m[e.U][e.V].Add(m[e.U][e.V], w)
		m[e.V][e.U].Add(m[e.V][e.U], w)
	}
	return PositiveDefinite(m)
}

// PositiveDefinite tells if all pivots of a symmetric matrix are positive. The matrix is changed.
func PositiveDefinite(m [][]*big.Rat) bool {
	f, p := new(big.Rat), new(big.Rat)
	for k := range m {
		if m[k][k].Sign() <= 0 {
			return false
		}
		for i := k + 1; i < len(m); i++ {
			if m[i][k].Sign() == 0 {
				continue
			}
			f.Quo(m[i][k], m[k][k])
			for j := k; j < len(m); j++ {
				m[i][j].Sub(m[i][j], p.Mul(f, m[k][j]))
			}
		}
	}
	return true
}
