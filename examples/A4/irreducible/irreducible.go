// Package irreducible tests polynomials for irreducibility, as in Chapter 6
// of A4. Over Z it shifts the variable and searches for a prime at which
// Eisenstein's criterion applies, and it reduces a polynomial modulo a prime
// to read the degrees of the factors there. Over F_p it tests irreducibility
// by trial division, factors by trial division, and counts the monic
// irreducible polynomials of each degree, by search and by Gauss's formula.
// It builds on the packages zpoly (Chapter 5) and fpoly (Chapter 2).
//
// The trial division tries every monic polynomial of degree at most n/2, so
// it is meant for the small degrees and primes of the chapter.
package irreducible

import (
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
	"github.com/tamnd/math3-handbook/examples/A4/zpoly"
)

// Shift returns f(x + a), by Horner's rule: g = (...(c_n (x + a) + c_(n-1))
// (x + a) + ...) + c_0.
func Shift(f zpoly.Poly, a int64) zpoly.Poly {
	xa := zpoly.New(a, 1) // x + a
	g := zpoly.Zero()
	for i := f.Deg(); i >= 0; i-- {
		g = g.Mul(xa).Add(zpoly.FromBig([]*big.Int{f.Coeff(i)}))
	}
	return g
}

// region eisenstein

// IsEisenstein reports whether f = a_n x^n + ... + a_0 of degree n >= 1
// satisfies Eisenstein's criterion at the prime p: p divides a_0, ...,
// a_(n-1), p does not divide a_n, and p^2 does not divide a_0.
func IsEisenstein(f zpoly.Poly, p int64) bool {
	n := f.Deg()
	if n < 1 {
		return false
	}
	bp := big.NewInt(p)
	r := new(big.Int)
	for i := 0; i < n; i++ {
		if r.Rem(f.Coeff(i), bp).Sign() != 0 {
			return false
		}
	}
	if r.Rem(f.Lead(), bp).Sign() == 0 {
		return false
	}
	return r.Rem(f.Coeff(0), new(big.Int).Mul(bp, bp)).Sign() != 0
}

// EisensteinSearch looks for a shift a with |a| <= maxShift, in the order
// 0, 1, -1, 2, -2, ..., and a prime p such that f(x + a) satisfies
// Eisenstein's criterion at p. The candidates for p are the prime factors of
// the constant term of f(x + a), found by trial division up to primeBound.
// It returns ok = false when no pair is found.
func EisensteinSearch(f zpoly.Poly, maxShift, primeBound int64) (p, a int64, ok bool) {
	for k := int64(0); k <= 2*maxShift; k++ {
		a = (k + 1) / 2
		if k%2 == 0 {
			a = -a
		}
		g := Shift(f, a)
		c := new(big.Int).Abs(g.Coeff(0))
		for _, q := range primesUpTo(primeBound) {
			if new(big.Int).Rem(c, big.NewInt(q)).Sign() == 0 && IsEisenstein(g, q) {
				return q, a, true
			}
		}
	}
	return 0, 0, false
}

// endregion

func primesUpTo(n int64) []int64 {
	var ps []int64
	for q := int64(2); q <= n; q++ {
		prime := true
		for d := int64(2); d*d <= q; d++ {
			if q%d == 0 {
				prime = false
				break
			}
		}
		if prime {
			ps = append(ps, q)
		}
	}
	return ps
}

// Monics returns the p^d monic polynomials of degree d over F_p, in the
// order of their coefficients read as the digits of a number in base p.
func Monics(p, d int) []fpoly.Poly {
	total := 1
	for i := 0; i < d; i++ {
		total *= p
	}
	out := make([]fpoly.Poly, 0, total)
	for k := 0; k < total; k++ {
		c := make([]int, d+1)
		m := k
		for i := 0; i < d; i++ {
			c[i] = m % p
			m /= p
		}
		c[d] = 1
		out = append(out, fpoly.New(p, c...))
	}
	return out
}

// region trial

// IsIrreducibleFp reports whether f of degree n >= 1 is irreducible over
// F_p, by trial division: f is reducible exactly when some monic g with
// 1 <= deg g <= n/2 divides f, since a factorization f = gh has a factor of
// degree at most n/2.
func IsIrreducibleFp(f fpoly.Poly) bool {
	n := f.Deg()
	if n < 1 {
		return false
	}
	for d := 1; 2*d <= n; d++ {
		for _, g := range Monics(f.P, d) {
			if f.Mod(g).IsZero() {
				return false
			}
		}
	}
	return true
}

// endregion

// FactorFp returns the monic irreducible factors of f over F_p, with
// repetition, in increasing degree. The leading coefficient of f is left
// out. It panics when f is zero.
func FactorFp(f fpoly.Poly) []fpoly.Poly {
	if f.IsZero() {
		panic("irreducible: the zero polynomial has no factorization")
	}
	f = f.Monic()
	var out []fpoly.Poly
	for d := 1; 2*d <= f.Deg(); d++ {
		for _, g := range Monics(f.P, d) {
			for {
				q, r := f.DivMod(g)
				if !r.IsZero() {
					break
				}
				out = append(out, g)
				f = q
			}
			if 2*d > f.Deg() {
				break
			}
		}
	}
	if f.Deg() >= 1 {
		out = append(out, f) // no factor of degree <= deg f / 2 is left
	}
	return out
}

// FactorDegrees returns the degrees of the irreducible factors of f modulo
// the prime p, in increasing order. The reduction must keep the degree,
// that is, p must not divide the leading coefficient of f.
func FactorDegrees(f zpoly.Poly, p int) []int {
	var ds []int
	for _, g := range FactorFp(f.Reduce(p)) {
		ds = append(ds, g.Deg())
	}
	sort.Ints(ds)
	return ds
}

// region count

// CountIrreducible returns the number of monic irreducible polynomials of
// degree n over F_p, by testing each of the p^n monic polynomials.
func CountIrreducible(p, n int) int {
	count := 0
	for _, f := range Monics(p, n) {
		if IsIrreducibleFp(f) {
			count++
		}
	}
	return count
}

// GaussCount returns the same number by Gauss's formula, in the form
// p^n = sum of d N(d) over the divisors d of n: N(n) is p^n minus the
// terms of the proper divisors, divided by n.
func GaussCount(p, n int) int {
	pw := func(k int) int {
		r := 1
		for i := 0; i < k; i++ {
			r *= p
		}
		return r
	}
	s := pw(n)
	for d := 1; d < n; d++ {
		if n%d == 0 {
			s -= d * GaussCount(p, d)
		}
	}
	return s / n
}

// endregion

// Cyclotomic returns the cyclotomic polynomial Phi_n over Z: x^n - 1
// divided by Phi_d for each proper divisor d of n. Each Phi_d is monic, so
// the division stays in Z.
func Cyclotomic(n int) zpoly.Poly {
	f := zpoly.Monomial(1, n).Sub(zpoly.New(1))
	for d := 1; d < n; d++ {
		if n%d == 0 {
			q, _, err := zpoly.DivModMonic(f, Cyclotomic(d))
			if err != nil {
				panic(err)
			}
			f = q
		}
	}
	return f
}
