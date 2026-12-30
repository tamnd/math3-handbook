// Package varred holds the programs of C13, Chapter 3: antithetic pairs, control variates with a fixed or a
// least squares coefficient, the regression estimator with a floor, stratified sampling with proportional and
// Neyman allocation, one point in each cube of a grid, Latin hypercube samples, conditional Monte Carlo and
// common random numbers. Every estimator takes its own *rand.Rand, so a fixed seed gives a fixed result.
package varred

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C13/mcint"
)

// Func is an integrand on the unit cube [0, 1]^d.
type Func func(x []float64) float64

func fill(x []float64, r *rand.Rand) {
	for j := range x {
		x[j] = r.Float64()
	}
}

// Crude is the mean of f at n independent uniform points of [0, 1]^d.
func Crude(f Func, d, n int, r *rand.Rand) float64 {
	x := make([]float64, d)
	s := 0.0
	for range n {
		fill(x, r)
		s += f(x)
	}
	return s / float64(n)
}

// Antithetic is the mean of (f(U) + f(1 - U))/2 over n independent pairs. It uses 2n values of f.
func Antithetic(f Func, d, pairs int, r *rand.Rand) float64 {
	// region antithetic
	x := make([]float64, d)
	y := make([]float64, d)
	s := 0.0
	for range pairs {
		fill(x, r)
		for j := range x {
			y[j] = 1 - x[j]
		}
		s += (f(x) + f(y)) / 2
	}
	return s / float64(pairs)
	// endregion
}

// ControlFixed is the mean of f(U) - beta (h(U) - mh) over n points, where mh is the known mean of h.
func ControlFixed(f, h Func, mh, beta float64, d, n int, r *rand.Rand) float64 {
	x := make([]float64, d)
	s := 0.0
	for range n {
		fill(x, r)
		s += f(x) - beta*(h(x)-mh)
	}
	return s / float64(n)
}

// moments returns the means of f and h, the sample covariance S_fh and the sample variance S_hh, both with the
// divisor n, from n uniform points.
func moments(f, h Func, d, n int, r *rand.Rand) (fbar, hbar, sfh, shh float64) {
	x := make([]float64, d)
	var mf, mh, cfh, chh float64
	for i := 1; i <= n; i++ {
		fill(x, r)
		a, b := f(x), h(x)
		da, db := a-mf, b-mh
		mf += da / float64(i)
		mh += db / float64(i)
		cfh += da * (b - mh)
		chh += db * (b - mh)
	}
	return mf, mh, cfh / float64(n), chh / float64(n)
}

// ControlLS uses the least squares coefficient betaHat = S_fh/S_hh from the same n points. It returns the
// estimate and betaHat; betaHat is 0 when S_hh = 0.
func ControlLS(f, h Func, mh float64, d, n int, r *rand.Rand) (theta, beta float64) {
	// region control
	fbar, hbar, sfh, shh := moments(f, h, d, n, r)
	if shh > 0 {
		beta = sfh / shh
	}
	return fbar - beta*(hbar-mh), beta
	// endregion
}

// Regression is the regression estimator with the floor tau: betaHat = S_fh/S_hh when S_hh >= tau, and 0 when
// S_hh < tau.
func Regression(f, h Func, mh, tau float64, d, n int, r *rand.Rand) float64 {
	fbar, hbar, sfh, shh := moments(f, h, d, n, r)
	beta := 0.0
	if shh >= tau {
		beta = sfh / shh
	}
	return fbar - beta*(hbar-mh)
}

// Stratified estimates the integral of g over [0, 1] with the strata [edges[k], edges[k+1]] and alloc[k] uniform
// points in stratum k. Each alloc[k] must be at least 1.
func Stratified(g func(float64) float64, edges []float64, alloc []int, r *rand.Rand) float64 {
	// region stratified
	est := 0.0
	for k, nk := range alloc {
		a, b := edges[k], edges[k+1]
		s := 0.0
		for range nk {
			s += g(a + (b-a)*r.Float64())
		}
		est += (b - a) * s / float64(nk)
	}
	return est
	// endregion
}

