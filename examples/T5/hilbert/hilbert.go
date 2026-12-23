// Package hilbert computes the Hilbert symbol over Q_p and over the real
// numbers, and the invariants, zeros and classes of diagonal quadratic forms.
//
// A place is a prime number p < 2^20, or Inf for the real numbers. The entries
// of a form are nonzero integers a[0], ..., a[n-1], and the form is the sum of
// the terms a[i] x_i^2.
package hilbert

import "math/big"

// Inf is the real place.
const Inf = 0

// split writes a = p^v u with an integer u that p does not divide.
func split(a, p int64) (v int, u int64) {
	for a%p == 0 {
		a /= p
		v++
	}
	return v, a
}

// legendre returns the quadratic symbol (u/p) for an odd prime p.
func legendre(u, p int64) int {
	u = (u%p + p) % p
	r := int64(1)
	for e := (p - 1) / 2; e > 0; e /= 2 {
		if e%2 == 1 {
			r = r * u % p
		}
		u = u * u % p
	}
	if r == 1 {
		return 1
	}
	return -1
}

// region symbol

// Symbol returns the Hilbert symbol (a, b) at the place p.
func Symbol(a, b, p int64) int {
	if p == Inf {
		if a < 0 && b < 0 {
			return -1
		}
		return 1
	}
	v, u := split(a, p)
	w, t := split(b, p)
	if p == 2 {
		e := func(u int64) int { return int(u&3) / 2 }       // 0 for 1, 5 and 1 for 3, 7
		o := func(u int64) int { return (int(u&7) + 1) / 4 } // even for 1, 7 and odd for 3, 5
		return sign(e(u)*e(t) + v*o(t) + w*o(u))
	}
	s := sign(v * w * int((p-1)/2))
	if w%2 == 1 {
		s *= legendre(u, p)
	}
	if v%2 == 1 {
		s *= legendre(t, p)
	}
	return s
}

// endregion

func sign(n int) int {
	if n%2 == 0 {
		return 1
	}
	return -1
}

// Class returns a small integer in the square class of a at the place p. Two
// numbers have the same class if and only if the results are equal.
func Class(a, p int64) int64 {
	if p == Inf {
		if a < 0 {
			return -1
		}
		return 1
	}
	v, u := split(a, p)
	c := int64(1)
	if p == 2 {
		c = u & 7
	} else if legendre(u, p) == -1 {
		for c = 2; legendre(c, p) == 1; c++ {
		}
	}
	if v%2 == 1 {
		c *= p
	}
	return c
}

// region isotropic

// Invariants returns the class of the discriminant and the Hasse invariant.
func Invariants(a []int64, p int64) (d int64, eps int) {
	d, eps = 1, 1
	for _, c := range a {
		eps *= Symbol(d, c, p)
		d = Class(d*Class(c, p), p)
	}
	return d, eps
}

// Isotropic says if the form has a zero over Q_p, for a prime p.
func Isotropic(a []int64, p int64) bool {
	d, eps := Invariants(a, p)
	switch len(a) {
	case 0, 1:
		return false
	case 2:
		return d == Class(-1, p)
	case 3:
		return eps == Symbol(-1, -d, p)
	case 4:
		return d != 1 || eps == Symbol(-1, -1, p)
	}
	return true
}

// endregion

// Equivalent says if two forms are equivalent over Q_p, for a prime p.
func Equivalent(a, b []int64, p int64) bool {
	d, e := Invariants(a, p)
	d1, e1 := Invariants(b, p)
	return len(a) == len(b) && d == d1 && e == e1
}

// region root

// Root returns x with x^2 = c mod p^n for a unit c, or nil if there is none.
func Root(c *big.Int, p int64, n int) *big.Int {
	q := big.NewInt(p)
	if p == 2 {
		if new(big.Int).And(c, big.NewInt(7)).Int64() != 1 {
			return nil
		}
		x := big.NewInt(1)
		for k := 3; k < n; k++ { // x^2 = c mod 2^k, and we find the next digit
			r := new(big.Int).Mul(x, x)
			if r.Sub(r, c).Bit(k) == 1 {
				x.SetBit(x, k-1, 1)
			}
		}
		return x
	}
	x := new(big.Int).ModSqrt(new(big.Int).Mod(c, q), q)
	if x == nil {
		return nil
	}
	m := new(big.Int).Exp(q, big.NewInt(int64(n)), nil)
	for k := 1; k < n; k *= 2 { // Newton's method for x^2 - c
		r := new(big.Int).Mul(x, x)
		r.Sub(r, c)
		r.Mul(r, new(big.Int).ModInverse(new(big.Int).Lsh(x, 1), m))
		x.Mod(x.Sub(x, r), m)
	}
	return x
}

