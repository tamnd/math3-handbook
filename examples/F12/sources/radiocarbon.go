// Package sources has the programs of F12 Chapter 1. It computes conventional radiocarbon ages and their errors,
// combines several ages by the inverse-variance weighted mean, computes the test statistic T with the 5 percent points of
// the chi-square law, and recomputes the tablet Plimpton 322 from its generating numbers to find the errors of the
// scribe.
package sources

import "math"

// LibbyHalfLife is the half-life of radiocarbon, in years, that the convention of Stuiver and Polach (1977) keeps.
const LibbyHalfLife = 5568.0

// MeanLife returns the Libby mean life 5568/ln 2, about 8033 years.
func MeanLife() float64 {
	return LibbyHalfLife / math.Ln2
}

// Age returns the conventional radiocarbon age, in years before 1950, of a sample whose activity is the fraction f of
// the modern activity. It also returns the first-order error of the age when f has the error sf.
func Age(f, sf float64) (t, st float64) {
	// region age
	tau := LibbyHalfLife / math.Ln2
	t = -tau * math.Log(f)
	st = tau * sf / f
	// endregion
	return t, st
}

// Fraction returns the fraction of the modern activity left after t years: 2^(-t/5568).
func Fraction(t float64) float64 {
	return math.Exp2(-t / LibbyHalfLife)
}

// Combined holds the inverse-variance weighted mean of k ages, its error and the statistic T, with k-1 degrees of
// freedom.
type Combined struct {
	Mean, Err, T float64
	DF           int
}

// Combine returns the weighted mean of the ages t with errors s, its error, and the statistic T. It computes T in
// both forms of the text and panics if they do not agree.
func Combine(t, s []float64) Combined {
	if len(t) != len(s) || len(t) < 2 {
		panic("Combine needs at least two ages with errors")
	}
	// region combine
	var sw, swt, swtt float64
	for i := range t {
		w := 1 / (s[i] * s[i])
		sw += w
		swt += w * t[i]
		swtt += w * t[i] * t[i]
	}
	mean := swt / sw
	var T float64
	for i := range t {
		d := t[i] - mean
		T += d * d / (s[i] * s[i])
	}
	// endregion
	T2 := swtt - swt*swt/sw
	if math.Abs(T-T2) > 1e-6*(1+T) {
		panic("the two forms of T disagree")
	}
	return Combined{Mean: mean, Err: 1 / math.Sqrt(sw), T: T, DF: len(t) - 1}
}

// ChiSquareTail returns the probability that a chi-square variable with df degrees of freedom exceeds x. It uses the
// series of the regularized lower incomplete gamma function, which converges for all x >= 0.
func ChiSquareTail(x float64, df int) float64 {
	a := float64(df) / 2
	z := x / 2
	if z <= 0 {
		return 1
	}
	term := 1 / a
	sum := term
	for n := 1; n < 10000; n++ {
		term *= z / (a + float64(n))
		sum += term
		if term < sum*1e-17 {
			break
		}
	}
	lg, _ := math.Lgamma(a)
	lower := math.Exp(a*math.Log(z) - z - lg + math.Log(sum))
	return 1 - lower
}

// ChiSquare5 returns the 5 percent point of the chi-square law with df degrees of freedom: the number c with tail
// probability 0.05. It finds c by bisection.
func ChiSquare5(df int) float64 {
	lo, hi := 0.0, 100.0+10*float64(df)
	for range 200 {
		mid := (lo + hi) / 2
		if ChiSquareTail(mid, df) > 0.05 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// Bakhshali holds the five radiocarbon ages of Chivall et al. (2024), Table 1, with their errors at one standard
// deviation, in years BP. The folios are 15, 16, 23, 33 and 55.
var Bakhshali = struct {
	Folio []int
	Age   []float64
	Err   []float64
}{
	Folio: []int{15, 16, 23, 33, 55},
	Age:   []float64{1145, 1047, 1096, 1108, 1137},
	Err:   []float64{23, 23, 24, 26, 23},
}

// SurvivalOfCopies returns (1-p)^n, the chance that a passage is copied n times with no error when each copy
// changes it with chance p, independently. It is a model, not a fact about scribes.
func SurvivalOfCopies(p float64, n int) float64 {
	return math.Pow(1-p, float64(n))
}
