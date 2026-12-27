// Package asymp has the methods of Chapter 6 of the volume on mathematical
// statistics: the delta method with numeric derivatives, the three statistics
// of a test in a large sample, the interval from the likelihood ratio, and the
// bootstrap-t interval.
package asymp

import (
	"math"
	"math/rand/v2"
	"slices"
)

// Phi is the distribution function of the standard normal law.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// Density is the density of the standard normal law.
func Density(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }

// Quantile is the inverse of Phi, for 0 < p < 1.
func Quantile(p float64) float64 { return math.Sqrt2 * math.Erfinv(2*p-1) }

// Tail1 is the chance that a chi-squared variable with one degree of freedom
// is larger than x.
func Tail1(x float64) float64 { return math.Erfc(math.Sqrt(x / 2)) }

// Means returns the mean of the rows.
func Means(rows [][]float64) []float64 {
	m := make([]float64, len(rows[0]))
	for _, x := range rows {
		for j, v := range x {
			m[j] += v / float64(len(rows))
		}
	}
	return m
}

// Delta returns phi at the mean of the rows, and the standard error of this
// estimate by the delta method, with a numeric derivative of phi.
func Delta(rows [][]float64, phi func([]float64) float64) (est, se float64) {
	m := Means(rows)
	// region delta
	g := make([]float64, len(m)) // the derivative of phi at the mean m
	for j := range m {
		h := 1e-5 * (1 + math.Abs(m[j]))
		up, down := slices.Clone(m), slices.Clone(m)
		up[j] += h
		down[j] -= h
		g[j] = (phi(up) - phi(down)) / (2 * h)
	}
	sum := 0.0
	for _, x := range rows {
		d := 0.0
		for j := range m {
			d += g[j] * (x[j] - m[j])
		}
		sum += d * d
	}
	return phi(m), math.Sqrt(sum) / float64(len(rows))
	// endregion
}

// Ends returns the two ends of the set of all t in [lo, hi] with q(t) <= c. The
// function q falls from lo to est, is at most c at est, and rises from est to
// hi.
func Ends(q func(float64) float64, est, lo, hi, c float64) (a, b float64) {
	// region ends
	search := func(in, out float64) float64 {
		for range 100 {
			mid := (in + out) / 2
			if q(mid) <= c {
				in = mid
			} else {
				out = mid
			}
		}
		return in
	}
	return search(est, lo), search(est, hi)
	// endregion
}

// BootstrapT returns the bootstrap-t interval with the level 1 - alpha for phi
// at the mean of the law of the rows, from B samples of the sample.
func BootstrapT(rows [][]float64, phi func([]float64) float64, alpha float64, B int, rng *rand.Rand) (a, b float64) {
	est, se := Delta(rows, phi)
	// region bootstrap
	t, star := make([]float64, B), make([][]float64, len(rows))
	for i := range t {
		for j := range star {
			star[j] = rows[rng.IntN(len(rows))]
		}
		e, s := Delta(star, phi)
		t[i] = (e - est) / s
	}
	slices.Sort(t)
	k := int(alpha / 2 * float64(B))
	return est - t[B-1-k]*se, est - t[k]*se
	// endregion
}

// Correlation is the correlation coefficient as a function of the five means of
// x, y, x*x, y*y and x*y.
func Correlation(m []float64) float64 {
	return (m[4] - m[0]*m[1]) / math.Sqrt((m[2]-m[0]*m[0])*(m[3]-m[1]*m[1]))
}

// Moments returns the row of the five values x, y, x*x, y*y and x*y.
func Moments(x, y float64) []float64 { return []float64{x, y, x * x, y * y, x * y} }

// CorrelationLR is the likelihood ratio statistic of n normal pairs with the
// sample correlation r, for the hypothesis that the correlation is rho.
func CorrelationLR(r, rho float64, n int) float64 {
	a := 1 - rho*r
	return float64(n) * math.Log(a*a/((1-rho*rho)*(1-r*r)))
}

// FisherInterval is the interval for a correlation from Fisher's logarithm,
// with the standard error 1/sqrt(n - 3).
func FisherInterval(r float64, n int, alpha float64) (a, b float64) {
	z, d := math.Atanh(r), Quantile(1-alpha/2)/math.Sqrt(float64(n-3))
	return math.Tanh(z - d), math.Tanh(z + d)
}

