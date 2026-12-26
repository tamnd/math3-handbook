// Package bounds computes the examples of P7 Chapter 3 on unbiased estimation.
//
// It finds the score and the information of a law by numerical derivatives and
// simulation, with a check that the mean of the score is 0. It computes the
// bound of Cramér and Rao, the bound of Hammersley, Chapman and Robbins, and
// the bound of van Trees, and it has U-statistics, the jackknife and the
// variance components of a balanced design.
package bounds

import "math"

// LogDensity is the logarithm of a density at x for a vector of parameters.
type LogDensity func(theta []float64, x float64) float64

// Score returns the gradient of logp in theta by central differences.
func Score(logp LogDensity, theta []float64, x, step float64) []float64 {
	s := make([]float64, len(theta))
	at := append([]float64(nil), theta...)
	for i := range theta {
		at[i] = theta[i] + step
		up := logp(at, x)
		at[i] = theta[i] - step
		s[i] = (up - logp(at, x)) / (2 * step)
		at[i] = theta[i]
	}
	return s
}

// Information draws n values and returns the mean of the score, the mean of
// its square matrix, and the largest distance of a mean from 0 in units of its
// standard error. If this distance is above 4, a condition may fail.
func Information(logp LogDensity, theta []float64, draw func() float64, n int, step float64) (mean []float64, info [][]float64, worst float64) {
	k, size := len(theta), float64(n)
	mean = make([]float64, k)
	info = make([][]float64, k)
	for i := range info {
		info[i] = make([]float64, k)
	}
	// region information
	for range n {
		s := Score(logp, theta, draw(), step)
		for i := range s {
			mean[i] += s[i] / size
			for j := range s {
				info[i][j] += s[i] * s[j] / size
			}
		}
	}
	// endregion
	for i := range mean {
		// Rounding can make the variance of a constant score negative.
		spread := math.Sqrt(max(info[i][i]-mean[i]*mean[i], 0) / size)
		if mean[i] != 0 {
			worst = max(worst, math.Abs(mean[i])/spread)
		}
	}
	return mean, info, worst
}

// integral returns the integral of f over [a, b] by Simpson's rule.
func integral(a, b float64, f func(t float64) float64) float64 {
	const n = 2000
	h := (b - a) / n
	sum := f(a) + f(b)
	for i := 1; i < n; i++ {
		sum += float64(2+2*(i%2)) * f(a+float64(i)*h)
	}
	return sum * h / 3
}

// Trigamma returns the second derivative of the logarithm of the gamma
// function at a > 0.
func Trigamma(a float64) float64 {
	sum := 0.0
	for ; a < 20; a++ {
		sum += 1 / (a * a)
	}
	u := 1 / (a * a)
	return sum + 1/a + u/2 + u/a*(1.0/6-u*(1.0/30-u/42))
}

// DifferenceBound returns the largest value of gain(t)^2/chi(t) for t in
// (0, end) and the point where it is reached. Here gain is a difference of two
// values of the target, and chi is the chi-squared distance of the two laws.
func DifferenceBound(gain, chi func(t float64) float64, end float64) (bound, at float64) {
	const n = 1000
	value := func(t float64) float64 { return gain(t) * gain(t) / chi(t) }
	for i := 1; i < n; i++ {
		if t := end * float64(i) / n; value(t) > bound {
			bound, at = value(t), t
		}
	}
	low, high := max(at-end/n, end/n/n), at+end/n
	for high-low > 1e-9*end {
		a, b := low+(high-low)/3, high-(high-low)/3
		if value(a) < value(b) {
			low = a
		} else {
			high = b
		}
	}
	return max(bound, value(low)), low
}

