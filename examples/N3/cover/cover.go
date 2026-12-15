// Package cover computes ε-nets and box counts, as in N3 Chapter 4: a greedy
// ε-net of a finite list of points (alg:cpt-greedy-net), and the number of
// boxes of a given side that meet a set of points of the line, used for the
// Cantor set.
package cover

import "math"

// GreedyNet returns the indices of a greedy ε-net of pts for the distance d.
// It scans the points in order and keeps a point when its distance to each
// kept point is at least eps. Each point then lies at distance less than eps
// from a kept point, and the kept points are at distance at least eps from
// each other.
func GreedyNet[P any](pts []P, d func(x, y P) float64, eps float64) []int {
	var net []int
	for i, x := range pts {
		// region greedy
		far := true
		for _, j := range net {
			if d(x, pts[j]) < eps {
				far = false // x is covered by the ball about pts[j]
				break
			}
		}
		if far {
			net = append(net, i) // x starts a new ball
		}
		// endregion
	}
	return net
}

// Covered reports whether each point of pts lies at distance less than eps
// from a point of pts with an index in net.
func Covered[P any](pts []P, d func(x, y P) float64, eps float64, net []int) bool {
	for _, x := range pts {
		ok := false
		for _, j := range net {
			if d(x, pts[j]) < eps {
				ok = true
				break
			}
		}
		if !ok {
			return false
		}
	}
	return true
}

// CantorLeft returns the left ends of the 2^m intervals of the stage C_m of
// the Cantor set, as integers over 3^m, in increasing order. They are the
// numbers with m ternary digits, each 0 or 2.
func CantorLeft(m int) []int64 {
	ends := []int64{0}
	for k := 0; k < m; k++ {
		next := make([]int64, 0, 2*len(ends))
		for _, a := range ends {
			// a new lowest digit 0 or 2; 3a + 2 < 3(a + 1) keeps the order
			next = append(next, 3*a, 3*a+2)
		}
		ends = next
	}
	return ends
}

// BoxCount returns the number of boxes [j s, (j+1) s) of side s > 0 that
// contain at least one of the points xs.
func BoxCount(xs []float64, s float64) int {
	seen := map[int64]bool{}
	for _, x := range xs {
		// region boxes
		seen[int64(math.Floor(x/s))] = true
		// endregion
	}
	return len(seen)
}

// Slope returns the slope of the least-squares line through the points
// (n log 2, log N_n) for n = lo, ..., hi, where N_n is the number of boxes of
// side 2^-n that meet xs. It estimates the box-counting dimension of the set
// that the points xs sample.
func Slope(xs []float64, lo, hi int) float64 {
	var u, v []float64
	for n := lo; n <= hi; n++ {
		u = append(u, float64(n)*math.Ln2)
		v = append(v, math.Log(float64(BoxCount(xs, math.Ldexp(1, -n)))))
	}
	mu, mv := mean(u), mean(v)
	var num, den float64
	for i := range u {
		num += (u[i] - mu) * (v[i] - mv)
		den += (u[i] - mu) * (u[i] - mu)
	}
	return num / den
}

func mean(a []float64) float64 {
	s := 0.0
	for _, x := range a {
		s += x
	}
	return s / float64(len(a))
}
