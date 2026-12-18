// Package profinite computes with the finite quotients of the infinite
// Galois groups of Chapter 12 of A5. An element of the profinite integers
// is a compatible family (a_n), one residue modulo n for each n, and the
// package checks the compatibility, finds the powers of the Frobenius that
// agree with a family on finitely many levels, counts the irreducible
// polynomials over F_p, finds the order of the Frobenius modulo an
// irreducible polynomial, and computes orders in (Z/p^k)^x.
package profinite

// Gcd returns the greatest common divisor of a and b, for a, b >= 0.
func Gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Mod returns a modulo n in 0..n-1, also for a negative a.
func Mod(a, n int) int {
	r := a % n
	if r < 0 {
		r += n
	}
	return r
}

// region compat

// A Family gives one residue a(n) in 0..n-1 for each level n >= 1.
type Family func(n int) int

// Compatible reports whether a(n) = a(m) mod m for all m | n <= N, the
// condition for the levels 1..N of a family to come from the inverse limit.
func Compatible(a Family, N int) bool {
	for n := 1; n <= N; n++ {
		for m := 1; m <= n; m++ {
			if n%m == 0 && Mod(a(n), m) != a(m) {
				return false
			}
		}
	}
	return true
}

// Power returns the family of the integer k, the residues k mod n. It is the
// family of the k-th power of the Frobenius in the Galois group of the
// algebraic closure of F_p.
func Power(k int) Family {
	return func(n int) int { return Mod(k, n) }
}

// TwoPart splits n = 2^e m with m odd, and returns 2^e and m.
func TwoPart(n int) (int, int) {
	t := 1
	for n%2 == 0 {
		n /= 2
		t *= 2
	}
	return t, n
}

// CRT returns the x in 0..m1*m2-1 with x = r1 mod m1 and x = r2 mod m2,
// for coprime m1 and m2.
func CRT(r1, m1, r2, m2 int) int {
	for x := Mod(r1, m1); x < m1*m2; x += m1 {
		if Mod(x, m2) == Mod(r2, m2) {
			return x
		}
	}
	panic("profinite: moduli not coprime")
}

// Odd is the family e with e(n) = 0 modulo the 2-part of n and e(n) = 1
// modulo the odd part. It is compatible, and it is not the family of any
// integer k: k would be divisible by every power of 2 and also 1 mod 3.
func Odd(n int) int {
	t, m := TwoPart(n)
	return CRT(0, t, 1, m)
}

// endregion

// region match

// Match returns the least k >= 0 with k = a(n) mod n for each n in levels,
// and the lcm L of the levels: the integers that agree with a on the levels
// are the k + jL. A power of the Frobenius agrees with a on any finite set
// of levels, and this is why the powers are dense.
func Match(a Family, levels []int) (int, int) {
	k, L := 0, 1
	for _, n := range levels {
		g := Gcd(L, n)
		l := L / g * n
		x := k
		for Mod(x, n) != a(n) {
			x += L
			if x >= l {
				panic("profinite: levels not compatible")
			}
		}
		k, L = x, l
	}
	return k, L
}

// endregion

// region count

// Mobius returns the Mobius function of n >= 1.
func Mobius(n int) int {
	mu := 1
	for l := 2; l*l <= n; l++ {
		if n%l == 0 {
			n /= l
			if n%l == 0 {
				return 0
			}
			mu = -mu
		}
	}
	if n > 1 {
		mu = -mu
	}
	return mu
}

func ipow(b, e int) int {
	r := 1
	for ; e > 0; e-- {
		r *= b
	}
	return r
}

// CountIrreducible returns the number of monic irreducible polynomials of
// degree n over F_p, (1/n) sum over d | n of mu(d) p^(n/d).
func CountIrreducible(p, n int) int {
	s := 0
	for d := 1; d <= n; d++ {
		if n%d == 0 {
			s += Mobius(d) * ipow(p, n/d)
		}
	}
	return s / n
}

