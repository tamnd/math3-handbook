package rank

import (
	"math"
	"slices"
)

// KS returns the Kolmogorov-Smirnov statistic D_n = sup |F_n(x) - F(x)| of
// the sample x against the continuous distribution function F.
func KS(x []float64, F func(float64) float64) float64 {
	// region ks
	xs := slices.Sorted(slices.Values(x))
	n := float64(len(xs))
	d := 0.0
	for i, v := range xs {
		u := F(v)
		// F_n jumps from i/n to (i+1)/n at xs[i]
		d = max(d, float64(i+1)/n-u, u-float64(i)/n)
	}
	return d
	// endregion
}

// KS2 returns the two-sample statistic D_{m,n} = sup |F_m(t) - G_n(t)|.
func KS2(x, y []float64) float64 {
	xs := slices.Sorted(slices.Values(x))
	ys := slices.Sorted(slices.Values(y))
	m, n := float64(len(xs)), float64(len(ys))
	i, j, d := 0, 0, 0.0
	for i < len(xs) && j < len(ys) {
		t := min(xs[i], ys[j])
		for i < len(xs) && xs[i] == t {
			i++
		}
		for j < len(ys) && ys[j] == t {
			j++
		}
		d = max(d, math.Abs(float64(i)/m-float64(j)/n))
	}
	return d
}

// KolmogorovCDF returns Kolmogorov's limit law
// K(t) = 1 - 2 sum_{k>=1} (-1)^(k-1) exp(-2 k^2 t^2) for t > 0.
func KolmogorovCDF(t float64) float64 {
	if t <= 0 {
		return 0
	}
	s := 0.0
	for k := 1; k <= 100; k++ {
		term := math.Exp(-2 * float64(k*k) * t * t)
		if k%2 == 1 {
			s += term
		} else {
			s -= term
		}
		if term < 1e-17 {
			break
		}
	}
	return 1 - 2*s
}
