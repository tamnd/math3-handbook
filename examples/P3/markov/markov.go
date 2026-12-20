// Package markov computes the examples of P3 Chapter 12 on Markov processes.
//
// It runs the AR(1) chain, applies and composes kernels on a finite set,
// estimates hitting probabilities, builds Poisson processes by exponential
// gaps and by uniform order statistics, thins them, measures the gap that
// covers a fixed time, simulates a chain in continuous time from its
// Q-matrix, computes e^{tQ} by scaling and squaring, and runs an M/M/1 queue.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package markov

import (
	"math"
	"math/rand/v2"
	"sort"
)

// region ar1
// AR1Path runs the chain X_{k+1} = a X_k + e_{k+1} from x0 for n steps, with
// independent standard normal noise e_k. The result holds X_0, ..., X_n.
func AR1Path(rng *rand.Rand, a, x0 float64, n int) []float64 {
	x := make([]float64, n+1)
	x[0] = x0
	for k := 0; k < n; k++ {
		x[k+1] = a*x[k] + rng.NormFloat64()
	}
	return x
}

// endregion

// AR1Moments runs one AR(1) path for burn + n steps and returns the time
// averages of X_k and X_k^2 over the last n steps.
func AR1Moments(rng *rand.Rand, a float64, burn, n int) (mean, meanSq float64) {
	x := 0.0
	for k := 0; k < burn+n; k++ {
		x = a*x + rng.NormFloat64()
		if k >= burn {
			mean += x
			meanSq += x * x
		}
	}
	return mean / float64(n), meanSq / float64(n)
}

// KernelApply returns the function Pf(x) = sum_y P(x, y) f(y).
func KernelApply(p [][]float64, f []float64) []float64 {
	g := make([]float64, len(p))
	for x := range p {
		for y, q := range p[x] {
			g[x] += q * f[y]
		}
	}
	return g
}

// MeasureApply returns the measure (mu P)(y) = sum_x mu(x) P(x, y).
func MeasureApply(mu []float64, p [][]float64) []float64 {
	nu := make([]float64, len(p[0]))
	for x, m := range mu {
		for y, q := range p[x] {
			nu[y] += m * q
		}
	}
	return nu
}

// Compose returns the kernel (PQ)(x, z) = sum_y P(x, y) Q(y, z).
func Compose(p, q [][]float64) [][]float64 {
	r := make([][]float64, len(p))
	for x := range p {
		r[x] = make([]float64, len(q[0]))
		for y, a := range p[x] {
			for z, b := range q[y] {
				r[x][z] += a * b
			}
		}
	}
	return r
}

// HitBefore runs a walk on {0, ..., n} that steps up with probability p and
// down otherwise, from i, and returns the fraction of runs that reach n
// before 0.
func HitBefore(rng *rand.Rand, p float64, i, n, runs int) float64 {
	hits := 0
	for r := 0; r < runs; r++ {
		x := i
		for x > 0 && x < n {
			if rng.Float64() < p {
				x++
			} else {
				x--
			}
		}
		if x == n {
			hits++
		}
	}
	return float64(hits) / float64(runs)
}

// HitExact is the probability that the walk of HitBefore reaches n before 0
// from i, the harmonic function with h(0) = 0 and h(n) = 1.
func HitExact(p float64, i, n int) float64 {
	if p == 0.5 {
		return float64(i) / float64(n)
	}
	s := (1 - p) / p
	return (1 - math.Pow(s, float64(i))) / (1 - math.Pow(s, float64(n)))
}

// region poisson
// PoissonByGaps returns the arrival times in [0, T] of a Poisson process of
// rate lambda, built from independent exponential gaps.
func PoissonByGaps(rng *rand.Rand, lambda, T float64) []float64 {
	var t []float64
	s := rng.ExpFloat64() / lambda
	for s <= T {
		t = append(t, s)
		s += rng.ExpFloat64() / lambda
	}
	return t
}

// PoissonByOrder returns the arrival times in [0, T] of a Poisson process of
// rate lambda: first the number N of arrivals, with the Poisson law of mean
// lambda T, then N uniform points of [0, T] in increasing order.
func PoissonByOrder(rng *rand.Rand, lambda, T float64) []float64 {
	n := PoissonSample(rng, lambda*T)
	t := make([]float64, n)
	for i := range t {
		t[i] = T * rng.Float64()
	}
	sort.Float64s(t)
	return t
}

// PoissonSample draws from the Poisson law of mean m by inversion of its
// distribution function.
func PoissonSample(rng *rand.Rand, m float64) int {
	u := rng.Float64()
	k, p := 0, math.Exp(-m)
	cdf := p
	for u > cdf && p > 0 {
		k++
		p *= m / float64(k)
		cdf += p
	}
	return k
}