// Proportional returns the allocation n_k = n p_k, rounded so that the sum is n and every n_k is at least 1.
func Proportional(p []float64, n int) []int {
	return largestRemainder(p, n)
}

// Neyman returns the allocation n_k proportional to p_k sigma_k, rounded so that the sum is n and every n_k is
// at least 1.
func Neyman(p, sigma []float64, n int) []int {
	w := make([]float64, len(p))
	for k := range p {
		w[k] = p[k] * sigma[k]
	}
	return largestRemainder(w, n)
}

// largestRemainder gives each stratum one point and splits the other n - K points in proportion to w by the
// method of the largest remainder.
func largestRemainder(w []float64, n int) []int {
	K := len(w)
	out := make([]int, K)
	tot := 0.0
	for _, v := range w {
		tot += v
	}
	rest := n - K
	if rest < 0 || tot <= 0 {
		for k := range out {
			out[k] = 1
		}
		return out
	}
	frac := make([]float64, K)
	used := 0
	for k, v := range w {
		q := float64(rest) * v / tot
		out[k] = 1 + int(math.Floor(q))
		frac[k] = q - math.Floor(q)
		used += int(math.Floor(q))
	}
	for used < rest {
		best := 0
		for k := range frac {
			if frac[k] > frac[best] {
				best = k
			}
		}
		out[best]++
		frac[best] = -1
		used++
	}
	return out
}

// Cube puts one uniform point in each of the k^d cubes of side 1/k and returns the mean of the k^d values of f.
func Cube(f Func, d, k int, r *rand.Rand) float64 {
	// region cube
	idx := make([]int, d)
	x := make([]float64, d)
	n := 1
	for range d {
		n *= k
	}
	s := 0.0
	for range n {
		for j := range x {
			x[j] = (float64(idx[j]) + r.Float64()) / float64(k)
		}
		s += f(x)
		for j := 0; j < d; j++ { // the next cube, as an odometer in base k
			idx[j]++
			if idx[j] < k {
				break
			}
			idx[j] = 0
		}
	}
	return s / float64(n)
	// endregion
}

// LatinHypercube returns n points of [0, 1]^d: X[i][j] = (pi_j(i) + V_ij)/n with independent uniform
// permutations pi_j of {0, ..., n-1} and independent uniform V_ij.
func LatinHypercube(d, n int, r *rand.Rand) [][]float64 {
	// region latin
	x := make([][]float64, n)
	for i := range x {
		x[i] = make([]float64, d)
	}
	for j := 0; j < d; j++ {
		perm := r.Perm(n)
		for i := range n {
			x[i][j] = (float64(perm[i]) + r.Float64()) / float64(n)
		}
	}
	return x
	// endregion
}

// Latin is the mean of f over a Latin hypercube sample of size n.
func Latin(f Func, d, n int, r *rand.Rand) float64 {
	s := 0.0
	for _, x := range LatinHypercube(d, n, r) {
		s += f(x)
	}
	return s / float64(n)
}

// TailCrude is the indicator of X + Y > t for independent exponential X and Y with the rate 1.
func TailCrude(t float64, r *rand.Rand) float64 {
	if r.ExpFloat64()+r.ExpFloat64() > t {
		return 1
	}
	return 0
}

// TailConditional is P(X + Y > t | X) = min(1, exp(-(t - X))), the conditional Monte Carlo value.
func TailConditional(t float64, r *rand.Rand) float64 {
	// region conditional
	x := r.ExpFloat64()
	return math.Min(1, math.Exp(-(t - x)))
	// endregion
}

