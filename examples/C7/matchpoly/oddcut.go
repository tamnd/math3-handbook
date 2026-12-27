package matchpoly

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C7/flows"
	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

// Split is a tree edge vw of a Gomory-Hu tree, with the side of v after its removal.
type Split struct {
	Edge flows.Edge
	Side []bool
	Odd  bool // the side has an odd number of vertices of T
}

// Splits returns all tree edges with their sides. The set T is given by its members.
func Splits(n int, tree []flows.Edge, inT []bool) (all []Split) {
	// region splits
	for k, e := range tree {
		side := make([]bool, n)
		side[e.U] = true
		for range n { // grow the side of e.U in the tree without e
			for i, f := range tree {
				if i != k && side[f.U] != side[f.V] {
					side[f.U], side[f.V] = true, true
				}
			}
		}
		odd := false
		for v, in := range side {
			if in && inT[v] {
				odd = !odd
			}
		}
		all = append(all, Split{e, side, odd})
	}
	// endregion
	return all
}

// SmallestOddCut returns the smallest capacity of a cut δ(U) for which U has an odd number of members of T, and such a
// set U. The number of members of T must be even and positive, and all capacities nonnegative.
func SmallestOddCut(n int, edges []flows.Edge, inT []bool) Split {
	// region odd-cut
	tree, _ := flows.CutTree(n, edges)
	best := -1
	splits := Splits(n, tree, inT)
	for i, s := range splits {
		if s.Odd && (best < 0 || s.Edge.Cap < splits[best].Edge.Cap) {
			best = i
		}
	}
	return splits[best]
	// endregion
}

// Scale returns the edges with the capacities q·x, where q is the common denominator of x.
func Scale(g Graph, x []*big.Rat) (edges []flows.Edge, q int) {
	den := big.NewInt(1)
	for _, a := range x {
		gcd := new(big.Int).GCD(nil, nil, den, a.Denom())
		den.Mul(den, new(big.Int).Quo(a.Denom(), gcd))
	}
	for i, e := range g.Edges {
		c := new(big.Rat).Mul(x[i], new(big.Rat).SetInt(den))
		if c.Sign() > 0 {
			edges = append(edges, flows.Edge{U: e[0], V: e[1], Cap: int(c.Num().Int64())})
		}
	}
	return edges, int(den.Int64())
}

// Violated returns the inequalities x(δ(U)) ≥ 1 that x violates and that belong to edges of a Gomory-Hu tree. If there
// is none, x satisfies all odd cut inequalities. The vector x must be nonnegative.
func Violated(g Graph, x []*big.Rat) (cuts []polyhedra.Row) {
	all := make([]bool, g.N)
	for v := range all {
		all[v] = true
	}
	edges, q := Scale(g, x)
	tree, _ := flows.CutTree(g.N, edges)
	for _, s := range Splits(g.N, tree, all) {
		if s.Odd && s.Edge.Cap < q {
			cuts = append(cuts, g.Cut(s.Side))
		}
	}
	return cuts
}

// Example returns the point of Section 6.7 in tenths: eight edges on six vertices, with the sum 10 at each vertex.
func Example() []flows.Edge {
	return []flows.Edge{{U: 0, V: 1, Cap: 8}, {U: 0, V: 2, Cap: 1}, {U: 1, V: 2, Cap: 2}, {U: 0, V: 3, Cap: 1},
		{U: 2, V: 4, Cap: 7}, {U: 3, V: 4, Cap: 1}, {U: 3, V: 5, Cap: 8}, {U: 4, V: 5, Cap: 2}}
}
