// Package pieces computes the examples of N13 Chapter 5: the Littlewood-Paley
// pieces of a sampled function of period 1 (alg:hlp-pieces), the Hölder
// exponent from the size of the pieces (alg:hlp-exponent), moments of sums
// with random signs, and the maximal functions of many short intervals.
package pieces

import (
	"math"
	"math/cmplx"
)

// eta is the smooth function e^{-1/s} for s > 0, and 0 for s <= 0.
func eta(s float64) float64 {
	if s <= 0 {
		return 0
	}
	return math.Exp(-1 / s)
}

// Low is the transform of Phi at a frequency of modulus r (eq:hlp-cutoff).
func Low(r float64) float64 {
	return eta(2-r) / (eta(2-r) + eta(r-1))
}

// Symbol is the transform of psi at a frequency of modulus r.
func Symbol(r float64) float64 { return Low(r) - Low(2*r) }

// FFT replaces c by its discrete Fourier transform with e^{-2 pi i jk/n}, or
// with e^{2 pi i jk/n} if inverse is true. It does not divide by n. The
// length n is a power of 2.
func FFT(c []complex128, inverse bool) {
	n := len(c)
	for i, j := 1, 0; i < n; i++ {
		bit := n >> 1
		for ; j&bit != 0; bit >>= 1 {
			j ^= bit
		}
		j |= bit
		if i < j {
			c[i], c[j] = c[j], c[i]
		}
	}
	sign := -1.0
	if inverse {
		sign = 1
	}
	for size := 2; size <= n; size *= 2 {
		h := size / 2
		w := make([]complex128, h)
		for k := range w {
			w[k] = cmplx.Exp(complex(0, sign*2*math.Pi*float64(k)/float64(size)))
		}
		for s := 0; s < n; s += size {
			for k := 0; k < h; k++ {
				a, b := c[s+k], w[k]*c[s+k+h]
				c[s+k], c[s+k+h] = a+b, a-b
			}
		}
	}
}

// Pieces returns the mean and the pieces of a real function of period 1 that
// is given by its values at i/n, 0 <= i < n. The length n = 2^m is a power of
// 2. The mean and the m pieces add up to f.
func Pieces(f []float64) (mean float64, p [][]float64) {
	n := len(f)
	c := make([]complex128, n)
	for i, v := range f {
		c[i] = complex(v/float64(n), 0)
	}
	// region pieces
	FFT(c, false)
	mean = real(c[0])
	for scale := 1; scale < n; scale *= 2 { // scale = 2^j
		d := make([]complex128, n)
		for k := 1; k < 2*scale && k <= n/2; k++ {
			s := complex(Symbol(float64(k)/float64(scale)), 0)
			d[k], d[n-k] = s*c[k], s*c[n-k]
		}
		FFT(d, true)
		p = append(p, realParts(d))
	}
	// endregion
	return mean, p
}

// realParts returns the real parts of c.
func realParts(c []complex128) []float64 {
	x := make([]float64, len(c))
	for i, v := range c {
		x[i] = real(v)
	}
	return x
}

// Sup returns the largest absolute value in x.
func Sup(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s = math.Max(s, math.Abs(v))
	}
	return s
}

// Exponent fits a line to the points (j, log2 y[j]), a <= j <= b, by least
// squares. It returns minus the slope and the standard error of the slope.
func Exponent(y []float64, a, b int) (gamma, err float64) {
	// region exponent
	n, mj, ml := float64(b-a+1), float64(a+b)/2, 0.0
	for j := a; j <= b; j++ {
		ml += math.Log2(y[j]) / n
	}
	sjj, sjl, sll := 0.0, 0.0, 0.0
	for j := a; j <= b; j++ {
		u, v := float64(j)-mj, math.Log2(y[j])-ml
		sjj, sjl, sll = sjj+u*u, sjl+u*v, sll+v*v
	}
	slope := sjl / sjj
	rest := math.Max(sll-slope*sjl, 0) // sum of the squared residuals
	return -slope, math.Sqrt(rest / (n - 2) / sjj)
	// endregion
}

// Sample returns the values f(i/n), 0 <= i < n.
func Sample(f func(float64) float64, n int) []float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = f(float64(i) / float64(n))
	}
	return x
}

