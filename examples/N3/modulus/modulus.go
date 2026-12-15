// Package modulus estimates the modulus of continuity of a sampled function,
// as in N3 Chapter 5 (alg:mcont-modulus). For samples (x_i, y_i) with
// increasing x_i, the modulus at scale delta is the largest |y_i - y_j| over
// the pairs with |x_i - x_j| <= delta.
package modulus

import "math"

// Modulus returns the largest |ys[i] - ys[j]| over the pairs with
// |xs[i] - xs[j]| <= delta. The xs must increase. It slides a window
// [lo, r] over the samples and keeps the indices of the window in two
// queues, one with decreasing values for the maximum and one with
// increasing values for the minimum, so each index enters and leaves each
// queue once and the work is linear in len(xs).
func Modulus(xs, ys []float64, delta float64) float64 {
	var maxq, minq []int
	lo, w := 0, 0.0
	for r := range xs {
		// region window
		for len(maxq) > 0 && ys[maxq[len(maxq)-1]] <= ys[r] {
			maxq = maxq[:len(maxq)-1] // r beats the last candidate for the maximum
		}
		maxq = append(maxq, r)
		for len(minq) > 0 && ys[minq[len(minq)-1]] >= ys[r] {
			minq = minq[:len(minq)-1] // r beats the last candidate for the minimum
		}
		minq = append(minq, r)
		for xs[r]-xs[lo] > delta {
			lo++ // the window keeps the samples within delta of xs[r]
		}
		for maxq[0] < lo {
			maxq = maxq[1:]
		}
		for minq[0] < lo {
			minq = minq[1:]
		}
		w = math.Max(w, ys[maxq[0]]-ys[minq[0]])
		// endregion
	}
	return w
}

// Brute computes the same number as Modulus by checking all pairs.
func Brute(xs, ys []float64, delta float64) float64 {
	w := 0.0
	for i := range xs {
		for j := i + 1; j < len(xs) && xs[j]-xs[i] <= delta; j++ {
			w = math.Max(w, math.Abs(ys[i]-ys[j]))
		}
	}
	return w
}

// Profile returns the modulus at each of the scales.
func Profile(xs, ys, deltas []float64) []float64 {
	out := make([]float64, len(deltas))
	for k, d := range deltas {
		out[k] = Modulus(xs, ys, d)
	}
	return out
}

// Exponent fits a line to the points (log delta, log omega) by least squares
// and returns its slope. For a function with omega(delta) = C delta^alpha the
// slope is alpha.
func Exponent(deltas, omegas []float64) float64 {
	n := float64(len(deltas))
	var sx, sy, sxx, sxy float64
	for k := range deltas {
		x, y := math.Log(deltas[k]), math.Log(omegas[k])
		sx += x
		sy += y
		sxx += x * x
		sxy += x * y
	}
	return (n*sxy - sx*sy) / (n*sxx - sx*sx)
}
