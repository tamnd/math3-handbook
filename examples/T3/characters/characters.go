// Package characters has the programs of Chapter 4 of T3: the Dirichlet characters modulo q from indices, their
// conductors, Gauss sums and partial sums, the characters χ_D, the functions L(s, χ) from Hurwitz zeta functions, and
// the zeros on the critical line as changes of sign of a real function.
//
// A character is stored with exact integers: the value at n is e(k/m) with m = Exponent. So products, conductors and
// tests for a real or a principal character have no rounding.
package characters

import "math"

// Character is a Dirichlet character modulo Modulus. For n prime to the modulus, χ(n) = e(phase[n mod Modulus]/Exponent),
// and for the other n the phase is -1 and χ(n) = 0.
type Character struct {
	Modulus  int
	Exponent int
	Index    []int // the numbers j_i of alg:anch-character-table, or nil
	phase    []int
	roots    []complex128 // roots[k] = e(k/Exponent)
}

// E returns e(k/m) = exp(2πik/m).
func E(k, m int) complex128 {
	k %= m
	if k < 0 {
		k += m
	}
	switch { // exact values, so that small sums of characters are exact
	case k == 0:
		return 1
	case 2*k == m:
		return -1
	case 4*k == m:
		return complex(0, 1)
	case 4*k == 3*m:
		return complex(0, -1)
	}
	sin, cos := math.Sincos(2 * math.Pi * float64(k) / float64(m))
	return complex(cos, sin)
}

// GCD returns the greatest common divisor of a and b, which is >= 0.
func GCD(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return max(a, -a)
}

// PowMod returns a^k modulo m for k >= 0 and m < 2^31.
func PowMod(a, k, m int) int {
	r := 1 % m
	for a %= m; k > 0; k >>= 1 {
		if k&1 == 1 {
			r = r * a % m
		}
		a = a * a % m
	}
	return r
}

// PrimeFactors returns the distinct primes that divide n, in increasing order.
func PrimeFactors(n int) []int {
	var ps []int
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			ps = append(ps, p)
		}
		for n%p == 0 {
			n /= p
		}
	}
	if n > 1 {
		ps = append(ps, n)
	}
	return ps
}

// Phi returns Euler's function φ(n).
func Phi(n int) int {
	for _, p := range PrimeFactors(n) {
		n -= n / p
	}
	return n
}

// Omega returns the number of the distinct primes that divide n.
func Omega(n int) int { return len(PrimeFactors(n)) }

// PrimitiveRoot returns the least primitive root modulo P = p^k, for an odd prime p.
func PrimitiveRoot(P int) int {
	phi := Phi(P)
	qs := PrimeFactors(phi)
next:
	for g := 2; ; g++ {
		if GCD(g, P) > 1 {
			continue
		}
		for _, q := range qs {
			if PowMod(g, phi/q, P) == 1 {
				continue next
			}
		}
		return g
	}
}

// Axis gives one index: Order is the number of its values, and Ind[n mod P] is the index of n, or -1 if n has a common
// factor with the prime power P.
type Axis struct {
	P, Order int
	Ind      []int
}

// Axes returns the indices whose vector describes the units modulo q: one for each odd prime power, one for 4, and two
// for 2^k with k >= 3, where n = ±5^j.
func Axes(q int) []Axis {
	// region axes
	var axes []Axis
	add := func(P, order int, unit func(sign, j int) int, signs int) {
		a := Axis{P, order, make([]int, P)}
		for n := range a.Ind {
			a.Ind[n] = -1
		}
		b := Axis{P, 2, append([]int(nil), a.Ind...)}
		for s := 0; s < signs; s++ {
			for j := 0; j < order; j++ {
				a.Ind[unit(s, j)], b.Ind[unit(s, j)] = j, s
			}
		}
		if axes = append(axes, a); signs == 2 {
			axes = append(axes, b)
		}
	}
	for _, p := range PrimeFactors(q) {
		P := p
		for q/P%p == 0 {
			P *= p
		}
		if p > 2 || P <= 4 { // cyclic: powers of a primitive root, which is 1 for P = 2 and 3 for P = 4
			g := P - 1
			if p > 2 {
				g = PrimitiveRoot(P)
			}
			add(P, Phi(P), func(_, j int) int { return PowMod(g, j, P) }, 1)
		} else { // n = 5^j or n = -5^j
			add(P, P/4, func(s, j int) int { return (P + PowMod(5, j, P)*(1-2*s)) % P }, 2)
		}
	}
	return axes
	// endregion
}

