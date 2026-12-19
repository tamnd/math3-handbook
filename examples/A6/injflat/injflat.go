// Package injflat computes in the divisible groups and the localizations of
// Chapter 7 of A6 Modules. It solves ny = x in the Prufer group Z(p^inf),
// the elements of Q/Z whose order is a power of p, and it finds the
// localization at a prime p of a finite abelian group given by its invariant
// factors.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package injflat

import "sort"

// Frac is the element Num/Den + Z of Q/Z, with 0 <= Num < Den and
// gcd(Num, Den) = 1.
type Frac struct {
	Num, Den int64
}

// NewFrac returns a/b + Z in lowest terms, for b >= 1.
func NewFrac(a, b int64) Frac {
	a %= b
	if a < 0 {
		a += b
	}
	g := gcd(a, b)
	return Frac{a / g, b / g}
}

// Divide returns all y in Z(p^inf) with n y = a/p^k, for a prime p, k >= 0
// and n >= 1, in increasing order. It follows the algorithm
// alg:injf-prufer: write n = p^j m with p not dividing m, invert m modulo
// p^(k+j), and add the p^j elements of H_j to the first solution.
func Divide(p, a, k, n int64) []Frac {
	// region divide
	j, m := int64(0), n
	for m%p == 0 {
		j, m = j+1, m/p
	}
	pk, pj := power(p, k), power(p, j)
	mod := pk * pj
	y0 := inverse(m, mod) * (a % mod) % mod
	var ys []Frac
	for i := int64(0); i < pj; i++ {
		ys = append(ys, NewFrac(y0+i*pk, mod))
	}
	// endregion
	sort.Slice(ys, func(s, t int) bool {
		return ys[s].Num*ys[t].Den < ys[t].Num*ys[s].Den
	})
	return ys
}

// Localize returns the invariant factors of the localization at the prime p
// of the finite abelian group with invariant factors d_1 | d_2 | ... | d_k.
// It follows the algorithm alg:injf-localize: the factor d_i gives Z/p^e_i,
// where p^e_i is the power of p in d_i, and the factors 1 are dropped.
func Localize(d []int64, p int64) []int64 {
	// region localize
	var out []int64
	for _, di := range d {
		q := int64(1)
		for di%p == 0 {
			q, di = q*p, di/p
		}
		if q > 1 {
			out = append(out, q)
		}
	}
	// endregion
	return out
}

// Primes returns the primes that divide some d_i, in increasing order. The
// localization of the group at any other prime is 0.
func Primes(d []int64) []int64 {
	seen := map[int64]bool{}
	var ps []int64
	for _, x := range d {
		for q := int64(2); q*q <= x; q++ {
			for x%q == 0 {
				if !seen[q] {
					seen[q] = true
					ps = append(ps, q)
				}
				x /= q
			}
		}
		if x > 1 && !seen[x] {
			seen[x] = true
			ps = append(ps, x)
		}
	}
	sort.Slice(ps, func(i, j int) bool { return ps[i] < ps[j] })
	return ps
}

// Order returns the order d_1 d_2 ... d_k of a group with these invariant
// factors.
func Order(d []int64) int64 {
	n := int64(1)
	for _, x := range d {
		n *= x
	}
	return n
}

func power(p, e int64) int64 {
	r := int64(1)
	for ; e > 0; e-- {
		r *= p
	}
	return r
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	if a < 0 {
		return -a
	}
	return a
}

// inverse returns the inverse of m modulo mod, for gcd(m, mod) = 1, by the
// extended Euclidean algorithm. For mod = 1 it returns 0.
func inverse(m, mod int64) int64 {
	r0, r1 := mod, m%mod
	s0, s1 := int64(0), int64(1)
	for r1 != 0 {
		q := r0 / r1
		r0, r1 = r1, r0-q*r1
		s0, s1 = s1, s0-q*s1
	}
	if mod == 1 {
		return 0
	}
	s0 %= mod
	if s0 < 0 {
		s0 += mod
	}
	return s0
}
