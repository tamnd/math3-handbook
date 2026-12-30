package rng

import "sort"

// region shuffle
// Shuffle puts a in a uniform random order by the Fisher-Yates method in
// the form of Durstenfeld (1964). It returns the number of calls to Below,
// which is len(a) - 1.
func Shuffle(s Source, a []int) int {
	calls := 0
	for i := len(a) - 1; i >= 1; i-- {
		j := int(Below(s, uint64(i+1)))
		calls++
		a[i], a[j] = a[j], a[i]
	}
	return calls
}

// endregion

// region reservoir
// Reservoir returns a uniform k-subset of the stream 0, 1, ..., n-1, seen
// once in order (Algorithm R in Vitter (1985)), and the number of
// replacements in the reservoir.
func Reservoir(s Source, n, k int) ([]int, int) {
	r := make([]int, 0, k)
	repl := 0
	for t := 0; t < n; t++ {
		if t < k {
			r = append(r, t)
			continue
		}
		j := int(Below(s, uint64(t+1))) // uniform on 0..t
		if j < k {
			r[j] = t
			repl++
		}
	}
	return r, repl
}

// endregion

// region poisson
// PoissonGaps returns the points in [0, T] of a Poisson process with rate
// rho, built from independent exponential gaps with mean 1/rho.
func PoissonGaps(s Source, rho, T float64) []float64 {
	var pts []float64
	t := Exponential(s) / rho
	for t <= T {
		pts = append(pts, t)
		t += Exponential(s) / rho
	}
	return pts
}

// PoissonUniform returns the points in [0, T] of a Poisson process with rate
// rho: a Poisson(rho T) count, then that many sorted uniform points.
func PoissonUniform(s Source, rho, T float64) []float64 {
	n := PoissonCount(s, rho*T)
	pts := make([]float64, n)
	for i := range pts {
		pts[i] = T * Uniform(s)
	}
	sort.Float64s(pts)
	return pts
}

// endregion

// PoissonCount samples the Poisson law with mean mu by counting
// exponential gaps of mean 1 below mu.
func PoissonCount(s Source, mu float64) int {
	n := 0
	t := Exponential(s)
	for t <= mu {
		n++
		t += Exponential(s)
	}
	return n
}
