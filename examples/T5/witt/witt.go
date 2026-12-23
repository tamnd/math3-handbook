// Package witt computes the polynomials of the sum and of the product of Witt
// vectors, and it computes with truncated Witt vectors over a finite field.
package witt

import (
	"fmt"
	"math/big"
)

// Size is the largest number of components for the polynomials.
const Size = 6

// Mono holds the exponents of X_0, ..., X_5 and then of Y_0, ..., Y_5.
type Mono [2 * Size]uint16

// Poly is a polynomial with integer coefficients. It has no zero coefficients.
type Poly map[Mono]*big.Int

// variable is the variable with the index i among all 2*Size variables.
func variable(i int) Poly {
	var m Mono
	m[i] = 1
	return Poly{m: big.NewInt(1)}
}

// X and Y are the variables.
func X(i int) Poly { return variable(i) }
func Y(i int) Poly { return variable(Size + i) }

// AddTo adds c*g to f.
func (f Poly) AddTo(g Poly, c *big.Int) {
	for m, b := range g {
		f.add(m, new(big.Int).Mul(c, b))
	}
}

func (f Poly) add(m Mono, b *big.Int) {
	if a, ok := f[m]; ok {
		b.Add(b, a)
	}
	if b.Sign() == 0 {
		delete(f, m)
	} else {
		f[m] = b
	}
}

// Mul is the product of two polynomials.
func (f Poly) Mul(g Poly) Poly {
	r := Poly{}
	t := new(big.Int)
	for m, a := range f {
		for n, b := range g {
			for i := range n {
				n[i] += m[i]
			}
			if c, ok := r[n]; ok {
				c.Add(c, t.Mul(a, b))
			} else {
				r[n] = new(big.Int).Mul(a, b)
			}
		}
	}
	for m, a := range r {
		if a.Sign() == 0 {
			delete(r, m)
		}
	}
	return r
}

// Pow is f^e.
func (f Poly) Pow(e int) Poly {
	r := Poly{Mono{}: big.NewInt(1)}
	for ; e > 0; e /= 2 {
		if e%2 == 1 {
			r = r.Mul(f)
		}
		if e > 1 {
			f = f.Mul(f)
		}
	}
	return r
}

func pow(p, n int) int {
	r := 1
	for ; n > 0; n-- {
		r *= p
	}
	return r
}

// Ghost is w_n(f_0, ..., f_n), the sum of p^i * f_i^(p^(n-i)).
func Ghost(p, n int, f []Poly) Poly {
	w := Poly{}
	for i := 0; i <= n && i < len(f); i++ {
		w.AddTo(f[i].Pow(pow(p, n-i)), big.NewInt(int64(pow(p, i))))
	}
	return w
}

// region polynomials

// Structure returns f_0, ..., f_(size-1) with w_n(f) = phi(w_n(X), w_n(Y)).
func Structure(p, size int, phi func(x, y Poly) Poly) ([]Poly, error) {
	var x, y, f []Poly
	for n := 0; n < size; n++ {
		x, y = append(x, X(n)), append(y, Y(n))
		r := phi(Ghost(p, n, x), Ghost(p, n, y))
		r.AddTo(Ghost(p, n, f), big.NewInt(-1)) // f has only n entries here
		q := big.NewInt(int64(pow(p, n)))
		for m, a := range r {
			b, rest := new(big.Int).QuoRem(a, q, new(big.Int))
			if rest.Sign() != 0 {
				return nil, fmt.Errorf("witt: %v is not divisible by %v", a, q)
			}
			r[m] = b
		}
		f = append(f, r)
	}
	return f, nil
}

// endregion

// Sum, Product and Negative are the three polynomials phi of the ring.
func Sum(x, y Poly) Poly {
	r := Poly{}
	r.AddTo(x, big.NewInt(1))
	r.AddTo(y, big.NewInt(1))
	return r
}

func Product(x, y Poly) Poly { return x.Mul(y) }

func Negative(x, _ Poly) Poly {
	r := Poly{}
	r.AddTo(x, big.NewInt(-1))
	return r
}

// Ring is the ring W_N(k) for the field k with P^F elements. The polynomial A
// of degree F is monic and irreducible modulo P; its entries are the
// coefficients from the constant one up, without the leading 1. An element of
// the ring O = (Z/P^N)[z]/(A) is a slice of F coefficients.
type Ring struct {
	P, N, F, M int // M = P^N
	A          []int
}

// Vec is a Witt vector: N elements of k, each with F coefficients modulo P.
type Vec [][]int

// New makes the ring.
func New(p, n int, a ...int) *Ring {
	return &Ring{P: p, N: n, F: len(a), M: pow(p, n), A: a}
}

