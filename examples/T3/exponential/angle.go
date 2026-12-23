// Package exponential computes the exponential sums of Chapter 9 of T3: sums
// over all integers and over primes, the parts of Vaughan's identity, the
// error terms of the divisor and circle problems, and Kloosterman sums.
package exponential

import (
	"math"
	"math/big"
	"math/bits"
	"math/cmplx"
)

// An Angle a stands for the real number a/2^64 modulo 1. Products with an
// integer wrap round, and this is the reduction modulo 1. So n*a has no
// rounding error of its own, only the error of a (at most 2^-64) times n.
type Angle uint64

// Golden is the angle of (sqrt 5 - 1)/2.
func Golden() Angle {
	r := new(big.Int).Lsh(big.NewInt(5), 130)
	r.Sqrt(r) // sqrt 5 times 2^65
	r.Sub(r, new(big.Int).Lsh(big.NewInt(1), 65))
	return Angle(r.Rsh(r, 2).Uint64())
}

// Root is the angle of the square root of d >= 0.
func Root(d int) Angle {
	r := new(big.Int).Lsh(big.NewInt(int64(d)), 128)
	r.Sqrt(r)
	return Angle(r.And(r, new(big.Int).SetUint64(math.MaxUint64)).Uint64())
}

// Ratio is the angle of a/q, for 0 <= a < q.
func Ratio(a, q int) Angle {
	x, _ := bits.Div64(uint64(a), 0, uint64(q))
	return Angle(x)
}

// Turns returns the number in [-1/2, 1/2) that a stands for.
func (a Angle) Turns() float64 { return float64(int64(a)) / (1 << 64) }

// Norm returns the distance to the nearest integer.
func (a Angle) Norm() float64 { return math.Abs(a.Turns()) }

// E returns e(a) = exp(2 pi i a).
func (a Angle) E() complex128 { return cmplx.Rect(1, 2*math.Pi*a.Turns()) }

// region convergents

// Convergents returns the numerators and the denominators of the convergents
// of a with denominator at most Q, for a > 1 and Q < 2^31.
func Convergents(a Angle, Q uint64) (ps, qs []uint64) {
	digit, rest := bits.Div64(1, 0, uint64(a)) // Euclid's algorithm for 2^64 and a
	last := uint64(a)
	p0, q0, p, q := uint64(1), uint64(0), uint64(0), uint64(1)
	for q <= Q {
		ps, qs = append(ps, p), append(qs, q)
		if last == 0 || digit > Q {
			break
		}
		p0, q0, p, q = p, q, digit*p+p0, digit*q+q0
		if rest == 0 {
			last = 0
			continue
		}
		digit, last, rest = last/rest, rest, last%rest
	}
	return ps, qs
}

// endregion
