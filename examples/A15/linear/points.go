package linear

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// Points lists the points of the space of dimension n over f. Each point is
// given by its vector whose last coordinate other than 0 is 1. For n = 2 the
// points x = (x, 1) come first, and the last one is infinity = (1, 0).
func (f *Field) Points(n int) (ps [][]int) {
	for last := n - 1; last >= 0; last-- {
		count := 1
		for range last {
			count *= f.Q
		}
		for a := range count {
			v := make([]int, n)
			for i := range last {
				v[i], a = a%f.Q, a/f.Q
			}
			v[last] = 1
			ps = append(ps, v)
		}
	}
	return ps
}

// code gives each vector a number.
func (f *Field) code(v []int) (c int) {
	for _, a := range v {
		c = c*f.Q + a
	}
	return c
}

// OnPoints returns the permutations of the points for the matrices ms
// (steps 1 and 2 of alg:pslq-points).
func (f *Field) OnPoints(ms ...Mat) (gens []perm.Perm) {
	// region points
	points, at := f.Points(len(ms[0])), map[int]int{}
	for i, v := range points {
		at[f.code(v)] = i
	}
	for _, m := range ms {
		g := make(perm.Perm, len(points))
		for i, v := range points {
			w := f.Apply(m, v)
			last := len(w) - 1
			for w[last] == 0 {
				last--
			}
			c := f.Inv(w[last])
			for k := range w {
				w[k] = f.Mul[c][w[k]]
			}
			g[i] = at[f.code(w)]
		}
		gens = append(gens, g)
	}
	// endregion
	return gens
}

// OnVectors returns the permutations of the vectors other than 0 for the
// matrices ms.
func (f *Field) OnVectors(ms ...Mat) (gens []perm.Perm) {
	n := len(ms[0])
	total := 1
	for range n {
		total *= f.Q
	}
	for _, m := range ms {
		g := make(perm.Perm, total-1)
		for a := 1; a < total; a++ {
			v, b := make([]int, n), a
			for i := n - 1; i >= 0; i-- {
				v[i], b = b%f.Q, b/f.Q
			}
			g[a-1] = f.code(f.Apply(m, v)) - 1
		}
		gens = append(gens, g)
	}
	return gens
}

// Orders returns the order of the group H of matrices that ms generate and
// the order of its image in PGL_n(q) (alg:pslq-points).
func (f *Field) Orders(ms ...Mat) (group, image *big.Int) {
	v, x := f.OnVectors(ms...), f.OnPoints(ms...)
	return permgroup.New(len(v[0]), v).Order(), permgroup.New(len(x[0]), x).Order()
}

// SL returns generators of SL_n(q): the matrices 1 + cE_ij with |i - j| = 1,
// where c runs over 1, t, t^2, ...
func (f *Field) SL(n int) (ms []Mat) {
	for i := range n - 1 {
		for c := 1; c < f.Q; c *= f.P {
			ms = append(ms, Elementary(n, i, i+1, c), Elementary(n, i+1, i, c))
		}
	}
	return ms
}

// GL returns generators of GL_n(q).
func (f *Field) GL(n int) []Mat {
	d := One(n)
	d[0][0] = f.Generator()
	return append(f.SL(n), d)
}

// OrderSL and OrderPSL are the orders of SL_n(q) and PSL_n(q) by the formula
// of thm:pslq-orders.
func OrderSL(n, q int) *big.Int {
	order, power := big.NewInt(1), big.NewInt(1)
	bq := big.NewInt(int64(q))
	for i := 1; i <= n; i++ {
		if i > 1 {
			power.Mul(power, bq) // q^(i-1)
			order.Mul(order, power)
			order.Mul(order, new(big.Int).Sub(new(big.Int).Mul(power, bq), big.NewInt(1)))
		}
	}
	return order
}

// OrderPSL returns the order of PSL_n(q).
func OrderPSL(n, q int) *big.Int {
	return new(big.Int).Div(OrderSL(n, q), big.NewInt(int64(gcd(n, q-1))))
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
