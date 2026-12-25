// Package maximal computes the examples of N13 Chapter 1: the dyadic maximal
// function of a table in linear time (alg:hmx-dyadic), the set where the
// one-sided maximal function of a step function is above a height, by the
// rising sun lemma (alg:hmx-rising-sun), and the centred and the uncentred
// maximal function of a step function at a point.
//
// A table a[0], ..., a[n-1] of numbers that are not negative stands for the
// step function f on the line with the value a[j] on [j, j+1) and 0 outside
// [0, n).
package maximal

import (
	"math"
	"sort"
)

// Dyadic returns the dyadic maximal function of the table a. The length of a
// is a power of 2.
func Dyadic(a []float64) []float64 {
	// region dyadic
	n := len(a)
	t := make([]float64, 2*n)
	copy(t[n:], a)
	for i := n - 1; i >= 1; i-- {
		t[i] = (t[2*i] + t[2*i+1]) / 2
	}
	for i := 2; i < 2*n; i++ {
		t[i] = math.Max(t[i], t[i/2])
	}
	return t[n:]
	// endregion
}

// Interval is an interval of the line with the end points A and B.
type Interval struct{ A, B float64 }

// RisingSun returns the set where M_+f > alpha, as disjoint intervals from
// the right to the left, with its length and the integral of f over it.
func RisingSun(a []float64, alpha float64) (set []Interval, length, integral float64) {
	add := func(x, y, v float64) {
		length += y - x
		integral += v * (y - x)
		if k := len(set); k > 0 && set[k-1].A == y {
			set[k-1].A = x
		} else {
			set = append(set, Interval{x, y})
		}
	}
	// region risingsun
	F := make([]float64, len(a)+1)
	for j, v := range a {
		F[j+1] = F[j] + v - alpha
	}
	top := F[len(a)]
	for j := len(a) - 1; j >= 0; j-- {
		s := 0.0
		if a[j] <= alpha && F[j] >= top {
			s = 1
			if d := (F[j] - top) / (alpha - a[j]); d < 1 {
				s = d
			}
		}
		if s < 1 {
			add(float64(j)+s, float64(j+1), a[j])
		}
		top = math.Max(top, F[j])
	}
	if top > 0 {
		add(-top/alpha, 0, 0)
	}
	// endregion
	return set, length, integral
}

// Reverse returns the table of the function f(n - x).
func Reverse(a []float64) []float64 {
	b := make([]float64, len(a))
	for j, v := range a {
		b[len(a)-1-j] = v
	}
	return b
}

// UncenteredLength returns the length of the set where the uncentred maximal
// function of a is above alpha. That set is the union of the sets of the two
// one-sided maximal functions.
func UncenteredLength(a []float64, alpha float64) float64 {
	n := float64(len(a))
	all, _, _ := RisingSun(a, alpha)
	left, _, _ := RisingSun(Reverse(a), alpha)
	for _, i := range left {
		all = append(all, Interval{n - i.B, n - i.A})
	}
	sort.Slice(all, func(i, j int) bool { return all[i].A < all[j].A })
	length, end := 0.0, math.Inf(-1)
	for _, i := range all {
		if i.B > end {
			length += i.B - math.Max(i.A, end)
			end = i.B
		}
	}
	return length
}

// primitive returns the integral of f from 0 to x, from the partial sums s.
func primitive(a, s []float64, x float64) float64 {
	if x <= 0 {
		return 0
	}
	j := int(x)
	if j >= len(a) {
		return s[len(a)]
	}
	return s[j] + a[j]*(x-float64(j))
}

func partialSums(a []float64) []float64 {
	s := make([]float64, len(a)+1)
	for j, v := range a {
		s[j+1] = s[j] + v
	}
	return s
}

// Centered returns the centred maximal function of a at x. Between two radii
// where x-r or x+r is an integer, the mean over (x-r, x+r) is monotone in r,
// so the supremum is at such a radius, or it is the limit for r to 0. An
// integer where f does not change can be left out.
func Centered(a []float64, x float64) float64 { return centered(a, partialSums(a), x) }

func centered(a, s []float64, x float64) float64 {
	best := 0.0
	if x > 0 && x < float64(len(a)) && x != math.Floor(x) {
		best = a[int(x)]
	}
	for j := 0; j <= len(a); j++ {
		if j > 0 && j < len(a) && a[j-1] == a[j] {
			continue
		}
		r := math.Abs(x - float64(j))
		if r > 0 {
			best = math.Max(best, (primitive(a, s, x+r)-primitive(a, s, x-r))/(2*r))
		}
	}
	return best
}

// Uncentered returns the uncentred maximal function of a at x, the supremum
// of the means over the intervals that hold x.
func Uncentered(a []float64, x float64) float64 {
	s := partialSums(a)
	best := Centered(a, x)
	f := primitive(a, s, x)
	for j := 0; j <= len(a); j++ {
		if y := float64(j); y != x {
			best = math.Max(best, (primitive(a, s, y)-f)/(y-x))
		}
	}
	return best
}

// WeakCentered estimates the supremum over alpha of alpha |{Mf > alpha}|
// divided by the integral of f, for the centred maximal function. It takes
// the values at m points in each interval [j, j+1) of [-w, n+w). The quotient
// tends to 1 for alpha to 0, so the result is at least 1.
func WeakCentered(a []float64, w, m int) float64 {
	s := partialSums(a)
	var v []float64
	for i := 0; i < (len(a)+2*w)*m; i++ {
		v = append(v, centered(a, s, -float64(w)+(float64(i)+0.5)/float64(m)))
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(v)))
	best := s[len(a)]
	for i, y := range v {
		best = math.Max(best, y*float64(i+1)/float64(m))
	}
	return best / s[len(a)]
}

// WeakUncentered returns the largest value of alpha |{f~ > alpha}| divided by
// the integral of f over the given heights, for the uncentred maximal
// function f~.
func WeakUncentered(a, heights []float64) float64 {
	s := partialSums(a)
	best := 0.0
	for _, h := range heights {
		best = math.Max(best, h*UncenteredLength(a, h))
	}
	return best / s[len(a)]
}

// Comb returns the table with the value 1 in n cells whose distance is gap.
func Comb(n, gap int) []float64 {
	a := make([]float64, (n-1)*gap+1)
	for i := 0; i < n; i++ {
		a[i*gap] = 1
	}
	return a
}

// CircleWeak returns the largest value of alpha mu{Mf > alpha} for the measure
// with the mass 1 at 0 and at n equally spaced points of the unit circle, and
// f the indicator function of {0}, for the uncentred and for the centred
// maximal function.
func CircleWeak(n int) (uncentred, centred float64) {
	// A disc that holds 0 and the point j holds two masses at least, and
	// one of them holds no more. A disc with center j that holds 0 holds
	// each point at an angle of at most 60 degrees.
	uncentred = math.Max(1, float64(n+1)/2)
	centred = math.Max(1, float64(n+1)/float64(2+2*(n/6)))
	return uncentred, centred
}
