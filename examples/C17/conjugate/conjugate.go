// Package conjugate has the programs of Chapter 2 of C17: the conjugate of convex data on a grid, computed in linear
// time with no hull, because the slopes of convex data already increase; the infimal convolution of two convex
// piecewise linear functions, computed by a merge of their slopes, because the epigraph of the infimal convolution
// is the sum of the two epigraphs; and the numbers of the examples of the chapter.
package conjugate

import (
	"errors"
	"math"
	"sort"
)

// ErrNotConvex reports data whose slopes do not increase.
var ErrNotConvex = errors.New("conjugate: the data are not convex")

// Convex reports whether the samples f[i] at the increasing points x[i] have nondecreasing slopes, up to the
// tolerance tol.
func Convex(x, f []float64, tol float64) bool {
	for i := 1; i+1 < len(x); i++ {
		left := (f[i] - f[i-1]) / (x[i] - x[i-1])
		right := (f[i+1] - f[i]) / (x[i+1] - x[i])
		if right < left-tol {
			return false
		}
	}
	return true
}

// Legendre returns g[j] = max_i (s[j] x[i] - f[i]) for convex samples f[i] at the increasing points x[i], at the
// increasing slopes s[j]. For convex data the maximizing index moves to the right as the slope grows, so one pass
// over the points and the slopes gives all the values: the work is O(n + m) for n points and m slopes. It returns
// ErrNotConvex when the slopes of the data decrease somewhere.
func Legendre(x, f, s []float64) ([]float64, error) {
	if !Convex(x, f, 1e-12) {
		return nil, ErrNotConvex
	}
	g := make([]float64, len(s))
	k := 0
	for j, sj := range s {
		// region legendre
		// move right while the next slope of the data is at most s_j
		for k+1 < len(x) && f[k+1]-f[k] <= sj*(x[k+1]-x[k]) {
			k++
		}
		g[j] = sj*x[k] - f[k] // the line of slope s_j through (x_k, f_k) lies below all the data
		// endregion
	}
	return g, nil
}

// PL is a convex piecewise linear function. It has the value F0 at X0, then pieces of lengths Len[i] > 0 with
// nondecreasing slopes Slope[i]. Outside the interval from X0 to X0 + sum Len[i] its value is +Inf.
type PL struct {
	X0, F0     float64
	Len, Slope []float64
}

// FromSamples returns the convex piecewise linear function through the points (x[i], f[i]). The x[i] must increase.
func FromSamples(x, f []float64) (PL, error) {
	if !Convex(x, f, 1e-12) {
		return PL{}, ErrNotConvex
	}
	p := PL{X0: x[0], F0: f[0]}
	for i := 1; i < len(x); i++ {
		h := x[i] - x[i-1]
		p.Len = append(p.Len, h)
		p.Slope = append(p.Slope, (f[i]-f[i-1])/h)
	}
	return p, nil
}

// Eval returns the value of p at t.
func (p PL) Eval(t float64) float64 {
	if t < p.X0 {
		return math.Inf(1)
	}
	x, v := p.X0, p.F0
	for i, h := range p.Len {
		if t <= x+h {
			return v + p.Slope[i]*(t-x)
		}
		x += h
		v += p.Slope[i] * h
	}
	if t <= x+1e-12 {
		return v
	}
	return math.Inf(1)
}

// InfConv returns the infimal convolution of the convex piecewise linear functions p and q. The epigraph of the
// result is the sum of the two epigraphs, so the result starts at the sum of the two starting points and runs
// through all the pieces of p and q in the order of their slopes.
func InfConv(p, q PL) PL {
	r := PL{X0: p.X0 + q.X0, F0: p.F0 + q.F0}
	i, j := 0, 0
	for i < len(p.Len) || j < len(q.Len) {
		// region merge
		// take the piece with the smaller slope next
		if j == len(q.Len) || (i < len(p.Len) && p.Slope[i] <= q.Slope[j]) {
			r.Len, r.Slope = append(r.Len, p.Len[i]), append(r.Slope, p.Slope[i])
			i++
		} else {
			r.Len, r.Slope = append(r.Len, q.Len[j]), append(r.Slope, q.Slope[j])
			j++
		}
		// endregion
	}
	return r
}

// InfConvBrute returns min over i + j = k of a[i] + b[j], for k = 0, ..., len(a) + len(b) - 2, by trying all the
// pairs. It is the check for InfConv on the integers.
func InfConvBrute(a, b []float64) []float64 {
	c := make([]float64, len(a)+len(b)-1)
	for k := range c {
		c[k] = math.Inf(1)
	}
	for i, ai := range a {
		for j, bj := range b {
			c[i+j] = math.Min(c[i+j], ai+bj)
		}
	}
	return c
}

// Grid returns the points a, a + h, ..., b.
func Grid(a, b, h float64) []float64 {
	n := int(math.Round((b - a) / h))
	x := make([]float64, n+1)
	for i := range x {
		x[i] = a + float64(i)*h
	}
	return x
}

// Sample returns the values f(x[i]).
func Sample(x []float64, f func(float64) float64) []float64 {
	y := make([]float64, len(x))
	for i, v := range x {
		y[i] = f(v)
	}
	return y
}

// Huber is the function x^2/2 for |x| <= 1 and |x| - 1/2 for |x| > 1, the infimal convolution of |x| and x^2/2.
func Huber(x float64) float64 {
	if math.Abs(x) <= 1 {
		return x * x / 2
	}
	return math.Abs(x) - 0.5
}

// OpeningConjugate returns the partial sums of the conjugate sum y_n^2/(4n) of the opening function
// f(x) = sum n x_n^2, for y_1, ..., y_N. The N-th partial sum is the value of the conjugate of the truncation
// sum_{n <= N} n x_n^2 at the truncation of y.
func OpeningConjugate(y []float64) []float64 {
	s := make([]float64, len(y))
	t := 0.0
	for i, v := range y {
		n := float64(i + 1)
		t += v * v / (4 * n)
		s[i] = t
	}
	return s
}

// GridError returns the largest error max_j |g[j] - fstar(s[j])| of the discrete conjugate of f, sampled with
// the step h on [a, b], at the slopes s.
func GridError(f, fstar func(float64) float64, a, b, h float64, s []float64) float64 {
	x := Grid(a, b, h)
	g, err := Legendre(x, Sample(x, f), s)
	if err != nil {
		return math.NaN()
	}
	e := 0.0
	for j, sj := range s {
		e = math.Max(e, math.Abs(g[j]-fstar(sj)))
	}
	return e
}

// LogSumExp returns log(sum exp(u_i)), computed stably.
func LogSumExp(u []float64) float64 {
	m := math.Inf(-1)
	for _, v := range u {
		m = math.Max(m, v)
	}
	s := 0.0
	for _, v := range u {
		s += math.Exp(v - m)
	}
	return m + math.Log(s)
}

// Sorted reports whether the slopes of p are nondecreasing.
func (p PL) Sorted() bool {
	return sort.Float64sAreSorted(p.Slope)
}
