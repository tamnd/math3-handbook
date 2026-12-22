// Package projective computes the examples of P4 Chapter 1 on the
// Kolmogorov extension theorem.
//
// It has fair coin tosses and the Gaussian random walk of the opening, the
// Cholesky factor of a covariance matrix and the sampler of a centred
// Gaussian family at finitely many times, the probability of a cylinder for
// the Gaussian walk, the two consistency conditions for a family of laws on
// a finite set, the Gaussian density with a marginal by numerical
// integration, the laws of a Markov chain at finitely many times, and the
// Pólya urn with its Kolmogorov distance to the uniform law.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package projective

import (
	"errors"
	"math"
	"math/rand/v2"
	"slices"
	"sort"
)

// Tosses returns n fair coin tosses, 1 for a head and 0 for a tail.
func Tosses(rng *rand.Rand, n int) []int {
	xs := make([]int, n)
	for i := range xs {
		xs[i] = int(rng.Uint64() & 1)
	}
	return xs
}

// GaussianWalk returns S_1, ..., S_n, the partial sums of n independent
// standard normal steps.
func GaussianWalk(rng *rand.Rand, n int) []float64 {
	s := make([]float64, n)
	x := 0.0
	for i := range s {
		x += rng.NormFloat64()
		s[i] = x
	}
	return s
}

// region gaussian
// CovMatrix returns the matrix K with K[i][j] = k(t[i], t[j]).
func CovMatrix(t []float64, k func(s, u float64) float64) [][]float64 {
	K := make([][]float64, len(t))
	for i := range t {
		K[i] = make([]float64, len(t))
		for j := range t {
			K[i][j] = k(t[i], t[j])
		}
	}
	return K
}

// Cholesky returns the lower triangular matrix L with L L^T = K, for a
// symmetric positive definite matrix K.
func Cholesky(K [][]float64) ([][]float64, error) {
	n := len(K)
	L := make([][]float64, n)
	for i := range L {
		L[i] = make([]float64, i+1)
		for j := 0; j <= i; j++ {
			s := K[i][j]
			for k := 0; k < j; k++ {
				s -= L[i][k] * L[j][k]
			}
			if i == j {
				if s <= 0 {
					return nil, errors.New("projective: matrix not positive definite")
				}
				L[i][i] = math.Sqrt(s)
			} else {
				L[i][j] = s / L[j][j]
			}
		}
	}
	return L, nil
}

// GaussianSample returns L Z for a vector Z of independent standard normal
// variables. If L L^T = K, the result has the law N(0, K).
func GaussianSample(rng *rand.Rand, L [][]float64) []float64 {
	z := make([]float64, len(L))
	for i := range z {
		z[i] = rng.NormFloat64()
	}
	x := make([]float64, len(L))
	for i, row := range L {
		for j, l := range row {
			x[i] += l * z[j]
		}
	}
	return x
}

// endregion

// MinCov is the covariance function min(s, t) of the Gaussian walk and of
// Brownian motion.
func MinCov(s, t float64) float64 { return math.Min(s, t) }

