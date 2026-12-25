// Package bmpaths measures simulated Brownian paths: their largest
// increments, their size at large times, their sign changes and their points
// of increase.
package bmpaths

import (
	"math"
	"math/rand/v2"
)

// Path returns a Brownian path at the times k/2^n for k = 0, ..., 2^n. The
// steps are independent with the law N(0, 2^-n).
func Path(rng *rand.Rand, n int) []float64 {
	size := 1 << n
	sd := math.Sqrt(1 / float64(size))
	b := make([]float64, size+1)
	for k := 1; k <= size; k++ {
		b[k] = b[k-1] + sd*rng.NormFloat64()
	}
	return b
}

// region modulus

// Largest takes a path on a grid and returns the largest |B(t+h) - B(t)| over
// the grid times t, where h is w steps of the grid.
func Largest(b []float64, w int) float64 {
	top := 0.0
	for k := w; k < len(b); k++ {
		top = max(top, math.Abs(b[k]-b[k-w]))
	}
	return top
}

// LargestIncrements takes a path at the times k/2^n. It returns the largest
// increments for h = 2^-j with j = 0, ..., n.
func LargestIncrements(b []float64) []float64 {
	var out []float64
	for w := len(b) - 1; w >= 1; w /= 2 {
		out = append(out, Largest(b, w))
	}
	return out
}

// Levy returns sqrt(2 h log(1/h)).
func Levy(h float64) float64 { return math.Sqrt(2 * h * math.Log(1/h)) }

// endregion

// region lil

// LogPath returns B(t)/sqrt(t) at the times t = e^(kd) for k = 0, ..., n.
// From t to t' the value is multiplied by sqrt(t/t'), and the increment
// B(t') - B(t) adds a normal variable with the variance 1 - t/t'.
func LogPath(rng *rand.Rand, n int, d float64) []float64 {
	keep, sd := math.Exp(-d/2), math.Sqrt(-math.Expm1(-d))
	x := make([]float64, n+1)
	x[0] = rng.NormFloat64()
	for k := 1; k <= n; k++ {
		x[k] = keep*x[k-1] + sd*rng.NormFloat64()
	}
	return x
}

// Peaks returns, for each j = 1, 2, ..., the largest B(t)/sqrt(2 t log log t)
// over the times of the path with 2^j <= log t < 2^(j+1).
func Peaks(x []float64, d float64) []float64 {
	var out []float64
	end := float64(len(x)-1) * d
	for lo := 2.0; 2*lo <= end; lo *= 2 {
		top := math.Inf(-1)
		for k := int(math.Ceil(lo / d)); float64(k)*d < 2*lo; k++ {
			top = max(top, x[k]/math.Sqrt(2*math.Log(float64(k)*d)))
		}
		out = append(out, top)
	}
	return out
}

// endregion

// region zeros

// SignChanges takes a path at the times k/2^n and returns, for each
// j = 0, ..., n, the number of intervals [k h, (k+1) h] with h = 2^-j and
// k >= 1 whose two end values have different signs.
func SignChanges(b []float64) []int {
	var out []int
	for w := len(b) - 1; w >= 1; w /= 2 {
		count := 0
		for k := w; k+w < len(b); k += w {
			if (b[k] > 0) != (b[k+w] > 0) {
				count++
			}
		}
		out = append(out, count)
	}
	return out
}

// endregion

// region increase

// PointsOfIncrease returns the times k with b[i] <= b[k] for i <= k and
// b[k] <= b[j] for j >= k.
func PointsOfIncrease(b []float64) []int {
	var keep []int
	top := math.Inf(-1)
	for k, x := range b {
		for len(keep) > 0 && b[keep[len(keep)-1]] > x {
			keep = keep[:len(keep)-1]
		}
		if x >= top {
			keep, top = append(keep, k), x
		}
	}
	return keep
}

// endregion

// Variations returns, for each j = 0, ..., n, the sum of |B(t+h) - B(t)| over
// the multiples t of h = 2^-j.
func Variations(b []float64) []float64 {
	var out []float64
	for w := len(b) - 1; w >= 1; w /= 2 {
		sum := 0.0
		for k := 0; k+w < len(b); k += w {
			sum += math.Abs(b[k+w] - b[k])
		}
		out = append(out, sum)
	}
	return out
}
