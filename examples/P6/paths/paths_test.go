package paths

import (
	"math"
	"math/rand/v2"
	"testing"
)

func rng(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g within %g", what, got, want, tol)
	}
}

// The sums of Section 1.1 on one path with 1000 steps, along the partitions
// with n = 10, 100 and 1000 pieces.
func TestOpening(t *testing.T) {
	b := Brownian(rng(1), 1000, 1)
	for _, n := range []int{10, 100, 1000} {
		sq, ab := Sums(b, 1000/n)
		t.Logf("n=%4d squares=%.4f sd=%.4f absolute=%.4f mean=%.4f", n, sq, math.Sqrt(2/float64(n)), ab, MeanAbsolute(n))
	}
	near(t, "sqrt(2n/pi) for n = 1000", MeanAbsolute(1000), 25.2313, 1e-4)
	near(t, "sqrt(2/n) for n = 1000", math.Sqrt(2.0/1000), 0.0447, 1e-4)
}

// The mean of the sum of the absolute increments lies within three standard
// errors of sqrt(2n/pi). Each |increment| has the variance (1 - 2/pi)/n, so
// the sum has the variance 1 - 2/pi for every n.
func TestMeanAbsolute(t *testing.T) {
	const paths = 8000
	for _, n := range []int{10, 100, 1000} {
		sum := 0.0
		for seed := range uint64(paths) {
			_, ab := Sums(Brownian(rng(seed+100), n, 1), 1)
			sum += ab
		}
		se := math.Sqrt((1 - 2/math.Pi) / paths)
		t.Logf("n=%4d mean absolute=%.4f want %.4f, se %.4f", n, sum/paths, MeanAbsolute(n), se)
		near(t, "mean of the sum of absolute increments", sum/paths, MeanAbsolute(n), 3*se)
	}
}

// The exercise (Compute): the mean and the standard deviation of the sum of
// squares over 1000 paths, for n = 10, 100 and 1000.
func TestSquareStats(t *testing.T) {
	const paths = 1000
	ns := []int{10, 100, 1000}
	s1, s2 := make([]float64, 3), make([]float64, 3)
	for seed := range uint64(paths) {
		b := Brownian(rng(seed+5000), 1000, 1)
		for i, n := range ns {
			sq, _ := Sums(b, 1000/n)
			s1[i] += sq
			s2[i] += sq * sq
		}
	}
	for i, n := range ns {
		mean := s1[i] / paths
		sd := math.Sqrt((s2[i] - paths*mean*mean) / (paths - 1))
		want := math.Sqrt(2 / float64(n))
		t.Logf("n=%4d mean=%.4f sd=%.4f want sd %.4f", n, mean, sd, want)
		near(t, "mean of the sum of squares", mean, 1, 4*want/math.Sqrt(paths))
		near(t, "sd of the sum of squares", sd, want, 0.1*want)
	}
}

// The means 2 Phi(1/sqrt(t)) - 1 of 1/|B_t| at t = 1 and t = 4, against the
// closed form and against 200000 samples.
func TestStrict(t *testing.T) {
	near(t, "mean at t = 1", InverseNormMean(1, 1), 0.6827, 5e-5)
	near(t, "mean at t = 4", InverseNormMean(4, 1), 0.3829, 5e-5)
	r := rng(7)
	for _, s := range []float64{1, 4} {
		const samples = 200000
		sum, sq := 0.0, 0.0
		for range samples {
			x := InverseNorm(r, s)
			sum += x
			sq += x * x
		}
		mean := sum / samples
		se := math.Sqrt((sq/samples - mean*mean) / samples)
		t.Logf("t=%g sample mean=%.4f exact=%.4f se=%.4f", s, mean, InverseNormMean(s, 1), se)
		near(t, "sample mean of 1/|B_t|", mean, InverseNormMean(s, 1), 4*se)
	}
	for _, s := range []float64{0.25, 1, 4, 16, 100} {
		t.Logf("t=%g mean=%.4f", s, InverseNormMean(s, 1))
	}
}

// Section 1.8: along finer partitions the sums of squares of M = N - lambda t
// tend to N_1, and N_1 has the mean and the variance lambda.
func TestPoisson(t *testing.T) {
	for _, lambda := range []float64{2, 3} {
		jumps := Poisson(rng(11), lambda, 1)
		m := Compensated(jumps, lambda, 1, 100000)
		for _, n := range []int{10, 100, 1000, 100000} {
			sq, _ := Sums(m, 100000/n)
			t.Logf("lambda=%g N_1=%d n=%6d squares=%.4f", lambda, len(jumps), n, sq)
		}
		sq, _ := Sums(m, 1)
		near(t, "sum of squares on the finest grid", sq, float64(len(jumps)), 0.01)
		const paths = 100000
		s1, s2 := 0.0, 0.0
		for seed := range uint64(paths) {
			c := float64(len(Poisson(rng(seed+20000), lambda, 1)))
			s1 += c
			s2 += c * c
		}
		mean := s1 / paths
		v := s2/paths - mean*mean
		t.Logf("lambda=%g mean of N_1=%.4f variance=%.4f", lambda, mean, v)
		near(t, "mean of N_1", mean, lambda, 0.03)
		near(t, "variance of N_1", v, lambda, 0.06)
	}
}