// All returns the φ(q) characters modulo q. The first one is the principal character.
func All(q int) []*Character {
	// region all
	axes := Axes(q)
	m := 1
	for _, a := range axes {
		m = m / GCD(m, a.Order) * a.Order
	}
	roots := make([]complex128, m)
	for k := range roots {
		roots[k] = E(k, m)
	}
	var list []*Character
	for i := 0; i < Phi(q); i++ {
		c := &Character{Modulus: q, Exponent: m, Index: make([]int, len(axes)), phase: make([]int, q), roots: roots}
		for r, rest := 0, i; r < len(axes); r++ {
			c.Index[r], rest = rest%axes[r].Order, rest/axes[r].Order
		}
		for n := range c.phase {
			for r, a := range axes {
				if a.Ind[n%a.P] < 0 {
					c.phase[n] = -1
					break
				}
				c.phase[n] = (c.phase[n] + c.Index[r]*a.Ind[n%a.P]*(m/a.Order)) % m
			}
		}
		list = append(list, c)
	}
	return list
	// endregion
}

// Phase returns k with χ(n) = e(k/Exponent), or -1 if χ(n) = 0.
func (c *Character) Phase(n int) int {
	if n %= c.Modulus; n < 0 {
		n += c.Modulus
	}
	return c.phase[n]
}

// At returns χ(n) for every integer n.
func (c *Character) At(n int) complex128 {
	if k := c.Phase(n); k >= 0 {
		return c.roots[k]
	}
	return 0
}

// Conj returns the character with the conjugate values.
func (c *Character) Conj() *Character {
	d := &Character{Modulus: c.Modulus, Exponent: c.Exponent, phase: make([]int, c.Modulus), roots: c.roots}
	for n, k := range c.phase {
		if d.phase[n] = k; k > 0 {
			d.phase[n] = c.Exponent - k
		}
	}
	return d
}

// all reports whether f holds for the phases of all units n modulo the modulus.
func (c *Character) all(f func(n, k int) bool) bool {
	for n, k := range c.phase {
		if k >= 0 && !f(n, k) {
			return false
		}
	}
	return true
}

// Principal reports whether χ is the principal character.
func (c *Character) Principal() bool { return c.all(func(_, k int) bool { return k == 0 }) }

// Real reports whether all values of χ are real.
func (c *Character) Real() bool { return c.all(func(_, k int) bool { return 2*k%c.Exponent == 0 }) }

// Parity returns 0 if χ(-1) = 1 and 1 if χ(-1) = -1.
func (c *Character) Parity() int {
	if c.Phase(-1) == 0 {
		return 0
	}
	return 1
}

// Conductor returns the least divisor d of the modulus such that χ(n) = 1 for all units n ≡ 1 modulo d.
func (c *Character) Conductor() int {
	// region conductor
	for d := 1; ; d++ {
		if c.Modulus%d == 0 && c.all(func(n, k int) bool { return k == 0 || n%d != 1%d }) {
			return d
		}
	}
	// endregion
}

// Primitive reports whether the conductor is the modulus.
func (c *Character) Primitive() bool { return c.Conductor() == c.Modulus }

// Induce returns the character modulo q that χ induces, for a multiple q of the modulus.
func (c *Character) Induce(q int) *Character {
	d := &Character{Modulus: q, Exponent: c.Exponent, phase: make([]int, q), roots: c.roots}
	for n := range d.phase {
		if d.phase[n] = -1; GCD(n, q) == 1 {
			d.phase[n] = c.Phase(n)
		}
	}
	return d
}

// Inducing returns the primitive character that induces χ.
func (c *Character) Inducing() *Character {
	f := c.Conductor()
	d := &Character{Modulus: f, Exponent: c.Exponent, phase: make([]int, f), roots: c.roots}
	for n := range d.phase {
		d.phase[n] = -1
		if GCD(n, f) == 1 {
			m := n
			for GCD(m, c.Modulus) > 1 {
				m += f
			}
			d.phase[n] = c.Phase(m)
		}
	}
	return d
}

