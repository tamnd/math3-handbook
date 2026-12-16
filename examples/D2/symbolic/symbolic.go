// Package symbolic holds the programs of Chapter 7 of D2: the counting
// sequences of the constructions SEQ, MSET, PSET and CYC applied to a class,
// the Motzkin, Schröder and Narayana numbers, and the unlabelled rooted and
// free trees.
//
// A counting sequence is a slice b of big integers, where b[n] is the number
// of objects of size n. The constructions need b[0] = 0, and they return a
// sequence of the same length.
package symbolic

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/D2/series"
)

func zeros(n int) []*big.Int {
	a := make([]*big.Int, n)
	for i := range a {
		a[i] = new(big.Int)
	}
	return a
}

// Positive returns the counting sequence of the class of the positive
// integers, with n of size n, up to the size n-1.
func Positive(n int) []*big.Int {
	b := zeros(n)
	for i := 1; i < n; i++ {
		b[i].SetInt64(1)
	}
	return b
}

// Seq returns the counting sequence of SEQ(B), the coefficients of
// 1/(1 - B(x)), by a_n = b_1 a_{n-1} + ... + b_n a_0.
func Seq(b []*big.Int) []*big.Int {
	a := zeros(len(b))
	a[0].SetInt64(1)
	t := new(big.Int)
	for n := 1; n < len(b); n++ {
		for k := 1; k <= n; k++ {
			a[n].Add(a[n], t.Mul(b[k], a[n-k]))
		}
	}
	return a
}

// eulerTransform returns the coefficients of exp(L), where L has the
// constant term 0 and x L'(x) is the sum of the c_k x^k. It uses
// n a_n = c_1 a_{n-1} + ... + c_n a_0, and the division by n must be exact.
func eulerTransform(c []*big.Int) []*big.Int {
	a := zeros(len(c))
	a[0].SetInt64(1)
	t, r := new(big.Int), new(big.Int)
	for n := 1; n < len(c); n++ {
		for k := 1; k <= n; k++ {
			a[n].Add(a[n], t.Mul(c[k], a[n-k]))
		}
		a[n].QuoRem(a[n], big.NewInt(int64(n)), r)
		if r.Sign() != 0 {
			panic("symbolic: the division is not exact")
		}
	}
	return a
}

// MSet returns the counting sequence of MSET(B), the coefficients of the
// Pólya exponential exp(B(x) + B(x^2)/2 + B(x^3)/3 + ...).
func MSet(b []*big.Int) []*big.Int {
	// region polyaexp
	c := zeros(len(b))
	for d := 1; d < len(b); d++ {
		db := new(big.Int).Mul(big.NewInt(int64(d)), b[d])
		for k := d; k < len(b); k += d {
			c[k].Add(c[k], db) // c_k is the sum of d b_d over d | k
		}
	}
	return eulerTransform(c) // n a_n = c_1 a_{n-1} + ... + c_n a_0
	// endregion
}

// PSet returns the counting sequence of PSET(B), the coefficients of
// exp(B(x) - B(x^2)/2 + B(x^3)/3 - ...).
func PSet(b []*big.Int) []*big.Int {
	c := zeros(len(b))
	for d := 1; d < len(b); d++ {
		db := new(big.Int).Mul(big.NewInt(int64(d)), b[d])
		for k, j := d, 1; k < len(b); k, j = k+d, j+1 {
			if j%2 == 1 {
				c[k].Add(c[k], db)
			} else {
				c[k].Sub(c[k], db)
			}
		}
	}
	return eulerTransform(c)
}

// Phi returns Euler's totient of n.
func Phi(n int) int {
	r := n
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			for n%p == 0 {
				n /= p
			}
			r -= r / p
		}
	}
	if n > 1 {
		r -= r / n
	}
	return r
}