// endregion

// PoissonPMF is the Poisson probability e^{-m} m^k / k!.
func PoissonPMF(m float64, k int) float64 {
	lg, _ := math.Lgamma(float64(k + 1))
	return math.Exp(-m + float64(k)*math.Log(m) - lg)
}

// CountStats builds runs Poisson processes of rate lambda on [0, 2] by gaps
// (or by order statistics when byOrder is true). It returns the mean and the
// variance of N_1, the covariance of N_1 and N_2 - N_1, and the fraction of
// runs with N_1 = k for k = 0, ..., 5.
func CountStats(rng *rand.Rand, lambda float64, runs int, byOrder bool) (mean, variance, cov float64, freq [6]float64) {
	var s1, s2, s11, s12 float64
	for r := 0; r < runs; r++ {
		var t []float64
		if byOrder {
			t = PoissonByOrder(rng, lambda, 2)
		} else {
			t = PoissonByGaps(rng, lambda, 2)
		}
		n1 := sort.SearchFloat64s(t, 1)
		n2 := len(t) - n1
		if n1 < 6 {
			freq[n1]++
		}
		a, b := float64(n1), float64(n2)
		s1 += a
		s2 += b
		s11 += a * a
		s12 += a * b
	}
	k := float64(runs)
	mean = s1 / k
	variance = s11/k - mean*mean
	cov = s12/k - mean*s2/k
	for i := range freq {
		freq[i] /= k
	}
	return mean, variance, cov, freq
}

// Thin sends each arrival of t to the first output with probability p and
// to the second otherwise, by independent coins.
func Thin(rng *rand.Rand, t []float64, p float64) (first, second []float64) {
	for _, s := range t {
		if rng.Float64() < p {
			first = append(first, s)
		} else {
			second = append(second, s)
		}
	}
	return first, second
}

// ThinStats thins runs Poisson processes of rate lambda on [0, 1] with
// probability p. It returns the means and the variances of the two counts
// and their covariance.
func ThinStats(rng *rand.Rand, lambda, p float64, runs int) (m1, v1, m2, v2, cov float64) {
	var s1, s2, s11, s22, s12 float64
	for r := 0; r < runs; r++ {
		a, b := Thin(rng, PoissonByGaps(rng, lambda, 1), p)
		x, y := float64(len(a)), float64(len(b))
		s1 += x
		s2 += y
		s11 += x * x
		s22 += y * y
		s12 += x * y
	}
	k := float64(runs)
	m1, m2 = s1/k, s2/k
	return m1, s11/k - m1*m1, m2, s22/k - m2*m2, s12/k - m1*m2
}

// Inspection builds runs Poisson processes of rate lambda and returns the
// mean length of the gap that covers the time t, and the mean of the first
// gap. A gap that starts at 0 counts from 0.
func Inspection(rng *rand.Rand, lambda, t float64, runs int) (cover, first float64) {
	for r := 0; r < runs; r++ {
		prev := 0.0
		g := rng.ExpFloat64() / lambda
		first += g
		s := g
		for s <= t {
			prev = s
			s += rng.ExpFloat64() / lambda
		}
		cover += s - prev
	}
	return cover / float64(runs), first / float64(runs)
}

// region gillespie
// Gillespie runs the chain in continuous time with the Q-matrix q from the
// state x0 up to the time T. In the state x it waits an exponential time of
// rate -q[x][x], then jumps to y with probability q[x][y] / (-q[x][x]). The
// result holds the jump times (from 0) and the states entered at them.
func Gillespie(rng *rand.Rand, q [][]float64, x0 int, T float64) (times []float64, states []int) {
	t, x := 0.0, x0
	times, states = []float64{0}, []int{x0}
	for {
		rate := -q[x][x]
		if rate <= 0 {
			return times, states
		}
		t += rng.ExpFloat64() / rate
		if t > T {
			return times, states
		}
		u := rng.Float64() * rate
		y := -1
		for z, r := range q[x] {
			if z == x || r <= 0 {
				continue
			}
			y = z
			u -= r
			if u < 0 {
				break
			}
		}
		x = y
		times = append(times, t)
		states = append(states, x)
	}
}

// endregion

// TimeFractions returns the fraction of [0, T] that the path of Gillespie
// spends in each of the k states.
func TimeFractions(times []float64, states []int, T float64, k int) []float64 {
	f := make([]float64, k)
	for i, s := range times {
		end := T
		if i+1 < len(times) {
			end = times[i+1]
		}
		f[states[i]] += end - s
	}
	for i := range f {
		f[i] /= T
	}
	return f
}

