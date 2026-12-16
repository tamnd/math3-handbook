package floating

// This file has the roots of a quadratic and the variance (Section 1.4), and
// the recurrence for the integrals I_n of Section 1.6.

import "math"

// QuadraticNaive returns the roots of a x^2 + b x + c by the school formula.
// It assumes real roots.
func QuadraticNaive(a, b, c float64) (float64, float64) {
	d := math.Sqrt(b*b - 4*a*c)
	return (-b - d) / (2 * a), (-b + d) / (2 * a)
}

// Quadratic returns the roots of a x^2 + b x + c, a != 0, with real roots,
// the root of larger size first. No step subtracts numbers of the same sign.
func Quadratic(a, b, c float64) (float64, float64) {
	// region quadratic
	d := math.Sqrt(b*b - 4*a*c)
	q := -(b + math.Copysign(d, b)) / 2 // b and sign(b) d have one sign
	if q == 0 {                         // b = 0 and c = 0: a double root 0
		return 0, 0
	}
	return q / a, c / q // x1 x2 = c/a gives the second root
	// endregion
}

// Forward returns I_0, ..., I_n from I_0 = 1 - 1/e by I_k = 1 - k I_(k-1).
func Forward(n int) []float64 {
	// region recurrence
	in := make([]float64, n+1)
	in[0] = 1 - math.Exp(-1)
	for k := 1; k <= n; k++ {
		in[k] = 1 - float64(float64(k)*in[k-1]) // multiplies the error by k
	}
	return in
	// endregion
}

// Backward returns I_0, ..., I_n from the guess I_m = 0, m > n, by
// I_(k-1) = (1 - I_k)/k, which divides the error by k.
func Backward(n, m int) []float64 {
	// region backward
	in := make([]float64, m+1)
	in[m] = 0 // wrong by less than 1/(m+1)
	for k := m; k >= 1; k-- {
		in[k-1] = (1 - in[k]) / float64(k)
	}
	return in[:n+1]
	// endregion
}

// VarianceOnePass returns the sample variance of x by the one-pass formula
// (sum x_i^2 - n m^2)/(n - 1), m the mean. It can cancel badly.
func VarianceOnePass(x []float64) float64 {
	// region variance-one-pass
	s, q := 0.0, 0.0 // the sums of x_i and of x_i^2
	for _, xi := range x {
		s += xi
		q += float64(xi * xi)
	}
	n := float64(len(x))
	m := s / n
	return (q - float64(n*m*m)) / (n - 1) // two large numbers, nearly equal
	// endregion
}

// VarianceTwoPass returns the sample variance of x: first the mean, then the
// sum of the squares of x_i - m.
func VarianceTwoPass(x []float64) float64 {
	// region variance-two-pass
	n := float64(len(x))
	m := SumRecursive(x) / n
	q := 0.0
	for _, xi := range x {
		d := xi - m // small numbers, computed with a small error
		q += float64(d * d)
	}
	return q / (n - 1)
	// endregion
}
