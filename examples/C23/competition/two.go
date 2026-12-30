package competition

// Competitors returns the field of x' = x(1 - x - a y), y' = rho y(1 - y - b x).
func Competitors(a, b, rho float64) Field {
	return func(x, dx []float64) {
		dx[0] = x[0] * (1 - x[0] - a*x[1])
		dx[1] = rho * x[1] * (1 - x[1] - b*x[0])
	}
}

// region equilibria
// Inner returns the inner equilibrium of two competitors and whether it is positive.
func Inner(a, b float64) (x, y float64, ok bool) {
	if a*b == 1 {
		return 0, 0, false
	}
	x, y = (1-a)/(1-a*b), (1-b)/(1-a*b)
	return x, y, x > 0 && y > 0
}

// Jacobian returns the matrix of partial derivatives of the two competitors at (x, y).
func Jacobian(a, b, rho, x, y float64) [2][2]float64 {
	return [2][2]float64{
		{1 - 2*x - a*y, -a * x},
		{-rho * b * y, rho * (1 - 2*y - b*x)},
	}
}

// endregion

// Outcome tells the case of the theorem on two competitors for the numbers a and b: "first" if the
// first species wins, "second" if the second wins, "both" if the inner equilibrium
// attracts and "saddle" if the inner equilibrium is a saddle.
func Outcome(a, b float64) string {
	switch {
	case a < 1 && b > 1:
		return "first"
	case a > 1 && b < 1:
		return "second"
	case a < 1 && b < 1:
		return "both"
	default:
		return "saddle"
	}
}

// Weights returns the ratio w1/w2 of the weights of the Lyapunov function of two
// competitors with ab < 1 at the centre of its interval, and the two ends of it.
func Weights(a, b, rho float64) (mid, lo, hi float64) {
	s := sqrt(1 - a*b)
	return rho * b / a, rho * sq(1-s) / (a * a), rho * sq(1+s) / (a * a)
}

// Lyapunov returns V = sum w_i (x_i - x*_i - x*_i ln(x_i / x*_i)).
func Lyapunov(w, xs, x []float64) float64 {
	v := 0.0
	for i := range x {
		v += w[i] * (x[i] - xs[i] - xs[i]*ln(x[i]/xs[i]))
	}
	return v
}
