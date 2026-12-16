// Package crt computes with the Chinese remainder theorem for rings, as in
// Chapter 7 of A4. It rebuilds an integer from its remainders modulo
// pairwise coprime moduli, with math/big, so that no step overflows. It
// interpolates over F_p, which is the same theorem in F_p[x], with the
// package fpoly. It multiplies large integers through their remainders
// modulo several primes, and it lists the idempotents of Z/n.
package crt

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
)

// ErrNotCoprime is returned when two moduli have a common factor.
var ErrNotCoprime = errors.New("crt: the moduli are not pairwise coprime")

// ErrModulus is returned when a modulus is less than 1.
var ErrModulus = errors.New("crt: a modulus is less than 1")

// Solve returns the x with 0 <= x < m_1 m_2 ... m_k and x = a_i mod m_i for
// each i (alg:rcrt-integers). The moduli must be at least 1 and pairwise
// coprime. It panics when the two slices have different lengths.
func Solve(a, m []*big.Int) (*big.Int, error) {
	if len(a) != len(m) {
		panic("crt: as many remainders as moduli are needed")
	}
	one := big.NewInt(1)
	for _, mi := range m {
		if mi.Cmp(one) < 0 {
			return nil, ErrModulus
		}
	}
	// region integers
	M := big.NewInt(1)
	for _, mi := range m {
		M.Mul(M, mi)
	}
	x := new(big.Int)
	for i, mi := range m {
		if mi.Cmp(one) == 0 {
			continue // modulo 1 every number is 0
		}
		Mi := new(big.Int).Quo(M, mi)        // the product of the other moduli
		u := new(big.Int).ModInverse(Mi, mi) // u Mi = 1 mod m_i
		if u == nil {
			return nil, ErrNotCoprime // gcd(Mi, m_i) > 1
		}
		e := u.Mul(u, Mi) // e_i: 1 mod m_i and 0 mod m_j for j != i
		x.Add(x, e.Mul(e, a[i]))
	}
	return x.Mod(x, M), nil
	// endregion
}

// Interpolate returns the polynomial f over F_p of degree less than
// len(xs) with f(xs[i]) = ys[i] for each i (alg:rcrt-polynomials). It is
// the theorem for the coprime ideals (x - a_i) of F_p[x]: the element e_i
// is the Lagrange basis polynomial of the node a_i. It panics when two
// nodes are equal modulo p, or when the slices have different lengths.
func Interpolate(p int, xs, ys []int) fpoly.Poly {
	if len(xs) != len(ys) {
		panic("crt: as many values as nodes are needed")
	}
	// region polynomials
	m := fpoly.New(p, 1) // m = (x - a_0)(x - a_1) ... (x - a_n)
	for _, a := range xs {
		m = m.Mul(fpoly.New(p, -a, 1))
	}
	f := fpoly.Zero(p)
	for i, a := range xs {
		mi, r := m.DivMod(fpoly.New(p, -a, 1)) // m_i = m / (x - a_i)
		if !r.IsZero() {
			panic("crt: impossible remainder")
		}
		v := mi.Eval(a) // m_i(a_i), not 0 when the nodes are distinct
		if v == 0 {
			panic("crt: two nodes are equal modulo p")
		}
		e := mi.Scale(fpoly.InvMod(v, p)) // e_i(a_i) = 1, e_i(a_j) = 0
		f = f.Add(e.Scale(ys[i]))
	}
	return f
	// endregion
}

// Primes returns the k largest primes below the bound b, in decreasing
// order. It panics when there are fewer than k of them.
func Primes(k int, b int64) []int64 {
	var ps []int64
	for q := b - 1; len(ps) < k; q-- {
		if q < 2 {
			panic("crt: not enough primes below the bound")
		}
		if big.NewInt(q).ProbablyPrime(20) {
			ps = append(ps, q)
		}
	}
	return ps
}

// MulModular returns the product a b of two nonnegative integers, computed
// through their remainders modulo the primes ps. The product of the primes
// must exceed a b, and each prime must be below 2^31, so that a product of
// two remainders fits in an int64. Otherwise the result is a b modulo the
// product of the primes.
func MulModular(a, b *big.Int, ps []int64) *big.Int {
	// region multimodular
	rs := make([]*big.Int, len(ps))
	ms := make([]*big.Int, len(ps))
	t := new(big.Int)
	for i, p := range ps {
		ms[i] = big.NewInt(p)
		x := t.Mod(a, ms[i]).Int64()
		y := t.Mod(b, ms[i]).Int64()
		rs[i] = big.NewInt(x * y % p) // the product in Z/p
	}
	c, err := Solve(rs, ms)
	if err != nil {
		panic(err) // the primes are distinct, so they are coprime
	}
	return c
	// endregion
}

// Idempotents returns the e in 0, ..., n-1 with e^2 = e mod n, in
// increasing order. It panics when n < 1.
func Idempotents(n int) []int {
	if n < 1 {
		panic("crt: the modulus is less than 1")
	}
	var es []int
	for e := 0; e < n; e++ {
		if e*e%n == e {
			es = append(es, e)
		}
	}
	return es
}

// SquareRootsOfOne returns the u in 0, ..., n-1 with u^2 = 1 mod n, in
// increasing order. It panics when n < 2.
func SquareRootsOfOne(n int) []int {
	if n < 2 {
		panic("crt: the modulus is less than 2")
	}
	var us []int
	for u := 1; u < n; u++ {
		if u*u%n == 1 {
			us = append(us, u)
		}
	}
	return us
}
