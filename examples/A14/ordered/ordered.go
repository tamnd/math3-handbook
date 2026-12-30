// Package ordered computes with ordered abelian groups, for Chapter 5 of A14.
//
// The group Z + Z√2 is ordered as a subgroup of the real line. Its elements are the pairs (A, B), for A + B√2, and
// the sign of such an element is found with integers only. The groups Z^n carry the lexicographic order and the
// orders of thm:ogh-levi, given by a basis of Q^n.
package ordered

import "math/big"

// Quad is the element A + B√2 of Z + Z√2. The functions of the package assume |A| and |B| below 2^31, so that A^2
// and 2B^2 fit in an int64.
type Quad struct {
	A, B int64
}

// Add returns x + y.
func (x Quad) Add(y Quad) Quad { return Quad{x.A + y.A, x.B + y.B} }

// Sub returns x - y.
func (x Quad) Sub(y Quad) Quad { return Quad{x.A - y.A, x.B - y.B} }

// Times returns n x, the sum of n copies of x.
func (x Quad) Times(n int64) Quad { return Quad{n * x.A, n * x.B} }

func sgn(a int64) int {
	switch {
	case a > 0:
		return 1
	case a < 0:
		return -1
	}
	return 0
}

// Sign returns -1, 0 or 1 as A + B√2 is negative, zero or positive.
func Sign(x Quad) int {
	// region sign
	sa, sb := sgn(x.A), sgn(x.B)
	if sa == sb || sb == 0 {
		return sa
	}
	if sa == 0 {
		return sb
	}
	// A and B have opposite signs. Then A^2 = 2B^2 is impossible, since √2 is irrational, and the term with the
	// larger square decides.
	if x.A*x.A > 2*x.B*x.B {
		return sa
	}
	return sb
	// endregion
}

// HolderFloor returns m_n(g) for the unit e = 1: the largest integer m with m ≤ n g, found from Sign(n g - m) ≥ 0.
func HolderFloor(g Quad, n int64) int64 {
	// region floor
	ng := g.Times(n)
	m := int64(0)
	for Sign(ng.Sub(Quad{m, 0})) < 0 {
		m--
	}
	for Sign(ng.Sub(Quad{m + 1, 0})) >= 0 {
		m++
	}
	return m
	// endregion
}

// HolderBounds returns, for 1 ≤ n ≤ N, the largest fraction m_n/n and the smallest fraction (m_n + 1)/n, with
// m_n = HolderFloor(g, n). The number φ_1(g) lies between them.
func HolderBounds(g Quad, N int64) (lo, hi *big.Rat) {
	for n := int64(1); n <= N; n++ {
		m := HolderFloor(g, n)
		below := big.NewRat(m, n)
		above := big.NewRat(m+1, n)
		if lo == nil || below.Cmp(lo) > 0 {
			lo = below
		}
		if hi == nil || above.Cmp(hi) < 0 {
			hi = above
		}
	}
	return lo, hi
}

// LexSign returns the sign of u in the lexicographic order of Z^n: the sign of the first nonzero coordinate.
func LexSign(u []int64) int {
	for _, a := range u {
		if a != 0 {
			return sgn(a)
		}
	}
	return 0
}

// Coefficients returns the coefficients of u in the basis v[0], ..., v[n-1] of Q^n, found by Gaussian elimination
// in exact rational arithmetic. It returns nil when the vectors v[i] are not a basis.
func Coefficients(v [][]int64, u []int64) []*big.Rat {
	n := len(u)
	// The augmented matrix has the basis vectors as columns and u as the last column.
	m := make([][]*big.Rat, n)
	for i := range n {
		m[i] = make([]*big.Rat, n+1)
		for j := range n {
			m[i][j] = new(big.Rat).SetInt64(v[j][i])
		}
		m[i][n] = new(big.Rat).SetInt64(u[i])
	}
	for col := range n {
		p := -1
		for r := col; r < n; r++ {
			if m[r][col].Sign() != 0 {
				p = r
				break
			}
		}
		if p < 0 {
			return nil
		}
		m[col], m[p] = m[p], m[col]
		for r := range n {
			if r == col || m[r][col].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Quo(m[r][col], m[col][col])
			for j := col; j <= n; j++ {
				m[r][j].Sub(m[r][j], new(big.Rat).Mul(f, m[col][j]))
			}
		}
	}
	out := make([]*big.Rat, n)
	for i := range n {
		out[i] = new(big.Rat).Quo(m[i][n], m[i][i])
	}
	return out
}

// BasisSign returns the sign of u in the order of thm:ogh-levi given by the basis v[0] < v[1] < ... < v[n-1]: the
// sign of the coefficient of the least basis vector with a nonzero coefficient. It returns 0 for u = 0, and also
// when v is not a basis.
func BasisSign(v [][]int64, u []int64) int {
	c := Coefficients(v, u)
	for i := 0; i < len(c); i++ {
		if s := c[i].Sign(); s != 0 {
			return s
		}
	}
	return 0
}

// IsConvexOnBox tells whether the subgroup with membership test in is convex in Z^n with the order given by sign, as
// far as the box [-r, r]^n shows: for all g ≤ h ≤ k in the box with g and k in the subgroup, h is in it too.
func IsConvexOnBox(n, r int, in func([]int64) bool, sign func([]int64) int) bool {
	box := boxPoints(n, r)
	less := func(x, y []int64) bool { return sign(sub(y, x)) >= 0 }
	var members [][]int64
	for _, p := range box {
		if in(p) {
			members = append(members, p)
		}
	}
	for _, h := range box {
		if in(h) {
			continue
		}
		for _, g := range members {
			if !less(g, h) {
				continue
			}
			for _, k := range members {
				if less(h, k) {
					return false
				}
			}
		}
	}
	return true
}

func sub(x, y []int64) []int64 {
	out := make([]int64, len(x))
	for i := range x {
		out[i] = x[i] - y[i]
	}
	return out
}

func boxPoints(n, r int) [][]int64 {
	out := [][]int64{{}}
	for range n {
		var next [][]int64
		for _, p := range out {
			for a := -r; a <= r; a++ {
				q := append(append([]int64{}, p...), int64(a))
				next = append(next, q)
			}
		}
		out = next
	}
	return out
}
