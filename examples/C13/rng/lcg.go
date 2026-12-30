package rng

import (
	"math"
	"math/bits"
)

// LCG is the linear congruential generator x -> (a x + c) mod m, with the
// output x / m. It needs 0 < m and a, c < m.
type LCG struct {
	A, C, M uint64
	X       uint64
}

// Next moves the state one step and returns it.
func (g *LCG) Next() uint64 {
	hi, lo := bits.Mul64(g.A, g.X)
	_, r := bits.Div64(hi, lo, g.M) // hi < m since a, x < m
	r += g.C
	if r >= g.M || r < g.C {
		r -= g.M
	}
	g.X = r
	return r
}

// Float64 returns the next state divided by m.
func (g *LCG) Float64() float64 {
	return float64(g.Next()) / float64(g.M)
}

// NewRANDU returns RANDU, x -> 65539 x mod 2^31, with an odd seed.
func NewRANDU(seed uint64) *LCG {
	return &LCG{A: 65539, C: 0, M: 1 << 31, X: seed | 1}
}

// symmod returns the representative of x mod m in (-m/2, m/2].
func symmod(x, m int64) int64 {
	r := x % m
	if r < 0 {
		r += m
	}
	if r > m/2 {
		r -= m
	}
	return r
}

// PlaneCount returns the number of integers j such that the hyperplane
// c . u = j meets the cube [0, 1)^d.
func PlaneCount(c []int64) int64 {
	var pos, neg int64
	for _, ci := range c {
		if ci > 0 {
			pos += ci
		} else {
			neg -= ci
		}
	}
	switch {
	case pos == 0:
		return neg
	case neg == 0:
		return pos
	}
	return pos + neg - 1
}

// region planes
// MinPlanes returns a nonzero integer vector c of length d = 2 or 3 with
// c_1 + c_2 a + c_3 a^2 = 0 mod m, among those the one with the least
// number of hyperplanes c . u = j that meet [0, 1)^d, and that number.
// All d-tuples of consecutive outputs of x -> a x mod m lie on these
// hyperplanes. The search is exhaustive over |c_2| + |c_3| <= bound.
func MinPlanes(a, m int64, d int) ([]int64, int64) {
	a2 := symmod(int64((uint64(a)*uint64(a))%uint64(m)), m)
	bound := int64(math.Pow(float64(m)*fact(d), 1/float64(d))) + 1
	var best []int64
	bestCount := int64(math.MaxInt64)
	try := func(c []int64) {
		if n := PlaneCount(c); n < bestCount {
			bestCount, best = n, append([]int64(nil), c...)
		}
	}
	switch d {
	case 2:
		for c2 := int64(1); c2 <= bound; c2++ {
			c1 := symmod(-mulmod(c2, a, m), m)
			try([]int64{c1, c2})
			try([]int64{-c1, -c2})
		}
	case 3:
		for c3 := int64(0); c3 <= bound; c3++ {
			for c2 := -bound; c2 <= bound; c2++ {
				if c3 == 0 && c2 <= 0 {
					continue
				}
				if abs(c2)+c3 > bound {
					continue
				}
				c1 := symmod(-(mulmod(c2, a, m) + mulmod(c3, a2, m)), m)
				try([]int64{c1, c2, c3})
				try([]int64{-c1, -c2, -c3})
			}
		}
	default:
		panic("rng: MinPlanes needs d = 2 or 3")
	}
	return best, bestCount
}

// endregion

// Spectral returns the length of the shortest nonzero integer vector c of
// length d = 2 or 3 with c_1 + c_2 a + c_3 a^2 = 0 mod m, and the vector.
// The parallel hyperplanes c . u = j are 1 / |c| apart, the largest gap
// between hyperplanes that cover all d-tuples of x -> a x mod m.
func Spectral(a, m int64, d int) (float64, []int64) {
	a2 := symmod(int64((uint64(a)*uint64(a))%uint64(m)), m)
	// Hermite's constants: nu^2 <= (4/3)^(1/2) m for d = 2 and
	// nu^2 <= 2^(1/3) m^(2/3) for d = 3.
	var r float64
	if d == 2 {
		r = math.Sqrt(math.Sqrt(4.0/3) * float64(m))
	} else {
		r = math.Sqrt(math.Cbrt(2) * math.Pow(float64(m), 2.0/3))
	}
	bound := int64(r) + 1
	best := math.Inf(1)
	var bc []int64
	for c3 := int64(0); c3 <= bound; c3++ {
		if d == 2 && c3 > 0 {
			break
		}
		for c2 := -bound; c2 <= bound; c2++ {
			if c3 == 0 && c2 <= 0 {
				continue
			}
			c1 := symmod(-(mulmod(c2, a, m) + mulmod(c3, a2, m)), m)
			n := math.Sqrt(float64(c1*c1 + c2*c2 + c3*c3))
			if n < best {
				best = n
				if d == 2 {
					bc = []int64{c1, c2}
				} else {
					bc = []int64{c1, c2, c3}
				}
			}
		}
	}
	return best, bc
}

func mulmod(x, y, m int64) int64 {
	neg := (x < 0) != (y < 0)
	hi, lo := bits.Mul64(uint64(abs(x)), uint64(abs(y)))
	_, r := bits.Div64(hi%uint64(m), lo, uint64(m))
	if neg {
		return -int64(r)
	}
	return int64(r)
}

func abs(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

func fact(d int) float64 {
	f := 1.0
	for i := 2; i <= d; i++ {
		f *= float64(i)
	}
	return f
}
