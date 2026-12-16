// Package rk solves the initial value problem y' = f(t, y), y(t0) = y0, for
// y in R^n by one-step methods with a fixed step: Euler's method, Heun's
// method and the classical Runge-Kutta method of order 4 (N4 Chapter 1,
// alg:foe-rk4). The later chapters of N4 use the same Field and Method types.
package rk

// Field is the right side f(t, y) of the equation. It returns a new slice and
// does not change y.
type Field func(t float64, y []float64) []float64

// Method takes one step of size h from (t, y) and returns the new value.
type Method func(f Field, t float64, y []float64, h float64) []float64

// axpy returns y + a*x as a new slice.
func axpy(y []float64, a float64, x []float64) []float64 {
	z := make([]float64, len(y))
	for i := range y {
		z[i] = y[i] + a*x[i]
	}
	return z
}

// Euler is the step of Euler's method, of order 1.
func Euler(f Field, t float64, y []float64, h float64) []float64 {
	// region euler
	return axpy(y, h, f(t, y))
	// endregion
}

// Heun is the step of Heun's method, of order 2: an Euler step predicts the
// value at t+h, and the step uses the mean of the slopes at both ends.
func Heun(f Field, t float64, y []float64, h float64) []float64 {
	// region heun
	k1 := f(t, y)
	k2 := f(t+h, axpy(y, h, k1))
	z := make([]float64, len(y))
	for i := range y {
		z[i] = y[i] + h/2*(k1[i]+k2[i])
	}
	return z
	// endregion
}

// RK4 is the step of the classical Runge-Kutta method, of order 4.
func RK4(f Field, t float64, y []float64, h float64) []float64 {
	// region rk4
	k1 := f(t, y)
	k2 := f(t+h/2, axpy(y, h/2, k1))
	k3 := f(t+h/2, axpy(y, h/2, k2))
	k4 := f(t+h, axpy(y, h, k3))
	z := make([]float64, len(y))
	for i := range y {
		z[i] = y[i] + h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])
	}
	return z
	// endregion
}

// Solve takes n steps of size h = (t1 - t0)/n with the method m, from
// y(t0) = y0. It returns the grid t_0, ..., t_n and the values y_0, ..., y_n.
func Solve(m Method, f Field, t0, t1 float64, y0 []float64, n int) ([]float64, [][]float64) {
	// region solve
	h := (t1 - t0) / float64(n)
	ts := make([]float64, n+1)
	ys := make([][]float64, n+1)
	ts[0], ys[0] = t0, append([]float64(nil), y0...)
	for k := 0; k < n; k++ {
		ys[k+1] = m(f, ts[k], ys[k], h)
		ts[k+1] = t0 + float64(k+1)*h
	}
	return ts, ys
	// endregion
}
