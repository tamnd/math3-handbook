// Package transport solves transport equations of the first order.
//
// Characteristics follows one characteristic curve back to the time 0
// (alg:pfo-characteristics). Upwind and Centered are explicit schemes on a
// grid for u_t + b u_x = 0 with b > 0 (alg:pfo-upwind). BreakingTime finds
// the time at which u_t + u u_x = 0 loses its smooth solution.
package transport

import "math"

// Characteristics returns the solution at the point x and the time t of
// u_t + b(x) . grad u = 0 with u(x, 0) = g(x). It follows the flow of b back
// from x with the given number of steps of the classical Runge-Kutta method.
func Characteristics(b func([]float64) []float64, g func([]float64) float64, x []float64, t float64, steps int) float64 {
	// region characteristics
	y := append([]float64(nil), x...)
	s := -t / float64(steps)
	for k := 0; k < steps; k++ {
		k1 := b(y)
		k2 := b(along(y, s/2, k1))
		k3 := b(along(y, s/2, k2))
		k4 := b(along(y, s, k3))
		for i := range y {
			y[i] += s / 6 * (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
		}
	}
	return g(y)
	// endregion
}

// along returns y + s*v.
func along(y []float64, s float64, v []float64) []float64 {
	z := make([]float64, len(y))
	for i := range y {
		z[i] = y[i] + s*v[i]
	}
	return z
}

// Upwind returns the values after the given number of steps of the upwind
// scheme with the Courant number lambda. The value u[0] flows in from the
// left and stays constant. The list u is not changed.
func Upwind(u []float64, lambda float64, steps int) []float64 {
	v := append([]float64(nil), u...)
	// region upwind
	for k := 0; k < steps; k++ {
		for j := len(v) - 1; j > 0; j-- {
			v[j] = (1-lambda)*v[j] + lambda*v[j-1]
		}
	}
	return v
	// endregion
}

// Centered returns the values after the given number of steps of the centered
// explicit scheme. The first and the last value stay constant.
func Centered(u []float64, lambda float64, steps int) []float64 {
	v := append([]float64(nil), u...)
	for k := 0; k < steps; k++ {
		w := append([]float64(nil), v...)
		for j := 1; j < len(v)-1; j++ {
			w[j] = v[j] - lambda/2*(v[j+1]-v[j-1])
		}
		v = w
	}
	return v
}

// BreakingTime returns -1/m, where m is the minimum of the derivative dg on a
// grid of n+1 points of [x0, x1], and the point of the minimum. It returns
// +Inf when m >= 0.
func BreakingTime(dg func(float64) float64, x0, x1 float64, n int) (t, xi float64) {
	m := math.Inf(1)
	for i := 0; i <= n; i++ {
		x := x0 + (x1-x0)*float64(i)/float64(n)
		if d := dg(x); d < m {
			m, xi = d, x
		}
	}
	if m >= 0 {
		return math.Inf(1), xi
	}
	return -1 / m, xi
}

// Errors runs the upwind scheme with b = 1 on [-3, 5] up to the time 1 and
// returns the largest error and h times the sum of the errors. The step size
// is h = 1/cells, and cells/lambda must be an integer.
func Errors(g func(float64) float64, cells int, lambda float64) (sup, sum float64) {
	h := 1 / float64(cells)
	steps := int(math.Round(float64(cells) / lambda))
	u := make([]float64, 8*cells+1)
	for j := range u {
		u[j] = g(float64(j-3*cells) * h)
	}
	for j, v := range Upwind(u, lambda, steps) {
		e := math.Abs(v - g(float64(j-4*cells)*h))
		sup = math.Max(sup, e)
		sum += h * e
	}
	return sup, sum
}