func (r *Ring) mod(c, m int) int { return ((c % m) + m) % m }

// mul multiplies two elements of O modulo m, where m divides M.
func (r *Ring) mul(x, y []int, m int) []int {
	z := make([]int, 2*r.F-1)
	for i, a := range x {
		for j, b := range y {
			z[i+j] = r.mod(z[i+j]+a*b, m)
		}
	}
	for d := 2*r.F - 2; d >= r.F; d-- {
		for i, a := range r.A {
			z[d-r.F+i] = r.mod(z[d-r.F+i]-z[d]*a, m)
		}
	}
	return z[:r.F]
}

func (r *Ring) power(x []int, e, m int) []int {
	z := make([]int, r.F)
	z[0] = 1 % m
	for ; e > 0; e /= 2 {
		if e%2 == 1 {
			z = r.mul(z, x, m)
		}
		x = r.mul(x, x, m)
	}
	return z
}

// Teichmuller is the representative [a] in O of a in k.
func (r *Ring) Teichmuller(a []int) []int {
	x := r.power(a, 1, r.M)
	for i := 1; i < r.N; i++ {
		x = r.power(x, pow(r.P, r.F), r.M)
	}
	return x
}

// frob applies the i-th power of Frobenius to a in k. The exponent i may be
// negative, since the F-th power of Frobenius is the identity on k.
func (r *Ring) frob(a []int, i int) []int {
	return r.power(a, pow(r.P, r.mod(i, r.F)), r.P)
}

// region add

// Value is the element of O with the components x: the sum of the terms
// p^i * [x_i^(1/p^i)].
func (r *Ring) Value(x Vec) []int {
	s := make([]int, r.F)
	for i := r.N - 1; i >= 0; i-- {
		for j, c := range r.Teichmuller(r.frob(x[i], -i)) {
			s[j] = r.mod(r.P*s[j]+c, r.M)
		}
	}
	return s
}

// Components is the inverse of Value: it splits off one digit at a time.
func (r *Ring) Components(s []int) Vec {
	x := make(Vec, r.N)
	s = append([]int(nil), s...)
	for i := range x {
		a := make([]int, r.F)
		for j := range a {
			a[j] = s[j] % r.P
		}
		x[i] = r.frob(a, i)
		for j, c := range r.Teichmuller(a) {
			s[j] = r.mod(s[j]-c, r.M) / r.P
		}
	}
	return x
}

// endregion

// Add is the sum of two Witt vectors.
func (r *Ring) Add(x, y Vec) Vec {
	s, t := r.Value(x), r.Value(y)
	for j := range s {
		s[j] = r.mod(s[j]+t[j], r.M)
	}
	return r.Components(s)
}

// Mul is the product of two Witt vectors.
func (r *Ring) Mul(x, y Vec) Vec {
	return r.Components(r.mul(r.Value(x), r.Value(y), r.M))
}

// Frobenius raises each component to the P-th power.
func (r *Ring) Frobenius(x Vec) Vec {
	y := make(Vec, r.N)
	for i := range x {
		y[i] = r.frob(x[i], 1)
	}
	return y
}

// Verschiebung moves the components one place to the right.
func (r *Ring) Verschiebung(x Vec) Vec {
	return append(Vec{make([]int, r.F)}, x[:r.N-1]...)
}

// Reduce returns a shorter polynomial with the same values on k: coefficients
// modulo P, and exponents by the rule a^q = a, where q = P^F.
func (r *Ring) Reduce(f Poly) Poly {
	g, bp, q := Poly{}, big.NewInt(int64(r.P)), uint16(pow(r.P, r.F))
	for m, c := range f {
		for i, e := range m {
			if e > 0 {
				m[i] = (e-1)%(q-1) + 1
			}
		}
		g.add(m, new(big.Int).Mod(c, bp))
	}
	for m, c := range g {
		if c.Mod(c, bp).Sign() == 0 {
			delete(g, m)
		}
	}
	return g
}

// Eval puts the components of x and y into a reduced polynomial.
func (r *Ring) Eval(f Poly, x, y Vec) []int {
	s := make([]int, r.F)
	for m, c := range f {
		t := make([]int, r.F)
		t[0] = int(c.Int64())
		for i := 0; i < r.N; i++ {
			if m[i] > 0 {
				t = r.mul(t, r.power(x[i], int(m[i]), r.P), r.P)
			}
			if m[Size+i] > 0 {
				t = r.mul(t, r.power(y[i], int(m[Size+i]), r.P), r.P)
			}
		}
		for j := range s {
			s[j] = (s[j] + t[j]) % r.P
		}
	}
	return s
}
