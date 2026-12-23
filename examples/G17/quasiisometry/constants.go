package quasiisometry

import "math"

// Pair holds the distance A of two points and the distance B of their images.
type Pair struct{ A, B float64 }

// region best

// BestL returns the least L >= 1 with a/L - c <= b <= La + c for each pair (a, b) with a > 0. It returns +Inf when
// c = 0 and two different points have the same image.
func BestL(pairs []Pair, c float64) float64 {
	l := 1.0
	for _, p := range pairs {
		if p.A > 0 {
			l = math.Max(l, math.Max((p.B-c)/p.A, p.A/(p.B+c)))
		}
	}
	return l
}

// endregion

// GridPairs returns the pairs of the orbit map of Z^2 on the plane for the points (x, y) with |x|, |y| <= n, against 0.
func GridPairs(n int) []Pair {
	var out []Pair
	for x := -n; x <= n; x++ {
		for y := -n; y <= n; y++ {
			out = append(out, Pair{math.Abs(float64(x)) + math.Abs(float64(y)), math.Hypot(float64(x), float64(y))})
		}
	}
	return out
}

// OrbitPairs returns the pairs (word length of g, distance from 0 to g0).
func OrbitPairs(list []Elem) []Pair {
	out := make([]Pair, len(list))
	for i, e := range list {
		out[i] = Pair{float64(e.Len), e.M.Move()}
	}
	return out
}
