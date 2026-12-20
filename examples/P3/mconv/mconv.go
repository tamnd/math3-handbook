// Package mconv computes the examples of P3 Chapter 11 on the convergence of
// martingales.
//
// It runs Pólya's urn and compares its draws with the exact beta-binomial
// law, counts the upcrossings of an interval by a path, follows the walk
// stopped at 1, the normalised sizes of a branching process, dyadic averages,
// the conditional probabilities of an event of the urn, and the likelihood
// ratios of two product laws.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package mconv

import (
	"math"
	"math/rand/v2"
	"sort"
)

// region polya
// PolyaPath runs Pólya's urn from r red and b blue balls for n draws. Each
// draw picks a ball uniformly and returns it with one more ball of its
// colour. The result holds the fractions of red balls M_0, ..., M_n.
func PolyaPath(rng *rand.Rand, r, b, n int) []float64 {
	m := make([]float64, n+1)
	red, total := r, r+b
	m[0] = float64(red) / float64(total)
	for k := 1; k <= n; k++ {
		if rng.IntN(total) < red {
			red++
		}
		total++
		m[k] = float64(red) / float64(total)
	}
	return m
}

// BetaBinomial returns the probability that k of the first n draws of the urn
// from r red and b blue balls are red:
// C(n, k) B(r + k, b + n - k) / B(r, b), with B the beta function.
func BetaBinomial(r, b, n, k int) float64 {
	if k < 0 || k > n {
		return 0
	}
	return math.Exp(lchoose(n, k) + lbeta(r+k, b+n-k) - lbeta(r, b))
}

// endregion

func lchoose(n, k int) float64 {
	a, _ := math.Lgamma(float64(n + 1))
	c, _ := math.Lgamma(float64(k + 1))
	d, _ := math.Lgamma(float64(n - k + 1))
	return a - c - d
}

func lbeta(a, b int) float64 {
	x, _ := math.Lgamma(float64(a))
	y, _ := math.Lgamma(float64(b))
	z, _ := math.Lgamma(float64(a + b))
	return x + y - z
}

// PolyaLimits returns the fraction M_n after n draws for runs urns from r red
// and b blue balls.
func PolyaLimits(rng *rand.Rand, r, b, n, runs int) []float64 {
	out := make([]float64, runs)
	for i := range out {
		red, total := r, r+b
		for range n {
			if rng.IntN(total) < red {
				red++
			}
			total++
		}
		out[i] = float64(red) / float64(total)
	}
	return out
}

// BetaCDF returns P(Y <= x) for Y with the beta law of integer parameters r
// and b, as the binomial tail P(Bin(r + b - 1, x) >= r).
func BetaCDF(x float64, r, b int) float64 {
	if x <= 0 {
		return 0
	}
	if x >= 1 {
		return 1
	}
	m := r + b - 1
	s := 0.0
	for j := r; j <= m; j++ {
		s += math.Exp(lchoose(m, j) + float64(j)*math.Log(x) + float64(m-j)*math.Log1p(-x))
	}
	return s
}

// KSBeta returns the Kolmogorov distance between the empirical law of xs and
// the beta law with parameters r and b.
func KSBeta(xs []float64, r, b int) float64 {
	s := append([]float64(nil), xs...)
	sort.Float64s(s)
	n := float64(len(s))
	d := 0.0
	for i, x := range s {
		f := BetaCDF(x, r, b)
		d = math.Max(d, math.Max(math.Abs(float64(i+1)/n-f), math.Abs(f-float64(i)/n)))
	}
	return d
}

// region upcrossings
// Upcrossings counts the completed upcrossings of [a, b] by the path x. An
// upcrossing starts at a time when the path is at most a, and it ends at the
// first later time when the path is at least b.
func Upcrossings(x []float64, a, b float64) int {
	count, below := 0, false
	for _, v := range x {
		if !below && v <= a {
			below = true
		} else if below && v >= b {
			count++
			below = false
		}
	}
	return count
}

// endregion

