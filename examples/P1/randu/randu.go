// Package randu implements RANDU, a bad generator of the 1960s, and shows its
// defect, an example of P1 Chapter 13.
//
// RANDU computes x_{k+1} = 65539 x_k mod 2^31 from an odd seed, and returns
// u_k = x_k / 2^31. Since 65539 = 2^16 + 3, the square of the multiplier is
// 6 * 65539 - 9 modulo 2^31, so x_{k+2} = 6 x_{k+1} - 9 x_k modulo 2^31.
// Every triple (u_k, u_{k+1}, u_{k+2}) therefore lies on one of 15 parallel
// planes in the unit cube (Marsaglia, 1968).
package randu

import "errors"

const (
	a = 65539
	m = 1 << 31
)

// Gen is a RANDU generator.
type Gen struct {
	x uint64
}

// New returns a generator with the given seed, which must be odd and less
// than 2^31.
func New(seed uint64) (*Gen, error) {
	if seed%2 == 0 || seed >= m {
		return nil, errors.New("randu: the seed must be odd and less than 2^31")
	}
	return &Gen{seed}, nil
}

// Next returns the next integer x in [1, 2^31).
func (g *Gen) Next() uint64 {
	// region randu
	g.x = a * g.x % m
	return g.x
	// endregion
}

// Float64 returns the next number x / 2^31 in (0, 1).
func (g *Gen) Float64() float64 {
	return float64(g.Next()) / m
}

// Plane returns the integer 9 x_k - 6 x_{k+1} + x_{k+2} divided by 2^31 for
// a triple of consecutive outputs. For RANDU the division is exact, and the
// result is between -5 and 9: the index of the plane of the triple.
func Plane(x0, x1, x2 uint64) (int64, bool) {
	// region plane
	s := 9*int64(x0) - 6*int64(x1) + int64(x2)
	return s / m, s%m == 0
	// endregion
}

// Period returns the length of the cycle of the generator from the seed, by
// running it until the seed comes back.
func Period(seed uint64) int {
	g := &Gen{seed}
	for n := 1; ; n++ {
		if g.Next() == seed {
			return n
		}
	}
}
