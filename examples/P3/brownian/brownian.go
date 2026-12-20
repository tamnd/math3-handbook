// Package brownian computes the examples of P3 Chapter 13 on Brownian motion.
//
// It rescales simple random walks, builds Brownian paths by Lévy's midpoint
// construction and by sums of normal increments on a grid, refines a grid by
// Brownian bridges, sums squared increments along nested partitions, gives
// the exact law of the maximum of a simple random walk by the reflection
// principle, and estimates the chance that a path on a grid reaches a level.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package brownian

import (
	"math"
	"math/rand/v2"
)

// RescaledWalk returns W_n(k/n) = S_k / sqrt(n) for k = 0, ..., n, where S is
// a simple random walk with steps of +1 and -1 with chance 1/2 each.
func RescaledWalk(rng *rand.Rand, n int) []float64 {
	w := make([]float64, n+1)
	s, r := 0, 1/math.Sqrt(float64(n))
	for k := 1; k <= n; k++ {
		if rng.IntN(2) == 0 {
			s++
		} else {
			s--
		}
		w[k] = float64(s) * r
	}
	return w
}

// GridPath returns B at the times k/n for k = 0, ..., n, as the cumulative
// sums of n independent N(0, 1/n) increments.
func GridPath(rng *rand.Rand, n int) []float64 {
	b := make([]float64, n+1)
	sd := 1 / math.Sqrt(float64(n))
	for k := 1; k <= n; k++ {
		b[k] = b[k-1] + sd*rng.NormFloat64()
	}
	return b
}

// region levy
// LevyPath runs Lévy's construction on [0, 1] up to the given level. The
// result holds B(k 2^-level) for k = 0, ..., 2^level. Level 0 sets B(0) = 0
// and B(1) = Z. Passing from level n to n + 1 puts at each new midpoint the
// mean of the two neighbours plus an independent N(0, 2^-(n+2)) correction.
func LevyPath(rng *rand.Rand, level int) []float64 {
	m := 1 << level
	b := make([]float64, m+1)
	b[m] = rng.NormFloat64()
	for n, gap := 0, m; n < level; n, gap = n+1, gap/2 {
		sd := math.Sqrt(math.Ldexp(1, -(n + 2)))
		for l := 0; l < m; l += gap {
			mid := l + gap/2
			b[mid] = (b[l]+b[l+gap])/2 + sd*rng.NormFloat64()
		}
	}
	return b
}

// endregion

// BridgeAt samples B(s) for u < s < v given B(u) = bu and B(v) = bv. The law
// is normal with the mean of the straight line between the two values and
// the variance (s - u)(v - s)/(v - u).
func BridgeAt(rng *rand.Rand, u, v, bu, bv, s float64) float64 {
	mean := bu + (s-u)/(v-u)*(bv-bu)
	return mean + math.Sqrt((s-u)*(v-s)/(v-u))*rng.NormFloat64()
}

// Refine doubles the resolution of a path given on a uniform grid of [0, T]
// by one Brownian bridge sample at each midpoint.
func Refine(rng *rand.Rand, b []float64, T float64) []float64 {
	n := len(b) - 1
	h := T / float64(n)
	out := make([]float64, 2*n+1)
	for k := 0; k < n; k++ {
		out[2*k] = b[k]
		out[2*k+1] = BridgeAt(rng, 0, h, b[k], b[k+1], h/2)
	}
	out[2*n] = b[n]
	return out
}

// region qv
// QuadVar returns the sums of squared increments of a path given at the
// times k 2^-L, k = 0, ..., 2^L, along the dyadic partitions of mesh 2^-j
// for j = 0, ..., L. Entry j uses every 2^(L-j)-th point.
func QuadVar(b []float64) []float64 {
	m := len(b) - 1
	var out []float64
	for step := m; step >= 1; step /= 2 {
		q := 0.0
		for k := step; k <= m; k += step {
			d := b[k] - b[k-step]
			q += d * d
		}
		out = append(out, q)
	}
	return out
}

