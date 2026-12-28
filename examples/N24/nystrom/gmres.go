package nystrom

import "math"

// GMRES returns approximate solutions of Ax = b in the Krylov spaces of A, with
// the start value 0. The residual has the smallest Euclidean norm. The method
// stops when that norm is at most tol |b|. The second result has the numbers
// |b - Ax_m|/|b| for m = 0, 1, 2, ....
func GMRES(apply func(x []float64) []float64, b []float64, tol float64, limit int) ([]float64, []float64) {
	beta := math.Sqrt(dot(b, b))
	v := [][]float64{scale(1/beta, b)}
	var h [][]float64 // the columns of the triangular matrix
	var cs, sn []float64
	rhs := []float64{beta}
	res := []float64{1}
	for m := 0; m < limit && res[m] > tol; m++ {
		w := apply(v[m])
		col := make([]float64, m+2)
		for i := range v { // orthogonalize against the earlier vectors
			col[i] = dot(w, v[i])
			for l := range w {
				w[l] -= col[i] * v[i][l]
			}
		}
		col[m+1] = math.Sqrt(dot(w, w))
		if col[m+1] > 0 {
			v = append(v, scale(1/col[m+1], w))
		} else {
			v = append(v, w)
		}
		for i := range cs {
			col[i], col[i+1] = cs[i]*col[i]+sn[i]*col[i+1], cs[i]*col[i+1]-sn[i]*col[i]
		}
		r := math.Hypot(col[m], col[m+1])
		cs, sn = append(cs, col[m]/r), append(sn, col[m+1]/r)
		col[m] = r
		rhs = append(rhs, -sn[m]*rhs[m])
		rhs[m] *= cs[m]
		h = append(h, col)
		res = append(res, math.Abs(rhs[m+1])/beta)
	}
	x := make([]float64, len(b))
	y := make([]float64, len(h))
	for i := len(h) - 1; i >= 0; i-- {
		y[i] = rhs[i]
		for j := i + 1; j < len(h); j++ {
			y[i] -= h[j][i] * y[j]
		}
		y[i] /= h[i][i]
		for l := range x {
			x[l] += y[i] * v[i][l]
		}
	}
	return x, res
}

// Apply returns the function x -> ax.
func Apply(a [][]float64) func(x []float64) []float64 {
	return func(x []float64) []float64 {
		y := make([]float64, len(a))
		for i := range a {
			y[i] = dot(a[i], x)
		}
		return y
	}
}

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func scale(c float64, x []float64) []float64 {
	y := make([]float64, len(x))
	for i := range x {
		y[i] = c * x[i]
	}
	return y
}
