package summability

import "math"

// Row gives the entry a_nk of a triangular matrix for 0 <= k <= n.
type Row func(n, k int) float64

// Mean returns the sum of a_nk s[k] over k <= n.
func Mean(a Row, s []float64, n int) float64 {
	t := 0.0
	for k := 0; k <= n; k++ {
		t += a(n, k) * s[k]
	}
	return t
}

// Partial returns the partial sums s_0, ..., s_(n-1) of the series with the
// terms a(0), a(1), ...
func Partial(a func(k int) float64, n int) []float64 {
	s := make([]float64, n)
	sum := 0.0
	for k := range s {
		sum += a(k)
		s[k] = sum
	}
	return s
}

// binom returns A_n^k = (k + 1)(k + 2)...(k + n)/n! for a real k > -1.
func binom(n int, k float64) float64 {
	a := 1.0
	for j := 1; j <= n; j++ {
		a *= (k + float64(j)) / float64(j)
	}
	return a
}

// Cesaro is the matrix of the means of order k > 0.
func Cesaro(k float64) Row {
	return func(n, j int) float64 { return binom(n-j, k-1) / binom(n, k) }
}

// Euler is the matrix of the method (E, q) for q > 0.
func Euler(q float64) Row {
	return func(n, k int) float64 {
		lg := func(m int) float64 { v, _ := math.Lgamma(float64(m + 1)); return v }
		x := lg(n) - lg(k) - lg(n-k) + float64(n-k)*math.Log(q) - float64(n)*math.Log1p(q)
		return math.Exp(x)
	}
}

// Norlund is the matrix of the means with the weights p(0) > 0, p(j) >= 0.
func Norlund(p func(j int) float64) Row {
	return func(n, k int) float64 {
		sum := 0.0
		for j := 0; j <= n; j++ {
			sum += p(j)
		}
		return p(n-k) / sum
	}
}
