// Package padic computes with p-adic numbers of stated precision, finds roots
// by Newton's method, and tests conics over Q at all places, for Chapter 11
// of T2.
package padic

import (
	"math"
	"math/big"
)

// Num is the p-adic number P^V (U + O(P^N)). The integer U lies in
// 0, ..., P^N - 1, and it is prime to P or 0. If U is 0, then N is 0, and the
// number is only known to be O(P^V).
type Num struct {
	P    int64
	V, N int
	U    *big.Int
}

func pow(p int64, n int) *big.Int {
	return new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(n)), nil)
}

// reduce returns p^v (u + O(p^n)) in the form of Num.
func reduce(p int64, v, n int, u *big.Int) Num {
	u.Mod(u, pow(p, n))
	if u.Sign() == 0 {
		return Num{p, v + n, 0, u}
	}
	k := val(u, p)
	return Num{p, v + k, n - k, u.Quo(u, pow(p, k))}
}

// New returns the rational number a/b in Q_p with n digits after its order.
func New(a, b, p int64, n int) Num {
	x, y := big.NewInt(a), big.NewInt(b)
	k, l := val(x, p), val(y, p)
	if a == 0 {
		return Num{p, n, 0, x}
	}
	x.Quo(x, pow(p, k))
	y.Quo(y, pow(p, l))
	return reduce(p, k-l, n, x.Mul(x, y.ModInverse(y, pow(p, n))))
}

// Digits returns the known digits of x, from the place V on.
func (x Num) Digits() []int64 {
	p, u := big.NewInt(x.P), new(big.Int).Set(x.U)
	d := make([]int64, x.N)
	for i := range d {
		r := new(big.Int)
		u.QuoRem(u, p, r)
		d[i] = r.Int64()
	}
	return d
}

// region arithmetic

// Add returns x + y with the digits that are certain.
func (x Num) Add(y Num) Num {
	v := min(x.V, y.V)
	n := min(x.V+x.N, y.V+y.N) - v
	s := new(big.Int).Mul(x.U, pow(x.P, x.V-v))
	t := new(big.Int).Mul(y.U, pow(y.P, y.V-v))
	return reduce(x.P, v, n, s.Add(s, t))
}

// Mul returns xy with the digits that are certain.
func (x Num) Mul(y Num) Num {
	u := new(big.Int).Mul(x.U, y.U)
	return reduce(x.P, x.V+y.V, min(x.N, y.N), u)
}

// endregion

// val returns the exponent of p in x, and a large number for x = 0.
func val(x *big.Int, p int64) int {
	if x.Sign() == 0 {
		return math.MaxInt32
	}
	k, q, r := 0, new(big.Int).Set(x), new(big.Int)
	for {
		q.QuoRem(q, big.NewInt(p), r)
		if r.Sign() != 0 {
			return k
		}
		k++
	}
}

// eval returns f(x), where f[i] is the coefficient of x^i.
func eval(f []int64, x *big.Int) *big.Int {
	y := new(big.Int)
	for i := len(f) - 1; i >= 0; i-- {
		y.Add(y.Mul(y, x), big.NewInt(f[i]))
	}
	return y
}

func derivative(f []int64) []int64 {
	var g []int64
	for i := 1; i < len(f); i++ {
		g = append(g, int64(i)*f[i])
	}
	return g
}

// region newton

// Root returns modulo p^n the root of f that belongs to a, by Newton's
// method. The hypothesis is |f(a)| < |f'(a)|^2, else ok is false.
func Root(f []int64, a, p int64, n int) (root *big.Int, ok bool) {
	x, g := big.NewInt(a), derivative(f)
	c := val(eval(g, x), p)
	if val(eval(f, x), p) <= 2*c {
		return nil, false
	}
	pc, q := pow(p, c), pow(p, n+c)
	for {
		y, d := eval(f, x), eval(g, x)
		if val(y, p) >= n+c { // the distance to the root is at most p^-n
			return x.Mod(x, pow(p, n)), true
		}
		y.Quo(y, pc)
		d.Quo(d, pc)
		y.Mul(y, d.ModInverse(d, q))
		x.Mod(x.Sub(x, y), q)
	}
}

// endregion

// oddPrimes returns the odd primes that divide n.
func oddPrimes(n int64) []int64 {
	var ps []int64
	n = max(n, -n)
	for n%2 == 0 {
		n /= 2
	}
	for p := int64(3); n > 1; p += 2 {
		if n%p == 0 {
			ps = append(ps, p)
		}
		for n%p == 0 {
			n /= p
		}
	}
	return ps
}

// isSquare tells whether n is a square modulo the odd prime p.
func isSquare(n, p int64) bool {
	return big.Jacobi(big.NewInt(n), big.NewInt(p)) >= 0
}

// region legendre

// Fails returns the places of Q where a x^2 + b y^2 + c z^2 = 0 has only the
// zero solution. The place 0 is the real field, and the place 2 is left out.
// The coefficients are nonzero, squarefree and pairwise coprime.
func Fails(a, b, c int64) []int64 {
	var bad []int64
	if (a > 0) == (b > 0) && (b > 0) == (c > 0) {
		bad = append(bad, 0)
	}
	for _, t := range [][2]int64{{a, -b * c}, {b, -c * a}, {c, -a * b}} {
		for _, p := range oddPrimes(t[0]) {
			if !isSquare(t[1], p) {
				bad = append(bad, p)
			}
		}
	}
	return bad
}

// endregion

// Normalize returns nonzero coefficients that are squarefree and pairwise
// coprime, and that give a conic with a rational point exactly when the conic
// of a, b, c has one. It follows the proof of the theorem on ternary forms.
func Normalize(a, b, c int64) (int64, int64, int64) {
	t := [3]int64{a, b, c}
	for p := int64(2); p <= max(t[0], -t[0], t[1], -t[1], t[2], -t[2]); p++ {
		for i := range t {
			for t[i]%(p*p) == 0 {
				t[i] /= p * p
			}
		}
		for i := range t {
			j, k := (i+1)%3, (i+2)%3
			if t[0]%p == 0 && t[1]%p == 0 && t[2]%p == 0 {
				t[0], t[1], t[2] = t[0]/p, t[1]/p, t[2]/p
			}
			if t[i]%p == 0 && t[j]%p == 0 {
				t[i], t[j], t[k] = t[i]/p, t[j]/p, t[k]*p
			}
		}
	}
	return t[0], t[1], t[2]
}
