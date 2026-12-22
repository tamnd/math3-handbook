// Package pointproc simulates Poisson point processes and fits them to data,
// for Chapter 5 of P4. Each function takes its random generator, so a run is
// fixed by its seed.
package pointproc

import (
	"math"
	"math/rand/v2"
	"slices"
)

// Rng returns the generator of the book for a seed.
func Rng(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

// region sample
// PoissonNumber draws from the Poisson law of mean m. It inverts the
// distribution function for means up to 500 and adds independent draws for
// larger means, by superposition.
func PoissonNumber(rng *rand.Rand, m float64) int {
	n := 0
	for ; m > 500; m -= 500 {
		n += PoissonNumber(rng, 500)
	}
	u := rng.Float64()
	k, p := 0, math.Exp(-m)
	for cdf := p; u > cdf && p > 0; cdf += p {
		k++
		p *= m / float64(k)
	}
	return n + k
}

// Sample returns the points of a Poisson point process with an intensity
// measure of finite total mass m: a Poisson number of independent points,
// each drawn from the normalized intensity.
func Sample[P any](rng *rand.Rand, m float64, draw func(*rand.Rand) P) []P {
	pts := make([]P, PoissonNumber(rng, m))
	for i := range pts {
		pts[i] = draw(rng)
	}
	return pts
}

// endregion

// Point is a point of the plane.
type Point struct{ X, Y float64 }

// Square draws a uniform point of the unit square.
func Square(rng *rand.Rand) Point { return Point{rng.Float64(), rng.Float64()} }

// region thin
// Thin splits a list of points by independent coins: the point x goes to
// kept with the probability p(x), and to rest otherwise.
func Thin[P any](rng *rand.Rand, pts []P, p func(P) float64) (kept, rest []P) {
	for _, x := range pts {
		if rng.Float64() < p(x) {
			kept = append(kept, x)
		} else {
			rest = append(rest, x)
		}
	}
	return kept, rest
}

// SampleRate returns the points in [a, b] of a Poisson process with the rate
// function rate, which must be at most top: thin a process of rate top.
func SampleRate(rng *rand.Rand, a, b, top float64, rate func(float64) float64) []float64 {
	all := Sample(rng, top*(b-a), func(r *rand.Rand) float64 {
		return a + (b-a)*r.Float64()
	})
	t, _ := Thin(rng, all, func(x float64) float64 { return rate(x) / top })
	slices.Sort(t)
	return t
}

// endregion

// region changepoint
// TwoLevel is a fitted rate with the value R1 on [a, C) and R2 on [C, b].
type TwoLevel struct {
	C, R1, R2 float64
	N1, N2    int     // the numbers of points before C and from C on
	Gain      float64 // log-likelihood minus that of a constant rate
}

// level returns n ln(n/s), the largest value of n ln(r) - r s + n over r.
func level(n int, s float64) float64 {
	if n == 0 {
		return 0
	}
	return float64(n) * math.Log(float64(n)/s)
}

// FitTwoLevel maximizes the likelihood of a two-level rate on [a, b] over
// both rates and the change time, for sorted points x inside (a, b). With k
// points before C the profile is convex in C, so only the ends of the gaps
// between points can be best. At C = x[i] the point x[i] counts after the
// change or, for C right after x[i], before it. The gain is convex in k too, so
// a split of two points at one time is never the only best one.
func FitTwoLevel(x []float64, a, b float64) TwoLevel {
	n := len(x)
	best := TwoLevel{Gain: math.Inf(-1)}
	for i, c := range x {
		for k := i; k <= i+1; k++ {
			gain := level(k, c-a) + level(n-k, b-c) - level(n, b-a)
			if gain > best.Gain {
				best = TwoLevel{c, float64(k) / (c - a), float64(n-k) / (b - c), k, n - k, gain}
			}
		}
	}
	return best
}

// endregion

// Compound returns the value at time t of a compound Poisson process of rate
// lambda with the jump law of draw.
func Compound(rng *rand.Rand, lambda, t float64, draw func(*rand.Rand) float64) float64 {
	sum := 0.0
	for _, y := range Sample(rng, lambda*t, draw) {
		sum += y
	}
	return sum
}

// ShotNoise returns the sums over the points X <= t of exp(-(t-X)) for a
// Poisson process of rate lambda on [-20, last], at the times ts.
func ShotNoise(rng *rand.Rand, lambda float64, ts []float64) []float64 {
	last := slices.Max(ts)
	x := Sample(rng, lambda*(last+20), func(r *rand.Rand) float64 {
		return -20 + (last+20)*r.Float64()
	})
	out := make([]float64, len(ts))
	for j, t := range ts {
		for _, s := range x {
			if s <= t {
				out[j] += math.Exp(-(t - s))
			}
		}
	}
	return out
}

// Ruined runs an insurer with the start surplus u, the premium rate c, claims
// at the rate lambda and exponential claims of the given mean, for at most
// claims claims. It says whether the surplus falls below 0.
func Ruined(rng *rand.Rand, u, c, lambda, mean float64, claims int) bool {
	for range claims {
		u += c*rng.ExpFloat64()/lambda - mean*rng.ExpFloat64()
		if u < 0 {
			return true
		}
	}
	return false
}

// Close returns the number of gaps shorter than d between neighbours in the
// sorted list x.
func Close(x []float64, d float64) int {
	n := 0
	for i := 1; i < len(x); i++ {
		if x[i]-x[i-1] < d {
			n++
		}
	}
	return n
}

// Pearson returns the statistic of Pearson for observed and expected counts.
func Pearson(obs, exp []float64) float64 {
	x := 0.0
	for i := range obs {
		x += (obs[i] - exp[i]) * (obs[i] - exp[i]) / exp[i]
	}
	return x
}

// ChiTail returns the probability that a chi-squared variable with df degrees
// of freedom is above x, by the series of the incomplete gamma function.
func ChiTail(x float64, df int) float64 {
	a, y := float64(df)/2, x/2
	lg, _ := math.Lgamma(a + 1)
	term := math.Exp(a*math.Log(y) - y - lg)
	sum := 0.0
	for k := 1; term > 1e-17; k++ {
		sum += term
		term *= y / (a + float64(k))
	}
	return 1 - sum
}

// PoissonCells returns the probabilities under the Poisson law of mean m of
// the cells {0..cut[0]}, {cut[0]+1..cut[1]}, ..., {above the last cut}.
func PoissonCells(m float64, cut []int) []float64 {
	out := make([]float64, len(cut)+1)
	j, p, rest := 0, math.Exp(-m), 1.0
	for k := 0; k <= cut[len(cut)-1]; k++ {
		if k > cut[j] {
			j++
		}
		out[j] += p
		rest -= p
		p *= m / float64(k+1)
	}
	out[len(cut)] = rest
	return out
}

// MeanVar returns the sample mean and the sample variance.
func MeanVar(x []float64) (mean, v float64) {
	for _, y := range x {
		mean += y
	}
	mean /= float64(len(x))
	for _, y := range x {
		v += (y - mean) * (y - mean)
	}
	return mean, v / float64(len(x)-1)
}
