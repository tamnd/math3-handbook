// Package hermite computes the integers of the transcendence proofs for e and
// pi, and the fractions of Beukers for zeta(2), for Chapter 3 of T8.
package hermite

import (
	"math"
	"math/big"
)

// region values

// DerivativeSum returns F(k) = f(k) + f'(k) + ... for the coefficients c of f.
func DerivativeSum(c []*big.Int, k int64) *big.Int {
	c, x := append([]*big.Int(nil), c...), big.NewInt(k)
	sum, fact := new(big.Int), big.NewInt(1)
	for i := range c {
		for j := len(c) - 2; j >= i; j-- {
			c[j] = new(big.Int).Add(c[j], new(big.Int).Mul(x, c[j+1]))
		}
		sum.Add(sum, new(big.Int).Mul(fact, c[i])) // c[i] belongs to x^i in f(x+k)
		fact.Mul(fact, big.NewInt(int64(i+1)))
	}
	return sum
}

// endregion

// timesLinear returns the coefficients of (x - k) times the polynomial c.
func timesLinear(c []*big.Int, k int64) []*big.Int {
	out := make([]*big.Int, len(c)+1)
	for i := range out {
		out[i] = new(big.Int)
	}
	for i, a := range c {
		out[i+1].Add(out[i+1], a)
		out[i].Sub(out[i], new(big.Int).Mul(big.NewInt(k), a))
	}
	return out
}

// Fractions returns Q, P_1, ..., P_m for zeros of order s at 1, ..., m and of
// order s-1 at 0.
func Fractions(m, s int64) []*big.Int {
	f := []*big.Int{big.NewInt(1)}
	for range s - 1 {
		f = timesLinear(f, 0)
	}
	for k := int64(1); k <= m; k++ {
		for range s {
			f = timesLinear(f, k)
		}
	}
	fact := new(big.Int).MulRange(1, s-1)
	var out []*big.Int
	for k := int64(0); k <= m; k++ {
		v, r := new(big.Int).QuoRem(DerivativeSum(f, k), fact, new(big.Int))
		if r.Sign() != 0 {
			panic("(s-1)! does not divide F(k)")
		}
		out = append(out, v)
	}
	return out
}

// Bound returns the bound for |N| in the proof for e, for the relation with the
// coefficients a and the prime p.
func Bound(a []int64, p int64) float64 {
	m, sum := float64(len(a)-1), 0.0
	for k, c := range a {
		sum += math.Abs(float64(c)) * float64(k) * math.Exp(float64(k))
	}
	lg, _ := math.Lgamma(float64(p))
	return sum * math.Exp(((m+1)*float64(p)-1)*math.Log(m)-lg)
}

// LeastPrime returns the least prime p > m, p > |a[0]| with Bound(a, p) < 1.
// The coefficient a[0] must not be 0.
func LeastPrime(a []int64) int64 {
	for p := int64(2); ; p++ {
		if p >= int64(len(a)) && p > max(a[0], -a[0]) &&
			big.NewInt(p).ProbablyPrime(0) && Bound(a, p) < 1 {
			return p
		}
	}
}
