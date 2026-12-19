// Package condexp computes the examples of P3 Chapter 9 on conditional
// expectation.
//
// It computes conditional expectations on a finite probability space given a
// partition, the averages of a function on the dyadic cells of [0, 1), the
// tosses of a coin with a random bias, the binned regression of a Gaussian
// pair, a pair given by a probability kernel, and the Kalman filter for a
// linear Gaussian model in one dimension.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package condexp

import (
	"math"
	"math/rand/v2"
)

// region partition
// CondExp returns E[X | G] on a finite probability space. The outcome i has
// the probability p[i] and the value x[i], and lies in the cell cell[i] of the
// partition that generates G. The result has one value for each outcome: the
// average of X on its cell, weighted by p. Cells of probability 0 get 0.
func CondExp(p, x []float64, cell []int) []float64 {
	mass := map[int]float64{}
	sum := map[int]float64{}
	for i := range p {
		mass[cell[i]] += p[i]
		sum[cell[i]] += p[i] * x[i]
	}
	out := make([]float64, len(p))
	for i := range p {
		if m := mass[cell[i]]; m > 0 {
			out[i] = sum[cell[i]] / m
		}
	}
	return out
}

// Defect returns the largest value of |E[X 1_C] - E[Y 1_C]| over the cells C
// of the partition. It is 0 exactly when Y satisfies the defining property of
// E[X | G] on the generating sets of G.
func Defect(p, x, y []float64, cell []int) float64 {
	d := map[int]float64{}
	for i := range p {
		d[cell[i]] += p[i] * (x[i] - y[i])
	}
	worst := 0.0
	for _, v := range d {
		worst = math.Max(worst, math.Abs(v))
	}
	return worst
}

// Refines reports whether each cell of fine lies inside one cell of coarse,
// that is, whether the σ-algebra of coarse is contained in that of fine.
func Refines(fine, coarse []int) bool {
	of := map[int]int{}
	for i := range fine {
		if c, ok := of[fine[i]]; ok && c != coarse[i] {
			return false
		}
		of[fine[i]] = coarse[i]
	}
	return true
}

// endregion

// Opening is the function X(ω) = ω + sin(4πω)/2 on [0, 1) of Section 9.1.
func Opening(w float64) float64 { return w + math.Sin(4*math.Pi*w)/2 }

// openingPrimitive is an antiderivative of Opening.
func openingPrimitive(w float64) float64 { return w*w/2 - math.Cos(4*math.Pi*w)/(8*math.Pi) }

// DyadicAverages returns the averages of Opening on the 2^k cells
// [j/2^k, (j+1)/2^k), computed exactly from an antiderivative.
func DyadicAverages(k int) []float64 {
	n := 1 << k
	out := make([]float64, n)
	for j := range out {
		a, b := float64(j)/float64(n), float64(j+1)/float64(n)
		out[j] = (openingPrimitive(b) - openingPrimitive(a)) / (b - a)
	}
	return out
}

// DyadicError returns the L^2 distance between Opening and its averages on the
// 2^k dyadic cells, by Simpson's rule with 64 panels on each cell.
func DyadicError(k int) float64 {
	avg := DyadicAverages(k)
	n := len(avg)
	h := 1 / float64(n)
	s := 0.0
	for j, c := range avg {
		a := float64(j) * h
		f := func(w float64) float64 { d := Opening(w) - c; return d * d }
		s += simpson(f, a, a+h, 64)
	}
	return math.Sqrt(s)
}

func simpson(f func(float64) float64, a, b float64, m int) float64 {
	h := (b - a) / float64(m)
	s := f(a) + f(b)
	for i := 1; i < m; i++ {
		w := 4.0
		if i%2 == 0 {
			w = 2
		}
		s += w * f(a+float64(i)*h)
	}
	return s * h / 3
}

// BiasRuns simulates runs of a coin whose bias U is uniform on (0, 1): in each
// run it draws U and then n tosses, independent given U. It returns the
// fraction of runs whose first two tosses are both heads, and, among the runs
// whose first n - 1 tosses are all heads, the fraction whose toss n is a head.
func BiasRuns(rng *rand.Rand, n, runs int) (both, next float64) {
	var nBoth, nPrefix, nNext int
	for r := 0; r < runs; r++ {
		u := rng.Float64()
		allHeads := true
		for i := 0; i < n; i++ {
			h := rng.Float64() < u
			if i == 1 && h && allHeads {
				nBoth++
			}
			if i == n-1 && allHeads {
				nPrefix++
				if h {
					nNext++
				}
			}
			allHeads = allHeads && h
		}
	}
	return float64(nBoth) / float64(runs), float64(nNext) / float64(nPrefix)
}

