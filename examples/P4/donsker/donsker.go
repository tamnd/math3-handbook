// Package donsker rescales random walks, reads three functionals off the
// rescaled path, and embeds a law with mean 0 into a Brownian path.
package donsker

import (
	"math"
	"math/rand/v2"
)

// region rescale

// Rescale returns the values at the times k/n, k = 0, ..., n, of the rescaled
// walk with the given n steps. Between these times the path is linear.
func Rescale(steps []float64, sigma float64) []float64 {
	w := make([]float64, len(steps)+1)
	scale := sigma * math.Sqrt(float64(len(steps)))
	sum := 0.0
	for k, x := range steps {
		sum += x
		w[k+1] = sum / scale
	}
	return w
}

// endregion

// region functionals

// Functionals returns the maximum, the time spent above 0 and the last zero
// of the path that joins the values w[k] at the times k/n by lines.
func Functionals(w []float64) (top, positive, last float64) {
	for k := 1; k < len(w); k++ {
		x, y := w[k-1], w[k]
		top = max(top, y)
		if x != y { // the share of the edge above 0
			positive += (max(y, 0) - max(x, 0)) / (y - x)
		} else if x > 0 {
			positive++
		}
		if y == 0 {
			last = float64(k)
		} else if x*y < 0 {
			last = float64(k-1) + x/(x-y)
		}
	}
	n := float64(len(w) - 1)
	return top, positive / n, last / n
}

// endregion

// region embed

// Pair draws the two levels for the law with the values x and the
// probabilities p, which must have the mean 0. It returns 0, 0 with the
// probability of the value 0.
func Pair(rng *rand.Rand, x, p []float64) (u, v float64) {
	c := 0.0
	for i := range x {
		c += p[i] * max(x[i], 0)
	}
	r := rng.Float64()
	for i := range x {
		for j := range x {
			if x[i] < 0 && x[j] > 0 {
				if r -= p[i] * p[j] * (x[j] - x[i]) / c; r < 0 {
					return x[i], x[j]
				}
			}
		}
	}
	return 0, 0
}

// Embed runs a Brownian path from 0 in steps of length h until it reaches u
// or v. It returns the end of the last step and the level.
func Embed(rng *rand.Rand, u, v, h float64) (t, level float64) {
	if u == 0 {
		return 0, 0
	}
	for a := 0.0; ; {
		b := a + math.Sqrt(h)*rng.NormFloat64()
		t += h
		if b >= v || b > u && crosses(rng, v-a, v-b, h) {
			return t, v
		}
		if b <= u || crosses(rng, a-u, b-u, h) {
			return t, u
		}
		a = b
	}
}

// endregion

// crosses decides whether a path reaches a level between two times at the
// distance h, when it has the distances d, e > 0 from the level at them.
func crosses(rng *rand.Rand, d, e, h float64) bool {
	return rng.Float64() < math.Exp(-2*d*e/h)
}

// K is the distribution function of the largest absolute value of a Brownian
// bridge on [0, 1].
func K(t float64) float64 {
	if t < 0.2 {
		return 0 // the value is below 1e-12
	}
	s, sign := 1.0, -2.0
	for k := 1.0; k <= 40; k++ {
		s += sign * math.Exp(-2*k*k*t*t)
		sign = -sign
	}
	return s
}

// KS is the Kolmogorov-Smirnov distance between the sorted sample u and the
// uniform law on [0, 1].
func KS(u []float64) float64 {
	n, d := float64(len(u)), 0.0
	for i, x := range u {
		d = max(d, float64(i+1)/n-x, x-float64(i)/n)
	}
	return d
}

// Cusum is the largest |S_k - (k/n) S_n| over sigma sqrt(n) for the partial
// sums of x.
func Cusum(x []float64, sigma float64) (stat float64, at int) {
	n, sum := float64(len(x)), 0.0
	for _, v := range x {
		sum += v
	}
	mean, s := sum/n, 0.0
	for k, v := range x {
		s += v - mean
		if a := math.Abs(s) / (sigma * math.Sqrt(n)); a > stat {
			stat, at = a, k+1
		}
	}
	return stat, at
}
