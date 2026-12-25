// Package weights computes with the weights of the modules of a semisimple Lie algebra. Elements of the root lattice are
// vectors of their integer coefficients on the simple roots. All arithmetic is exact, with math/big.
package weights

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
)

// This file serves A9, Chapter 11, "Highest weight modules".

// Table holds a number for each vector g with 0 <= g[i] <= m[i], at its place in lexicographic order.
type Table struct {
	bound  []int
	values []*big.Int
}

// index returns the place of g in the lexicographic order of the box.
func (t Table) index(g []int) int {
	k := 0
	for i, m := range t.bound {
		k = k*(m+1) + g[i]
	}
	return k
}

// At returns the entry at g. It is 0 when an entry of g is negative. The entries of g must be at most the bound.
func (t Table) At(g ...int) *big.Int {
	for i, a := range g {
		if a < 0 {
			return new(big.Int)
		}
		if a > t.bound[i] {
			panic("weights: the vector is outside the box")
		}
	}
	return t.values[t.index(g)]
}

// newTable returns a table of zeros and the vectors of its box in lexicographic order.
func newTable(m []int) (Table, [][]int) {
	box := [][]int{{}}
	for _, top := range m {
		var next [][]int
		for _, g := range box {
			for a := 0; a <= top; a++ {
				next = append(next, append(g[:len(g):len(g)], a))
			}
		}
		box = next
	}
	t := Table{bound: m, values: make([]*big.Int, len(box))}
	for k := range t.values {
		t.values[k] = new(big.Int)
	}
	return t, box
}

// sub returns g - beta and reports whether all its entries are >= 0.
func sub(g, beta []int) ([]int, bool) {
	d, ok := make([]int, len(g)), true
	for i := range g {
		d[i] = g[i] - beta[i]
		ok = ok && d[i] >= 0
	}
	return d, ok
}

// VermaDims returns the Kostant partition function p of the given positive roots on the box 0 <= g <= m. The number
// p(g) is the dimension of the weight space of weight lambda - g in the Verma module M(lambda), for every lambda.
func VermaDims(positive [][]int, m []int) Table {
	// region vermadims
	p, box := newTable(m)
	p.values[0].SetInt64(1) // the family of zeros
	for _, beta := range positive {
		for k, g := range box {
			if d, ok := sub(g, beta); ok { // one more copy of beta
				p.values[k].Add(p.values[k], p.At(d...))
			}
		}
	}
	return p
	// endregion
}

// Dot returns s_beta(lambda + rho) - rho for a positive root beta. A weight is given by its values on the coroots of
// the simple roots, so rho is (1, ..., 1). The second result is the value of lambda + rho on the coroot of beta.
func Dot(c algebras.Cartan, lambda []*big.Rat, beta []int) ([]*big.Rat, *big.Rat) {
	// The coroot of beta = sum b_i alpha_i is the sum of b_i (alpha_i, alpha_i) / (beta, beta) times the coroot i.
	value, simple := new(big.Rat), make([]int, len(beta))
	for i, b := range beta {
		simple[i] = 1
		f := new(big.Rat).Quo(c.Inner(simple, simple), c.Inner(beta, beta))
		simple[i] = 0
		f.Mul(f, new(big.Rat).SetInt64(int64(b)))
		value.Add(value, f.Mul(f, new(big.Rat).Add(lambda[i], big.NewRat(1, 1))))
	}
	mu := make([]*big.Rat, len(lambda))
	for j := range mu {
		step := new(big.Rat).SetInt64(int64(c.Pair(beta, j)))
		mu[j] = new(big.Rat).Sub(lambda[j], step.Mul(step, value))
	}
	return mu, value
}

// Below returns the weights that chains of steps reach from lambda, with lambda itself first. A step goes from mu to
// s_beta(mu + rho) - rho for a positive root beta on whose coroot mu + rho is an integer >= 1.
func Below(c algebras.Cartan, lambda []*big.Rat) [][]*big.Rat {
	found, seen := [][]*big.Rat{lambda}, map[string]bool{key(lambda): true}
	for k := 0; k < len(found); k++ {
		for _, beta := range c.PositiveRoots() {
			mu, value := Dot(c, found[k], beta)
			if value.IsInt() && value.Sign() > 0 && !seen[key(mu)] {
				seen[key(mu)] = true
				found = append(found, mu)
			}
		}
	}
	return found
}

func key(v []*big.Rat) string {
	s := ""
	for _, a := range v {
		s += a.RatString() + " "
	}
	return s
}
