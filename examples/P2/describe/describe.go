// Package describe computes the descriptive statistics of P2 Chapter 1: the
// mean and variance in one pass, sample quantiles, the five-number summary,
// the trimmed mean, the median absolute deviation, the kernel density
// estimate and the band of Dvoretzky, Kiefer and Wolfowitz.
package describe

import (
	"math"
	"math/rand/v2"
	"slices"

	"github.com/tamnd/math3-handbook/examples/P1/ecdf"
)

// Welford keeps the count, the mean and the sum of squared deviations of the
// values seen so far. The zero value is an empty sample.
type Welford struct {
	n    int
	mean float64
	m2   float64 // the sum of (x_i - mean)^2 over the values seen
}

// Add takes one more value into the running summary.
func (w *Welford) Add(x float64) {
	// region welford
	w.n++
	d := x - w.mean            // the distance to the old mean
	w.mean += d / float64(w.n) // the new mean
	w.m2 += d * (x - w.mean)   // old distance times new distance
	// endregion
}

// N returns the number of values seen.
func (w *Welford) N() int { return w.n }

// Mean returns the sample mean, or NaN for an empty sample.
func (w *Welford) Mean() float64 {
	if w.n == 0 {
		return math.NaN()
	}
	return w.mean
}

// Variance returns the sample variance with the divisor n - 1, or NaN when
// fewer than two values were seen.
func (w *Welford) Variance() float64 {
	if w.n < 2 {
		return math.NaN()
	}
	return w.m2 / float64(w.n-1)
}

// TwoPass returns the mean and the sample variance (divisor n - 1) by two
// passes over the data: first the mean, then the squared deviations.
func TwoPass(xs []float64) (mean, variance float64) {
	n := float64(len(xs))
	for _, x := range xs {
		mean += x
	}
	mean /= n
	for _, x := range xs {
		variance += (x - mean) * (x - mean)
	}
	return mean, variance / (n - 1)
}

// OnePass returns the mean and the sample variance by the textbook formula
// (sum x^2 - n mean^2) / (n - 1) in one pass. It loses digits when the mean is
// large compared with the spread; the tests show the loss.
func OnePass(xs []float64) (mean, variance float64) {
	n := float64(len(xs))
	var s, s2 float64
	// region onepass
	for _, x := range xs {
		s += x
		s2 += x * x
	}
	mean = s / n
	variance = (s2 - n*mean*mean) / (n - 1)
	// endregion
	return mean, variance
}

// Sorted returns a sorted copy of the data.
func Sorted(xs []float64) []float64 {
	ys := slices.Clone(xs)
	slices.Sort(ys)
	return ys
}

// QuantileInverse returns the p-quantile of the empirical distribution
// function, the order statistic x_(k) with k = ceil(n p), for 0 < p <= 1.
// The data must be sorted.
func QuantileInverse(sorted []float64, p float64) float64 {
	n := len(sorted)
	k := int(math.Ceil(float64(n) * p))
	k = min(max(k, 1), n)
	return sorted[k-1]
}

// QuantileLinear returns the p-quantile that joins the points
// ((k - 1)/(n - 1), x_(k)) by straight lines, for 0 <= p <= 1. Many programs
// use it as their default. The data must be sorted.
func QuantileLinear(sorted []float64, p float64) float64 {
	n := len(sorted)
	// region linear
	h := float64(n-1) * p // the place, counted from 0
	k := int(math.Floor(h))
	if k >= n-1 {
		return sorted[n-1]
	}
	return sorted[k] + (h-float64(k))*(sorted[k+1]-sorted[k])
	// endregion
}

// Median returns the middle value of the data, or the mean of the two middle
// values when the number of values is even.
func Median(xs []float64) float64 {
	return middle(Sorted(xs))
}

func middle(s []float64) float64 {
	n := len(s)
	if n%2 == 1 {
		return s[n/2]
	}
	return (s[n/2-1] + s[n/2]) / 2
}

// FiveNumber returns the least value, the lower quartile, the median, the
// upper quartile and the greatest value. The quartiles are the medians of the
// lower and upper halves; for odd n the median is in neither half.
func FiveNumber(xs []float64) [5]float64 {
	s := Sorted(xs)
	n := len(s)
	half := n / 2
	return [5]float64{s[0], middle(s[:half]), middle(s), middle(s[n-half:]), s[n-1]}
}

// TrimmedMean returns the mean of the data after the floor(alpha n) least and
// the floor(alpha n) greatest values are removed, for 0 <= alpha < 1/2.
func TrimmedMean(xs []float64, alpha float64) float64 {
	s := Sorted(xs)
	// region trimmed
	g := int(math.Floor(alpha * float64(len(s)))) // removed at each end
	sum := 0.0
	for _, x := range s[g : len(s)-g] {
		sum += x
	}
	return sum / float64(len(s)-2*g)
	// endregion
}

// MAD returns the median absolute deviation, the median of the distances
// |x_i - m| of the values from their median m.
func MAD(xs []float64) float64 {
	m := Median(xs)
	d := make([]float64, len(xs))
	for i, x := range xs {
		d[i] = math.Abs(x - m)
	}
	return Median(d)
}

// MADNormal is the factor 1/Phi^{-1}(3/4) that turns the MAD into an estimate
// of sigma for normal data.
const MADNormal = 1.482602218505602

// KDE returns the kernel density estimate with the standard normal kernel and
// the bandwidth h at the point x.
func KDE(xs []float64, h, x float64) float64 {
	// region kde
	sum := 0.0
	for _, xi := range xs {
		u := (x - xi) / h
		sum += math.Exp(-u*u/2) / math.Sqrt(2*math.Pi)
	}
	return sum / (float64(len(xs)) * h)
	// endregion
}

// Bandwidth returns Silverman's rule of thumb
// 0.9 min(s, IQR/1.34) n^(-1/5), with the quartiles of QuantileLinear.
func Bandwidth(xs []float64) float64 {
	s := Sorted(xs)
	_, v := TwoPass(s)
	iqr := QuantileLinear(s, 0.75) - QuantileLinear(s, 0.25)
	spread := math.Sqrt(v)
	if iqr > 0 {
		spread = min(spread, iqr/1.34)
	}
	return 0.9 * spread * math.Pow(float64(len(s)), -0.2)
}

// DKWBand returns the half width sqrt(ln(2/alpha) / (2n)) of the band around
// the empirical distribution function that holds F with probability at least
// 1 - alpha, by the inequality of Dvoretzky, Kiefer and Wolfowitz with
// Massart's constant.
func DKWBand(n int, alpha float64) float64 {
	return math.Sqrt(math.Log(2/alpha) / (2 * float64(n)))
}

// BandMisses draws trials samples of size n from the waiting time with rate 1
// and returns the fraction of samples whose empirical distribution function
// leaves the DKW band of level alpha somewhere.
func BandMisses(rng *rand.Rand, n, trials int, alpha float64) float64 {
	eps := DKWBand(n, alpha)
	miss := 0
	// region dkw
	for range trials {
		xs := ecdf.Quantile(rng, n, ecdf.ExpQuantile) // a fresh sample
		if ecdf.Distance(xs, ecdf.ExpCDF) > eps {     // F leaves the band
			miss++
		}
	}
	// endregion
	return float64(miss) / float64(trials)
}
