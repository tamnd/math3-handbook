// Package chains computes the examples of P4 Chapter 2 on Markov chains on countable spaces.
//
// It fits the two-state chain of wet and dry winter days at Los Angeles, simulates chains on the integers from a
// step rule, measures the visits in the excursions from a state, computes the stationary law of a birth and death
// chain on the natural numbers with a bound on the error of the truncation, and gives the exact tail of the return
// time of the simple random walk.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a fixed seed prints the same numbers each
// time.
package chains

import (
	"math"
	"math/rand/v2"
	"time"

	"github.com/tamnd/math3-handbook/examples/P4/data"
)

// Step draws the next state of a chain from the state x.
type Step func(rng *rand.Rand, x int) int

// region simulate
// Simulate runs the chain with the step rule step from x0 for n steps. The result holds X_0, ..., X_n.
func Simulate(rng *rand.Rand, step Step, x0, n int) []int {
	x := make([]int, n+1)
	x[0] = x0
	for k := 0; k < n; k++ {
		x[k+1] = step(rng, x[k])
	}
	return x
}

// endregion

// TwoState is the chain on {0, 1}, with 0 for a dry day and 1 for a wet day. It goes from 0 to 1 with the
// probability a and from 1 to 0 with the probability b.
func TwoState(a, b float64) Step {
	return func(rng *rand.Rand, x int) int {
		u := rng.Float64()
		if x == 0 {
			if u < a {
				return 1
			}
			return 0
		}
		if u < b {
			return 0
		}
		return 1
	}
}

// ReflectedWalk is the walk on {0, 1, 2, ...} that steps up with the probability p and down with the probability
// 1 - p, and stays at 0 when it would step below 0.
func ReflectedWalk(p float64) Step {
	return func(rng *rand.Rand, x int) int {
		if rng.Float64() < p {
			return x + 1
		}
		if x == 0 {
			return 0
		}
		return x - 1
	}
}

// WalkZ is the walk on the integers that steps up with the probability p and down with the probability 1 - p.
func WalkZ(p float64) Step {
	return func(rng *rand.Rand, x int) int {
		if rng.Float64() < p {
			return x + 1
		}
		return x - 1
	}
}

// Ehrenfest is the urn chain with n balls: the state is the number of balls in the first urn, and at each step one
// ball, chosen uniformly, moves to the other urn.
func Ehrenfest(n int) Step {
	return func(rng *rand.Rand, x int) int {
		if rng.IntN(n) < x {
			return x - 1
		}
		return x + 1
	}
}

// Fit returns the transition probabilities a = n01 / (n00 + n01) and b = n10 / (n10 + n11) of the two-state chain
// from the counts n[i][j] of the pairs of consecutive days, with 0 for dry and 1 for wet.
func Fit(n [2][2]int) (a, b float64) {
	a = float64(n[0][1]) / float64(n[0][0]+n[0][1])
	b = float64(n[1][0]) / float64(n[1][0]+n[1][1])
	return a, b
}

// Winters cuts the days into runs of consecutive days, one for each winter, and returns 1 for a wet day and 0 for
// a dry day.
func Winters(days []data.Day) [][]int {
	var out [][]int
	var cur []int
	for k, d := range days {
		if k > 0 && d.Date.Sub(days[k-1].Date) != 24*time.Hour {
			out = append(out, cur)
			cur = nil
		}
		s := 0
		if d.Wet() {
			s = 1
		}
		cur = append(cur, s)
	}
	return append(out, cur)
}

// Spells returns the lengths of the complete runs of the state s in the path x: the runs that have a day of the
// other state on both sides. A run at the start or the end of x does not count, since its length is cut.
func Spells(x []int, s int) []int {
	var out []int
	for i := 0; i < len(x); {
		j := i
		for j < len(x) && x[j] == x[i] {
			j++
		}
		if x[i] == s && i > 0 && j < len(x) {
			out = append(out, j-i)
		}
		i = j
	}
	return out
}

// Mean returns the mean of the integers v.
func Mean(v []int) float64 {
	s := 0
	for _, x := range v {
		s += x
	}
	return float64(s) / float64(len(v))
}

