package hermite

import "math/big"

// Factor is a set of conjugate exponents in a complete formal sum: the zeros of
// an irreducible polynomial over Q with the leading coefficient 1. Poly[i] is
// the coefficient of x^i, and Beta is the common coefficient of the exponents.
type Factor struct {
	Poly []*big.Rat
	Beta int64
}

// FalseProduct returns the product N of the numbers J_i that a relation with
// value 0 would give, for the prime p. The factors are distinct, and l times
// each exponent is an algebraic integer.
func FalseProduct(sum []Factor, l, p int64) *big.Rat {
	psi, g := falsePsi(sum, l, p)
	return NormMod(psi, g)
}

// falsePsi returns g, the product of all y - a over the exponents a, and the
// polynomial psi with J_i = psi(a_i).
func falsePsi(sum []Factor, l, p int64) (psi, g []*big.Rat) {
	g = []*big.Rat{big.NewRat(1, 1)}
	for _, f := range sum {
		g = polyMul(g, f.Poly)
	}
	n := len(g) - 1
	power := []*big.Rat{big.NewRat(1, 1)} // g^(p-1)
	for range p - 1 {
		power = polyMul(power, g)
	}
	s := weightedSums(sum, n*int(p))

	// g(x)/(x-y) is the sum of h[j](y) x^j. The number w[j] is the sum of
	// beta_k F(a_k) for F = f + f' + ... and f(x) = x^j g(x)^(p-1).
	h := make([][]*big.Rat, n)
	h[n-1] = []*big.Rat{big.NewRat(1, 1)}
	for j := n - 1; j > 0; j-- {
		h[j-1] = append([]*big.Rat{new(big.Rat).Set(g[j])}, h[j]...)
	}
	psi = zeros(n)
	for j := range n {
		w := derivativeValue(append(zeros(j), power...), s)
		for i, c := range h[j] {
			psi[i].Sub(psi[i], new(big.Rat).Mul(w, c))
		}
	}
	scale := new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(l), big.NewInt(int64(n)*p), nil))
	for _, c := range psi {
		c.Mul(c, scale)
	}
	return psi, g
}

// derivativeValue returns the sum of beta_k F(a_k), where F = f + f' + ... and
// s[m] is the sum of beta_k a_k^m.
func derivativeValue(f, s []*big.Rat) *big.Rat {
	v := new(big.Rat)
	for i, c := range f {
		fall := new(big.Rat).Set(c) // c i(i-1)...(m+1)
		for m := i; m >= 0; m-- {
			v.Add(v, new(big.Rat).Mul(fall, s[m]))
			fall.Mul(fall, big.NewRat(int64(m), 1))
		}
	}
	return v
}

// weightedSums returns the sums of beta_k a_k^m for m < count, with Newton's
// identities for the power sums of each factor.
func weightedSums(sum []Factor, count int) []*big.Rat {
	out := zeros(count)
	for _, f := range sum {
		d := len(f.Poly) - 1
		s := zeros(count)
		for m := range count {
			if m == 0 {
				s[0].SetInt64(int64(d))
			}
			if m > 0 && m <= d {
				s[m].Mul(big.NewRat(int64(-m), 1), f.Poly[d-m])
			}
			for i := 1; i <= d && i < m; i++ {
				s[m].Sub(s[m], new(big.Rat).Mul(f.Poly[d-i], s[m-i]))
			}
			out[m].Add(out[m], new(big.Rat).Mul(big.NewRat(f.Beta, 1), s[m]))
		}
	}
	return out
}

func polyMul(a, b []*big.Rat) []*big.Rat {
	c := zeros(len(a) + len(b) - 1)
	for i, x := range a {
		for j, y := range b {
			c[i+j].Add(c[i+j], new(big.Rat).Mul(x, y))
		}
	}
	return c
}

func zeros(n int) []*big.Rat {
	z := make([]*big.Rat, n)
	for i := range z {
		z[i] = new(big.Rat)
	}
	return z
}

// mulRows returns the matrix of the multiplication by psi on Q[y]/(g): row i
// has the coefficients of y^i psi modulo g.
func mulRows(psi, g []*big.Rat) [][]*big.Rat {
	n := len(g) - 1
	m := make([][]*big.Rat, n)
	for i := range m {
		m[i] = zeros(n)
		for j := range n {
			if i == 0 {
				m[0][j].Set(psi[j])
				continue
			}
			if j > 0 {
				m[i][j].Set(m[i-1][j-1])
			}
			m[i][j].Sub(m[i][j], new(big.Rat).Mul(m[i-1][n-1], g[j]))
		}
	}
	return m
}

// region norm

// NormMod returns the product of psi(a) over the zeros a of g, as the
// determinant of the multiplication by psi on Q[y]/(g). Index i belongs to y^i.
// The leading coefficient of g is 1, and psi has len(g)-1 coefficients.
func NormMod(psi, g []*big.Rat) *big.Rat {
	n := len(g) - 1
	m := mulRows(psi, g) // row i is y^i psi modulo g
	det := big.NewRat(1, 1)
	for c := range n {
		r := c
		for r < n && m[r][c].Sign() == 0 {
			r++
		}
		if r == n {
			return new(big.Rat)
		}
		if r != c {
			m[r], m[c] = m[c], m[r]
			det.Neg(det)
		}
		det.Mul(det, m[c][c])
		for r := c + 1; r < n; r++ {
			q := new(big.Rat).Quo(m[r][c], m[c][c])
			for j := c; j < n; j++ {
				m[r][j].Sub(m[r][j], new(big.Rat).Mul(q, m[c][j]))
			}
		}
	}
	return det
}

// endregion
