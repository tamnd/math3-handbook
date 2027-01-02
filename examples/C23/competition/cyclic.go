package competition

import "math"

// Cyclic returns the field of x_i' = x_i(1 - x_i - alpha x_{i+1} - beta x_{i+2}),
// with the indices taken modulo 3.
func Cyclic(alpha, beta float64) Field {
	return func(x, dx []float64) {
		for i := range 3 {
			dx[i] = x[i] * (1 - x[i] - alpha*x[(i+1)%3] - beta*x[(i+2)%3])
		}
	}
}

// region identity
// Ratio returns P/S^3 with P = x1 x2 x3 and S = x1 + x2 + x3, and its derivative
// along the cyclic system by the identity of the section on three competitors,
// (P/S^4)(1 - (alpha + beta)/2) times the sum of (x_i - x_j)^2 over i < j.
func Ratio(alpha, beta float64, x []float64) (r, dr float64) {
	s := x[0] + x[1] + x[2]
	p := x[0] * x[1] * x[2]
	q := sq(x[0]-x[1]) + sq(x[1]-x[2]) + sq(x[2]-x[0])
	return p / (s * s * s), p / (s * s * s * s) * (1 - (alpha+beta)/2) * q
}

// endregion

// RatioDot returns the derivative of P/S^3 along the cyclic system by the
// quotient rule, as a check of the formula in Ratio.
func RatioDot(alpha, beta float64, x []float64) float64 {
	dx := make([]float64, 3)
	Cyclic(alpha, beta)(x, dx)
	s := x[0] + x[1] + x[2]
	p := x[0] * x[1] * x[2]
	ds := dx[0] + dx[1] + dx[2]
	dp := dx[0]*x[1]*x[2] + x[0]*dx[1]*x[2] + x[0]*x[1]*dx[2]
	return (dp*s - 3*p*ds) / (s * s * s * s)
}

// region saddles
// Visits follows the cyclic system from x0 up to the time t with the step h. It returns
// the index of the species that is above 1/2 during each visit near a saddle,
// and the length of each visit, the time during which that species stays above 1/2.
func Visits(alpha, beta float64, x0 []float64, t, h float64) (who []int, length []float64) {
	f := Cyclic(alpha, beta)
	x := append([]float64(nil), x0...)
	cur, start := -1, 0.0
	for i := 0; float64(i)*h < t; i++ {
		Step(f, x, h)
		now := float64(i+1) * h
		top := -1
		for j := range 3 {
			if x[j] > 0.5 {
				top = j
			}
		}
		if top != cur {
			if cur >= 0 {
				who, length = append(who, cur), append(length, now-start)
			}
			cur, start = top, now
		}
	}
	return who, length
}

// endregion

// LogFlow is the cyclic system in the variables u_i = ln x_i, which keeps the tiny
// sizes near the saddles accurate.
func LogFlow(alpha, beta float64) Field {
	return func(u, du []float64) {
		for i := range 3 {
			du[i] = 1 - math.Exp(u[i]) - alpha*math.Exp(u[(i+1)%3]) - beta*math.Exp(u[(i+2)%3])
		}
	}
}