// normCDF is the standard normal distribution function.
func normCDF(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// WalkCylinder returns P(S_s in [a1, b1], S_t in [a2, b2]) for s < t, where
// (S_u) is centred Gaussian with the covariance min(s, t). It integrates over
// the value x of S_s, with S_t - S_s independent of the law N(0, t - s), by
// the midpoint rule with n cells.
func WalkCylinder(s, t, a1, b1, a2, b2 float64, n int) float64 {
	h := (b1 - a1) / float64(n)
	sd, sg := math.Sqrt(s), math.Sqrt(t-s)
	p := 0.0
	for i := range n {
		x := a1 + (float64(i)+0.5)*h
		dens := math.Exp(-x*x/(2*s)) / (sd * math.Sqrt(2*math.Pi))
		p += dens * (normCDF((b2-x)/sg) - normCDF((a2-x)/sg)) * h
	}
	return p
}

// GaussianDensity returns the density at x of the law N(0, K), for a
// symmetric positive definite matrix K.
func GaussianDensity(x []float64, K [][]float64) (float64, error) {
	L, err := Cholesky(K)
	if err != nil {
		return 0, err
	}
	// Solve L y = x; then x^T K^{-1} x = |y|^2.
	y := make([]float64, len(x))
	q, logdet := 0.0, 0.0
	for i := range x {
		s := x[i]
		for k := 0; k < i; k++ {
			s -= L[i][k] * y[k]
		}
		y[i] = s / L[i][i]
		q += y[i] * y[i]
		logdet += math.Log(L[i][i])
	}
	d := float64(len(x))
	return math.Exp(-q/2-logdet) / math.Pow(2*math.Pi, d/2), nil
}

// IntegrateOut returns the integral of the density of N(0, K) over the
// coordinate i, at the point y of the other coordinates. It uses the
// trapezoid rule on [-r, r] with n cells.
func IntegrateOut(K [][]float64, i int, y []float64, r float64, n int) (float64, error) {
	x := make([]float64, len(y)+1)
	copy(x, y[:i])
	copy(x[i+1:], y[i:])
	h := 2 * r / float64(n)
	sum := 0.0
	for k := 0; k <= n; k++ {
		x[i] = -r + float64(k)*h
		f, err := GaussianDensity(x, K)
		if err != nil {
			return 0, err
		}
		if k == 0 || k == n {
			f /= 2
		}
		sum += f * h
	}
	return sum, nil
}

// Law is a law on {0, ..., M-1}^J for a list J of distinct times. P holds
// the masses in mixed radix M, with the first time as the leading digit.
type Law struct {
	Times []int
	M     int
	P     []float64
}

// digits writes the index c in radix m with k digits, the leading digit first.
func digits(c, m, k int) []int {
	d := make([]int, k)
	for i := k - 1; i >= 0; i-- {
		d[i] = c % m
		c /= m
	}
	return d
}

// index is the inverse of digits.
func index(d []int, m int) int {
	c := 0
	for _, x := range d {
		c = c*m + x
	}
	return c
}

// region consistency
// Drop returns the image of the law under the map that deletes the
// coordinate i: the masses are summed over the value at the time Times[i].
func (l Law) Drop(i int) Law {
	k := len(l.Times)
	times := slices.Delete(slices.Clone(l.Times), i, i+1)
	p := make([]float64, len(l.P)/l.M)
	for c, mass := range l.P {
		d := digits(c, l.M, k)
		p[index(slices.Delete(d, i, i+1), l.M)] += mass
	}
	return Law{times, l.M, p}
}

// Permute returns the image of the law under the map that puts the
// coordinates in the order perm: the new coordinate j is the old perm[j].
func (l Law) Permute(perm []int) Law {
	k := len(l.Times)
	times := make([]int, k)
	for j, q := range perm {
		times[j] = l.Times[q]
	}
	p := make([]float64, len(l.P))
	e := make([]int, k)
	for c, mass := range l.P {
		d := digits(c, l.M, k)
		for j, q := range perm {
			e[j] = d[q]
		}
		p[index(e, l.M)] += mass
	}
	return Law{times, l.M, p}
}

// Family gives a law on {0, ..., M-1}^J for each list J of distinct times.
type Family func(times []int) Law

// Inconsistency tests a family on the list of times J. It compares the law
// of J with deletions and swaps of the laws of shorter or reordered lists,
// for each coordinate and each pair of neighbours. It returns the largest
// difference of two masses, which is 0 for a consistent family.
func Inconsistency(f Family, times []int) float64 {
	l := f(times)
	worst := 0.0
	cmp := func(a, b Law) {
		for c := range a.P {
			worst = math.Max(worst, math.Abs(a.P[c]-b.P[c]))
		}
	}
	for i := range times {
		if len(times) > 1 {
			cmp(l.Drop(i), f(slices.Delete(slices.Clone(times), i, i+1)))
		}
		if i+1 < len(times) {
			perm := make([]int, len(times))
			for j := range perm {
				perm[j] = j
			}
			perm[i], perm[i+1] = i+1, i
			cmp(l.Permute(perm), f(l.Permute(perm).Times))
		}
	}
	return worst
}

// endregion

// matPow returns the n-th power of the square matrix p.
func matPow(p [][]float64, n int) [][]float64 {
	m := len(p)
	r := make([][]float64, m)
	for i := range r {
		r[i] = make([]float64, m)
		r[i][i] = 1
	}
	for range n {
		s := make([][]float64, m)
		for i := range s {
			s[i] = make([]float64, m)
			for k := range m {
				for j := range m {
					s[i][j] += r[i][k] * p[k][j]
				}
			}
		}
		r = s
	}
	return r
}

// MarkovFamily returns the family of the laws of (X_t, t in J) for the
// Markov chain on {0, ..., m-1} with the initial law mu and the transition
// matrix p. The times are distinct and at least 0, in any order.
func MarkovFamily(mu []float64, p [][]float64) Family {
	m := len(mu)
	return func(times []int) Law {
		k := len(times)
		order := make([]int, k)
		for i := range order {
			order[i] = i
		}
		sort.Slice(order, func(a, b int) bool { return times[order[a]] < times[order[b]] })
		sorted := make([]int, k)
		for j, q := range order {
			sorted[j] = times[q]
		}
		// The law at the sorted times, step by step with P^(t_j - t_{j-1}).
		probs := make([]float64, 1)
		probs[0] = 1
		prev := 0
		start := mu
		for j, t := range sorted {
			pj := matPow(p, t-prev)
			next := make([]float64, len(probs)*m)
			for c, mass := range probs {
				if j == 0 {
					for y := range m {
						for x := range m {
							next[y] += start[x] * pj[x][y]
						}
					}
					break
				}
				x := c % m
				for y := range m {
					next[c*m+y] += mass * pj[x][y]
				}
			}
			probs = next
			prev = t
		}
		// Back to the order of times: coordinate i of the result is sorted
		// coordinate inv[i].
		inv := make([]int, k)
		for j, q := range order {
			inv[q] = j
		}
		return Law{sorted, m, probs}.Permute(inv)
	}
}

// region polya
// PolyaFraction runs a Pólya urn for n draws, from one red and one black
// ball. Each draw returns the ball with one more ball of its colour. The
// result is the fraction of red balls after the n draws.
func PolyaFraction(rng *rand.Rand, n int) float64 {
	red, total := 1, 2
	for range n {
		if rng.IntN(total) < red {
			red++
		}
		total++
	}
	return float64(red) / float64(total)
}

// KSUniform returns the Kolmogorov distance sup |F_n(x) - x| between the
// empirical distribution function of xs and the uniform law on [0, 1].
func KSUniform(xs []float64) float64 {
	s := slices.Clone(xs)
	slices.Sort(s)
	n := float64(len(s))
	d := 0.0
	for i, x := range s {
		d = math.Max(d, math.Max(float64(i+1)/n-x, x-float64(i)/n))
	}
	return d
}

// endregion

// PolyaSequenceProb returns the probability that the first draws of the
// Pólya urn give the colours seq, 1 for red and 0 for black, as the product
// of the conditional probabilities of the draws.
func PolyaSequenceProb(seq []int) float64 {
	red, total := 1, 2
	p := 1.0
	for _, x := range seq {
		if x == 1 {
			p *= float64(red) / float64(total)
			red++
		} else {
			p *= float64(total-red) / float64(total)
		}
		total++
	}
	return p
}

// IncrementVariances samples paths of the Gaussian family with the
// covariance min(s, t) at the times k/n for k = 1, ..., n, and returns the
// sample variances of the n increments over the paths.
func IncrementVariances(rng *rand.Rand, n, paths int) ([]float64, error) {
	t := make([]float64, n)
	for k := range t {
		t[k] = float64(k+1) / float64(n)
	}
	L, err := Cholesky(CovMatrix(t, MinCov))
	if err != nil {
		return nil, err
	}
	sum := make([]float64, n)
	sq := make([]float64, n)
	for range paths {
		x := GaussianSample(rng, L)
		prev := 0.0
		for k, v := range x {
			d := v - prev
			sum[k] += d
			sq[k] += d * d
			prev = v
		}
	}
	v := make([]float64, n)
	m := float64(paths)
	for k := range v {
		mean := sum[k] / m
		v[k] = (sq[k] - m*mean*mean) / (m - 1)
	}
	return v, nil
}
