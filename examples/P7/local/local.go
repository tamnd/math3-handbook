// Package local has the methods of Chapter 10 of the volume on mathematical
// statistics: exact and limit power for a coin that is nearly fair, the slopes
// of three tests for a shift, and the simulation of an alternative with
// weights from samples under the hypothesis.
package local

import (
	"math"
	"math/rand/v2"
	"slices"
)

// Phi is the distribution function of the standard normal law.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// Quantile is the inverse of Phi, for 0 < p < 1.
func Quantile(p float64) float64 { return math.Sqrt2 * math.Erfinv(2*p-1) }

// Tail is the chance of k or more heads in n tosses with the chance p of a
// head.
func Tail(n, k int, p float64) float64 {
	sum := 0.0
	for j := n; j >= k; j-- {
		sum += binomial(n, j, p)
	}
	return sum
}

func binomial(n, j int, p float64) float64 {
	a, _ := math.Lgamma(float64(n + 1))
	b, _ := math.Lgamma(float64(j + 1))
	c, _ := math.Lgamma(float64(n - j + 1))
	return math.Exp(a - b - c + float64(j)*math.Log(p) + float64(n-j)*math.Log1p(-p))
}

// Coin is the test of a fair coin for n tosses. It rejects for K or more heads,
// and for K-1 heads with the chance Gamma. Its size is alpha.
type Coin struct {
	N, K  int
	Gamma float64
}

// NewCoin finds the test of the size alpha.
func NewCoin(n int, alpha float64) Coin {
	k, size := n+1, 0.0
	for size+binomial(n, k-1, 0.5) <= alpha {
		k--
		size += binomial(n, k, 0.5)
	}
	return Coin{n, k, (alpha - size) / binomial(n, k-1, 0.5)}
}

// Power is the chance to reject if a head has the chance p.
func (c Coin) Power(p float64) float64 {
	return Tail(c.N, c.K, p) + c.Gamma*binomial(c.N, c.K-1, p)
}

// LimitPower is the limit of the power at h/sqrt(n) for a test with the given
// slope.
func LimitPower(slope, h, alpha float64) float64 {
	return Phi(h*slope - Quantile(1-alpha))
}

// SampleSize is the number of data at which the limit formula gives the power
// beta at the shift theta.
func SampleSize(slope, theta, alpha, beta float64) float64 {
	return math.Pow((Quantile(1-alpha)+Quantile(beta))/(slope*theta), 2)
}

func simpson(f func(float64) float64, a, b float64, n int) float64 {
	h, s := (b-a)/float64(n), f(a)+f(b)
	for i := 1; i < n; i++ {
		s += f(a+float64(i)*h) * float64(2+2*(i%2))
	}
	return s * h / 3
}

// Slopes returns the slopes of the t test, the sign test and Wilcoxon's
// signed-rank test for a shift of a density f. The density is symmetric about 0
// and is 0, or too small to matter, outside [-end, end].
func Slopes(f func(float64) float64, end float64) (t, sign, wilcoxon float64) {
	// region slopes
	variance := 2 * simpson(func(x float64) float64 { return x * x * f(x) }, 0, end, 20000)
	square := 2 * simpson(func(x float64) float64 { return f(x) * f(x) }, 0, end, 20000)
	return 1 / math.Sqrt(variance), 2 * f(0), math.Sqrt(12) * square
	// endregion
}

// Weighted estimates the chance that a test rejects under the shift
// h/sqrt(n), from samples that are drawn under the shift 0. The function
// logRatio(x, t) is ln(f(x-t)/f(x)). It returns the estimate and
// an estimate of its standard error. The second one is too small if the rare
// samples with the largest weights are missing.
func Weighted(rng *rand.Rand, draw func(*rand.Rand) float64, logRatio func(x, t float64) float64,
	reject func([]float64) bool, n, reps int, h float64) (power, se float64) {
	x, shift := make([]float64, n), h/math.Sqrt(float64(n))
	sum, squares := 0.0, 0.0
	// region weights
	for range reps {
		l := 0.0 // the logarithm of the likelihood ratio
		for i := range x {
			x[i] = draw(rng)
			l += logRatio(x[i], shift)
		}
		if reject(x) {
			w := math.Exp(l)
			sum += w
			squares += w * w
		}
	}
	power = sum / float64(reps)
	se = math.Sqrt((squares/float64(reps) - power*power) / float64(reps))
	// endregion
	return power, se
}

// SignedRank is Wilcoxon's statistic, the sum of the ranks of |x_i| over the
// positive x_i. It changes the order of x.
func SignedRank(x []float64) int {
	slices.SortFunc(x, func(a, b float64) int {
		if math.Abs(a) < math.Abs(b) {
			return -1
		}
		return 1
	})
	w := 0
	for i, v := range x {
		if v > 0 {
			w += i + 1
		}
	}
	return w
}

// SignedRankCritical returns the least w for which the chance of a signed-rank
// statistic of at least w is at most alpha under a law that is symmetric about
// 0, and this chance.
func SignedRankCritical(n int, alpha float64) (w int, size float64) {
	top := n * (n + 1) / 2
	p := make([]float64, top+1)
	p[0] = 1
	for i := 1; i <= n; i++ {
		for s := top; s >= 0; s-- {
			p[s] /= 2
			if s >= i {
				p[s] += p[s-i] / 2
			}
		}
	}
	w = top + 1
	for size+p[w-1] <= alpha {
		w--
		size += p[w]
	}
	return w, size
}
