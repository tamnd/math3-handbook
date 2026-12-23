// Package ramify finds the ramification groups of a totally ramified extension
// of Q_p from an Eisenstein polynomial, and it computes Herbrand's function.
package ramify

import (
	"fmt"
	"math/big"
)

// inf stands for the valuation of 0.
const inf = 1 << 40

// val returns the p-adic valuation of c.
func val(c *big.Int, p int64) int {
	if c.Sign() == 0 {
		return inf
	}
	q, r, d := new(big.Int).Set(c), new(big.Int), big.NewInt(p)
	for v := 0; ; v++ {
		if q.QuoRem(q, d, r); r.Sign() != 0 {
			return v
		}
	}
}

// region polygon

// Side is a side of the ramification polygon. Its slope is -Num/Den, and Len
// roots of the polynomial g(Pi x + Pi) have the valuation Num/Den.
type Side struct{ Num, Den, Len int }

// Points returns the valuations v_L(c_j) for j = 1, ..., n, where c_j is the
// coefficient of x^j in g(Pi x + Pi)/Pi^n. The polynomial g has the
// coefficients a[0], ..., a[n], and it is an Eisenstein polynomial for p.
func Points(p int64, a []*big.Int) []int {
	n := len(a) - 1
	c := make([]int, n+1)
	for j := 1; j <= n; j++ {
		c[j] = inf
		for i := j; i <= n; i++ {
			b := new(big.Int).Binomial(int64(i), int64(j))
			if v := val(b.Mul(b, a[i]), p); v < inf {
				c[j] = min(c[j], n*v+i-n)
			}
		}
	}
	return c[1:]
}

// Polygon returns the sides of the lower convex hull, from left to right.
func Polygon(c []int) []Side {
	var out []Side
	for j := 0; j+1 < len(c); {
		k := j + 1
		for i := k + 1; i < len(c); i++ { // the smallest slope, and the longest side
			if (c[i]-c[j])*(k-j) <= (c[k]-c[j])*(i-j) {
				k = i
			}
		}
		out = append(out, Side{c[j] - c[k], k - j, k - j})
		j = k
	}
	return out
}

// endregion

// region orders

// Orders returns the orders of G_0, G_1, ..., up to the first group of order 1.
// It fails if a slope is not a whole number: then the field is not Galois.
func Orders(p int64, a []*big.Int) ([]int, error) {
	g := []int{len(a) - 1}
	sides := Polygon(Points(p, a))
	for m := 1; g[m-1] > 1; m++ {
		order := 1
		for _, s := range sides {
			if s.Num%s.Den != 0 {
				return nil, fmt.Errorf("ramify: slope -%d/%d, not a Galois extension", s.Num, s.Den)
			}
			if s.Num >= m*s.Den {
				order += s.Len
			}
		}
		g = append(g, order)
	}
	return g, nil
}

// endregion

// Breaks returns the breaks in the lower numbering from the orders of the groups.
func Breaks(g []int) []int {
	var out []int
	for m := 0; m+1 < len(g); m++ {
		if g[m] != g[m+1] {
			out = append(out, m)
		}
	}
	return out
}

// region herbrand

// Phi returns Herbrand's function at u. The orders of G_0, G_1, ... are g, and
// the last one is 1.
func Phi(g []int, u *big.Rat) *big.Rat {
	if u.Sign() <= 0 {
		return new(big.Rat).Set(u)
	}
	sum, rest := new(big.Rat), new(big.Rat).Set(u)
	one := big.NewRat(1, 1)
	for m := 1; rest.Sign() > 0; m++ {
		step, slope := rest, big.NewRat(1, int64(g[0]))
		if m < len(g)-1 {
			slope = big.NewRat(int64(g[m]), int64(g[0]))
			if rest.Cmp(one) > 0 {
				step = one
			}
		}
		sum.Add(sum, new(big.Rat).Mul(step, slope))
		rest = new(big.Rat).Sub(rest, step)
	}
	return sum
}

// Psi returns the inverse of Phi at v.
func Psi(g []int, v *big.Rat) *big.Rat {
	if v.Sign() <= 0 {
		return new(big.Rat).Set(v)
	}
	u, rest := new(big.Rat), new(big.Rat).Set(v)
	for m := 1; ; m++ {
		order := 1
		if m < len(g) {
			order = g[m]
		}
		slope := big.NewRat(int64(order), int64(g[0]))
		if order == 1 || rest.Cmp(slope) <= 0 {
			return u.Add(u, new(big.Rat).Quo(rest, slope))
		}
		rest.Sub(rest, slope)
		u.Add(u, big.NewRat(1, 1))
	}
}

// endregion

// Cyclotomic returns the polynomial Phi_q(x + 1) for q = p^n, the minimal
// polynomial of zeta - 1.
func Cyclotomic(p, n int64) []*big.Int {
	r := int64(1)
	for i := int64(1); i < n; i++ {
		r *= p
	}
	a := make([]*big.Int, r*(p-1)+1)
	for j := range a {
		a[j] = new(big.Int)
	}
	for k := int64(0); k < p; k++ { // the sum of (x + 1)^(kr)
		for j := int64(0); j <= k*r; j++ {
			a[j].Add(a[j], new(big.Int).Binomial(k*r, j))
		}
	}
	return a
}

// Poly makes a polynomial from small coefficients, lowest degree first.
func Poly(c ...int64) []*big.Int {
	a := make([]*big.Int, len(c))
	for i, x := range c {
		a[i] = big.NewInt(x)
	}
	return a
}

// SquareClass returns the number among 1, 2, 3, 5, 6, 7, 10, 14 with the same
// class as c in Q_2^x modulo squares.
func SquareClass(c int) int {
	v := 0
	for ; c%2 == 0; c /= 2 {
		v++
	}
	u := (c%8 + 8) % 8
	if v%2 == 0 {
		return u
	}
	return map[int]int{1: 2, 3: 6, 5: 10, 7: 14}[u]
}

// NormClasses returns the classes that contain a norm x^2 - d y^2 with
// 0 <= x, y < 2^k. It looks only at values with a valuation below k - 2, so
// the class is the same for all x', y' with the same residues modulo 2^k.
func NormClasses(d, k int) map[int]bool {
	out := map[int]bool{}
	m := 1 << k
	for x := 0; x < m; x++ {
		for y := 0; y < m; y++ {
			if c := x*x - d*y*y; c%(m/4) != 0 {
				out[SquareClass(c)] = true
			}
		}
	}
	return out
}
