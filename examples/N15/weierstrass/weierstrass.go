// Package weierstrass holds the programs of N15 Chapter 7: division and
// preparation of germs of two variables with exact rational coefficients,
// the polynomial whose roots are the values of a Puiseux series, Newton
// polygons, and the same coefficients again from integrals over a circle.
package weierstrass

import (
	"math/big"
	"sort"
)

// Series is a germ in (z, w): Series[i][j] is the coefficient of z^i w^j.
// The length of the outer slice is the order in z that is kept.
type Series [][]*big.Rat

// New returns the zero series with n powers of z and m powers of w.
func New(n, m int) Series {
	s := make(Series, n)
	for i := range s {
		s[i] = row(m)
	}
	return s
}

func row(m int) []*big.Rat {
	r := make([]*big.Rat, m)
	for j := range r {
		r[j] = new(big.Rat)
	}
	return r
}

// Set puts the coefficient a/b at z^i w^j and returns the series.
func (s Series) Set(i, j int, a, b int64) Series {
	s[i][j] = big.NewRat(a, b)
	return s
}

// subProduct takes the product of the rows p and q away from r.
func subProduct(r, p, q []*big.Rat) {
	t := new(big.Rat)
	for i, a := range p {
		if a.Sign() == 0 {
			continue
		}
		for j, b := range q {
			if i+j < len(r) && b.Sign() != 0 {
				r[i+j].Sub(r[i+j], t.Mul(a, b))
			}
		}
	}
}

// region divide

// Divide writes g = q*f + r for a germ f that is regular of order k in w.
// The remainder r has degree less than k in w. The row q[0] has k terms
// fewer in w than g[0], and each further row loses k more terms.
func Divide(g, f Series, k int) (q, r Series) {
	unit := invert(f[0][k:])
	for i := range g {
		rest := row(len(g[i]) - i*k)
		for j := range rest {
			rest[j].Set(g[i][j])
		}
		for l := 0; l < i; l++ {
			subProduct(rest, q[l], f[i-l])
		}
		// Now rest = q[i]*f[0] + r[i], and f[0] = w^k times a unit.
		r = append(r, rest[:k])
		q = append(q, multiply(rest[k:], unit))
	}
	return q, r
}

// endregion

// invert returns 1/p as a series in w, for p[0] not 0.
func invert(p []*big.Rat) []*big.Rat {
	inv := row(len(p))
	inv[0].Inv(p[0])
	t := new(big.Rat)
	for j := 1; j < len(p); j++ {
		for i := 1; i <= j; i++ {
			inv[j].Sub(inv[j], t.Mul(p[i], inv[j-i]))
		}
		inv[j].Mul(inv[j], inv[0])
	}
	return inv
}

// multiply returns p*q with as many terms as p has.
func multiply(p, q []*big.Rat) []*big.Rat {
	r := row(len(p))
	t := new(big.Rat)
	for i, a := range p {
		for j, b := range q {
			if i+j < len(r) {
				r[i+j].Add(r[i+j], t.Mul(a, b))
			}
		}
	}
	return r
}

// region prepare

// Prepare returns the coefficients a[1], ..., a[k] of the Weierstrass
// polynomial w^k + a[1] w^(k-1) + ... + a[k] of f. Each a[j] is a series
// in z. The division w^k = q*f + r gives the polynomial w^k - r.
func Prepare(f Series, k int) [][]*big.Rat {
	n, m := len(f), len(f[0])
	_, r := Divide(New(n, m).Set(0, k, 1, 1), f, k)
	a := make([][]*big.Rat, k+1)
	for j := 1; j <= k; j++ {
		for i := range r {
			a[j] = append(a[j], new(big.Rat).Neg(r[i][k-j]))
		}
	}
	return a
}

// endregion

// region norm

// Norm returns the coefficients a[1], ..., a[d] of the product of the
// factors w - h(c t) over all c with c^d = 1. Each a[j] is a series in
// z = t^d with n terms. The power sums of the d roots are d times the
// terms of h^m whose exponent is a multiple of d.
func Norm(h []*big.Rat, d, n int) [][]*big.Rat {
	long := row(n * d)
	for i := range min(len(h), len(long)) {
		long[i].Set(h[i])
	}
	power := row(n * d)
	power[0].SetInt64(1)
	sums := make([][]*big.Rat, d+1)
	for m := 1; m <= d; m++ {
		power = multiply(power, long)
		for i := 0; i < n; i++ {
			c := big.NewRat(int64(d), 1)
			sums[m] = append(sums[m], c.Mul(c, power[i*d]))
		}
	}
	a := make([][]*big.Rat, d+1)
	a[0] = row(n)
	a[0][0].SetInt64(1)
	for m := 1; m <= d; m++ { // Newton: s_m + a_1 s_(m-1) + ... + m a_m = 0
		a[m] = row(n)
		for j := 0; j < m; j++ {
			subProduct(a[m], a[j], sums[m-j])
		}
		for i := range a[m] {
			a[m][i].Mul(a[m][i], big.NewRat(1, int64(m)))
		}
	}
	return a
}

// endregion

// Edge is one edge of a Newton polygon: Count roots have the order Order.
type Edge struct {
	Count int
	Order *big.Rat
}

// region polygon

// Polygon returns the edges of the lower boundary of the convex hull of the
// points (i, order[i]), from the right to the left. Here order[i] is the
// order of the coefficient of w^i, and it is negative if that is 0.
func Polygon(order []int) []Edge {
	var edges []Edge
	for i := len(order) - 1; i > 0; {
		next, best := -1, new(big.Rat)
		for j := i - 1; j >= 0; j-- {
			if order[j] < 0 {
				continue
			}
			slope := big.NewRat(int64(order[j]-order[i]), int64(i-j))
			if next < 0 || slope.Cmp(best) <= 0 {
				next, best = j, slope
			}
		}
		if next < 0 { // the other coefficients are 0, and so are i roots
			break
		}
		edges = append(edges, Edge{i - next, best})
		i = next
	}
	sort.Slice(edges, func(a, b int) bool {
		return edges[a].Order.Cmp(edges[b].Order) < 0
	})
	return edges
}

// endregion
