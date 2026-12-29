// Package noise has the programs of D9 Chapter 4. It computes the noise stability and the noise sensitivity of a
// function on the cube {-1,1}^n exactly, from the Fourier weights and by a direct sum over correlated pairs. It
// counts the rational results of elections with three candidates over all profiles and by samples, and it gives the
// halfspaces, the tribes and the recursive majority of the chapter.
package noise

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/D9/walsh"
)

// A point x of {-1,1}^n is a number from 0 to 2^n - 1: bit j of the number is 1 when x_{j+1} = -1. A function is
// the slice of its 2^n values in the order of the points, as in the packages walsh and influence.

// Dim returns n for a table of 2^n values.
func Dim(v []int64) int {
	return bits.TrailingZeros(uint(len(v)))
}

// Weights returns W^0[f], ..., W^n[f].
func Weights(v []int64) []*big.Rat {
	return walsh.Weights(walsh.Coefficients(v))
}

// StabilityOfWeights returns sum_k rho^k W^k, the noise stability of a function with the weights w.
func StabilityOfWeights(w []*big.Rat, rho *big.Rat) *big.Rat {
	s := new(big.Rat)
	p := big.NewRat(1, 1) // rho^k
	for _, wk := range w {
		s.Add(s, new(big.Rat).Mul(p, wk))
		p = new(big.Rat).Mul(p, rho)
	}
	return s
}

// Stability returns Stab_rho[f] from the Fourier weights.
func Stability(v []int64, rho *big.Rat) *big.Rat {
	return StabilityOfWeights(Weights(v), rho)
}

// Sensitivity returns NS_delta[f] = (1 - Stab_{1-2 delta}[f]) / 2 for a Boolean f.
func Sensitivity(v []int64, delta *big.Rat) *big.Rat {
	rho := new(big.Rat).Sub(big.NewRat(1, 1), new(big.Rat).Mul(big.NewRat(2, 1), delta))
	s := new(big.Rat).Sub(big.NewRat(1, 1), Stability(v, rho))
	return s.Mul(s, big.NewRat(1, 2))
}

// StabilityByPairs returns E[f(x) f(y)] for a rho-correlated pair by the sum over all 4^n pairs of points. A pair
// whose points differ in d coordinates has the probability ((1 + rho)/4)^(n-d) ((1 - rho)/4)^d.
func StabilityByPairs(v []int64, rho *big.Rat) *big.Rat {
	n := Dim(v)
	same := new(big.Rat).Mul(new(big.Rat).Add(big.NewRat(1, 1), rho), big.NewRat(1, 4))
	diff := new(big.Rat).Mul(new(big.Rat).Sub(big.NewRat(1, 1), rho), big.NewRat(1, 4))
	pr := make([]*big.Rat, n+1)
	for d := range pr {
		pr[d] = new(big.Rat).Mul(ratPow(same, n-d), ratPow(diff, d))
	}
	count := make([]int64, n+1) // sum of f(x) f(y) over the pairs at distance d
	for x := range v {
		for y := range v {
			count[bits.OnesCount(uint(x^y))] += v[x] * v[y]
		}
	}
	s := new(big.Rat)
	for d, c := range count {
		s.Add(s, new(big.Rat).Mul(big.NewRat(c, 1), pr[d]))
	}
	return s
}

// NoiseAt returns T_rho f(x), the mean of f(y) over the copies y of x with the correlation rho.
func NoiseAt(v []int64, rho *big.Rat, x int) *big.Rat {
	n := Dim(v)
	keep := new(big.Rat).Mul(new(big.Rat).Add(big.NewRat(1, 1), rho), big.NewRat(1, 2))
	flip := new(big.Rat).Mul(new(big.Rat).Sub(big.NewRat(1, 1), rho), big.NewRat(1, 2))
	s := new(big.Rat)
	for y := range v {
		d := bits.OnesCount(uint(x ^ y))
		p := new(big.Rat).Mul(ratPow(keep, n-d), ratPow(flip, d))
		s.Add(s, p.Mul(p, big.NewRat(v[y], 1)))
	}
	return s
}

func ratPow(a *big.Rat, k int) *big.Rat {
	p := big.NewRat(1, 1)
	for range k {
		p = new(big.Rat).Mul(p, a)
	}
	return p
}

// Rankings lists the six triples (x_i, y_i, z_i) that are not all equal, as three bits: bit 0 for x_i, bit 1 for
// y_i and bit 2 for z_i, where the bit 1 stands for -1. The triples 0 and 7 are the two circles.
var Rankings = [6]int{1, 2, 3, 4, 5, 6}

// Rational counts the profiles of n voters, out of all 6^n, whose result (f(x), g(y), h(z)) is a ranking.
func Rational(f, g, h []int64) (rational, total int64) {
	n := Dim(f)
	digits := make([]int, n) // the ranking of each voter, as an index into Rankings
	for {
		x, y, z := 0, 0, 0
		for i, d := range digits {
			r := Rankings[d]
			x |= (r & 1) << i
			y |= (r >> 1 & 1) << i
			z |= (r >> 2 & 1) << i
		}
		a, b, c := f[x], g[y], h[z]
		if !(a == b && b == c) {
			rational++
		}
		total++
		i := 0
		for i < n && digits[i] == 5 {
			digits[i] = 0
			i++
		}
		if i == n {
			return rational, total
		}
		digits[i]++
	}
}

