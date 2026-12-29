// Package walsh has the programs of D9 Chapter 1. It computes the Fourier coefficients of a function on the cube
// {-1,1}^n with the fast transform, the weights of the levels and the coefficients of restrictions. It also builds the
// functions of the catalogue of Section 1.6, and it gives the coefficients of majority by their formula, as exact
// fractions.
package walsh

import (
	"math/big"
	"math/bits"
)

// A point x of {-1,1}^n is a number from 0 to 2^n - 1: bit j of the number is 1 when x_{j+1} = -1. A set S of
// coordinates is also a number: bit j is 1 when j+1 is in S. So the bit 1 stands for -1, as in the dictionary of
// Section 1.2, and chi_S(x) is -1 to the power of the number of common bits of S and x.

// Chi returns chi_S(x) for the set s and the point x.
func Chi(s, x int) int64 {
	if bits.OnesCount(uint(s&x))%2 == 1 {
		return -1
	}
	return 1
}

// Values returns the 2^n values of f, in the order of the points.
func Values(n int, f func(x int) int64) []int64 {
	v := make([]int64, 1<<n)
	for x := range v {
		v[x] = f(x)
	}
	return v
}

// Transform replaces the values of f by the numbers 2^n hat f(S), in the order of the sets. The length of v must be
// a power of 2. Round j adds and subtracts the pairs of entries whose indices differ in bit j - 1 only, so the n rounds
// make n 2^n additions and subtractions.
func Transform(v []int64) {
	// region transform
	for h := 1; h < len(v); h *= 2 {
		for i := 0; i < len(v); i += 2 * h {
			for j := i; j < i+h; j++ {
				a, b := v[j], v[j+h]
				v[j], v[j+h] = a+b, a-b
			}
		}
	}
	// endregion
}

// Coefficients returns the Fourier coefficients hat f(S) of the function with the values v, as exact fractions.
func Coefficients(v []int64) []*big.Rat {
	w := append([]int64(nil), v...)
	Transform(w)
	c := make([]*big.Rat, len(w))
	for s, a := range w {
		c[s] = big.NewRat(a, int64(len(w)))
	}
	return c
}

// Weights returns W^0[f], ..., W^n[f] from the coefficients of f.
func Weights(c []*big.Rat) []*big.Rat {
	n := bits.Len(uint(len(c))) - 1
	w := make([]*big.Rat, n+1)
	for k := range w {
		w[k] = new(big.Rat)
	}
	for s, a := range c {
		k := bits.OnesCount(uint(s))
		w[k].Add(w[k], new(big.Rat).Mul(a, a))
	}
	return w
}

// Restrict returns the values of the restriction f_z. The coordinates in the set fixed keep the values of the point
// z, and the free coordinates, in their order, give the points of the smaller cube.
func Restrict(v []int64, fixed, z int) []int64 {
	var free []int
	for j := 0; 1<<j < len(v); j++ {
		if fixed&(1<<j) == 0 {
			free = append(free, j)
		}
	}
	// region restriction
	r := make([]int64, 1<<len(free))
	for y := range r {
		x := z & fixed
		for i, j := range free {
			if y&(1<<i) != 0 {
				x |= 1 << j
			}
		}
		r[y] = v[x]
	}
	// endregion
	return r
}

// Majority returns the majority of n bits as a function of the points, with n odd.
func Majority(n int) func(x int) int64 {
	return func(x int) int64 {
		if 2*bits.OnesCount(uint(x)) > n {
			return -1
		}
		return 1
	}
}

// And returns the function that is -1 (true) only at the point where all n bits are -1.
func And(n int) func(x int) int64 {
	return func(x int) int64 {
		if x == 1<<n-1 {
			return -1
		}
		return 1
	}
}

// Parity returns chi_[n], the product of all n bits.
func Parity(n int) func(x int) int64 {
	return func(x int) int64 { return Chi(1<<n-1, x) }
}

// InnerProduct returns the inner product mod 2 on 2k bits, in signs: the product over i of the AND of the bits i and
// k + i.
func InnerProduct(k int) func(x int) int64 {
	return func(x int) int64 {
		return Chi(x&(x>>k)&(1<<k-1), 1<<k-1)
	}
}

// Address returns the address function on k + 2^k bits. The first k bits name one of the last 2^k bits, and the
// value is that bit.
func Address(k int) func(x int) int64 {
	return func(x int) int64 {
		a := x & (1<<k - 1)
		if x&(1<<(k+a)) != 0 {
			return -1
		}
		return 1
	}
}

// MajorityCoefficient returns hat Maj_n(S) for a set S of size k, with n odd, by the formula of Section 1.6.
func MajorityCoefficient(n, k int) *big.Rat {
	if k%2 == 0 {
		return new(big.Rat)
	}
	// region majority
	m, j := (n-1)/2, (k-1)/2
	c := new(big.Rat).SetFrac(binom(m, j), binom(n-1, k-1))
	c.Mul(c, new(big.Rat).SetFrac(binom(n-1, m), new(big.Int).Lsh(big.NewInt(1), uint(n-1))))
	if j%2 == 1 {
		c.Neg(c)
	}
	// endregion
	return c
}

func binom(n, k int) *big.Int {
	return new(big.Int).Binomial(int64(n), int64(k))
}

// Support returns the number of points where f is not 0 and the number of sets where hat f is not 0.
func Support(v []int64) (points, sets int) {
	w := append([]int64(nil), v...)
	Transform(w)
	for i := range v {
		if v[i] != 0 {
			points++
		}
		if w[i] != 0 {
			sets++
		}
	}
	return points, sets
}