// WalkUpcrossings runs runs fair walks of n steps from 0 and returns the mean
// number of upcrossings of [a, b] and Doob's bound
// (E[(S_n - a)^+] - (-a)^+) / (b - a), which it computes exactly from the
// binomial law.
func WalkUpcrossings(rng *rand.Rand, n int, a, b float64, runs int) (mean, bound float64) {
	path := make([]float64, n+1)
	total := 0
	for range runs {
		s := 0.0
		for k := 1; k <= n; k++ {
			if rng.IntN(2) == 0 {
				s--
			} else {
				s++
			}
			path[k] = s
		}
		total += Upcrossings(path, a, b)
	}
	for j := 0; j <= n; j++ {
		v := float64(2*j-n) - a
		if v > 0 {
			bound += v * math.Exp(lchoose(n, j)-float64(n)*math.Ln2)
		}
	}
	return float64(total) / float64(runs), (bound - math.Max(-a, 0)) / (b - a)
}

// StoppedWalk runs runs fair walks from 0, stopped at the first visit to 1,
// for n steps. It returns the fraction of walks that have stopped, the mean of
// S at time n, and the mean of S over the walks that have not stopped.
func StoppedWalk(rng *rand.Rand, n, runs int) (stopped, mean, meanAlive float64) {
	alive, sumAll, sumAlive := 0, 0, 0
	for range runs {
		s := 0
		for k := 0; k < n && s < 1; k++ {
			if rng.IntN(2) == 0 {
				s--
			} else {
				s++
			}
		}
		sumAll += s
		if s < 1 {
			alive++
			sumAlive += s
		}
	}
	return 1 - float64(alive)/float64(runs), float64(sumAll) / float64(runs), float64(sumAlive) / float64(alive)
}

// ZeroProb returns P(S_n = 0) for the fair walk, which is also the chance
// that the walk stopped at 1 has not stopped by time n when n is even.
func ZeroProb(n int) float64 {
	if n%2 == 1 {
		return 0
	}
	return math.Exp(lchoose(n, n/2) - float64(n)*math.Ln2)
}

// Branching runs runs branching processes for n generations with the
// offspring law p0 = 1/4, p1 = 1/4, p2 = 1/2 of mean m = 5/4, and returns the
// mean and the variance of W_n = Z_n / m^n and the fraction of runs with Z_n = 0.
func Branching(rng *rand.Rand, n, runs int) (mean, variance, extinct float64) {
	s, s2, dead := 0.0, 0.0, 0
	for range runs {
		z := 1
		for range n {
			next := 0
			for range z {
				switch u := rng.IntN(4); {
				case u == 1:
					next++
				case u >= 2:
					next += 2
				}
			}
			z = next
			if z == 0 {
				break
			}
		}
		if z == 0 {
			dead++
		}
		w := float64(z) / math.Pow(1.25, float64(n))
		s += w
		s2 += w * w
	}
	mean = s / float64(runs)
	return mean, s2/float64(runs) - mean*mean, float64(dead) / float64(runs)
}

// ExtinctBy returns P(Z_n = 0) = G_n(0) for the offspring generating function
// G(s) = 1/4 + s/4 + s^2/2.
func ExtinctBy(n int) float64 {
	q := 0.0
	for range n {
		q = 0.25 + q/4 + q*q/2
	}
	return q
}

// DyadicMean returns the average of f over the dyadic interval of length
// 2^-n that holds u, from an antiderivative F of f.
func DyadicMean(F func(float64) float64, n int, u float64) float64 {
	h := math.Ldexp(1, -n)
	a := math.Floor(u/h) * h
	return (F(a+h) - F(a)) / h
}

// UrnAbove returns P(M_inf > 1/2) for Pólya's urn that now holds r red and b
// blue balls. The limit has the beta law with parameters r and b.
func UrnAbove(r, b int) float64 { return 1 - BetaCDF(0.5, r, b) }

// Likelihood returns, for runs samples X_1, ..., X_n of independent N(0, 1)
// variables, the mean of L_n and of sqrt(L_n), and the mean and the variance
// of log L_n, where L_n is the likelihood ratio of N(a_k, 1) to N(0, 1).
func Likelihood(rng *rand.Rand, a func(k int) float64, n, runs int) (meanL, meanSqrt, meanLog, varLog float64) {
	for range runs {
		l := 0.0
		for k := 1; k <= n; k++ {
			ak := a(k)
			l += ak*rng.NormFloat64() - ak*ak/2
		}
		meanL += math.Exp(l)
		meanSqrt += math.Exp(l / 2)
		meanLog += l
		varLog += l * l
	}
	r := float64(runs)
	meanLog /= r
	return meanL / r, meanSqrt / r, meanLog, varLog/r - meanLog*meanLog
}
