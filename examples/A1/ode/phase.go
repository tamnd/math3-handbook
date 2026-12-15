package ode

func mulVec(a Matrix, x []float64) []float64 {
	y := make([]float64, len(a))
	for i, row := range a {
		for j, v := range row {
			y[i] += v * x[j]
		}
	}
	return y
}

// Euler returns the points x_0, ..., x_n of Euler's method with the step h
// for x' = Ax: x_{k+1} = x_k + h A x_k.
func Euler(a Matrix, x0 []float64, h float64, n int) [][]float64 {
	// region euler
	pts := [][]float64{x0}
	x := x0
	for range n {
		ax := mulVec(a, x)
		y := make([]float64, len(x))
		for i := range x {
			y[i] = x[i] + h*ax[i] // one step along the arrow Ax
		}
		x = y
		pts = append(pts, x)
	}
	return pts
	// endregion
}

// Exact returns the points x(0), x(h), ..., x(nh) of the solution of
// x' = Ax, x(0) = x0: each step multiplies by the matrix e^{hA}.
func Exact(a Matrix, x0 []float64, h float64, n int) [][]float64 {
	// region exact
	step := Expm(a, h) // computed once
	pts := [][]float64{x0}
	for k := range n {
		pts = append(pts, mulVec(step, pts[k]))
	}
	return pts
	// endregion
}