// VanTrees returns the bound of van Trees for the prior with the density
// cos^2 on [center-m, center+m]. Here slope is the derivative of the target,
// and info is the information of the whole sample.
func VanTrees(slope, info func(theta float64) float64, center, m float64) float64 {
	prior := func(t float64) float64 {
		c := math.Cos(math.Pi * (t - center) / (2 * m))
		return c * c / m
	}
	top := integral(center-m, center+m, func(t float64) float64 { return slope(t) * prior(t) })
	mean := integral(center-m, center+m, func(t float64) float64 { return info(t) * prior(t) })
	return top * top / (mean + math.Pi*math.Pi/(m*m))
}

// OverPoisson returns the mean of f(S) for a Poisson variable S with mean m.
func OverPoisson(m float64, f func(s int) float64) float64 {
	w, sum := math.Exp(-m), 0.0
	for s := 0; s <= 80+int(4*m); s++ {
		sum += w * f(s)
		w *= m / float64(s+1)
	}
	return sum
}

// UStatistic returns the mean of the symmetric function h over all subsets of
// x with r elements.
func UStatistic(x []float64, r int, h func(v []float64) float64) float64 {
	v := make([]float64, r)
	sum, count := 0.0, 0.0
	var choose func(first, filled int)
	choose = func(first, filled int) {
		if filled == r {
			sum += h(v)
			count++
			return
		}
		for i := first; i <= len(x)-(r-filled); i++ {
			v[filled] = x[i]
			choose(i+1, filled+1)
		}
	}
	choose(0, 0)
	return sum / count
}

// binomial returns the number of subsets with k of n elements.
func binomial(n, k int) float64 {
	c := 1.0
	for i := 1; i <= k; i++ {
		c *= float64(n-k+i) / float64(i)
	}
	return max(c, 0)
}

// UVariance returns the variance of a U-statistic for n values from the
// numbers zeta[c], c = 1, ..., r. The entry zeta[0] is not used.
func UVariance(n int, zeta []float64) float64 {
	r, sum := len(zeta)-1, 0.0
	for c := 1; c <= r; c++ {
		sum += binomial(r, c) * binomial(n-r, r-c) * zeta[c]
	}
	return sum / binomial(n, r)
}

// Jackknife returns the jackknife estimate that belongs to the statistic f.
func Jackknife(x []float64, f func(x []float64) float64) float64 {
	n, sum := len(x), 0.0
	for i := range x {
		rest := append(append([]float64(nil), x[:i]...), x[i+1:]...)
		sum += f(rest)
	}
	return float64(n)*f(x) - float64(n-1)*sum/float64(n)
}

// Mean returns the mean of the numbers x.
func Mean(x []float64) float64 {
	sum := 0.0
	for _, v := range x {
		sum += v
	}
	return sum / float64(len(x))
}

// MeanSquares returns the mean square between the rows of x and the mean
// square within the rows. All rows have the same length.
func MeanSquares(x [][]float64) (between, within float64) {
	k, m := float64(len(x)), float64(len(x[0]))
	var means []float64
	for _, row := range x {
		means = append(means, Mean(row))
	}
	grand := Mean(means)
	for i, row := range x {
		between += m * (means[i] - grand) * (means[i] - grand) / (k - 1)
		for _, v := range row {
			within += (v - means[i]) * (v - means[i]) / (k * (m - 1))
		}
	}
	return between, within
}

// NegativeChance returns the chance that the estimate of the batch variance
// is negative, for k batches of m values. The batch variance is ratio times
// the variance of one value in a batch.
func NegativeChance(k, m int, ratio float64) float64 {
	a, b := float64(k-1)/2, float64(k*(m-1))/2
	// U = S_B/tau^2 / (S_B/tau^2 + S_W/sigma^2) has the beta law with a and b.
	c := float64(k-1) / float64(k*(m-1)) / (1 + float64(m)*ratio)
	la, _ := math.Lgamma(a)
	lb, _ := math.Lgamma(b)
	lc, _ := math.Lgamma(a + b)
	return integral(0, math.Sqrt(c/(1+c)), func(t float64) float64 {
		return 2 * math.Exp(lc-la-lb) * math.Pow(t, 2*a-1) * math.Pow(1-t*t, b-1)
	})
}
