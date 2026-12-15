// Package stieltjes computes Riemann-Stieltjes sums and the variation of a
// sampled function, as in N3 Chapter 12 (alg:bv-variation and
// alg:bv-rs-sum). A partition is a slice x of increasing points
// x_0 < x_1 < ... < x_m, and its tags are a slice t of m points with t_i in
// the piece [x_{i-1}, x_i] (index i-1 in the slice).
package stieltjes

import "errors"

// ErrTags reports tags that do not match the partition.
var ErrTags = errors.New("stieltjes: the tags do not match the partition")

// Uniform returns the partition of [a, b] into n pieces of equal length.
func Uniform(a, b float64, n int) []float64 {
	x := make([]float64, n+1)
	for i := range x {
		x[i] = a + (b-a)*float64(i)/float64(n)
	}
	x[n] = b
	return x
}

// Tags returns the tags t_i = x_{i-1} + theta (x_i - x_{i-1}) with theta in
// [0, 1]: theta = 0 gives the left ends, 0.5 the midpoints and 1 the right
// ends.
func Tags(x []float64, theta float64) []float64 {
	t := make([]float64, len(x)-1)
	for i := range t {
		t[i] = x[i] + theta*(x[i+1]-x[i])
	}
	return t
}

// Variation returns V(f, P), the sum of |f(x_i) - f(x_{i-1})| over the
// pieces of the partition x.
func Variation(f func(float64) float64, x []float64) float64 {
	// region variation
	v := 0.0
	prev := f(x[0])
	for _, xi := range x[1:] {
		cur := f(xi)
		if cur > prev {
			v += cur - prev
		} else {
			v += prev - cur
		}
		prev = cur
	}
	// endregion
	return v
}

// RSSum returns the Riemann-Stieltjes sum of f against the integrator alpha
// for the partition x with the tags t: the sum of
// f(t_i) (alpha(x_i) - alpha(x_{i-1})).
func RSSum(f, alpha func(float64) float64, x, t []float64) (float64, error) {
	if len(x) < 2 || len(t) != len(x)-1 {
		return 0, ErrTags
	}
	// region rs-sum
	s := 0.0
	prev := alpha(x[0])
	for i, ti := range t {
		if ti < x[i] || ti > x[i+1] {
			return 0, ErrTags
		}
		cur := alpha(x[i+1])
		s += f(ti) * (cur - prev)
		prev = cur
	}
	// endregion
	return s, nil
}