// endregion

// Variation returns the sum of |B(t_k) - B(t_{k-1})| over the points of b.
func Variation(b []float64) float64 {
	v := 0.0
	for k := 1; k < len(b); k++ {
		v += math.Abs(b[k] - b[k-1])
	}
	return v
}

// logChoose returns log C(n, k).
func logChoose(n, k int) float64 {
	a, _ := math.Lgamma(float64(n + 1))
	b, _ := math.Lgamma(float64(k + 1))
	c, _ := math.Lgamma(float64(n - k + 1))
	return a - b - c
}

// WalkLaw returns P(S_n = x) for the simple random walk, as a slice indexed
// by x + n for x = -n, ..., n.
func WalkLaw(n int) []float64 {
	p := make([]float64, 2*n+1)
	for up := 0; up <= n; up++ {
		p[2*up] = math.Exp(logChoose(n, up) - float64(n)*math.Ln2)
	}
	return p
}

// region walkmax
// WalkMaxLaw returns P(M_n = a) for a = 0, ..., n, where M_n is the maximum
// of S_0 = 0, S_1, ..., S_n. By the reflection principle P(M_n >= a) equals
// P(S_n >= a) + P(S_n > a), so P(M_n = a) = P(S_n = a) + P(S_n = a + 1).
func WalkMaxLaw(n int) []float64 {
	s := WalkLaw(n)
	at := func(x int) float64 {
		if x > n {
			return 0
		}
		return s[x+n]
	}
	m := make([]float64, n+1)
	for a := 0; a <= n; a++ {
		m[a] = at(a) + at(a+1)
	}
	return m
}

// endregion

// WalkMaxCount counts, for each a, the paths of n steps whose maximum is a,
// by going through all 2^n paths. It serves to check WalkMaxLaw for small n.
func WalkMaxCount(n int) []int {
	c := make([]int, n+1)
	for mask := 0; mask < 1<<n; mask++ {
		s, mx := 0, 0
		for k := 0; k < n; k++ {
			if mask>>k&1 == 1 {
				s++
			} else {
				s--
			}
			mx = max(mx, s)
		}
		c[mx]++
	}
	return c
}

// GridHit estimates P(max_{k <= n} B(k/n) >= a) from the given number of
// grid paths with n steps on [0, 1].
func GridHit(rng *rand.Rand, n, paths int, a float64) float64 {
	sd := 1 / math.Sqrt(float64(n))
	hits := 0
	for i := 0; i < paths; i++ {
		b := 0.0
		for k := 0; k < n; k++ {
			b += sd * rng.NormFloat64()
			if b >= a {
				hits++
				break
			}
		}
	}
	return float64(hits) / float64(paths)
}

// Phi is the standard normal distribution function.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// ExitLeft runs grid paths with n steps per unit time from 0 until they
// leave (-a, b) and returns the fraction that leave at -a and the mean exit
// time.
func ExitLeft(rng *rand.Rand, a, b float64, n, paths int) (left, meanTime float64) {
	sd := 1 / math.Sqrt(float64(n))
	nl, steps := 0, 0
	for i := 0; i < paths; i++ {
		x := 0.0
		for x > -a && x < b {
			x += sd * rng.NormFloat64()
			steps++
		}
		if x <= -a {
			nl++
		}
	}
	return float64(nl) / float64(paths), float64(steps) / float64(n) / float64(paths)
}

// LevyHit estimates P(max_k B(k 2^-level) >= a) from the given number of
// paths built by LevyPath on [0, 1].
func LevyHit(rng *rand.Rand, level, paths int, a float64) float64 {
	hits := 0
	for i := 0; i < paths; i++ {
		for _, v := range LevyPath(rng, level) {
			if v >= a {
				hits++
				break
			}
		}
	}
	return float64(hits) / float64(paths)
}
