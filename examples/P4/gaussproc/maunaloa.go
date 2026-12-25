package gaussproc

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/P4/data"
)

// MaunaLoa returns the covariance function of Section 5.4.3 of Rasmussen and Williams with the parameters
// p[0], ..., p[9], in ppm and years. The variance p[10]^2 of the independent noise is not part of it.
func MaunaLoa(p []float64) Cov {
	return func(s, t float64) float64 {
		d := s - t
		sin := math.Sin(math.Pi * d)
		trend := p[0] * p[0] * math.Exp(-d*d/(2*p[1]*p[1]))
		season := p[2] * p[2] * math.Exp(-d*d/(2*p[3]*p[3])-2*sin*sin/(p[4]*p[4]))
		medium := p[5] * p[5] * math.Pow(1+d*d/(2*p[7]*p[6]*p[6]), -p[7])
		short := p[8] * p[8] * math.Exp(-d*d/(2*p[9]*p[9]))
		return trend + season + medium + short
	}
}

// Start holds rounded starting values for the eleven parameters.
var Start = []float64{50, 50, 2, 100, 1, 1, 1, 1, 0.2, 0.1, 0.2}

// Long and Short hold the parameters at the two highest local maxima of the marginal likelihood of the months to
// December 2015, with the shape p[7] = 1. Long is the higher one. TestMaunaLoaFit finds both again.
var (
	Long  = []float64{195.2, 127.4, 2.816, 145.8, 1.506, 0.6870, 1.213, 1, 0.1990, 0.1293, 0.1975}
	Short = []float64{60.29, 35.65, 2.804, 143.8, 1.504, 0.5869, 1.057, 1, 0.1956, 0.1267, 0.1971}
)

// WithShape puts the shape 1 into a vector of the ten other parameters.
func WithShape(q []float64) []float64 {
	p := append([]float64(nil), q[:7]...)
	return append(append(p, 1), q[7:]...)
}

// FitMaunaLoa maximizes the marginal likelihood of the centered monthly values y with the shape 1. With free
// true it fits the shape as well.
func FitMaunaLoa(y []float64, free bool, restarts int, rng *rand.Rand) ([]float64, float64) {
	l := GridLikelihood(y)
	if free {
		return Fit(l, Start, restarts, rng)
	}
	start := append(append([]float64(nil), Start[:7]...), Start[8:]...)
	q, v := Fit(func(q []float64) float64 { return l(WithShape(q)) }, start, restarts, rng)
	return WithShape(q), v
}

// Score holds the errors of a prediction: value minus predicted mean, and the half width of the 95 percent band
// for a noisy value.
type Score struct{ Err, Half []float64 }

// Predict conditions on the months of train, centered at their mean, and compares with the months of test.
func Predict(train, test Record, p []float64) (Score, error) {
	m, y := Center(train.Value)
	noise := p[10] * p[10]
	post, err := Condition(train.Time, y, MaunaLoa(p), noise)
	if err != nil {
		return Score{}, err
	}
	var s Score
	for i, t := range test.Time {
		a, v := post.At(t)
		s.Err = append(s.Err, test.Value[i]-m-a)
		s.Half = append(s.Half, 1.96*math.Sqrt(v+noise))
	}
	return s, nil
}

// PredictNext predicts each month of test from all months before it, with the parameters p and the mean of train.
func PredictNext(train, test Record, p []float64) Score {
	m, y := Center(train.Value)
	for _, v := range test.Value {
		y = append(y, v-m)
	}
	e, v := OneStep(y, Lags(p, len(y)))
	var s Score
	for i := len(train.Value); i < len(y); i++ {
		s.Err = append(s.Err, e[i])
		s.Half = append(s.Half, 1.96*math.Sqrt(v[i]))
	}
	return s
}

// Summary returns the mean error, the mean absolute error and the number of values inside the band.
func (s Score) Summary() (mean, abs float64, inside int) {
	for i, e := range s.Err {
		mean += e / float64(len(s.Err))
		abs += math.Abs(e) / float64(len(s.Err))
		if math.Abs(e) <= s.Half[i] {
			inside++
		}
	}
	return mean, abs, inside
}

// Quadratic fits a parabola in time plus one constant for each calendar month by least squares, and returns the
// errors on test.
func Quadratic(train, test Record) []float64 {
	row := func(t float64) []float64 {
		x := make([]float64, 14)
		u := (t - 1987) / 29
		x[int(math.Floor(12*(t-math.Floor(t))))] = 1
		x[12], x[13] = u, u*u
		return x
	}
	A, b := make([][]float64, 14), make([]float64, 14)
	for i := range A {
		A[i] = make([]float64, 14)
	}
	for i, t := range train.Time {
		x := row(t)
		for j := range x {
			b[j] += x[j] * train.Value[i]
			for k := range x {
				A[j][k] += x[j] * x[k]
			}
		}
	}
	L, err := Factor(A, 0)
	if err != nil {
		return nil
	}
	c := backward(L, forward(L, b))
	var e []float64
	for i, t := range test.Time {
		e = append(e, test.Value[i]-dot(c, row(t)))
	}
	return e
}

// Record holds the monthly means: Time in years, with a month at its middle, and Value in ppm.
type Record struct{ Time, Value []float64 }

// Split returns the months to December of the year last and the months after it.
func Split(ms []data.Month, last int) (train, test Record) {
	for _, m := range ms {
		r := &train
		if m.Year > last {
			r = &test
		}
		r.Time = append(r.Time, float64(m.Year)+(float64(m.Month)-0.5)/12)
		r.Value = append(r.Value, m.Average)
	}
	return train, test
}

// Center returns the mean of y and the values minus the mean.
func Center(y []float64) (float64, []float64) {
	m := 0.0
	for _, v := range y {
		m += v / float64(len(y))
	}
	c := make([]float64, len(y))
	for i, v := range y {
		c[i] = v - m
	}
	return m, c
}

// Lags returns the covariances of n monthly values at the lags 0, ..., n-1, with the noise at the lag 0.
func Lags(p []float64, n int) []float64 {
	k, r := MaunaLoa(p), make([]float64, n)
	for h := range r {
		r[h] = k(0, float64(h)/12)
	}
	r[0] += p[10] * p[10]
	return r
}

// GridLikelihood returns the log marginal likelihood of monthly values y as a function of the parameters.
func GridLikelihood(y []float64) func([]float64) float64 {
	return func(p []float64) float64 {
		if l := LogLikelihoodGrid(y, Lags(p, len(y))); !math.IsNaN(l) {
			return l
		}
		return math.Inf(-1)
	}
}