// Replicate runs est R times and returns the mean and the sample variance of the R results.
func Replicate(est func(*rand.Rand) float64, R int, r *rand.Rand) (mean, v float64) {
	var w mcint.Welford
	for range R {
		w.Add(est(r))
	}
	return w.Mean(), w.Var()
}

// ReplicateSE runs est R times and returns the mean, the sample variance and their
// standard errors. The standard error of the variance is the square root of
// (m4 - m2^2)/R, with the central moments m2 and m4 of the R results.
func ReplicateSE(est func(*rand.Rand) float64, R int, r *rand.Rand) (mean, v, seMean, seVar float64) {
	xs := make([]float64, R)
	for i := range xs {
		xs[i] = est(r)
		mean += xs[i]
	}
	mean /= float64(R)
	m2, m4 := 0.0, 0.0
	for _, x := range xs {
		q := (x - mean) * (x - mean)
		m2 += q
		m4 += q * q
	}
	m2 /= float64(R)
	m4 /= float64(R)
	v = m2 * float64(R) / float64(R-1)
	seMean = math.Sqrt(v / float64(R))
	seVar = math.Sqrt((m4 - m2*m2) / float64(R))
	return mean, v, seMean, seVar
}

// NormalInv is the standard normal quantile, the inverse of the distribution function.
func NormalInv(u float64) float64 { return math.Sqrt2 * math.Erfinv(2*u-1) }

// Call holds a European call on a stock that follows a geometric Brownian motion.
type Call struct {
	S0, K, Rate, Vol, T float64
}

// Terminal is the price of the stock at time T for the standard normal value z.
func (c Call) Terminal(z float64) float64 {
	return c.S0 * math.Exp((c.Rate-c.Vol*c.Vol/2)*c.T+c.Vol*math.Sqrt(c.T)*z)
}

// Payoff is the discounted payoff exp(-rT) max(S_T - K, 0) for the normal value z.
func (c Call) Payoff(z float64) float64 {
	return math.Exp(-c.Rate*c.T) * math.Max(c.Terminal(z)-c.K, 0)
}

// Under is the discounted stock price exp(-rT) S_T, the control; its mean is S0.
func (c Call) Under(z float64) float64 { return math.Exp(-c.Rate*c.T) * c.Terminal(z) }

// BlackScholes is the exact price of the call.
func (c Call) BlackScholes() float64 {
	sq := c.Vol * math.Sqrt(c.T)
	d1 := (math.Log(c.S0/c.K) + (c.Rate+c.Vol*c.Vol/2)*c.T) / sq
	d2 := d1 - sq
	Phi := func(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }
	return c.S0*Phi(d1) - c.K*math.Exp(-c.Rate*c.T)*Phi(d2)
}

// NormalMean is the integral of g against the standard normal density on [-12, 12], by Simpson's rule with m
// panels; m must be even.
func NormalMean(g func(float64) float64, m int) float64 {
	a, b := -12.0, 12.0
	h := (b - a) / float64(m)
	phi := func(z float64) float64 { return math.Exp(-z*z/2) / math.Sqrt(2*math.Pi) }
	s := g(a)*phi(a) + g(b)*phi(b)
	for i := 1; i < m; i++ {
		z := a + float64(i)*h
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * g(z) * phi(z)
	}
	return s * h / 3
}

// ExpStrata returns the variance of e^U for U uniform on [a, b].
func ExpStrata(a, b float64) float64 {
	w := b - a
	m := (math.Exp(b) - math.Exp(a)) / w
	m2 := (math.Exp(2*b) - math.Exp(2*a)) / (2 * w)
	return m2 - m*m
}

// ExpProduct is the integrand prod_j e^{x_j}/(e - 1) of the stock, with the integral 1.
func ExpProduct(x []float64) float64 {
	p := 1.0
	for _, v := range x {
		p *= math.Exp(v) / (math.E - 1)
	}
	return p
}

// SumCoords is the control h(x) = x_1 + ... + x_d, with the mean d/2.
func SumCoords(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v
	}
	return s
}
