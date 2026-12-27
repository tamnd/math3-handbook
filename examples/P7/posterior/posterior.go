// Package posterior has the computations of the chapter on the theorem of
// Bernstein and von Mises: posterior laws on a grid and their distance from
// normal laws, Laplace's method for the evidence of a coin, a random walk of
// Metropolis in two dimensions, and the coverage of credible intervals.
package posterior

import (
	"math"
	"math/rand/v2"
)

// Phi is the distribution function of N(0, 1).
func Phi(x float64) float64 { return math.Erfc(-x/math.Sqrt2) / 2 }

// Distance returns the total variation distance of a law on [a, b] and the
// normal law with the given mean and standard deviation. The logarithm of the
// density is known up to a constant. It uses m cells.
func Distance(logDensity func(float64) float64, mean, sd, a, b float64, m int) float64 {
	step := (b - a) / float64(m)
	w := make([]float64, m)
	top := math.Inf(-1)
	for i := range w {
		w[i] = logDensity(a + (float64(i)+0.5)*step)
		top = math.Max(top, w[i])
	}
	total := 0.0
	for i := range w {
		w[i] = math.Exp(w[i] - top)
		total += w[i]
	}
	d := Phi((a-mean)/sd) + Phi((mean-b)/sd) // normal mass outside [a, b]
	for i := range w {
		t := (a + (float64(i)+0.5)*step - mean) / sd
		d += math.Abs(w[i]/total - step*math.Exp(-t*t/2)/(sd*math.Sqrt(2*math.Pi)))
	}
	return d / 2
}

// LogBeta is the logarithm of the beta function.
func LogBeta(a, b float64) float64 {
	x, _ := math.Lgamma(a)
	y, _ := math.Lgamma(b)
	z, _ := math.Lgamma(a + b)
	return x + y - z
}

// LogBetaDensity returns the logarithm of the density of Beta(a, b), without
// its constant.
func LogBetaDensity(a, b float64) func(float64) float64 {
	return func(p float64) float64 { return (a-1)*math.Log(p) + (b-1)*math.Log1p(-p) }
}

// CoinDistance is the distance of the posterior law for k heads in n tosses
// and the prior Beta(a, b) from the normal law with the mean k/n and the
// variance (k/n)(1 - k/n)/n.
func CoinDistance(n, k int, a, b float64) float64 {
	p := float64(k) / float64(n)
	sd := math.Sqrt(p * (1 - p) / float64(n))
	f := LogBetaDensity(a+float64(k), b+float64(n-k))
	return Distance(f, p, sd, 0, 1, 200000)
}

// BetaCDF is the distribution function of Beta(a, b), by a continued fraction.
func BetaCDF(x, a, b float64) float64 {
	if x <= 0 {
		return 0
	}
	if x >= 1 {
		return 1
	}
	if x > (a+1)/(a+b+2) {
		return 1 - BetaCDF(1-x, b, a)
	}
	const tiny = 1e-300
	c, d := 1.0, 1-(a+b)*x/(a+1)
	if math.Abs(d) < tiny {
		d = tiny
	}
	d = 1 / d
	h := d
	for m := 1.0; m < 10000; m++ {
		for _, t := range []float64{
			m * (b - m) * x / ((a + 2*m - 1) * (a + 2*m)),
			-(a + m) * (a + b + m) * x / ((a + 2*m) * (a + 2*m + 1)),
		} {
			d = 1 + t*d
			if math.Abs(d) < tiny {
				d = tiny
			}
			c = 1 + t/c
			if math.Abs(c) < tiny {
				c = tiny
			}
			d = 1 / d
			h *= d * c
		}
		if math.Abs(d*c-1) < 1e-15 {
			break
		}
	}
	return h * math.Exp(a*math.Log(x)+b*math.Log1p(-x)-LogBeta(a, b)) / a
}

