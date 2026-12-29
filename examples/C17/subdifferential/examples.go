package subdifferential

import "math"

// OpeningRow holds the numbers of the opening example for one N.
type OpeningRow struct {
	N     int
	Eps   float64 // the sum over n > N of n^-1.8, the gap f(x) + f*(y) - <x, y>
	Dist  float64 // the l^2 distance from the truncated point z to x
	Bound float64 // 1.25 N^-0.8, the bound of the text for Eps
	Norm  float64 // the l^2 norm of y, the subgradient at z
}

// Opening computes the row for N. It sums the tails up to n = terms and
// adds an estimate of the rest.
// In l^2, f(x) = sum n x_n^2 and x_n = n^-1.4. The vector y has
// y_n = 2 n x_n for n <= N and 0 after, the point z has z_n = x_n for n <= N
// and 0 after, and the subdifferential of f at z is the single point y.
func Opening(n, terms int) OpeningRow {
	// region opening
	eps, d2 := 0.0, 0.0
	for k := terms; k > n; k-- { // small terms first
		x := math.Pow(float64(k), -1.4)
		eps += float64(k) * x * x // for n > N the term (y_n - 2n x_n)^2/(4n) of the gap is n x_n^2
		d2 += x * x
	}
	// The terms after n = terms: sum over n > T of n^-s is T^(1-s)/(s-1) - T^-s/2
	// up to an error of order T^(-s-1).
	t := float64(terms)
	eps += math.Pow(t, -0.8)/0.8 - math.Pow(t, -1.8)/2
	d2 += math.Pow(t, -1.8)/1.8 - math.Pow(t, -2.8)/2
	// endregion
	y2 := 0.0
	for k := n; k >= 1; k-- {
		y := 2 * math.Pow(float64(k), -0.4) // y_k = 2 k x_k
		y2 += y * y
	}
	return OpeningRow{N: n, Eps: eps, Dist: math.Sqrt(d2),
		Bound: 1.25 * math.Pow(float64(n), -0.8), Norm: math.Sqrt(y2)}
}

// DualityLp returns J(x) for the norm of l^p in R^d, 1 < p < infinity:
// J(x)_i = |x|_p^(2-p) |x_i|^(p-1) sign x_i.
func DualityLp(x []float64, p float64) []float64 {
	// region duality
	norm := 0.0
	for _, v := range x {
		norm += math.Pow(math.Abs(v), p)
	}
	norm = math.Pow(norm, 1/p)
	j := make([]float64, len(x))
	for i, v := range x {
		j[i] = math.Copysign(math.Pow(norm, 2-p)*math.Pow(math.Abs(v), p-1), v)
	}
	return j
	// endregion
}

// NormLp returns the l^p norm of x.
func NormLp(x []float64, p float64) float64 {
	s := 0.0
	for _, v := range x {
		s += math.Pow(math.Abs(v), p)
	}
	return math.Pow(s, 1/p)
}