// TransitionAt runs Gillespie runs times from x0 to the time t and returns
// the fraction of runs in each of the k states at t.
func TransitionAt(rng *rand.Rand, q [][]float64, x0 int, t float64, runs int) []float64 {
	f := make([]float64, len(q))
	for r := 0; r < runs; r++ {
		_, s := Gillespie(rng, q, x0, t)
		f[s[len(s)-1]]++
	}
	for i := range f {
		f[i] /= float64(runs)
	}
	return f
}

// ExpQ computes e^{tQ} by scaling and squaring: it halves tQ until its
// largest row sum is below 1/2, sums the Taylor series to 20 terms, and
// squares the result back.
func ExpQ(q [][]float64, t float64) [][]float64 {
	k := len(q)
	norm := 0.0
	for _, row := range q {
		s := 0.0
		for _, v := range row {
			s += math.Abs(v)
		}
		norm = math.Max(norm, s*t)
	}
	sq := 0
	for norm > 0.5 {
		norm /= 2
		sq++
	}
	a := make([][]float64, k)
	for i := range a {
		a[i] = make([]float64, k)
		for j := range a[i] {
			a[i][j] = q[i][j] * t / math.Pow(2, float64(sq))
		}
	}
	e := identity(k)
	term := identity(k)
	for n := 1; n <= 20; n++ {
		term = Compose(term, a)
		for i := range term {
			for j := range term[i] {
				term[i][j] /= float64(n)
				e[i][j] += term[i][j]
			}
		}
	}
	for ; sq > 0; sq-- {
		e = Compose(e, e)
	}
	return e
}

func identity(k int) [][]float64 {
	m := make([][]float64, k)
	for i := range m {
		m[i] = make([]float64, k)
		m[i][i] = 1
	}
	return m
}

// Stationary solves pi Q = 0 with sum pi = 1 by Gaussian elimination, with
// the last equation replaced by the sum.
func Stationary(q [][]float64) []float64 {
	k := len(q)
	a := make([][]float64, k)
	for i := range a {
		a[i] = make([]float64, k+1)
		for j := 0; j < k; j++ {
			a[i][j] = q[j][i]
		}
	}
	for j := 0; j <= k; j++ {
		a[k-1][j] = 1
	}
	for c := 0; c < k; c++ {
		p := c
		for r := c + 1; r < k; r++ {
			if math.Abs(a[r][c]) > math.Abs(a[p][c]) {
				p = r
			}
		}
		a[c], a[p] = a[p], a[c]
		for r := 0; r < k; r++ {
			if r != c {
				f := a[r][c] / a[c][c]
				for j := c; j <= k; j++ {
					a[r][j] -= f * a[c][j]
				}
			}
		}
	}
	pi := make([]float64, k)
	for i := range pi {
		pi[i] = a[i][k] / a[i][i]
	}
	return pi
}

// region mm1
// MM1 runs an M/M/1 queue that starts empty, with arrivals at rate lambda
// and service at rate mu, up to the time T. It serves the customers in
// order of arrival. It returns the time average of the number in the
// system, the mean time in the system of the customers who leave by T, the
// number of arrivals per unit time, and the fraction of time with k in the
// system for k = 0, ..., 4.
func MM1(rng *rand.Rand, lambda, mu, T float64) (meanQ, meanW, rate float64, frac [5]float64) {
	t := 0.0
	var queue []float64 // arrival times of the customers in the system
	nextA := rng.ExpFloat64() / lambda
	nextD := math.Inf(1)
	area, sumW, left, arrived := 0.0, 0.0, 0, 0
	for {
		next := math.Min(nextA, nextD)
		if next > T {
			next = T
		}
		n := len(queue)
		area += float64(n) * (next - t)
		if n < 5 {
			frac[n] += next - t
		}
		t = next
		if t >= T {
			break
		}
		if nextA <= nextD {
			queue = append(queue, t)
			arrived++
			if len(queue) == 1 {
				nextD = t + rng.ExpFloat64()/mu
			}
			nextA = t + rng.ExpFloat64()/lambda
		} else {
			sumW += t - queue[0]
			left++
			queue = queue[1:]
			if len(queue) > 0 {
				nextD = t + rng.ExpFloat64()/mu
			} else {
				nextD = math.Inf(1)
			}
		}
	}
	for i := range frac {
		frac[i] /= T
	}
	return area / T, sumW / float64(left), float64(arrived) / T, frac
}

// endregion