// Laplace returns the probability (k + 1)/(n + 2) that the next toss is a
// head, given k heads in n tosses of a coin with a uniform bias.
func Laplace(k, n int) float64 { return float64(k+1) / float64(n+2) }

// BinnedRegression draws n pairs (X, Y) of standard normal variables with the
// correlation rho, sorts them into the bins [lo + i w, lo + (i + 1) w) of Y,
// and returns for each bin the mean of Y, the mean of X and the count.
func BinnedRegression(rng *rand.Rand, n int, rho, lo, w float64, bins int) (my, mx []float64, cnt []int) {
	sy := make([]float64, bins)
	sx := make([]float64, bins)
	cnt = make([]int, bins)
	c := math.Sqrt(1 - rho*rho)
	for i := 0; i < n; i++ {
		y := rng.NormFloat64()
		x := rho*y + c*rng.NormFloat64()
		b := int(math.Floor((y - lo) / w))
		if b < 0 || b >= bins {
			continue
		}
		sy[b] += y
		sx[b] += x
		cnt[b]++
	}
	my = make([]float64, bins)
	mx = make([]float64, bins)
	for b := range cnt {
		if cnt[b] > 0 {
			my[b] = sy[b] / float64(cnt[b])
			mx[b] = sx[b] / float64(cnt[b])
		}
	}
	return my, mx, cnt
}

// KernelPair draws Y with the gamma density y e^{-y} and then X with the
// exponential law of the rate Y. It returns the fraction of samples with
// X > x and the mean of X.
func KernelPair(rng *rand.Rand, n int, x float64) (tail, mean float64) {
	var over int
	s := 0.0
	for i := 0; i < n; i++ {
		y := rng.ExpFloat64() + rng.ExpFloat64()
		v := rng.ExpFloat64() / y
		if v > x {
			over++
		}
		s += v
	}
	return float64(over) / float64(n), s / float64(n)
}

// region kalman
// Kalman runs the Kalman filter for the hidden walk X_k = X_{k-1} + W_k and
// the observations Y_k = X_k + V_k, with W_k ~ N(0, q), V_k ~ N(0, r) and
// X_0 ~ N(m0, p0), all independent. It returns the means m_k = E[X_k | Y_1,
// ..., Y_k] and the variances p_k of the conditional laws, for k = 1, ..., n.
func Kalman(y []float64, q, r, m0, p0 float64) (m, p []float64) {
	m = make([]float64, len(y))
	p = make([]float64, len(y))
	mean, v := m0, p0
	for k, obs := range y {
		v += q                   // predict: the law of X_k given Y_1, ..., Y_{k-1}
		g := v / (v + r)         // the gain
		mean += g * (obs - mean) // update with Y_k
		v *= 1 - g
		m[k], p[k] = mean, v
	}
	return m, p
}

// endregion

// SteadyVariance returns the limit of the variances p_k of Kalman, the
// positive root of p^2 + q p - q r = 0.
func SteadyVariance(q, r float64) float64 { return (-q + math.Sqrt(q*q+4*q*r)) / 2 }

// SimulateWalk draws the hidden walk and the observations of Kalman, with
// X_0 = 0, the case m0 = p0 = 0 of Kalman.
func SimulateWalk(rng *rand.Rand, n int, q, r float64) (x, y []float64) {
	x = make([]float64, n)
	y = make([]float64, n)
	cur := 0.0
	for k := 0; k < n; k++ {
		cur += math.Sqrt(q) * rng.NormFloat64()
		x[k] = cur
		y[k] = cur + math.Sqrt(r)*rng.NormFloat64()
	}
	return x, y
}

// GaussianPosterior2 returns the mean and the variance of X_2 given Y_1 = y1
// and Y_2 = y2 in the model of Kalman, computed from the joint Gaussian law
// of (X_2, Y_1, Y_2) by the formula of the Gaussian conditioning, without the
// recursion.
func GaussianPosterior2(y1, y2, q, r, m0, p0 float64) (mean, v float64) {
	// Var X_1 = p0 + q, Var X_2 = p0 + 2q, Cov(X_1, X_2) = p0 + q.
	a := p0 + q
	b := p0 + 2*q
	// Covariance of (Y_1, Y_2), and the covariance of X_2 with them.
	s11, s12, s22 := a+r, a, b+r
	c1, c2 := a, b
	det := s11*s22 - s12*s12
	// Solve S w = c for w, the weights of the observations.
	w1 := (s22*c1 - s12*c2) / det
	w2 := (s11*c2 - s12*c1) / det
	mean = m0 + w1*(y1-m0) + w2*(y2-m0)
	v = b - (w1*c1 + w2*c2)
	return mean, v
}