// endregion

// Zero returns integers x_i, not all divisible by p, with Q(x) = 0 mod p^n.
// There is a zero of Q in Q_p that is close to x. If Q has no zero except 0,
// the result is nil. The place p is a prime number, and n is at least 3.
func Zero(a []int64, p int64, n int) []*big.Int {
	if !Isotropic(a, p) {
		return nil
	}
	// Remove the squares of p: then all entries have the valuation 0 or 1.
	b, k, top := make([]int64, len(a)), make([]int, len(a)), 0
	for i, c := range a {
		v, u := split(c, p)
		b[i], k[i] = u, v/2
		if v%2 == 1 {
			b[i] *= p
		}
		top = max(top, k[i])
	}
	var x []*big.Int
	if p == 2 {
		x = zeroTwo(b, n)
	} else {
		x = zeroOdd(b, p, n)
	}
	for i := range x {
		x[i].Mul(x[i], new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(top-k[i])), nil))
	}
	for q, r := big.NewInt(p), new(big.Int); ; { // make x primitive
		for i := range x {
			if r.Mod(x[i], q); r.Sign() != 0 {
				return x
			}
		}
		for i := range x {
			x[i].Quo(x[i], q)
		}
	}
}

// ratio returns -c/a modulo p^n for a number a that p does not divide.
func ratio(c *big.Int, a, p int64, n int) *big.Int {
	m := new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(n)), nil)
	r := new(big.Int).ModInverse(new(big.Int).Mod(big.NewInt(a), m), m)
	return r.Mod(r.Mul(r, new(big.Int).Neg(c)), m)
}

func zeros(n int) []*big.Int {
	x := make([]*big.Int, n)
	for i := range x {
		x[i] = new(big.Int)
	}
	return x
}

// zeroOdd finds a zero of one of the two reductions, and lifts it.
func zeroOdd(b []int64, p int64, n int) []*big.Int {
	x := zeros(len(b))
	for part := 0; part < 2; part++ {
		var ix []int
		c := map[int]int64{}
		for i, e := range b {
			if v, u := split(e, p); v == part {
				ix = append(ix, i)
				c[i] = u
			}
		}
		for s, i := range ix {
			for _, j := range ix[s+1:] {
				if r := Root(ratio(big.NewInt(c[j]), c[i], p, n), p, n); r != nil {
					x[i], x[j] = r, big.NewInt(1)
					return x
				}
			}
		}
		if len(ix) < 3 {
			continue
		}
		for y := int64(1); y < p; y++ { // a zero with three coordinates that are not 0
			s := new(big.Int).Mul(big.NewInt(c[ix[1]]), big.NewInt(y*y))
			t := ratio(s.Add(s, big.NewInt(c[ix[2]])), c[ix[0]], p, n)
			if new(big.Int).Mod(t, big.NewInt(p)).Sign() == 0 {
				continue
			}
			if r := Root(t, p, n); r != nil {
				x[ix[0]], x[ix[1]], x[ix[2]] = r, big.NewInt(y), big.NewInt(1)
				return x
			}
		}
	}
	return nil
}

// zeroTwo finds a zero modulo 32 with an odd coordinate, and lifts it.
func zeroTwo(b []int64, n int) []*big.Int {
	r := min(len(b), 5) // five variables are always enough
	y := make([]int64, r)
	for c := 1; c < 1<<(3*r); c++ {
		s, odd := int64(0), -1
		for i := range y {
			y[i] = int64(c >> (3 * i) & 7)
			s = (s + b[i]%32*y[i]*y[i]) % 32
			if y[i]%2 == 1 && (odd < 0 || b[i]%2 != 0) {
				odd = i
			}
		}
		if s != 0 || odd < 0 {
			continue
		}
		x := zeros(len(b))
		for i := range y {
			x[i].SetInt64(y[i])
		}
		// Solve b x^2 = -t for the odd coordinate, where t is the sum of the rest.
		t := new(big.Int)
		for i := range y {
			if i != odd {
				t.Add(t, big.NewInt(0).Mul(big.NewInt(b[i]), big.NewInt(y[i]*y[i])))
			}
		}
		u := b[odd]
		if u%2 == 0 {
			u /= 2
			t.Rsh(t, 1)
		}
		x[odd] = Root(ratio(t, u, 2, n+1), 2, n+1)
		return x
	}
	return nil
}
