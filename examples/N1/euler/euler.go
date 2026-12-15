// Package euler solves an initial value problem y' = f(x, y), y(x0) = y0 step
// by step, for N1, Chapter 17 (alg:euler-method, alg:heun-method). Euler's
// method follows the tangent line for one step of size h. Heun's method takes
// the mean of the slopes at the two ends of the step, as the trapezoidal rule
// does for an integral. The error at a fixed x falls like h for Euler and like
// h^2 for Heun.
package euler

// F is the right side f(x, y) of the equation y' = f(x, y).
type F func(x, y float64) float64

// Euler takes n steps of size h from (x0, y0) and returns y_0, y_1, ..., y_n,
// the approximations to y(x0), y(x0 + h), ..., y(x0 + nh).
func Euler(f F, x0, y0, h float64, n int) []float64 {
	ys := make([]float64, n+1)
	ys[0] = y0
	// region euler
	for k := 0; k < n; k++ {
		x := x0 + float64(k)*h
		ys[k+1] = ys[k] + h*f(x, ys[k])
	}
	// endregion
	return ys
}

// Heun takes n steps of Heun's method and returns y_0, y_1, ..., y_n.
func Heun(f F, x0, y0, h float64, n int) []float64 {
	ys := make([]float64, n+1)
	ys[0] = y0
	// region heun
	for k := 0; k < n; k++ {
		x := x0 + float64(k)*h
		s1 := f(x, ys[k])             // the slope at the left end
		s2 := f(x+h, ys[k]+h*s1)      // the slope at the Euler guess for the right end
		ys[k+1] = ys[k] + h*(s1+s2)/2 // step with the mean slope
	}
	// endregion
	return ys
}

// EulerLast is Euler without the slice: it returns y_n only, for very many
// steps.
func EulerLast(f F, x0, y0, h float64, n int) float64 {
	y := y0
	for k := 0; k < n; k++ {
		y += h * f(x0+float64(k)*h, y)
	}
	return y
}
