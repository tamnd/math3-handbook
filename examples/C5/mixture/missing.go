package mixture

import "math"

// Normal2 is a bivariate normal distribution of a pair (x, y).
type Normal2 struct {
	Mx, My, Sxx, Sxy, Syy float64
}

// Beta returns the slope Sxy/Sxx of the regression of y on x.
func (d Normal2) Beta() float64 { return d.Sxy / d.Sxx }

// Tau2 returns the conditional variance Syy - Sxy^2/Sxx of y given x.
func (d Normal2) Tau2() float64 { return d.Syy - d.Sxy*d.Sxy/d.Sxx }

// Cond returns the conditional mean of y given x.
func (d Normal2) Cond(x float64) float64 { return d.My + d.Beta()*(x-d.Mx) }

// LogLikMissing returns the log-likelihood of d for the pairs (x_i, y_i), where y_i is NaN when it is missing: the
// density of x_i, times the conditional density of y_i given x_i when y_i is observed.
func LogLikMissing(x, y []float64, d Normal2) float64 {
	ll, t2 := 0.0, d.Tau2()
	for i := range x {
		u := x[i] - d.Mx
		ll += -0.5*math.Log(2*math.Pi*d.Sxx) - u*u/(2*d.Sxx)
		if !math.IsNaN(y[i]) {
			v := y[i] - d.Cond(x[i])
			ll += -0.5*math.Log(2*math.Pi*t2) - v*v/(2*t2)
		}
	}
	return ll
}

// StepMissing returns one step of EM for a bivariate normal from d, where x is observed for every point and y_i is
// NaN when it is missing. It also returns the filled values E(y_i | x_i) of the E step.
func StepMissing(x, y []float64, d Normal2) (Normal2, []float64) {
	// region gmm-em-missing
	n := float64(len(x))
	fill := make([]float64, len(x))
	var sx, sy, sxx, sxy, syy float64
	for i := range x {
		yi, extra := y[i], 0.0
		if math.IsNaN(yi) { // the E step: E(y | x) and E(y^2 | x) = E(y | x)^2 + tau^2
			yi, extra = d.Cond(x[i]), d.Tau2()
		}
		fill[i] = yi
		sx += x[i]
		sy += yi
		sxx += x[i] * x[i]
		sxy += x[i] * yi
		syy += yi*yi + extra
	}
	mx, my := sx/n, sy/n // the M step: the mean and covariance of the completed sums
	next := Normal2{Mx: mx, My: my, Sxx: sxx/n - mx*mx, Sxy: sxy/n - mx*my, Syy: syy/n - my*my}
	// endregion
	return next, fill
}

// StartMissing returns the start of EM used in the text: the mean and covariance, with the divisor n, of the data
// with each missing y replaced by the mean of the observed ones.
func StartMissing(x, y []float64) Normal2 {
	sum, m := 0.0, 0.0
	for _, v := range y {
		if !math.IsNaN(v) {
			sum += v
			m++
		}
	}
	mean := sum / m
	d := Normal2{Mx: mean, My: mean, Sxx: 1, Syy: 1}
	z := make([]float64, len(y))
	for i, v := range y {
		if math.IsNaN(v) {
			v = mean
		}
		z[i] = v
	}
	d, _ = StepMissing(x, z, d)
	return d
}

// EMMissing runs at most iters steps of EM from d and stops when a step raises the log-likelihood by less than tol.
// It returns the fit, the filled values of the last E step, the log-likelihood before each step and after the last
// one, and the number of steps.
func EMMissing(x, y []float64, d Normal2, iters int, tol float64) (Normal2, []float64, []float64, int) {
	trace := []float64{LogLikMissing(x, y, d)}
	var fill []float64
	for t := 1; t <= iters; t++ {
		d, fill = StepMissing(x, y, d)
		trace = append(trace, LogLikMissing(x, y, d))
		if trace[t]-trace[t-1] < tol {
			return d, fill, trace, t
		}
	}
	return d, fill, trace, iters
}

// CompleteCase returns the least squares line y = a + b x of the pairs with y observed, and its residual sum of
// squares and the number of those pairs.
func CompleteCase(x, y []float64) (a, b, rss float64, m int) {
	var sx, sy, sxx, sxy float64
	for i := range x {
		if !math.IsNaN(y[i]) {
			sx += x[i]
			sy += y[i]
			m++
		}
	}
	mx, my := sx/float64(m), sy/float64(m)
	for i := range x {
		if !math.IsNaN(y[i]) {
			sxx += (x[i] - mx) * (x[i] - mx)
			sxy += (x[i] - mx) * (y[i] - my)
		}
	}
	b = sxy / sxx
	a = my - b*mx
	for i := range x {
		if !math.IsNaN(y[i]) {
			r := y[i] - a - b*x[i]
			rss += r * r
		}
	}
	return a, b, rss, m
}
