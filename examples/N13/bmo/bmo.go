// Package bmo computes the examples of N13 Chapter 7: the dyadic seminorm of
// a table (alg:hbm-seminorm), the share of the interval where a function is
// far from its mean, and the three parts of a product (alg:hbm-paraproduct).
package bmo

import (
	"math"
	"math/rand"

	"github.com/tamnd/math3-handbook/examples/N13/pieces"
)

// Seminorm returns the largest mean oscillation of the step function with the
// values f[0], ..., f[n-1] on n equal cells, over the dyadic intervals that
// contain at least two cells. The length n is a power of 2.
func Seminorm(f []float64) float64 {
	n := len(f)
	// region seminorm
	best := 0.0
	mean := append([]float64(nil), f...)
	for size := 2; size <= n; size *= 2 {
		for i := 0; i < n/size; i++ {
			mean[i] = (mean[2*i] + mean[2*i+1]) / 2
			sum := 0.0
			for _, v := range f[i*size : (i+1)*size] {
				sum += math.Abs(v - mean[i])
			}
			best = math.Max(best, sum/float64(size))
		}
	}
	return best
	// endregion
}

// Three returns the three parts of the product b f for tables of the length
// 2^m: the paraproducts of b with f and of f with b, and the diagonal part.
func Three(b, f []float64) (low, high, diag []float64) {
	n := len(b)
	low, high, diag = make([]float64, n), make([]float64, n), make([]float64, n)
	// region three
	mb, pb := pieces.Pieces(b)
	mf, pf := pieces.Pieces(f)
	for x := range b {
		sb, sf := mb, mf // the pieces with an index below j-2
		diag[x] = mb * mf
		for j := range pb {
			if j >= 3 {
				sb, sf = sb+pb[j-3][x], sf+pf[j-3][x]
			}
			low[x] += pb[j][x] * sf
			high[x] += pf[j][x] * sb
			for k := max(j-2, 0); k <= min(j+2, len(pf)-1); k++ {
				diag[x] += pb[j][x] * pf[k][x]
			}
		}
	}
	// endregion
	return low, high, diag
}

// Mean returns the mean of f.
func Mean(f []float64) float64 {
	s := 0.0
	for _, v := range f {
		s += v
	}
	return s / float64(len(f))
}

// Norm returns the norm of f in L^2(0, 1).
func Norm(f []float64) float64 {
	s := 0.0
	for _, v := range f {
		s += v * v
	}
	return math.Sqrt(s / float64(len(f)))
}

// Share returns the part of the cells where |f - mean of f| > alpha.
func Share(f []float64, alpha float64) float64 {
	m, c := Mean(f), 0
	for _, v := range f {
		if math.Abs(v-m) > alpha {
			c++
		}
	}
	return float64(c) / float64(len(f))
}

// Bound is the right side of eq:hbm-john-nirenberg for n = 1 and |Q| = 1.
func Bound(alpha, a float64) float64 {
	return math.E * math.Exp(-alpha/(2*math.E*a))
}

// prim is the primitive x log|x| - x of log|x|.
func prim(x float64) float64 {
	if x == 0 {
		return 0
	}
	return x*math.Log(math.Abs(x)) - x
}

// LogCells returns the means of log x over the n equal cells of (0, 1).
func LogCells(n int) []float64 {
	f := make([]float64, n)
	h := 1 / float64(n)
	for i := range f {
		f[i] = (prim(float64(i+1)*h) - prim(float64(i)*h)) / h
	}
	return f
}

// LogOscillation returns the mean oscillation of log|x| over (-a, 1), for
// 0 <= a <= 1. It is twice the mean of the positive part of log|x| - m.
func LogOscillation(a float64) float64 {
	m := (prim(1) - prim(-a)) / (1 + a)
	t := math.Exp(m)
	s := prim(1) - prim(t) - m*(1-t)
	if a > t {
		s += prim(a) - prim(t) - m*(a-t)
	}
	return 2 * s / (1 + a)
}

// Haar returns a random sum of Haar functions on 2^m cells. In each step the
// two halves of an interval move by +c and -c, with c uniform in [-1, 1].
func Haar(m int, r *rand.Rand) []float64 {
	f := []float64{0}
	for ; m > 0; m-- {
		g := make([]float64, 0, 2*len(f))
		for _, v := range f {
			c := 2*r.Float64() - 1
			g = append(g, v+c, v-c)
		}
		f = g
	}
	return f
}

// Signs returns n random numbers 1 and -1.
func Signs(n int, r *rand.Rand) []float64 {
	f := make([]float64, n)
	for i := range f {
		f[i] = float64(2*r.Intn(2) - 1)
	}
	return f
}

// Steps returns the table of n cells that has the values v on equal blocks.
func Steps(n int, v []float64) []float64 {
	f := make([]float64, n)
	for i := range f {
		f[i] = v[i*len(v)/n]
	}
	return f
}

// Hilbert returns the Hilbert transform of a table of period 1: the
// coefficient of the frequency k is multiplied by -i sgn k.
func Hilbert(f []float64) []float64 {
	n := len(f)
	c := make([]complex128, n)
	for i, v := range f {
		c[i] = complex(v/float64(n), 0)
	}
	pieces.FFT(c, false)
	c[0], c[n/2] = 0, 0
	for k := 1; k < n/2; k++ {
		c[k] *= -1i
		c[n-k] *= 1i
	}
	pieces.FFT(c, true)
	g := make([]float64, n)
	for i, v := range c {
		g[i] = real(v)
	}
	return g
}

// LogSine returns -log|2 sin pi x| at the points x = (i + 1/2)/n.
func LogSine(n int) []float64 {
	f := make([]float64, n)
	for i := range f {
		f[i] = -math.Log(2 * math.Sin(math.Pi*(float64(i)+0.5)/float64(n)))
	}
	return f
}

// Block returns the function that is constant on the cells at a distance
// below h from the integers and 0 elsewhere, with the norm 1 in L^2.
func Block(n int, h float64) []float64 {
	f := make([]float64, n)
	for i := range f {
		x := (float64(i) + 0.5) / float64(n)
		if math.Min(x, 1-x) < h {
			f[i] = 1 / math.Sqrt(2*h)
		}
	}
	return f
}
