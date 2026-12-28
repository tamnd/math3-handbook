// Package cartier computes the Hasse coefficients of cubic curves, sums of
// Witt vectors of length two, and the Cartier map on polynomial forms.
package cartier

import "math/big"

// This file serves G14, Chapter 11, "Characteristic p and the degeneration of the spectral sequence".

// region hasse

// Hasse returns the coefficient of x^(p-1) in f^((p-1)/2) modulo the odd
// prime p. The number f[i] is the coefficient of x^i.
func Hasse(f []int, p int) int {
	power := []int{1}
	for range (p - 1) / 2 {
		next := make([]int, len(power)+len(f)-1)
		for i, a := range power {
			for j, b := range f {
				next[i+j] = (next[i+j] + a*b) % p
			}
		}
		power = next
	}
	if len(power) < p {
		return 0
	}
	return (power[p-1]%p + p) % p
}

// endregion

// Points counts the points of y^2 = f(x) over the field with p elements,
// with one point at infinity, for a polynomial f of degree 3.
func Points(f []int, p int) int {
	roots := make([]int, p)
	for y := range p {
		roots[y*y%p]++
	}
	n := 1
	for x := range p {
		v := 0
		for i := len(f) - 1; i >= 0; i-- {
			v = ((v*x+f[i])%p + p) % p
		}
		n += roots[v]
	}
	return n
}

// Witt is a Witt vector of length two over the field with p elements.
type Witt struct{ A, B int }

// correction is the sum of (1/p) binom(p, i) a^i c^(p-i) for 0 < i < p.
func correction(a, c, p int) int {
	sum := new(big.Int)
	for i := 1; i < p; i++ {
		t := new(big.Int).Binomial(int64(p), int64(i))
		t.Div(t, big.NewInt(int64(p)))
		t.Mul(t, new(big.Int).Exp(big.NewInt(int64(a)), big.NewInt(int64(i)), nil))
		t.Mul(t, new(big.Int).Exp(big.NewInt(int64(c)), big.NewInt(int64(p-i)), nil))
		sum.Add(sum, t)
	}
	return int(sum.Mod(sum, big.NewInt(int64(p))).Int64())
}

// Add returns the sum of two Witt vectors with entries from 0 to p-1.
func Add(x, y Witt, p int) Witt {
	return Witt{(x.A + y.A) % p, (x.B + y.B + p - correction(x.A, y.A, p)) % p}
}

// Mul returns the product. In the field with p elements a^p = a.
func Mul(x, y Witt, p int) Witt {
	return Witt{x.A * y.A % p, (x.A*y.B + y.A*x.B) % p}
}

// Cartier returns the polynomial g with C(f dz) = g dz' for a polynomial f
// with coefficients in the field with p elements.
func Cartier(f []int, p int) []int {
	var g []int
	for i := p - 1; i < len(f); i += p {
		g = append(g, (f[i]%p+p)%p)
	}
	return g
}
