// Package martingale computes the examples of P3 Chapter 10 on martingales
// in discrete time.
//
// It plays betting strategies against a fair coin, computes ruin
// probabilities and mean durations by the formulas of optional stopping and by
// the linear equations of first-step analysis, computes the mean waiting time
// of a word by the casino formula, and simulates exit times, Doob's maximal
// inequality and the Azuma-Hoeffding inequality.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package martingale

import (
	"math"
	"math/rand/v2"
)

// sign returns +1 or -1 with probability 1/2 each.
func sign(rng *rand.Rand) int {
	if rng.IntN(2) == 0 {
		return -1
	}
	return 1
}

// Strategy names a way to bet one round of a fair game. Given the round n
// (from 1) and the gain so far, it returns the stake, or 0 to stop playing.
type Strategy func(n, gain int) int

// Flat bets 1 for rounds rounds.
func Flat(rounds int) Strategy {
	return func(n, gain int) int {
		if n > rounds {
			return 0
		}
		return 1
	}
}

// StopAhead bets 1 until the gain is 1, or for at most rounds rounds.
func StopAhead(rounds int) Strategy {
	return func(n, gain int) int {
		if n > rounds || gain >= 1 {
			return 0
		}
		return 1
	}
}

// Doubling bets 1, 2, 4, ... until the first win, for at most rounds bets.
func Doubling(rounds int) Strategy {
	return func(n, gain int) int {
		if n > rounds || gain >= 1 {
			return 0
		}
		return 1 << (n - 1)
	}
}

// Play runs the strategy runs times against fair coins, and returns the mean
// final gain, the fraction of runs that end with a positive gain, and the
// smallest gain seen.
func Play(rng *rand.Rand, s Strategy, runs int) (mean, ahead float64, worst int) {
	sum := 0.0
	won := 0
	worst = math.MaxInt
	for range runs {
		gain := 0
		for n := 1; ; n++ {
			h := s(n, gain)
			if h == 0 {
				break
			}
			gain += h * sign(rng)
		}
		sum += float64(gain)
		if gain > 0 {
			won++
		}
		worst = min(worst, gain)
	}
	return sum / float64(runs), float64(won) / float64(runs), worst
}

// RuinProb returns the probability that a walk with up-steps of probability p
// and down-steps of probability q = 1 - p, started at i, hits 0 before N.
// The martingales S_n (p = 1/2) and (q/p)^S_n (p != 1/2) give it.
func RuinProb(i, N int, p float64) float64 {
	if p == 0.5 {
		return 1 - float64(i)/float64(N)
	}
	rho := (1 - p) / p
	return (math.Pow(rho, float64(i)) - math.Pow(rho, float64(N))) / (1 - math.Pow(rho, float64(N)))
}

// MeanDuration returns the mean number of steps of the same game. The
// martingales S_n^2 - n (p = 1/2) and S_n - (p - q)n (p != 1/2) give it.
func MeanDuration(i, N int, p float64) float64 {
	if p == 0.5 {
		return float64(i * (N - i))
	}
	q := 1 - p
	r := RuinProb(i, N, p)
	// E[S_tau] = i + (p - q) E[tau], and E[S_tau] = N (1 - r).
	return (float64(N)*(1-r) - float64(i)) / (p - q)
}

// RuinLinear solves the equations of first-step analysis, r_0 = 1, r_N = 0,
// r_i = p r_{i+1} + q r_{i-1}, and k_0 = k_N = 0, k_i = 1 + p k_{i+1} + q
// k_{i-1}, by elimination on the tridiagonal system. It returns r and k.
func RuinLinear(N int, p float64) (r, k []float64) {
	q := 1 - p
	solve := func(rhs float64, left, right float64) []float64 {
		// Unknowns x_1..x_{N-1}: -q x_{i-1} + x_i - p x_{i+1} = rhs, with the
		// boundary values x_0 = left and x_N = right.
		n := N - 1
		c := make([]float64, n) // modified upper diagonal
		d := make([]float64, n) // modified right side
		for j := range n {
			b := rhs
			if j == 0 {
				b += q * left
			}
			if j == n-1 {
				b += p * right
			}
			den := 1.0
			if j > 0 {
				den = 1 - (-q)*c[j-1]
				b -= (-q) * d[j-1]
			}
			c[j] = -p / den
			d[j] = b / den
		}
		x := make([]float64, N+1)
		x[0], x[N] = left, right
		for j := n - 1; j >= 0; j-- {
			x[j+1] = d[j]
			if j < n-1 {
				x[j+1] -= c[j] * x[j+2]
			}
		}
		return x
	}
	return solve(0, 1, 0), solve(1, 0, 0)
}

// SimulateRuin plays the game runs times from i, and returns the fraction of
// ruins and the mean duration.
func SimulateRuin(rng *rand.Rand, i, N int, p float64, runs int) (ruin, duration float64) {
	ruined, steps := 0, 0
	for range runs {
		s := i
		for s > 0 && s < N {
			if rng.Float64() < p {
				s++
			} else {
				s--
			}
			steps++
		}
		if s == 0 {
			ruined++
		}
	}
	return float64(ruined) / float64(runs), float64(steps) / float64(runs)
}