// Fraction returns the fraction of the times k < len(x) - 1 with x[k] == y.
func Fraction(x []int, y int) float64 {
	c := 0
	for _, v := range x[:len(x)-1] {
		if v == y {
			c++
		}
	}
	return float64(c) / float64(len(x)-1)
}

// TimeAverage returns (1/n) (f(X_0) + ... + f(X_{n-1})) for the path X_0, ..., X_n.
func TimeAverage(x []int, f func(int) float64) float64 {
	s := 0.0
	for _, v := range x[:len(x)-1] {
		s += f(v)
	}
	return s / float64(len(x)-1)
}

// region excursion-measure
// ExcursionMeasure runs the chain from x until it has come back to x runs times. It returns the mean number of
// visits to each state y in one excursion, counting the time 0 and not the return, and the mean length of an
// excursion, which estimates the mean return time m_x.
func ExcursionMeasure(rng *rand.Rand, step Step, x, runs int) (mu map[int]float64, meanLen float64) {
	mu = map[int]float64{}
	steps := 0
	for r := 0; r < runs; r++ {
		y := x
		for {
			mu[y]++
			y = step(rng, y)
			steps++
			if y == x {
				break
			}
		}
	}
	for y := range mu {
		mu[y] /= float64(runs)
	}
	return mu, float64(steps) / float64(runs)
}

// endregion

// region stationary-truncated
// StationaryTruncated returns the stationary law of the birth and death chain on {0, 1, 2, ...} with the up
// probabilities p(k) and the down probabilities q(k), cut at the state K, and a bound on its total variation
// distance from the true law. The caller gives r < 1 with p(k) / q(k+1) <= r for each k >= K. The weights are
// w_0 = 1 and w_k = w_{k-1} p(k-1) / q(k); their tail beyond K is at most T = w_K r / (1 - r), and the distance is
// at most T / (W + T), where W = w_0 + ... + w_K.
func StationaryTruncated(p, q func(k int) float64, K int, r float64) (pi []float64, bound float64) {
	w := make([]float64, K+1)
	w[0] = 1
	W := 1.0
	for k := 1; k <= K; k++ {
		w[k] = w[k-1] * p(k-1) / q(k)
		W += w[k]
	}
	for k := range w {
		w[k] /= W
	}
	T := w[K] * W * r / (1 - r)
	return w, T / (W + T)
}

// endregion

// ReturnTail returns P_0(tau_0^+ > 2n) for n = 0, ..., m for the simple random walk on the integers, which is
// binom(2n, n) / 4^n.
func ReturnTail(m int) []float64 {
	u := make([]float64, m+1)
	u[0] = 1
	for n := 1; n <= m; n++ {
		u[n] = u[n-1] * float64(2*n-1) / float64(2*n)
	}
	return u
}

// ReturnTimes runs the simple random walk from 0 for runs excursions and returns the return times, capped at cap:
// an excursion longer than cap is stopped and recorded as cap + 1.
func ReturnTimes(rng *rand.Rand, runs, cap int) []int {
	out := make([]int, runs)
	step := WalkZ(0.5)
	for r := range out {
		x, n := step(rng, 0), 1
		for x != 0 && n <= cap {
			x = step(rng, x)
			n++
		}
		out[r] = n
	}
	return out
}

// TwoStatePower returns the matrix P^n of the two-state chain with the probabilities a and b, by the formula
// P^n = Pi + (1 - a - b)^n (I - Pi), where the rows of Pi are the stationary law (b, a) / (a + b).
func TwoStatePower(a, b float64, n int) [2][2]float64 {
	l := math.Pow(1-a-b, float64(n))
	p0, p1 := b/(a+b), a/(a+b)
	return [2][2]float64{
		{p0 + l*p1, p1 - l*p1},
		{p0 - l*p0, p1 + l*p0},
	}
}

// SimulateWinters draws one path of the chain TwoState(a, b) for each length in lengths. Each path starts from the
// stationary law, wet with the probability a / (a + b), as a model of a set of winters of these lengths.
func SimulateWinters(rng *rand.Rand, a, b float64, lengths []int) [][]int {
	out := make([][]int, len(lengths))
	for i, n := range lengths {
		x0 := 0
		if rng.Float64() < a/(a+b) {
			x0 = 1
		}
		out[i] = Simulate(rng, TwoState(a, b), x0, n-1)
	}
	return out
}