// BetaQuantile is the quantile of Beta(a, b), by bisection.
func BetaQuantile(q, a, b float64) float64 {
	lo, hi := 0.0, 1.0
	for range 60 {
		mid := (lo + hi) / 2
		if BetaCDF(mid, a, b) < q {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// LogEvidence returns the logarithm of the integral of p^k (1-p)^(n-k) over
// the uniform prior, exact and by Laplace's method.
func LogEvidence(n, k int) (exact, laplace float64) {
	N, K := float64(n), float64(k)
	p := K / N
	best := K*math.Log(p) + (N-K)*math.Log(1-p)
	exact = LogBeta(K+1, N-K+1)
	laplace = best + math.Log(2*math.Pi/N)/2 + math.Log(p*(1-p))/2
	return exact, laplace
}

// LogBayesJeffreys is the logarithm of the Bayes factor of a coin with the
// prior of Jeffreys, Beta(1/2, 1/2), against a fair coin: exact, and by
// Laplace's method, where the information leaves only its constant pi.
func LogBayesJeffreys(n, k int) (exact, laplace float64) {
	N, K := float64(n), float64(k)
	p := K / N
	gain := K*math.Log(2*p) + (N-K)*math.Log(2*(1-p))
	exact = LogBeta(K+0.5, N-K+0.5) - LogBeta(0.5, 0.5) + N*math.Ln2
	return exact, gain + math.Log(2*math.Pi/N)/2 - math.Log(math.Pi)
}

// LogBayesFair returns the logarithm of the Bayes factor of a coin with a
// uniform chance against a fair coin: exact, by Laplace's method, and by the
// criterion of Schwarz.
func LogBayesFair(n, k int) (exact, laplace, schwarz float64) {
	N, K := float64(n), float64(k)
	p, fair := K/N, -N*math.Ln2
	e, l := LogEvidence(n, k)
	s := K*math.Log(p) + (N-K)*math.Log(1-p) - math.Log(N)/2
	return e - fair, l - fair, s - fair
}

// Interval is an interval as a function of the number k of heads in n tosses.
type Interval func(n, k int) (lo, hi float64)

// Credible is the interval between the quantiles 0.025 and 0.975 of the
// posterior law for the prior Beta(a, b).
func Credible(a, b float64) Interval {
	return func(n, k int) (float64, float64) {
		x, y := a+float64(k), b+float64(n-k)
		return BetaQuantile(0.025, x, y), BetaQuantile(0.975, x, y)
	}
}

// Wald is the interval k/n plus and minus 1.96 estimated standard errors.
func Wald(n, k int) (float64, float64) {
	p := float64(k) / float64(n)
	r := 1.959964 * math.Sqrt(p*(1-p)/float64(n))
	return p - r, p + r
}

// Coverage is the exact chance that the interval contains the chance p.
func Coverage(f Interval, n int, p float64) float64 {
	sum := 0.0
	for k := 0; k <= n; k++ {
		if lo, hi := f(n, k); lo <= p && p <= hi {
			sum += Binomial(n, k, p)
		}
	}
	return sum
}

// Binomial is the chance of k heads in n tosses.
func Binomial(n, k int, p float64) float64 {
	N, K := float64(n), float64(k)
	return math.Exp(-math.Log(N+1) - LogBeta(K+1, N-K+1) + K*math.Log(p) + (N-K)*math.Log1p(-p))
}

// Walk makes a random walk of Metropolis for the density exp(logDensity). A
// step is c times a normal vector with the covariance l l^T, where l is lower
// triangular. It returns the points after a start of burn steps, and the share
// of the steps that the walk accepts.
func Walk(logDensity func([2]float64) float64, start [2]float64, l [3]float64, c float64,
	burn, steps int, rng *rand.Rand) (points [][2]float64, accepted float64) {
	x, now, moves := start, logDensity(start), 0
	points = make([][2]float64, 0, burn+steps)
	for range burn + steps {
		u, v := rng.NormFloat64(), rng.NormFloat64()
		y := [2]float64{x[0] + c*l[0]*u, x[1] + c*(l[1]*u+l[2]*v)}
		// region: metropolis
		next := logDensity(y)
		if math.Log(rng.Float64()) < next-now {
			x, now = y, next
			moves++
		}
		points = append(points, x) // a refused step repeats the old point
		// endregion
	}
	return points[burn:], float64(moves) / float64(burn+steps)
}

// BatchMeans returns the mean of the values and its standard error from the
// means over the given number of blocks.
func BatchMeans(x []float64, batches int) (mean, se float64) {
	size := len(x) / batches
	means := make([]float64, batches)
	for j := range means {
		for _, v := range x[j*size : (j+1)*size] {
			means[j] += v / float64(size)
		}
		mean += means[j] / float64(batches)
	}
	s := 0.0
	for _, m := range means {
		s += (m - mean) * (m - mean)
	}
	return mean, math.Sqrt(s / float64(batches-1) / float64(batches))
}

// TwoCoins is the logarithm of the posterior density of (a, b), where a is the
// logit of the second chance and b the logarithm of the odds ratio, for k1 of
// n1 and k2 of n2, with independent priors N(0, 4).
func TwoCoins(n1, k1, n2, k2 int) func([2]float64) float64 {
	term := func(n, k int, x float64) float64 {
		return float64(k)*x - float64(n)*math.Log1p(math.Exp(x))
	}
	return func(t [2]float64) float64 {
		return term(n2, k2, t[0]) + term(n1, k1, t[0]+t[1]) - (t[0]*t[0]+t[1]*t[1])/8
	}
}

// Grid returns the mean and the standard deviation of b and the chance of
// b > 0 for the density exp(logDensity) of (a, b), by a grid of m times m
// cells on [-5, 3] x [-3, 6].
func Grid(logDensity func([2]float64) float64, m int) (mean, sd, positive float64) {
	top := math.Inf(-1)
	at := func(i, j int) [2]float64 {
		return [2]float64{-5 + 8*(float64(i)+0.5)/float64(m), -3 + 9*(float64(j)+0.5)/float64(m)}
	}
	for i := range m {
		for j := range m {
			top = math.Max(top, logDensity(at(i, j)))
		}
	}
	total, square := 0.0, 0.0
	for i := range m {
		for j := range m {
			x := at(i, j)
			w := math.Exp(logDensity(x) - top)
			total += w
			mean += w * x[1]
			square += w * x[1] * x[1]
			if x[1] > 0 {
				positive += w
			}
		}
	}
	mean /= total
	return mean, math.Sqrt(square/total - mean*mean), positive / total
}