// Table has the counts of a table with two rows and two columns.
type Table [2][2]float64

// margins returns the sums of the rows, the sums of the columns, and the total.
func (t Table) margins() (row, col [2]float64, n float64) {
	for i := range 2 {
		for j := range 2 {
			row[i] += t[i][j]
			col[j] += t[i][j]
			n += t[i][j]
		}
	}
	return row, col, n
}

// Pearson is Pearson's statistic for the independence of rows and columns.
func (t Table) Pearson() float64 {
	row, col, n := t.margins()
	s := 0.0
	for i := range 2 {
		for j := range 2 {
			e := row[i] * col[j] / n
			s += (t[i][j] - e) * (t[i][j] - e) / e
		}
	}
	return s
}

// Likelihood is twice the logarithm of the likelihood ratio for independence.
func (t Table) Likelihood() float64 {
	row, col, n := t.margins()
	s := 0.0
	for i := range 2 {
		for j := range 2 {
			if t[i][j] > 0 {
				s += 2 * t[i][j] * math.Log(t[i][j]*n/(row[i]*col[j]))
			}
		}
	}
	return s
}

// WaldOdds is Wald's statistic for the logarithm of the odds ratio.
func (t Table) WaldOdds() float64 {
	b := math.Log(t[0][0] * t[1][1] / (t[0][1] * t[1][0]))
	return b * b / (1/t[0][0] + 1/t[0][1] + 1/t[1][0] + 1/t[1][1])
}

// WaldDifference is Wald's statistic for the difference of the two shares.
func (t Table) WaldDifference() float64 {
	row, _, _ := t.margins()
	p, q := t[0][0]/row[0], t[1][0]/row[1]
	return (p - q) * (p - q) / (p*(1-p)/row[0] + q*(1-q)/row[1])
}

// Digamma is the derivative of the logarithm of the gamma function, for x > 0.
func Digamma(x float64) float64 {
	s := 0.0
	for ; x < 12; x++ {
		s -= 1 / x
	}
	y := 1 / (x * x)
	return s + math.Log(x) - 1/(2*x) - y*(1.0/12-y*(1.0/120-y*(1.0/252-y/240)))
}

// Trigamma is the derivative of Digamma.
func Trigamma(x float64) float64 {
	s := 0.0
	for ; x < 12; x++ {
		s += 1 / (x * x)
	}
	y := 1 / (x * x)
	return s + 1/x + y/2 + y/x*(1.0/6-y*(1.0/30-y*(1.0/42-y/30)))
}

// GammaShape tests the hypothesis that a gamma law with a free mean has the
// shape 1. The number D is the logarithm of the mean minus the mean of the
// logarithms. It returns the estimate of the shape and the three statistics.
func GammaShape(n int, D float64) (shape, lr, wald, score float64) {
	N := float64(n)
	lo, hi := 1e-6, 1e6
	for range 200 {
		mid := math.Sqrt(lo * hi)
		if math.Log(mid)-Digamma(mid) > D {
			lo = mid
		} else {
			hi = mid
		}
	}
	a := math.Sqrt(lo * hi)
	lg, _ := math.Lgamma(a)
	lr = 2 * N * (a*math.Log(a) - lg - (a-1)*D - (a - 1))
	wald = N * (a - 1) * (a - 1) * (Trigamma(a) - 1/a)
	s := -Digamma(1) - D
	score = N * s * s / (Trigamma(1) - 1)
	return a, lr, wald, score
}

// PoissonTests returns the three statistics for the hypothesis that the mean of
// a Poisson law is t0, from the sum s of n data. Wald's statistic is infinite
// for s = 0.
func PoissonTests(s, n int, t0 float64) (lr, wald, score float64) {
	N := float64(n)
	x := float64(s) / N
	if s > 0 {
		lr = 2 * N * x * math.Log(x/t0)
	}
	lr += 2 * N * (t0 - x)
	d := N * (x - t0) * (x - t0)
	return lr, d / x, d / t0
}