// Kalai returns 3/4 - (3/4) Stab_{-1/3}[f], the probability of a rational result when f decides all three pairs.
func Kalai(v []int64) *big.Rat {
	s := Stability(v, big.NewRat(-1, 3))
	s.Mul(s, big.NewRat(-3, 4))
	return s.Add(s, big.NewRat(3, 4))
}

// RationalSample draws the given number of profiles under impartial culture and returns the fraction with a
// rational result, when f decides all three pairs.
func RationalSample(f []int64, samples int, seed uint64) float64 {
	n := Dim(f)
	r := rand.New(rand.NewPCG(seed, 1))
	good := 0
	for range samples {
		x, y, z := 0, 0, 0
		for i := range n {
			k := Rankings[r.IntN(6)]
			x |= (k & 1) << i
			y |= (k >> 1 & 1) << i
			z |= (k >> 2 & 1) << i
		}
		if !(f[x] == f[y] && f[y] == f[z]) {
			good++
		}
	}
	return float64(good) / float64(samples)
}

// Unanimous reports whether f(-1, ..., -1) = -1 and f(1, ..., 1) = 1.
func Unanimous(f []int64) bool {
	return f[len(f)-1] == -1 && f[0] == 1
}

// Halfspace returns sgn(a0 + a_1 x_1 + ... + a_n x_n), with sgn 0 = 1.
func Halfspace(a0 int64, a []int64) func(x int) int64 {
	return func(x int) int64 {
		s := a0
		for i, ai := range a {
			if x>>i&1 == 1 {
				s -= ai
			} else {
				s += ai
			}
		}
		if s < 0 {
			return -1
		}
		return 1
	}
}

// Influences returns Inf_i[f] = Pr[f(x) != f(x with bit i changed)] for each i.
func Influences(v []int64) []*big.Rat {
	n := Dim(v)
	r := make([]*big.Rat, n)
	for i := range n {
		c := 0
		for x := range v {
			if v[x] != v[x^(1<<i)] {
				c++
			}
		}
		r[i] = big.NewRat(int64(c), int64(len(v)))
	}
	return r
}

// TribesS returns the number s_w of tribes of width w, the largest s with (1 - 2^-w)^s >= 1/2, in floating point.
// The package influence has an exact version for small w.
func TribesS(w int) int {
	q := 1 - math.Ldexp(1, -w)
	return int(math.Floor(math.Log(0.5) / math.Log(q)))
}

// TribesStability returns Stab_rho[Tribes_{w,s}] = 4A + 1 - 4P and Cov(f(x), f(y)) = 4A - 4P^2, with
// P = (1 - p)^s, A = (1 - 2p + q)^s, p = 2^-w and q = ((1 + rho)/4)^w.
func TribesStability(w, s int, rho float64) (stab, cov float64) {
	p := math.Ldexp(1, -w)
	q := math.Pow((1+rho)/4, float64(w))
	a := math.Pow(1-2*p+q, float64(s))
	pp := math.Pow(1-p, float64(s))
	return 4*a + 1 - 4*pp, 4*a - 4*pp*pp
}

// TribesStabilityExact is TribesStability in exact fractions.
func TribesStabilityExact(w, s int, rho *big.Rat) *big.Rat {
	p := big.NewRat(1, int64(1)<<w)
	q := ratPow(new(big.Rat).Mul(new(big.Rat).Add(big.NewRat(1, 1), rho), big.NewRat(1, 4)), w)
	a := new(big.Rat).Sub(big.NewRat(1, 1), new(big.Rat).Mul(big.NewRat(2, 1), p))
	a = ratPow(a.Add(a, q), s)
	pp := ratPow(new(big.Rat).Sub(big.NewRat(1, 1), p), s)
	r := new(big.Rat).Mul(big.NewRat(4, 1), a)
	r.Add(r, big.NewRat(1, 1))
	return r.Sub(r, new(big.Rat).Mul(big.NewRat(4, 1), pp))
}

// RecursiveMajority returns the values of R_h on 3^h bits: R_0(x_1) = x_1, and R_h is the majority of three copies
// of R_{h-1} on the blocks of bits 1..3^(h-1), and so on.
func RecursiveMajority(h int) []int64 {
	n := 1
	for range h {
		n *= 3
	}
	var r func(x, lo, size int) int64
	r = func(x, lo, size int) int64 {
		if size == 1 {
			if x>>lo&1 == 1 {
				return -1
			}
			return 1
		}
		t := size / 3
		s := r(x, lo, t) + r(x, lo+t, t) + r(x, lo+2*t, t)
		if s < 0 {
			return -1
		}
		return 1
	}
	v := make([]int64, 1<<n)
	for x := range v {
		v[x] = r(x, 0, n)
	}
	return v
}

// RecursiveStability returns Stab_rho[R_h] by the map t -> (3t + t^3)/4, applied h times to rho.
func RecursiveStability(h int, rho *big.Rat) *big.Rat {
	t := new(big.Rat).Set(rho)
	for range h {
		c := new(big.Rat).Mul(t, new(big.Rat).Mul(t, t))
		t = new(big.Rat).Add(new(big.Rat).Mul(big.NewRat(3, 1), t), c)
		t.Mul(t, big.NewRat(1, 4))
	}
	return t
}

// Selector returns the function f_m of Section 4.8: x_1 if x_2 = 1, and x_3 x_4 ... x_{m+2} if x_2 = -1.
func Selector(m int) func(x int) int64 {
	return func(x int) int64 {
		if x>>1&1 == 0 {
			return 1 - 2*int64(x&1)
		}
		if bits.OnesCount(uint(x>>2))%2 == 1 {
			return -1
		}
		return 1
	}
}
