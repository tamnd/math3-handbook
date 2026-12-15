// Package cubature holds the product rules on boxes and the Monte Carlo method
// of N2 Chapter 10 (alg:cubature, alg:monte-carlo-integral).
package cubature

import (
	"math"
	"math/rand/v2"
)

// Func is a real function of n real variables.
type Func func(x []float64) float64

// MidpointRule returns the nodes and weights of the composite midpoint rule
// on [0, 1] with k panels.
func MidpointRule(k int) (t, w []float64) {
	t, w = make([]float64, k), make([]float64, k)
	for j := range k {
		t[j] = (float64(j) + 0.5) / float64(k)
		w[j] = 1 / float64(k)
	}
	return t, w
}

// SimpsonRule returns the nodes and weights of the composite Simpson rule on
// [0, 1] with an even number k of panels.
func SimpsonRule(k int) (t, w []float64) {
	if k%2 != 0 {
		panic("cubature: Simpson needs an even number of panels")
	}
	t, w = make([]float64, k+1), make([]float64, k+1)
	for j := 0; j <= k; j++ {
		t[j] = float64(j) / float64(k)
		w[j] = 2.0 / (3 * float64(k)) // weights 1, 4, 2, 4, ..., 2, 4, 1 times 1/(3k)
		if j%2 == 1 {
			w[j] = 4.0 / (3 * float64(k))
		}
	}
	w[0], w[k] = 1/(3*float64(k)), 1/(3*float64(k))
	return t, w
}

// Product returns the product rule for f on the box with the lower corner a
// and the upper corner b, built from the rule on [0, 1] with the nodes t and
// the weights w. It uses len(t)^n points in dimension n = len(a).
func Product(f Func, a, b, t, w []float64) float64 {
	// region product
	n, m := len(a), len(t)
	vol := 1.0
	for i := range n {
		vol *= b[i] - a[i]
	}
	j := make([]int, n) // the index of the node in each coordinate
	x := make([]float64, n)
	s := 0.0
	for {
		wt := 1.0
		for i := range n {
			x[i] = a[i] + t[j[i]]*(b[i]-a[i])
			wt *= w[j[i]]
		}
		s += wt * f(x)
		i := 0 // step to the next index, like a counter with n digits
		for i < n && j[i] == m-1 {
			j[i] = 0
			i++
		}
		if i == n {
			return vol * s
		}
		j[i]++
	}
	// endregion
}

// MonteCarlo returns the Monte Carlo estimate of the integral of f over the
// box with corners a and b from N uniform random points, and its standard
// error. The mean and the variance are updated one point at a time.
func MonteCarlo(f Func, a, b []float64, N int, r *rand.Rand) (est, se float64) {
	// region montecarlo
	n := len(a)
	vol := 1.0
	for i := range n {
		vol *= b[i] - a[i]
	}
	x := make([]float64, n)
	mean, m2 := 0.0, 0.0 // the mean of the values so far, and N-1 times their variance
	for k := 1; k <= N; k++ {
		for i := range n {
			x[i] = a[i] + r.Float64()*(b[i]-a[i])
		}
		y := f(x)
		d := y - mean
		mean += d / float64(k)
		m2 += d * (y - mean)
	}
	s := math.Sqrt(m2 / float64(N-1)) // the sample standard deviation
	return vol * mean, vol * s / math.Sqrt(float64(N))
	// endregion
}