// Root returns the function |sin pi x|^s. It has a cusp for s < 1 and a corner
// for s = 1.
func Root(s float64) func(float64) float64 {
	return func(x float64) float64 { return math.Pow(math.Abs(math.Sin(math.Pi*x)), s) }
}

// Jump is the sign of sin 2 pi x, with the value 0 at the jumps.
func Jump(x float64) float64 {
	switch x -= math.Floor(x); {
	case x == 0 || x == 0.5:
		return 0
	case x < 0.5:
		return 1
	}
	return -1
}

// Weierstrass returns the sum of 2^{-gamma j} cos(2 pi 2^j x) for 1 <= j <= 15.
func Weierstrass(gamma float64) func(float64) float64 {
	return func(x float64) float64 {
		s := 0.0
		for j := 1; j <= 15; j++ {
			_, y := math.Modf(math.Exp2(float64(j)) * x)
			s += math.Exp2(-gamma*float64(j)) * math.Cos(2*math.Pi*y)
		}
		return s
	}
}

// SignPiece returns the function G of ex:hlp-sign at x, by the midpoint rule
// for its Fourier integral.
func SignPiece(x float64) float64 {
	const n = 1000
	s := 0.0
	for i := 0; i < n; i++ {
		xi := 0.5 + 1.5*(float64(i)+0.5)/n
		s += Symbol(xi) * math.Sin(2*math.Pi*x*xi) / xi
	}
	return 2 / math.Pi * s * 1.5 / n
}

// CuspPiece returns the function F of ex:hlp-root at x. The transform of
// |x|^{1/2} is Gamma(3/4) / (pi Gamma(-1/4)) |xi|^{-3/2} away from 0.
func CuspPiece(x float64) float64 {
	const n = 1000
	c := math.Gamma(0.75) / (math.Pi * math.Gamma(-0.25))
	s := 0.0
	for i := 0; i < n; i++ {
		xi := 0.5 + 1.5*(float64(i)+0.5)/n
		s += Symbol(xi) * math.Pow(xi, -1.5) * math.Cos(2*math.Pi*x*xi)
	}
	return 2 * c * s * 1.5 / n
}

// SignSums returns the sum of (+-a_1 +- ... +- a_N)^4 over all 2^N signs.
func SignSums(a []int64) int64 {
	total := int64(0)
	for signs := 0; signs < 1<<len(a); signs++ {
		s := int64(0)
		for j, v := range a {
			if signs>>j&1 == 0 {
				s += v
			} else {
				s -= v
			}
		}
		total += s * s * s * s
	}
	return total
}

// FourthMoment returns 3 (sum a_j^2)^2 - 2 sum a_j^4 (eq:hlp-fourth-moment).
func FourthMoment(a []float64) float64 {
	s2, s4 := 0.0, 0.0
	for _, v := range a {
		s2, s4 = s2+v*v, s4+v*v*v*v
	}
	return 3*s2*s2 - 2*s4
}

// Quadruples returns the number of the solutions of a + b = c + d in the list
// k, which is the fourth power of the norm in L^4 of the sum of the e_k
// (eq:hlp-count).
func Quadruples(k []int) int {
	r := map[int]int{}
	for _, a := range k {
		for _, b := range k {
			r[a+b]++
		}
	}
	s := 0
	for _, v := range r {
		s += v * v
	}
	return s
}

// ManyIntervals returns the sum of the maximal functions of the indicator
// functions of the n intervals [(j-1)/n, j/n) at a point x of [0, 1). The
// largest mean over an interval with the center x has its end at an end
// point of the interval with the number j.
func ManyIntervals(n int, x float64) float64 {
	s := 0.0
	for j := 1; j <= n; j++ {
		a, b := float64(j-1)/float64(n), float64(j)/float64(n)
		best := 0.0
		if a < x && x < b {
			best = 1
		}
		for _, r := range []float64{math.Abs(x - a), math.Abs(x - b)} {
			if r > 0 {
				l := math.Min(b, x+r) - math.Max(a, x-r)
				best = math.Max(best, l/(2*r))
			}
		}
		s += best
	}
	return s
}
