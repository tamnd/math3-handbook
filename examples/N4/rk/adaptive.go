package rk

import "math"

// The Dormand-Prince pair of orders 5 and 4 (N4 Chapter 4, alg:dep-adaptive).
// Row i of dpA holds the coefficients a_ij of the stage i, dpC the times c_i,
// dpB5 the weights of order 5 and dpB4 the weights of order 4.
var (
	dpC = [7]float64{0, 1.0 / 5, 3.0 / 10, 4.0 / 5, 8.0 / 9, 1, 1}
	dpA = [7][6]float64{
		{},
		{1.0 / 5},
		{3.0 / 40, 9.0 / 40},
		{44.0 / 45, -56.0 / 15, 32.0 / 9},
		{19372.0 / 6561, -25360.0 / 2187, 64448.0 / 6561, -212.0 / 729},
		{9017.0 / 3168, -355.0 / 33, 46732.0 / 5247, 49.0 / 176, -5103.0 / 18656},
		{35.0 / 384, 0, 500.0 / 1113, 125.0 / 192, -2187.0 / 6784, 11.0 / 84},
	}
	dpB5 = [7]float64{35.0 / 384, 0, 500.0 / 1113, 125.0 / 192, -2187.0 / 6784, 11.0 / 84, 0}
	dpB4 = [7]float64{5179.0 / 57600, 0, 7571.0 / 16695, 393.0 / 640, -92097.0 / 339200, 187.0 / 2100, 1.0 / 40}
)

// DP54 takes one step of size h from (t, y) with the Dormand-Prince pair. It
// returns the value of order 5 and the estimate
// max_i |z5_i - z4_i| / (1 + |y_i|) of the error of one step.
func DP54(f Field, t float64, y []float64, h float64) ([]float64, float64) {
	// region dp54
	var k [7][]float64
	k[0] = f(t, y)
	for i := 1; i < 7; i++ {
		yi := y
		for j := 0; j < i; j++ {
			yi = axpy(yi, h*dpA[i][j], k[j])
		}
		k[i] = f(t+dpC[i]*h, yi)
	}
	z := make([]float64, len(y))
	est := 0.0
	for m := range y {
		s5, s4 := 0.0, 0.0
		for i := 0; i < 7; i++ {
			s5 += dpB5[i] * k[i][m]
			s4 += dpB4[i] * k[i][m]
		}
		z[m] = y[m] + h*s5
		est = math.Max(est, math.Abs(h*(s5-s4))/(1+math.Abs(y[m])))
	}
	return z, est
	// endregion
}

// DP5 is the step of order 5 of the pair as a Method with a fixed step.
func DP5(f Field, t float64, y []float64, h float64) []float64 {
	z, _ := DP54(f, t, y, h)
	return z
}

// Adaptive solves y' = f(t, y), y(t0) = y0 on [t0, t1] with steps chosen so
// that the estimate of DP54 stays below tol. It starts with the step h0 and
// returns the accepted times and values, and the number of rejected steps.
func Adaptive(f Field, t0, t1 float64, y0 []float64, tol, h0 float64) ([]float64, [][]float64, int) {
	// region adaptive
	t, y, h := t0, append([]float64(nil), y0...), h0
	ts, ys := []float64{t}, [][]float64{y}
	rejected := 0
	for t < t1 {
		last := t+h >= t1
		if last {
			h = t1 - t
		}
		z, est := DP54(f, t, y, h)
		if est <= tol {
			t, y = t+h, z
			if last {
				t = t1
			}
			ts, ys = append(ts, t), append(ys, y)
		} else {
			rejected++
		}
		fac := 0.9 * math.Pow(est/tol, -0.2)
		h *= math.Min(5, math.Max(0.2, fac))
	}
	return ts, ys, rejected
	// endregion
}

// Order estimates the order of the method m from three runs on [t0, t1] with
// n, 2n and 4n steps, without the exact solution: if the error is about C h^p,
// the differences of the end values shrink by the factor 2^p.
func Order(m Method, f Field, t0, t1 float64, y0 []float64, n int) float64 {
	// region order
	end := func(k int) []float64 {
		_, ys := Solve(m, f, t0, t1, y0, k)
		return ys[k]
	}
	y1, y2, y4 := end(n), end(2*n), end(4*n)
	d1, d2 := 0.0, 0.0
	for i := range y1 {
		d1 = math.Max(d1, math.Abs(y1[i]-y2[i]))
		d2 = math.Max(d2, math.Abs(y2[i]-y4[i]))
	}
	return math.Log2(d1 / d2)
	// endregion
}
