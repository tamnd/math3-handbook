package roots

import "math"

// FixedPoint iterates x = g(x) from x0 until a step is at most tol, for at
// most maxit steps, and returns x0, x1, ...
func FixedPoint(g Func, x0, tol float64, maxit int) []float64 {
	// region fixed-point
	xs := []float64{x0}
	for n := 0; n < maxit; n++ {
		x := g(xs[n])
		xs = append(xs, x)
		if math.Abs(x-xs[n]) <= tol {
			break
		}
	}
	return xs
	// endregion
}

// Aitken returns the sequence of Aitken's process applied to x: element n
// uses x[n], x[n+1] and x[n+2]. It stops where a second difference is 0.
func Aitken(x []float64) []float64 {
	var y []float64
	for n := 0; n+2 < len(x); n++ {
		// region aitken
		d1 := x[n+1] - x[n]
		d2 := x[n+2] - 2*x[n+1] + x[n]
		if d2 == 0 {
			return y
		}
		y = append(y, x[n]-d1*d1/d2)
		// endregion
	}
	return y
}

// Steffensen applies Aitken's process to two steps of x = g(x) at a time,
// until a step is at most tol, for at most maxit steps. It returns x0, x1, ...
func Steffensen(g Func, x0, tol float64, maxit int) []float64 {
	xs := []float64{x0}
	for n := 0; n < maxit; n++ {
		// region steffensen
		x := xs[n]
		y := g(x)
		z := g(y)
		d := z - 2*y + x
		if d == 0 {
			return xs
		}
		xn := x - (y-x)*(y-x)/d
		// endregion
		xs = append(xs, xn)
		if math.Abs(xn-x) <= tol {
			break
		}
	}
	return xs
}
