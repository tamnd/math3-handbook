// Package growth computes the examples of C23 Chapter 1 on the growth of a single population.
//
// It fits the logistic curve through three census counts, integrates scalar equations and
// delay equations with the Runge-Kutta method of order 4, finds the periodic solution of a
// seasonal equation, follows the fold curve of the budworm model, iterates the Ricker and
// Beverton-Holt maps, and treats the linear birth-death process. The random parts take a
// generator of Go's math/rand/v2, so that a run with a fixed seed prints the same numbers.
package growth

import "math"

// region threepoint
// ThreePoint fits the logistic curve x(t) = K/(1 + c e^{-rt}) through the
// counts p0, p1, p2 at the times 0, h, 2h. It returns K and r.
func ThreePoint(p0, p1, p2, h float64) (k, r float64) {
	k = (2*p0*p1*p2 - p1*p1*(p0+p2)) / (p0*p2 - p1*p1)
	r = -math.Log((k/p1-1)/(k/p0-1)) / h
	return k, r
}

// endregion

// Logistic returns x(t) for x' = rx(1 - x/K) with x(0) = x0.
func Logistic(k, r, x0, t float64) float64 {
	return k / (1 + (k/x0-1)*math.Exp(-r*t))
}

// Gompertz returns x(t) for x' = rx ln(K/x) with x(0) = x0 > 0.
func Gompertz(k, r, x0, t float64) float64 {
	return k * math.Exp(math.Log(x0/k)*math.Exp(-r*t))
}

// region rk4
// RK4 integrates x' = f(t, x) from x(t0) = x0 with n steps of size h.
// It returns the n+1 values x(t0), x(t0+h), ..., x(t0+nh).
func RK4(f func(t, x float64) float64, t0, x0, h float64, n int) []float64 {
	x := make([]float64, n+1)
	x[0] = x0
	for i := range n {
		t, y := t0+float64(i)*h, x[i]
		k1 := f(t, y)
		k2 := f(t+h/2, y+h/2*k1)
		k3 := f(t+h/2, y+h/2*k2)
		k4 := f(t+h, y+h*k3)
		x[i+1] = y + h/6*(k1+2*k2+2*k3+k4)
	}
	return x
}

// endregion

// CollapseTime returns the time that x' = rx(1 - x/K) - H takes from x0 to 0,
// for a quota H above rK/4.
func CollapseTime(r, k, h, x0 float64) float64 {
	a, d := r/k, h-r*k/4
	s := math.Sqrt(a / d)
	return (math.Atan((x0-k/2)*s) + math.Atan(k/2*s)) / math.Sqrt(a*d)
}

// CollapseBound returns pi / sqrt((r/K)(H - rK/4)), a bound for each collapse time.
func CollapseBound(r, k, h float64) float64 {
	return math.Pi / math.Sqrt(r/k*(h-r*k/4))
}

// region periodic
// Periodic returns x*(0) for the T-periodic solution of x' = x(r(t) - a(t)x).
// With y = 1/x the equation is y' = -r(t)y + a(t), which is linear: one period
// sends y0 to A y0 + B. RK4 with n steps gives B from y0 = 0 and A + B from
// y0 = 1, and the fixed point B/(1 - A) of the step map gives y*(0).
func Periodic(r, a func(float64) float64, period float64, n int) float64 {
	f := func(t, y float64) float64 { return -r(t)*y + a(t) }
	h := period / float64(n)
	b := RK4(f, 0, 0, h, n)[n]
	ab := RK4(f, 0, 1, h, n)[n]
	return (1 - (ab - b)) / b
}

// endregion

// Mean returns the mean over [0, T] of the values v at n equal steps, by Simpson's rule.
// The number of steps n = len(v) - 1 must be even.
func Mean(v []float64) float64 {
	n := len(v) - 1
	s := v[0] + v[n]
	for i := 1; i < n; i++ {
		if i%2 == 1 {
			s += 4 * v[i]
		} else {
			s += 2 * v[i]
		}
	}
	return s / (3 * float64(n))
}
