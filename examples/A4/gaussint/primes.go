package gaussint

import "slices"

// isPrime64 tests a natural number for primality by trial division.
func isPrime64(n int64) bool {
	if n < 2 {
		return false
	}
	for d := int64(2); d*d <= n; d++ {
		if n%d == 0 {
			return false
		}
	}
	return true
}

// IsPrime reports whether z is a Gaussian prime. By the theorem on the
// Gaussian primes, z is prime exactly when N(z) is a prime of Z, or z is an
// associate of a prime p of Z with p = 3 mod 4.
func IsPrime(z Int) bool {
	n := z.Norm()
	if isPrime64(n) {
		return true
	}
	w := z.Normal()
	return w.Im == 0 && w.Re%4 == 3 && isPrime64(w.Re)
}

// powMod returns a^e modulo m.
func powMod(a, e, m int64) int64 {
	r, a := int64(1), a%m
	for e > 0 {
		if e&1 == 1 {
			r = r * a % m
		}
		a = a * a % m
		e >>= 1
	}
	return r
}

// SqrtMinusOne returns x with 0 < x < p and x^2 = -1 modulo p, for a prime
// p = 1 mod 4. For a quadratic nonresidue c, x = c^((p-1)/4) works, since
// c^((p-1)/2) = -1 by Euler's criterion. It panics when p is not 1 mod 4.
func SqrtMinusOne(p int64) int64 {
	if p%4 != 1 || !isPrime64(p) {
		panic("gaussint: SqrtMinusOne needs a prime p = 1 mod 4")
	}
	for c := int64(2); ; c++ {
		if powMod(c, (p-1)/2, p) == p-1 {
			return powMod(c, (p-1)/4, p)
		}
	}
}

// SplitPrime returns the Gaussian prime pi in normal form with N(pi) = p and
// Re > Im, for p = 2 (where it is 1 + i) or a prime p = 1 mod 4. The other
// prime factor of p is the normal form of the conjugate of pi.
func SplitPrime(p int64) Int {
	if p == 2 {
		return Int{1, 1}
	}
	// region split
	x := SqrtMinusOne(p)                     // p divides x^2 + 1 = (x + i)(x - i)
	pi := GCD(Int{p, 0}, Int{x, 1}).Normal() // a proper factor of p, of norm p
	// endregion
	if pi.Im > pi.Re {
		pi = pi.Conj().Normal()
	}
	return pi
}

// TwoSquares returns a > b >= 0 with a^2 + b^2 = p, for p = 2 (where it is
// 1, 1) or a prime p = 1 mod 4.
func TwoSquares(p int64) (a, b int64) {
	pi := SplitPrime(p)
	return pi.Re, pi.Im
}

// PrimesAbove returns the Gaussian primes in normal form that divide the
// prime p of Z: one prime when p = 2 or p = 3 mod 4, two when p = 1 mod 4.
func PrimesAbove(p int64) []Int {
	// region above
	switch {
	case p == 2:
		return []Int{{1, 1}} // 2 = -i (1 + i)^2: 2 ramifies
	case p%4 == 3:
		return []Int{{p, 0}} // p stays prime, and N(p) = p^2
	}
	pi := SplitPrime(p) // p = 1 mod 4 splits: p = pi times its conjugate
	return []Int{pi, pi.Conj().Normal()}
	// endregion
}

// Factor is a Gaussian prime P in normal form with its exponent E.
type Factor struct {
	P Int
	E int
}

// FactorInt factors z != 0 as u P1^E1 ... Pk^Ek with a unit u and distinct
// Gaussian primes Pj in normal form, sorted by norm and then by real part.
// It finds the primes of Z that divide N(z) by trial division, and for each
// one it finds the Gaussian primes above it.
func FactorInt(z Int) (u Int, fs []Factor) {
	if z.IsZero() {
		panic("gaussint: the zero element has no factorization")
	}
	n := z.Norm()
	for p := int64(2); p*p <= n || n > 1; p++ {
		if p*p > n {
			p = n // the rest of n is a prime
		}
		e := 0
		for n%p == 0 {
			n /= p
			e++
		}
		if e == 0 {
			continue
		}
		for _, pi := range PrimesAbove(p) {
			k := 0
			for q, ok := Quo(z, pi); ok; q, ok = Quo(z, pi) {
				z, k = q, k+1
			}
			if k > 0 {
				fs = append(fs, Factor{pi, k})
			}
		}
	}
	slices.SortFunc(fs, func(a, b Factor) int {
		if c := a.P.Norm() - b.P.Norm(); c != 0 {
			return sign(c)
		}
		return sign(a.P.Re - b.P.Re)
	})
	return z, fs // z is now a unit
}

func sign(x int64) int {
	switch {
	case x < 0:
		return -1
	case x > 0:
		return 1
	}
	return 0
}

// Product returns u P1^E1 ... Pk^Ek.
func Product(u Int, fs []Factor) Int {
	z := u
	for _, f := range fs {
		z = z.Mul(f.P.Pow(f.E))
	}
	return z
}

// Primes returns all Gaussian primes a + bi with N(a + bi) <= maxNorm, all
// four associates of each, sorted by norm, then by Re, then by Im.
func Primes(maxNorm int64) []Int {
	var out []Int
	for a := int64(1); a*a <= maxNorm; a++ { // the normal forms a + bi
		for b := int64(0); a*a+b*b <= maxNorm; b++ {
			if z := (Int{a, b}); IsPrime(z) {
				as := z.Associates()
				out = append(out, as[:]...)
			}
		}
	}
	slices.SortFunc(out, func(x, y Int) int {
		if c := x.Norm() - y.Norm(); c != 0 {
			return sign(c)
		}
		if c := x.Re - y.Re; c != 0 {
			return sign(c)
		}
		return sign(x.Im - y.Im)
	})
	return out
}
