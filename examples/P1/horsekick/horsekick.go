// Package horsekick fits a Poisson law to the horse kick data of Bortkiewicz,
// an example of P1 Chapter 5.
//
// Bortkiewicz counted the soldiers of the Prussian army killed by the kick of a
// horse, for each army corps and each year. In 200 corps-years there were 109
// years with no death, 65 with one, 22 with two, 3 with three and 1 with four.
// The Poisson law with the same mean predicts nearly the same counts.
package horsekick

import (
	"math"
	"math/rand/v2"
)

// Deaths[k] is the number of corps-years with exactly k deaths
// (Bortkiewicz 1898, pages 23 to 25).
var Deaths = []int{109, 65, 22, 3, 1}

// Poisson returns the Poisson probability e^{-lambda} lambda^k / k!.
func Poisson(lambda float64, k int) float64 {
	p := math.Exp(-lambda)
	for j := 1; j <= k; j++ {
		p *= lambda / float64(j)
	}
	return p
}

// Fit returns the number n of observations, the sample mean and the sample
// variance (with the divisor n) of a table of counts.
func Fit(counts []int) (n int, mean, variance float64) {
	// region fit
	s, s2 := 0.0, 0.0
	for k, c := range counts {
		n += c
		s += float64(k * c)      // the total number of events
		s2 += float64(k * k * c) // the sum of the squares
	}
	mean = s / float64(n)
	variance = s2/float64(n) - mean*mean
	// endregion
	return n, mean, variance
}

// Expected returns the counts that the Poisson law with the parameter lambda
// predicts among n observations, for the values 0, ..., m-2, and the count of
// the values at least m-1 in the last cell, so that the cells add up to n.
func Expected(n int, lambda float64, m int) []float64 {
	e := make([]float64, m)
	// region expected
	rest := float64(n)
	for k := 0; k < m-1; k++ {
		e[k] = float64(n) * Poisson(lambda, k) // n times P(X = k)
		rest -= e[k]
	}
	e[m-1] = rest // n times P(X >= m-1)
	// endregion
	return e
}

// Merge returns the counts of the values 0, ..., m-2, and the count of the
// values at least m-1 in the last cell.
func Merge(counts []int, m int) []int {
	c := make([]int, m)
	for k, x := range counts {
		c[min(k, m-1)] += x
	}
	return c
}

// ChiSquare returns the sum of (observed - expected)^2 / expected over the cells.
func ChiSquare(observed []int, expected []float64) float64 {
	s := 0.0
	for k, o := range observed {
		d := float64(o) - expected[k]
		s += d * d / expected[k]
	}
	return s
}

// Statistic fits a Poisson law to a table of counts and returns the sum of
// ChiSquare over m cells, the last of them for the values at least m-1.
func Statistic(counts []int, m int) float64 {
	n, mean, _ := Fit(counts)
	return ChiSquare(Merge(counts, m), Expected(n, mean, m))
}

// Sample draws one value of the Poisson law with the parameter lambda, by
// inversion of the distribution function.
func Sample(rng *rand.Rand, lambda float64) int {
	u := rng.Float64()
	k, p := 0, math.Exp(-lambda)
	f := p
	for u > f && k < 1000 {
		k++
		p *= lambda / float64(k)
		f += p
	}
	return k
}

// Exceed simulates reps tables of n values of the Poisson law with the
// parameter lambda. It returns the fraction of the tables whose Statistic
// over m cells is at least s.
func Exceed(rng *rand.Rand, lambda float64, n, m, reps int, s float64) float64 {
	hits := 0
	for range reps {
		counts := make([]int, m)
		for range n {
			counts[min(Sample(rng, lambda), m-1)]++
		}
		if Statistic(counts, m) >= s {
			hits++
		}
	}
	return float64(hits) / float64(reps)
}
