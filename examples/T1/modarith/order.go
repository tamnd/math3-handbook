package modarith

import "math"

// This file holds the orders, primitive roots and discrete logarithms of
// Chapter 2 of T1.

// Factor returns the prime factorization of n >= 1 by trial division: the
// primes in increasing order and their exponents.
func Factor(n uint64) (ps []uint64, es []int) {
	for p := uint64(2); p*p <= n; p++ {
		if n%p == 0 {
			e := 0
			for n%p == 0 {
				n /= p
				e++
			}
			ps = append(ps, p)
			es = append(es, e)
		}
	}
	if n > 1 {
		ps = append(ps, n)
		es = append(es, 1)
	}
	return ps, es
}

// Phi returns Euler's function φ(n) for n >= 1.
func Phi(n uint64) uint64 {
	ps, _ := Factor(n)
	r := n
	for _, p := range ps {
		r = r / p * (p - 1)
	}
	return r
}

// Order returns the order of a modulo n >= 2, the least k >= 1 with
// a^k ≡ 1 (mod n), and true. It returns 0 and false when gcd(a, n) > 1.
func Order(a, n uint64) (uint64, bool) {
	if _, ok := Inverse(a, n); !ok {
		return 0, false
	}
	// region order
	k := Phi(n) // a^k ≡ 1 by Euler's theorem
	qs, _ := Factor(k)
	for _, q := range qs {
		for k%q == 0 && PowMod(a, k/q, n) == 1 {
			k /= q // a^(k/q) ≡ 1 too, so the order divides k/q
		}
	}
	return k, true
	// endregion
}

// PrimitiveRoot returns the least primitive root modulo the prime p.
func PrimitiveRoot(p uint64) uint64 {
	if p == 2 {
		return 1
	}
	// region primroot
	qs, _ := Factor(p - 1)
	for g := uint64(2); ; g++ {
		ok := true
		for _, q := range qs {
			if PowMod(g, (p-1)/q, p) == 1 {
				ok = false // the order of g divides (p-1)/q
				break
			}
		}
		if ok {
			return g
		}
	}
	// endregion
}

func gcd(a, b uint64) uint64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Carmichael returns λ_C(n), the largest order of a unit modulo n >= 1:
// the lcm of λ_C(p^e) over the prime powers p^e of n, where λ_C(p^e) is
// φ(p^e), except that λ_C(2^e) = 2^(e-2) for e >= 3.
func Carmichael(n uint64) uint64 {
	ps, es := Factor(n)
	l := uint64(1)
	for i, p := range ps {
		pe := uint64(1) // p^(e-1)
		for j := 1; j < es[i]; j++ {
			pe *= p
		}
		t := pe * (p - 1)
		if p == 2 && es[i] >= 3 {
			t = pe / 2
		}
		l = l / gcd(l, t) * t
	}
	return l
}

// DLog returns the least x >= 0 with g^x ≡ h (mod n), and true, by the
// baby-step giant-step method. N must be a multiple of the order of g, such
// as φ(n); g must be a unit modulo n, and n must be less than 2^63. DLog
// returns false when h is not a power of g.
func DLog(g, h, n, N uint64) (uint64, bool) {
	// region bsgs
	m := uint64(math.Sqrt(float64(N))) + 1
	baby := make(map[uint64]uint64, m) // g^j -> the least such j
	x := uint64(1)
	for j := uint64(0); j < m; j++ {
		if _, seen := baby[x]; !seen {
			baby[x] = j
		}
		x = MulMod(x, g, n)
	}
	step, _ := Inverse(PowMod(g, m, n), n) // a giant step multiplies by g^(-m)
	y := h % n
	for i := uint64(0); i < m; i++ {
		if j, ok := baby[y]; ok {
			return i*m + j, true // h ≡ g^(im + j)
		}
		y = MulMod(y, step, n)
	}
	return 0, false
	// endregion
}
