// Package drift computes the examples of P4 Chapter 3 on harmonic functions and drift conditions.
//
// It solves the system of the hitting probabilities of 0 on a truncated {0, 1, 2, ...} with a bound on the error,
// computes the drift of a test function at a state of a chain that is given by the rows of its transition matrix,
// and simulates a queue in discrete time until it empties.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a fixed seed prints the same numbers each
// time.
package drift

import (
	"math"
	"math/rand/v2"
)

// region hitting
// HitZero returns h[x] = P_x(tau_0 < tau_N) for x = 0, ..., N, for a chain on {0, 1, 2, ...} that steps from x >= 1
// up with the probability up(x) and down with the probability 1 - up(x), 0 < up(x) < 1. It solves h[0] = 1, h[N] = 0,
// and h[x] = up(x) h[x+1] + (1 - up(x)) h[x-1] by elimination: h[x] = a[x] h[x+1] + b[x], with a[0] = 0 and b[0] = 1.
// The probability to hit 0 from x lies between h[x] and h[x] + (1 - h[x]) psi(N), for each function psi >= 0 with
// psi(0) >= 1 that satisfies up(x) psi(x+1) + (1 - up(x)) psi(x-1) <= psi(x) at each x >= 1.
func HitZero(up func(x int) float64, N int) []float64 {
	a, b := make([]float64, N+1), make([]float64, N+1)
	b[0] = 1
	for x := 1; x < N; x++ {
		p, q := up(x), 1-up(x)
		a[x] = p / (1 - q*a[x-1])
		b[x] = q * b[x-1] / (1 - q*a[x-1])
	}
	h := make([]float64, N+1)
	for x := N - 1; x >= 0; x-- {
		h[x] = a[x]*h[x+1] + b[x]
	}
	return h
}

// endregion

// region drift
// Move is a transition of a chain on S: the next state and its probability.
type Move[S any] struct {
	To S
	P  float64
}

// Drift returns the drift PV(x) - V(x), the sum of P(x, y) (V(y) - V(x)) over the moves y from x. The function row
// lists the moves from each state.
func Drift[S any](row func(x S) []Move[S], V func(x S) float64, x S) float64 {
	d, v := 0.0, V(x)
	for _, m := range row(x) {
		d += m.P * (V(m.To) - v)
	}
	return d
}

// endregion

// QueueRow is the row function of the queue X' = max(X-1, 0) + A with A Poisson of mean rho. It lists the arrivals
// 0, ..., 60; for rho <= 2 the rest has a probability below 1e-60.
func QueueRow(rho float64) func(x int) []Move[int] {
	return ServerRow(rho, 1)
}

// ServerRow is the row function of the queue X' = max(X-s, 0) + A with s servers and A Poisson of mean rho.
func ServerRow(rho float64, s int) func(x int) []Move[int] {
	return func(x int) []Move[int] {
		ms := make([]Move[int], 0, 61)
		p := math.Exp(-rho)
		for a := 0; a <= 60; a++ {
			ms = append(ms, Move[int]{max(x-s, 0) + a, p})
			p *= rho / float64(a+1)
		}
		return ms
	}
}

// StepRow is the row function of a chain on the integers that steps from x up with the probability up(x) and down
// with the probability 1 - up(x).
func StepRow(up func(x int) float64) func(x int) []Move[int] {
	return func(x int) []Move[int] {
		p := up(x)
		return []Move[int]{{x + 1, p}, {x - 1, 1 - p}}
	}
}

// Point is a point of the lattice Z^3.
type Point [3]int

// WalkRow is the row function of the simple random walk on Z^3.
func WalkRow(x Point) []Move[Point] {
	ms := make([]Move[Point], 0, 6)
	for i := range 3 {
		for _, s := range []int{1, -1} {
			y := x
			y[i] += s
			ms = append(ms, Move[Point]{y, 1.0 / 6})
		}
	}
	return ms
}

// Power returns the function |x|^(-alpha) on Z^3, with the value 1 at 0.
func Power(alpha float64) func(x Point) float64 {
	return func(x Point) float64 {
		n := x[0]*x[0] + x[1]*x[1] + x[2]*x[2]
		if n == 0 {
			return 1
		}
		return math.Pow(float64(n), -alpha/2)
	}
}

// NearHalf returns the up probabilities min(1/2 + c/x, 3/4) for x >= 1, and 1 at 0.
func NearHalf(c float64) func(x int) float64 {
	return func(x int) float64 {
		if x == 0 {
			return 1
		}
		return min(0.5+c/float64(x), 0.75)
	}
}

// Poisson draws from the Poisson law of mean rho: the number of uniforms whose running product stays above
// exp(-rho).
func Poisson(rng *rand.Rand, rho float64) int {
	limit, k := math.Exp(-rho), 0
	for u := rng.Float64(); u > limit; u *= rng.Float64() {
		k++
	}
	return k
}

// region empty
// TimeToEmpty runs the queue X' = max(X-1, 0) + A, with A Poisson of mean rho < 1, from x until it is empty, and
// returns the number of steps.
func TimeToEmpty(rng *rand.Rand, rho float64, x int) int {
	n := 0
	for ; x > 0; n++ {
		x += Poisson(rng, rho) - 1
	}
	return n
}

// endregion

// MeanTimeToEmpty returns the mean of runs values of TimeToEmpty, and the standard error of the mean.
func MeanTimeToEmpty(rng *rand.Rand, rho float64, x, runs int) (mean, se float64) {
	var s, s2 float64
	for range runs {
		t := float64(TimeToEmpty(rng, rho, x))
		s += t
		s2 += t * t
	}
	r := float64(runs)
	mean = s / r
	return mean, math.Sqrt((s2/r - mean*mean) / r)
}

// QueueStationary returns the stationary law of the queue with rho < 1 on 0, ..., K. The chain goes down by at most 1,
// so pi(y) = pi(0) a(y) + sum over x = 1, ..., y+1 of pi(x) a(y-x+1) gives pi(y+1) from the values before it, with
// pi(0) = 1 - rho and a the Poisson probabilities.
func QueueStationary(rho float64, K int) []float64 {
	a := make([]float64, K+2)
	a[0] = math.Exp(-rho)
	for k := 1; k < len(a); k++ {
		a[k] = a[k-1] * rho / float64(k)
	}
	pi := make([]float64, K+1)
	pi[0] = 1 - rho
	for y := 0; y < K; y++ {
		s := pi[y] - pi[0]*a[y]
		for x := 1; x <= y; x++ {
			s -= pi[x] * a[y-x+1]
		}
		pi[y+1] = max(s/a[0], 0)
	}
	return pi
}