// Cyc returns the counting sequence of CYC(B), the coefficients of the sum
// over k >= 1 of phi(k)/k log(1/(1 - B(x^k))).
func Cyc(b []*big.Int) []*big.Int {
	n := len(b)
	L := series.Log(series.Inv(series.Sub(series.One(n), series.FromBig(b))))
	s := series.Zero(n)
	for k := 1; k < n; k++ {
		s = series.Add(s, series.Scale(big.NewRat(int64(Phi(k)), int64(k)), series.Substitute(L, k)))
	}
	a, ok := s.Ints()
	if !ok {
		panic("symbolic: CYC gave a coefficient that is not an integer")
	}
	return a
}

// Motzkin returns M_0, ..., M_{n-1} from M = 1 + x M + x^2 M^2, that is,
// M_n = M_{n-1} + (M_0 M_{n-2} + ... + M_{n-2} M_0).
func Motzkin(n int) []*big.Int {
	m := zeros(n)
	t := new(big.Int)
	for i := range m {
		if i == 0 {
			m[0].SetInt64(1)
			continue
		}
		m[i].Set(m[i-1])
		for k := 0; k <= i-2; k++ {
			m[i].Add(m[i], t.Mul(m[k], m[i-2-k]))
		}
	}
	return m
}

// Schroeder returns the large Schröder numbers r_0, ..., r_{n-1} from
// R = 1 + x R + x R^2, that is, r_n = r_{n-1} + (r_0 r_{n-1} + ... +
// r_{n-1} r_0).
func Schroeder(n int) []*big.Int {
	r := zeros(n)
	t := new(big.Int)
	for i := range r {
		if i == 0 {
			r[0].SetInt64(1)
			continue
		}
		r[i].Set(r[i-1])
		for k := 0; k <= i-1; k++ {
			r[i].Add(r[i], t.Mul(r[k], r[i-1-k]))
		}
	}
	return r
}

// Narayana returns N(n, k) = binom(n, k) binom(n, k-1) / n, the number of
// plane trees with n edges and k leaves, for n >= 1.
func Narayana(n, k int) *big.Int {
	if n < 1 || k < 1 || k > n {
		return new(big.Int)
	}
	a := new(big.Int).Binomial(int64(n), int64(k))
	a.Mul(a, new(big.Int).Binomial(int64(n), int64(k-1)))
	return a.Quo(a, big.NewInt(int64(n)))
}

// RootedTrees returns h_0, ..., h_{n-1}, where h_m is the number of
// unlabelled rooted trees with m vertices. A tree is a root and a multiset
// of trees, so H(x) = x MSET(H)(x), and h_{m+1} is the coefficient of x^m
// in the Pólya exponential of H.
func RootedTrees(n int) []*big.Int {
	// region rooted
	h, c := zeros(n), zeros(n)
	t := new(big.Int)
	if n > 1 {
		h[1].SetInt64(1)
	}
	for m := 1; m+1 < n; m++ {
		for d := 1; d <= m; d++ { // c_m is the sum of d h_d over d | m
			if m%d == 0 {
				c[m].Add(c[m], t.Mul(big.NewInt(int64(d)), h[d]))
			}
		}
		for k := 1; k <= m; k++ { // m h_{m+1} = c_1 h_m + ... + c_m h_1
			h[m+1].Add(h[m+1], t.Mul(c[k], h[m+1-k]))
		}
		h[m+1].Quo(h[m+1], big.NewInt(int64(m)))
	}
	return h
	// endregion
}

// FreeTrees returns f_0, ..., f_{n-1}, the numbers of unlabelled free trees,
// by Otter's formula F(x) = H(x) - (H(x)^2 - H(x^2))/2, with f_0 = 1 by
// convention.
func FreeTrees(n int) []*big.Int {
	h := RootedTrees(n)
	f := zeros(n)
	t := new(big.Int)
	for m := range f {
		s := new(big.Int)
		for k := 0; k <= m; k++ {
			s.Add(s, t.Mul(h[k], h[m-k]))
		}
		if m%2 == 0 {
			s.Sub(s, h[m/2])
		}
		f[m].Sub(h[m], s.Rsh(s, 1))
	}
	if n > 0 {
		f[0].SetInt64(1)
	}
	return f
}
