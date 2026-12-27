// Package jackson computes Bernstein polynomials, the derivative of a trigonometric polynomial with the formula of
// M. Riesz, and best approximations by trigonometric polynomials. It belongs to Chapter 13 of N23.
package jackson

import (
	"math"
	"sort"
)

// Bernstein returns the value at x of the Bernstein polynomial of degree n >= 1 of f, for x in [0, 1].
func Bernstein(f func(float64) float64, n int, x float64) float64 {
	b := make([]float64, n+1) // the scheme of de Casteljau
	for k := range b {
		b[k] = f(float64(k) / float64(n))
	}
	for m := n; m > 0; m-- {
		for k := 0; k < m; k++ {
			b[k] = (1-x)*b[k] + x*b[k+1]
		}
	}
	return b[0]
}

// RieszDerivative returns the derivative at t of a trigonometric polynomial f of degree at most n, where n >= 1.
// region riesz
func RieszDerivative(f func(float64) float64, n int, t float64) float64 {
	sum := 0.0
	for k := 1; k <= 2*n; k++ {
		tk := float64(2*k-1) * math.Pi / float64(2*n)
		s := math.Sin(tk / 2)
		w := 1 / (4 * float64(n) * s * s)
		if k%2 == 0 {
			w = -w
		}
		sum += w * f(t+tk)
	}
	return sum
}

// endregion

// Approx is a trigonometric polynomial T of degree at most len(X)/2-1. It is given by its values Y at the points X
// of [0, 2*pi), which increase. The error f - T has the values Level, -Level, Level, ... at the points of X, and its
// largest absolute value is Max.
type Approx struct {
	X, W, Y    []float64
	Level, Max float64
	At         float64 // a point where |f - T| is Max
}

// weights returns numbers w[i] with sum of w[i]*T(x[i]) = 0 for each trigonometric polynomial T of degree at most
// len(x)/2-1. The signs of w alternate, w[0] is positive, and the sum of the absolute values is 1.
func weights(x []float64) []float64 {
	w := make([]float64, len(x))
	sum := 0.0
	for i := range x {
		w[i] = -1
		for j := range x {
			if j != i {
				w[i] /= 2 * math.Sin((x[i]-x[j])/2)
			}
		}
		sum += math.Abs(w[i])
	}
	for i := range w {
		w[i] /= sum
	}
	return w
}

// leveled returns the T whose error is Level, -Level, Level, ... at the points x.
func leveled(f func(float64) float64, x []float64) Approx {
	p := Approx{X: x, W: weights(x), Y: make([]float64, len(x))}
	for i := range x {
		p.Y[i] = f(x[i])
		p.Level += p.W[i] * p.Y[i]
	}
	for i := range x {
		p.Y[i] -= p.Level * float64(1-2*(i%2))
	}
	return p
}

// Eval returns T(t). Both sums below are T(t) and 1 times the same function of t.
func (p Approx) Eval(t float64) float64 {
	num, den := 0.0, 0.0
	for i, x := range p.X {
		s, c := math.Sincos((t - x) / 2)
		if s == 0 {
			return p.Y[i]
		}
		num += p.W[i] * c / s * p.Y[i]
		den += p.W[i] * c / s
	}
	return num / den
}

// Best finds the best approximation of f of degree at most n on the circle with the exchange method. It starts from
// 2n+2 points at equal distances and stops when Max <= (1+tol)*|Level|, or after the given number of steps.
func Best(f func(float64) float64, n int, tol float64, steps int) Approx {
	x := make([]float64, 2*n+2)
	for i := range x {
		x[i] = 0.1 + math.Pi*float64(i)/float64(n+1)
	}
	for ; ; steps-- {
		p := leveled(f, append([]float64(nil), x...))
		p.At, p.Max = largest(func(t float64) float64 { return math.Abs(f(t) - p.Eval(t)) }, 40*(n+1))
		if p.Max <= (1+tol)*math.Abs(p.Level) || steps == 0 {
			return p
		}
		// The new point lies between two neighbors on the circle. One of them has an error of the same sign.
		j := sort.SearchFloat64s(x, p.At) % len(x)
		if ((j%2 == 0) == (p.Level >= 0)) != (f(p.At) > p.Eval(p.At)) {
			j = (j + len(x) - 1) % len(x)
		}
		x[j] = p.At
		sort.Float64s(x)
	}
}

// largest finds the largest value of e on [0, 2*pi). It looks at each local maximum on m equal steps, and then for a
// larger value between the two neighbors of that point.
func largest(e func(float64) float64, m int) (at, max float64) {
	h := 2 * math.Pi / float64(m)
	v := make([]float64, m)
	for i := range v {
		v[i] = e(float64(i) * h)
	}
	for i := range v {
		if v[(i+m-1)%m] > v[i] || v[(i+1)%m] > v[i] {
			continue
		}
		if v[i] > max {
			at, max = float64(i)*h, v[i]
		}
		l, r := float64(i-1)*h, float64(i+1)*h
		for r-l > 1e-9 {
			s, t := l+(r-l)/3, r-(r-l)/3
			if e(s) > e(t) {
				r = t
			} else {
				l = s
			}
		}
		if w := e((l + r) / 2); w > max {
			at, max = math.Mod((l+r)/2+2*math.Pi, 2*math.Pi), w
		}
	}
	return at, max
}