// BruteIrreducible counts the monic irreducible polynomials of degree n over
// F_p by striking out every product of two monic polynomials of lower degree.
// A monic polynomial of degree d is coded as the integer p^d + sum c_i p^i.
func BruteIrreducible(p, n int) int {
	reducible := map[int]bool{}
	for d := 1; 2*d <= n; d++ {
		for f := ipow(p, d); f < 2*ipow(p, d) && f < ipow(p, d+1); f++ {
			for g := ipow(p, n-d); g < ipow(p, n-d+1); g++ {
				if g/ipow(p, n-d) != 1 {
					continue
				}
				reducible[code(mul(poly(f, p), poly(g, p), p), p)] = true
			}
		}
	}
	return ipow(p, n) - len(reducible)
}

// poly decodes an integer into its coefficients, the constant term first.
func poly(c, p int) []int {
	var f []int
	for ; c > 0; c /= p {
		f = append(f, c%p)
	}
	return f
}

func code(f []int, p int) int {
	c := 0
	for i := len(f) - 1; i >= 0; i-- {
		c = c*p + f[i]
	}
	return c
}

// endregion

// region frob

func mul(f, g []int, p int) []int {
	h := make([]int, len(f)+len(g)-1)
	for i, a := range f {
		for j, b := range g {
			h[i+j] = (h[i+j] + a*b) % p
		}
	}
	return h
}

// rem returns f modulo the monic polynomial m over F_p.
func rem(f, m []int, p int) []int {
	f = append([]int(nil), f...)
	n := len(m) - 1
	for i := len(f) - 1; i >= n; i-- {
		c := f[i]
		if c == 0 {
			continue
		}
		for j := 0; j <= n; j++ {
			f[i-n+j] = Mod(f[i-n+j]-c*m[j], p)
		}
	}
	if len(f) > n {
		f = f[:n]
	}
	for len(f) < n {
		f = append(f, 0)
	}
	return f
}

// powmod returns f^e modulo m over F_p.
func powmod(f []int, e int, m []int, p int) []int {
	r := rem([]int{1}, m, p)
	b := rem(f, m, p)
	for ; e > 0; e /= 2 {
		if e%2 == 1 {
			r = rem(mul(r, b, p), m, p)
		}
		b = rem(mul(b, b, p), m, p)
	}
	return r
}

// FrobOrder returns the least k >= 1 with x^(p^k) = x modulo the monic
// polynomial m over F_p, the order of the Frobenius on F_p[x]/(m). For an
// irreducible m of degree n it is n, the order of Gal(F_(p^n)/F_p).
func FrobOrder(m []int, p int) int {
	x := rem([]int{0, 1}, m, p)
	y := x
	for k := 1; ; k++ {
		y = powmod(y, p, m, p)
		if equal(y, x) {
			return k
		}
	}
}

func equal(f, g []int) bool {
	if len(f) != len(g) {
		return false
	}
	for i := range f {
		if f[i] != g[i] {
			return false
		}
	}
	return true
}

// endregion

// region units

// Order returns the multiplicative order of a modulo m, for gcd(a, m) = 1.
func Order(a, m int) int {
	x := Mod(a, m)
	for k := 1; ; k++ {
		if x == 1%m {
			return k
		}
		x = x * Mod(a, m) % m
	}
}

// Inverses returns the inverses of a modulo p, p^2, ..., p^k. They form a
// compatible family, the p-adic integer 1/a.
func Inverses(a, p, k int) []int {
	var out []int
	q := 1
	for j := 1; j <= k; j++ {
		q *= p
		for x := 1; x < q; x++ {
			if Mod(a*x, q) == 1 {
				out = append(out, x)
				break
			}
		}
	}
	return out
}

// endregion

// Sign returns the value at the square-free d > 1 of the sign vector eps:
// the product of eps[p] over the primes p | d. The automorphism with signs
// eps sends sqrt(d) to Sign(d, eps) sqrt(d).
func Sign(d int, eps map[int]int) int {
	s := 1
	for p := 2; p <= d; p++ {
		if d%p == 0 {
			s *= eps[p]
			d /= p
		}
	}
	return s
}
