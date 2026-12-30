package rng

import "math"

// ChiSquared returns the statistic sum (O_j - E_j)^2 / E_j for observed
// counts O and expected counts E.
func ChiSquared(obs []int, exp []float64) float64 {
	q := 0.0
	for j := range obs {
		d := float64(obs[j]) - exp[j]
		q += d * d / exp[j]
	}
	return q
}

// ChiSquaredBound returns the Wilson-Hilferty approximation of the upper
// quantile of the chi-squared law with k degrees of freedom at the normal
// point z: k (1 - 2/(9k) + z sqrt(2/(9k)))^3. At z = 5.5 the normal tail is
// about 1.9e-8, so a test with this bound fails by chance far less often
// than once in 10^6 runs, even with the error of the approximation.
func ChiSquaredBound(k int, z float64) float64 {
	t := 2 / (9 * float64(k))
	b := 1 - t + z*math.Sqrt(t)
	return float64(k) * b * b * b
}

// BinCounts sorts the samples x into the bins cut by the increasing points
// cuts, with one bin below cuts[0] and one above the last cut, and returns
// the expected counts from the cdf F.
func BinCounts(x []float64, cuts []float64, F func(float64) float64) ([]int, []float64) {
	k := len(cuts) + 1
	obs := make([]int, k)
	for _, v := range x {
		j := 0
		for j < len(cuts) && v > cuts[j] {
			j++
		}
		obs[j]++
	}
	exp := make([]float64, k)
	n := float64(len(x))
	prev := 0.0
	for j := 0; j < k; j++ {
		next := 1.0
		if j < len(cuts) {
			next = F(cuts[j])
		}
		exp[j] = n * (next - prev)
		prev = next
	}
	return obs, exp
}