// region waiting-word
// Overlaps returns the lengths j = 1, ..., len(w) for which the first j letters
// of w equal its last j letters. The length len(w) is always one of them.
func Overlaps(w string) []int {
	var out []int
	for j := 1; j <= len(w); j++ {
		if w[:j] == w[len(w)-j:] {
			out = append(out, j)
		}
	}
	return out
}

// WaitingTime returns the mean number of letters until the word w first
// appears in a sequence of independent letters, uniform on an alphabet of m
// letters. By the casino of gamblers it is the sum of m^j over the overlaps j.
func WaitingTime(w string, m uint64) uint64 {
	var t uint64
	for _, j := range Overlaps(w) {
		p := uint64(1)
		for range j {
			p *= m
		}
		t += p
	}
	return t
}

// endregion

// SimulateWaiting draws uniform letters from alphabet until w appears, runs
// times, and returns the mean waiting time.
func SimulateWaiting(rng *rand.Rand, w, alphabet string, runs int) float64 {
	total := 0
	buf := make([]byte, 0, 64)
	for range runs {
		buf = buf[:0]
		n := 0
		for {
			buf = append(buf, alphabet[rng.IntN(len(alphabet))])
			n++
			if len(buf) >= len(w) && string(buf[len(buf)-len(w):]) == w {
				break
			}
			if len(buf) == cap(buf) {
				buf = append(buf[:0], buf[len(buf)-len(w)+1:]...)
			}
		}
		total += n
	}
	return float64(total) / float64(runs)
}

// ExitTime runs a walk from 0 with steps uniform on [-1, 1] until it leaves
// (-a, b), runs times. It returns the mean exit time, and the means of S_tau
// and S_tau^2.
func ExitTime(rng *rand.Rand, a, b float64, runs int) (meanTau, meanS, meanS2 float64) {
	for range runs {
		s, n := 0.0, 0
		for s > -a && s < b {
			s += 2*rng.Float64() - 1
			n++
		}
		meanTau += float64(n)
		meanS += s
		meanS2 += s * s
	}
	r := float64(runs)
	return meanTau / r, meanS / r, meanS2 / r
}

// MaxAbsWalk simulates runs fair walks of n steps, and returns for each
// level in levels the fraction of walks with max_{k<=n} |S_k| >= level, and the
// mean of |S_n| and of max_{k<=n} S_k^2.
func MaxAbsWalk(rng *rand.Rand, n, runs int, levels []int) (tail []float64, meanAbs, meanMax2 float64) {
	tail = make([]float64, len(levels))
	for range runs {
		s, m := 0, 0
		for range n {
			s += sign(rng)
			m = max(m, s, -s)
		}
		for j, l := range levels {
			if m >= l {
				tail[j]++
			}
		}
		meanAbs += math.Abs(float64(s))
		meanMax2 += float64(m * m)
	}
	for j := range tail {
		tail[j] /= float64(runs)
	}
	return tail, meanAbs / float64(runs), meanMax2 / float64(runs)
}

// AbsMeanWalk returns E|S_n| for a fair walk of n steps, exactly.
func AbsMeanWalk(n int) float64 {
	// P(S_n = n - 2j) = C(n, j) / 2^n.
	lc := func(j int) float64 {
		a, _ := math.Lgamma(float64(n + 1))
		b, _ := math.Lgamma(float64(j + 1))
		c, _ := math.Lgamma(float64(n - j + 1))
		return a - b - c - float64(n)*math.Ln2
	}
	e := 0.0
	for j := 0; j <= n; j++ {
		e += math.Abs(float64(n-2*j)) * math.Exp(lc(j))
	}
	return e
}

// EmptyBins throws m balls into n bins, runs times, and returns the counts
// of empty bins.
func EmptyBins(rng *rand.Rand, m, n, runs int) []int {
	out := make([]int, runs)
	full := make([]bool, n)
	for r := range runs {
		clear(full)
		empty := n
		for range m {
			b := rng.IntN(n)
			if !full[b] {
				full[b] = true
				empty--
			}
		}
		out[r] = empty
	}
	return out
}

// TailFrom returns the fraction of xs with x - mean >= s, for each s.
func TailFrom(xs []int, mean float64, ss []float64) []float64 {
	t := make([]float64, len(ss))
	for _, x := range xs {
		for j, s := range ss {
			if float64(x)-mean >= s {
				t[j]++
			}
		}
	}
	for j := range t {
		t[j] /= float64(len(xs))
	}
	return t
}

// Azuma returns the bound exp(-s^2 / (2 sum c_k^2)) for n increments bounded
// by c.
func Azuma(s, c float64, n int) float64 {
	return math.Exp(-s * s / (2 * c * c * float64(n)))
}

// Polya runs Polya's urn from one red and one blue ball for n draws, runs
// times, and returns the mean and the variance of the fraction of red balls.
func Polya(rng *rand.Rand, n, runs int) (mean, variance float64) {
	for range runs {
		red, total := 1, 2
		for range n {
			if rng.IntN(total) < red {
				red++
			}
			total++
		}
		f := float64(red) / float64(total)
		mean += f
		variance += f * f
	}
	mean /= float64(runs)
	return mean, variance/float64(runs) - mean*mean
}
