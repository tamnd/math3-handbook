// Package variational computes descent times along curves, the cycloid arc to
// a given point, the catenaries between two rings, and curves that make a
// discrete action stationary (C8 Chapter 3, alg:varp-descent-time and
// alg:varp-discrete-action).
package variational

import (
	"errors"
	"math"
)

// DescentTime returns the time in which a bead slides without friction from
// rest along the curve (x(s), y(s)), 0 <= s <= 1, where y is the depth below
// the start and dx, dy are the derivatives. It needs y(0) = 0, y > 0 on (0, 1]
// and dy(0) > 0. The value s = 0, where the integrand is infinite, is not used.
func DescentTime(dx, dy, y func(float64) float64, g float64, n int) float64 {
	// region descent
	sum := 0.0
	for i := 0; i < n; i++ {
		u := (float64(i) + 0.5) / float64(n)
		s := u * u
		speed := math.Sqrt(2 * g * y(s))
		sum += 2 * u * math.Hypot(dx(s), dy(s)) / speed
	}
	return sum / float64(n)
	// endregion
}

// bisect returns a zero of f between a and b, where f changes sign.
func bisect(f func(float64) float64, a, b float64) float64 {
	fa := f(a) > 0
	for i := 0; i < 200; i++ {
		m := (a + b) / 2
		if (f(m) > 0) == fa {
			a = m
		} else {
			b = m
		}
	}
	return (a + b) / 2
}

// CycloidArc returns the end parameter th and the radius r of the only arc
// x = r(t - sin t), y = r(1 - cos t), 0 <= t <= th < 2 pi, that ends at (a, b),
// for a > 0 and b > 0.
func CycloidArc(a, b float64) (th, r float64) {
	f := func(t float64) float64 {
		return b*(t-math.Sin(t)) - a*(1-math.Cos(t))
	}
	// Near 0 the function f is about -a t^2/2 < 0, and f(2 pi) = 2 pi b > 0.
	lo := 1.0
	for f(lo) >= 0 {
		lo /= 2
	}
	th = bisect(f, lo, 2*math.Pi)
	return th, b / (1 - math.Cos(th))
}

// Catenaries returns the two radii c >= c1 of the necks of the catenaries
// y = c cosh(x/c) through (l, 1) and (-l, 1). It returns ok = false if l is
// larger than the largest possible value.
func Catenaries(l float64) (c, c1 float64, ok bool) {
	us := bisect(func(u float64) float64 { return u*math.Tanh(u) - 1 }, 1, 2)
	f := func(u float64) float64 { return u/math.Cosh(u) - l }
	if l <= 0 || f(us) < 0 {
		return 0, 0, false
	}
	hi := 2.0
	for f(hi) >= 0 {
		hi *= 2
	}
	return 1 / math.Cosh(bisect(f, 0, us)), 1 / math.Cosh(bisect(f, us, hi)), true
}

// ErrPivot reports a zero pivot of the elimination, ErrSteps that Newton's
// method did not converge.
var (
	ErrPivot = errors.New("zero pivot")
	ErrSteps = errors.New("no convergence")
)

// DiscretePath looks for a stationary point of the discrete action of
// L = v^2/2 - U(q) on n steps of the time T with the ends qa and qb. It starts
// from the straight line and uses Newton's method. It returns the n + 1 values
// and the number of negative pivots in the last elimination.
func DiscretePath(dU, d2U func(float64) float64, qa, qb, T float64, n int) ([]float64, int, error) {
	h := T / float64(n)
	q := make([]float64, n+1)
	for j := range q {
		q[j] = qa + (qb-qa)*float64(j)/float64(n)
	}
	q[n] = qb
	p := make([]float64, n)
	r := make([]float64, n)
	for it := 0; it < 50; it++ {
		// region newton
		neg := 0
		for j := 1; j < n; j++ {
			p[j] = 2/h - h*d2U(q[j])
			r[j] = (q[j+1]-2*q[j]+q[j-1])/h + h*dU(q[j])
			if j > 1 {
				p[j] -= 1 / (h * h * p[j-1])
				r[j] += r[j-1] / (h * p[j-1])
			}
			if p[j] == 0 {
				return nil, 0, ErrPivot
			}
			if p[j] < 0 {
				neg++
			}
		}
		// endregion
		// region back
		step, size := 0.0, 0.0
		for j := n - 1; j > 0; j-- {
			step = (r[j] + step/h) / p[j]
			q[j] += step
			size = math.Max(size, math.Abs(step))
		}
		// endregion
		if size <= 1e-11 {
			return q, neg, nil
		}
	}
	return nil, 0, ErrSteps
}

// DiscreteAction returns the discrete action of the values q on steps h.
func DiscreteAction(U func(float64) float64, q []float64, h float64) float64 {
	s := 0.0
	for j := 1; j < len(q); j++ {
		d := q[j] - q[j-1]
		s += d*d/(2*h) - h*(U(q[j-1])+U(q[j]))/2
	}
	return s
}

// Shoot returns q(T) for the motion with the acceleration -dU(q), q(0) = qa and
// the velocity v at 0, by n steps of the classical Runge-Kutta method.
func Shoot(dU func(float64) float64, qa, v, T float64, n int) float64 {
	h, q := T/float64(n), qa
	for i := 0; i < n; i++ {
		k1, l1 := v, -dU(q)
		k2, l2 := v+h/2*l1, -dU(q+h/2*k1)
		k3, l3 := v+h/2*l2, -dU(q+h/2*k2)
		k4, l4 := v+h*l3, -dU(q+h*k3)
		q += h / 6 * (k1 + 2*k2 + 2*k3 + k4)
		v += h / 6 * (l1 + 2*l2 + 2*l3 + l4)
	}
	return q
}

// Refract returns the crossing point x of the fastest path from (0, a) to
// (d, -b) with the speed v1 above the x-axis and v2 below it, and its time.
func Refract(a, b, d, v1, v2 float64) (x, t float64) {
	x = bisect(func(x float64) float64 {
		return x/math.Hypot(x, a)/v1 - (d-x)/math.Hypot(d-x, b)/v2
	}, 0, d)
	return x, math.Hypot(x, a)/v1 + math.Hypot(d-x, b)/v2
}