// PrimitiveCount returns the number of primitive characters modulo q by the product of prop:anch-primitive-count.
func PrimitiveCount(q int) int {
	n := 1
	for _, p := range PrimeFactors(q) {
		P := p
		for q/P%p == 0 {
			P *= p
		}
		if P == p {
			n *= p - 2
		} else {
			n *= P / (p * p) * (p - 1) * (p - 1)
		}
	}
	return n
}

// Jacobi returns the Jacobi symbol (a/n) for an odd n > 0.
func Jacobi(a, n int) int {
	a = (a%n + n) % n
	r := 1
	for a != 0 {
		for a%2 == 0 {
			if a /= 2; n%8 == 3 || n%8 == 5 {
				r = -r
			}
		}
		if a, n = n, a; a%4 == 3 && n%4 == 3 {
			r = -r
		}
		a %= n
	}
	if n > 1 {
		return 0
	}
	return r
}

// Fundamental reports whether D is a fundamental discriminant other than 1.
func Fundamental(D int) bool {
	squarefree := func(m int) bool {
		m = max(m, -m)
		for p := 2; p*p <= m; p++ {
			if m%(p*p) == 0 {
				return false
			}
		}
		return m > 0
	}
	switch r := (D%16 + 16) % 16; {
	case D == 1:
		return false
	case r%4 == 1:
		return squarefree(D)
	case r == 8 || r == 12:
		return squarefree(D / 4)
	}
	return false
}

// ChiD returns χ_D(n) for a fundamental discriminant D and n >= 1: a Jacobi symbol for the odd part of n, and a rule at
// the prime 2.
func ChiD(D, n int) int {
	// region chid
	r := 1
	for n%2 == 0 {
		switch n /= 2; (D%8 + 8) % 8 {
		case 1:
		case 5:
			r = -r
		default: // D is even
			return 0
		}
	}
	return r * Jacobi(D, n)
	// endregion
}

// Quadratic returns χ_D as a character modulo |D|.
func Quadratic(D int) *Character {
	q := max(D, -D)
	c := &Character{Modulus: q, Exponent: 2, phase: make([]int, q), roots: []complex128{1, -1}}
	for n := range c.phase {
		c.phase[n] = []int{1, -1, 0}[ChiD(D, n+q)+1]
	}
	return c
}

// GaussSum returns the sum of χ(n)e(an/q) over n modulo q. For a = 1 it is g(χ).
func GaussSum(c *Character, a int) complex128 {
	var g complex128
	for n := 0; n < c.Modulus; n++ {
		g += c.At(n) * E(a%c.Modulus*n, c.Modulus)
	}
	return g
}

// QuadraticGauss returns the sum of e(n²/N) for 0 <= n < N.
func QuadraticGauss(N int) complex128 {
	var g complex128
	for n := 0; n < N; n++ {
		g += E(n*n, N)
	}
	return g
}

// MaxPartialSum returns the largest |Σ_{M<n<=M+N} χ(n)| over M and N, and the largest one with M = 0.
func MaxPartialSum(c *Character) (interval, initial float64) {
	s := make([]complex128, c.Modulus)
	for n := 1; n < c.Modulus; n++ {
		s[n] = s[n-1] + c.At(n)
	}
	abs := func(z complex128) float64 { return math.Hypot(real(z), imag(z)) }
	for i, z := range s {
		initial = max(initial, abs(z))
		for _, w := range s[:i] {
			interval = max(interval, abs(z-w))
		}
	}
	return interval, initial
}

// Legendre returns the table of the Legendre symbols (n/p), 0 <= n < p, for an odd prime p.
func Legendre(p int) []int8 {
	t := make([]int8, p)
	for n := range t {
		t[n] = -1
	}
	for x, y := 0, 0; 2*x < p; x++ {
		t[y] = 1
		if y += 2*x + 1; y >= p { // (x+1)² = x² + 2x + 1 < 2p
			y -= p
		}
	}
	t[0] = 0
	return t
}

// LegendreMax returns the largest |Σ_{n<=N} (n/p)| for an odd prime p. The sums up to p/2 are enough, since
// the sums up to N and up to p - 1 - N have the same absolute value.
func LegendreMax(p int) int {
	s, m := 0, 0
	for _, v := range Legendre(p)[:p/2+1] {
		s += int(v)
		m = max(m, s, -s)
	}
	return m
}

// PolyaVinogradov returns the bound of thm:anch-polya-vinogradov for a primitive character modulo q.
func PolyaVinogradov(q int) float64 { return math.Sqrt(float64(q)) * math.Log(float64(q)) }

