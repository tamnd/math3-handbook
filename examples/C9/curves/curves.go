// Package curves holds the programs of C9 Chapter 7: the running curves over
// F_1019, Edwards and Montgomery forms with the ladder on one coordinate, the
// invalid curve attack, the lift attack on an anomalous curve, the Weil
// pairing with the MOV transfer and the exchange of Joux, and a walk in a
// supersingular isogeny graph. All numbers are toy numbers, and nothing here
// is constant time. For real data use the packages crypto/ecdh, crypto/ecdsa
// and crypto/ed25519 of the Go standard library.
package curves

// Mod is x mod m in [0, m).
func Mod(x, m int64) int64 {
	x %= m
	if x < 0 {
		x += m
	}
	return x
}

// Inv is the inverse of x modulo m, or 0 if x is not invertible.
func Inv(x, m int64) int64 {
	a, b := Mod(x, m), m
	s, t := int64(1), int64(0)
	for b != 0 {
		q := a / b
		a, b = b, a-q*b
		s, t = t, s-q*t
	}
	if a != 1 {
		return 0
	}
	return Mod(s, m)
}

// Pow is x^e mod m for e >= 0.
func Pow(x, e, m int64) int64 {
	r, x := int64(1)%m, Mod(x, m)
	for e > 0 {
		if e&1 == 1 {
			r = r * x % m
		}
		x = x * x % m
		e >>= 1
	}
	return r
}

// Legendre is the Legendre symbol (a/p) for an odd prime p.
func Legendre(a, p int64) int64 {
	a = Mod(a, p)
	if a == 0 {
		return 0
	}
	if Pow(a, (p-1)/2, p) == 1 {
		return 1
	}
	return -1
}

// Sqrt is a square root of a modulo a prime p = 3 mod 4, and ok = false if a
// is not a square.
func Sqrt(a, p int64) (r int64, ok bool) {
	a = Mod(a, p)
	r = Pow(a, (p+1)/4, p)
	return r, r*r%p == a
}

// IsPrime tests n by trial division.
func IsPrime(n int64) bool {
	if n < 2 {
		return false
	}
	for i := int64(2); i*i <= n; i++ {
		if n%i == 0 {
			return false
		}
	}
	return true
}

// OrderMod is the multiplicative order of a modulo n, for gcd(a, n) = 1.
func OrderMod(a, n int64) int64 {
	k, x := int64(1), Mod(a, n)
	for x != 1 {
		x = x * Mod(a, n) % n
		k++
	}
	return k
}
