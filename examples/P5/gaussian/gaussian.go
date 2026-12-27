// Package gaussian holds the programs of P5 Chapter 10: entropies of rounded
// values, the information of finite sets of levels in normal noise, the bound
// of the strong converse, and water-filling.
//
// All logarithms have the base 2, unless a name says Ln. In Information the
// noise has the power 1, so the levels are measured in units of its size.
package gaussian

import (
	"math"
	"slices"
)

// Capacity returns log(1 + P/N) / 2.
func Capacity(p, n float64) float64 {
	return math.Log2(1+p/n) / 2
}

// Levels returns m levels with equal distances and the mean square p.
func Levels(m int, p float64) []float64 {
	a := math.Sqrt(3 * p / float64(m*m-1))
	x := make([]float64, m)
	for j := range x {
		x[j] = a * float64(2*j+1-m)
	}
	return x
}

// Uniform returns m equal chances.
func Uniform(m int) []float64 {
	p := make([]float64, m)
	for j := range p {
		p[j] = 1 / float64(m)
	}
	return p
}

// SignSum returns the values and the chances of a sum of k fair signs that is
// scaled to the mean square v.
func SignSum(k int, v float64) (x, p []float64) {
	c := math.Exp2(-float64(k))
	for j := 0; j <= k; j++ {
		x = append(x, float64(2*j-k)*math.Sqrt(v/float64(k)))
		p = append(p, c)
		c *= float64(k-j) / float64(j+1)
	}
	return x, p
}

// region information
// Information returns I(X; Y) in bits for Y = X + Z with normal noise Z of
// the power 1. The input has the values x with the chances p. The integral
// over the noise z is a sum with the given step from -10 to 10.
func Information(x, p []float64, step float64) float64 {
	sum := 0.0
	for i := -int(10 / step); i <= int(10/step); i++ {
		z := float64(i) * step
		density := math.Exp(-z*z/2) / math.Sqrt(2*math.Pi)
		for j := range x {
			q := 0.0
			for k := range x {
				d := x[j] - x[k]
				q += p[k] * math.Exp(-d*d/2-d*z)
			}
			sum -= density * p[j] * math.Log2(q)
		}
	}
	return sum * step
}

// endregion

// StepError bounds the error of Information for equally likely levels
// between -a and a: step^2/8 times a bound for the integral of the absolute
// second derivative, plus the part outside of [-10, 10].
func StepError(m int, a, step float64) float64 {
	second := math.Log(float64(m)) + 2 + 3.2*a + a*a
	return (step*step/8*second + 1e-18) / math.Ln2
}

// WaterFill returns the level and the shares of the power p for channels with
// the given noise powers.
func WaterFill(noise []float64, p float64) (level float64, shares []float64) {
	s := slices.Sorted(slices.Values(noise))
	sum := 0.0
	for k, n := range s {
		sum += n
		level = (p + sum) / float64(k+1)
		if k+1 == len(s) || level <= s[k+1] {
			break
		}
	}
	for _, n := range noise {
		shares = append(shares, max(level-n, 0))
	}
	return level, shares
}

// Sum returns the sum of the capacities for the given shares.
func Sum(noise, shares []float64) float64 {
	c := 0.0
	for i, n := range noise {
		c += Capacity(shares[i], n)
	}
	return c
}

// Spread returns the number V of the strong converse.
func Spread(p, n float64) float64 {
	return math.Log2E * math.Log2E / 2 * (1 - n*n/((p+n)*(p+n)))
}

// Success returns the bound of the strong converse for the noise power 1,
// with the best delta on a grid of 10,000 points.
func Success(n int, rate, p float64) float64 {
	gap := rate - Capacity(p, 1)
	best := 1.0
	for i := 1; i <= 10000; i++ {
		d := gap * float64(i) / 10000
		best = min(best, math.Exp2(-float64(n)*(gap-d))+Spread(p, 1)/(float64(n)*d*d))
	}
	return best
}

// Rounded returns the entropy of a variable with the distribution function f
// on [a, b], rounded to the multiples of the width w.
func Rounded(f func(float64) float64, a, b, w float64) float64 {
	h := 0.0
	for k := math.Floor(a/w) - 1; k*w <= b+w; k++ {
		if q := f((k+0.5)*w) - f((k-0.5)*w); q > 0 {
			h -= q * math.Log2(q)
		}
	}
	return h
}

// Entropy returns the differential entropy of a density on [a, b] by the
// midpoint rule with n cells.
func Entropy(f func(float64) float64, a, b float64, n int) float64 {
	w, h := (b-a)/float64(n), 0.0
	for i := range n {
		if t := f(a + (float64(i)+0.5)*w); t > 0 {
			h -= t * math.Log2(t)
		}
	}
	return h * w
}
