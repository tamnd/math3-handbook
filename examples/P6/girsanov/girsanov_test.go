package girsanov

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f within %.6f", what, got, want, tol)
	}
}

// The seeds of the worked examples of Chapter 7 and of its figures.
const (
	plainSeed     = 71 // ex:girs-opening-weights and exr:girs-compute, plain simulation
	weightSeed    = 72 // ex:girs-opening-weights and exr:girs-compute, weights of Girsanov
	igSeed        = 73 // ex:girs-inverse-gaussian-sample
	quadSeed      = 74 // ex:girs-quadratic-sample
	novikovSeed   = 75 // ex:girs-quadratic-sample, the mean of exp(int B^2 / 2)
	driftSeed     = 76 // the estimator of Section 7.8
	horizon       = 20.0
	inverseE      = 0.36787944117144233
	coshOneMinus2 = 0.8050075153 // (cosh 1)^(-1/2)
	cosOneMinus2  = 1.3604447953 // (cos 1)^(-1/2)
)

func TestValues(t *testing.T) {
	near(t, "e^{-1}", math.Exp(-1), inverseE, 1e-12)
	near(t, "(cosh 1)^{-1/2}", 1/math.Sqrt(math.Cosh(1)), coshOneMinus2, 1e-9)
	near(t, "(cos 1)^{-1/2}", 1/math.Sqrt(math.Cos(1)), cosOneMinus2, 1e-9)
	near(t, "P(B_1 > 1)", Tail(1), 0.15865525, 1e-8)
	near(t, "P(max B > 1) on [0, 1]", HitExact(0, 1, 1), 0.31731051, 1e-8)
	near(t, "the limit of HitExact", HitExact(-0.5, 1, 1e6), inverseE, 1e-9)
	t.Logf("P(max (B_s - s/2) >= 1) on [0, 1] = %.4f, on [0, 20] = %.4f", HitExact(-0.5, 1, 1), HitExact(-0.5, 1, horizon))
	t.Logf("e^{-4} = %.4f, OU variance (1 - e^{-2})/2 = %.4f", math.Exp(-4), (1-math.Exp(-2))/2)
}

func TestPlain(t *testing.T) {
	x := PlainSample(NewSource(plainSeed), 10000, -0.5, 1, horizon, 2000)
	m, se := MeanSE(x)
	t.Logf("plain simulation on [0, 20]: %.4f (se %.4f)", m, se)
	near(t, "plain, against e^{-1}", m, inverseE, 3*se)
	near(t, "plain, against the value on [0, 20]", m, HitExact(-0.5, 1, horizon), 3*se)
}

func TestWeights(t *testing.T) {
	x := WeightSample(NewSource(weightSeed), 10000, -0.5, 1, math.Inf(1))
	m, se := MeanSE(x)
	t.Logf("weights of Girsanov on [0, infinity): %.4f (se %.4f)", m, se)
	near(t, "weights, against e^{-1}", m, inverseE, 3*se)
	y := WeightSample(NewSource(weightSeed), 10000, -0.5, 1, horizon)
	m20, se20 := MeanSE(y)
	t.Logf("weights of Girsanov on [0, 20]: %.4f (se %.4f)", m20, se20)
	near(t, "weights, against the value on [0, 20]", m20, HitExact(-0.5, 1, horizon), 3*se20)
	z := WeightSample(NewSource(weightSeed), 10000, -0.5, 1, 1)
	m1, se1 := MeanSE(z)
	t.Logf("weights of Girsanov on [0, 1]: %.4f (se %.4f)", m1, se1)
	near(t, "weights, against the value on [0, 1]", m1, HitExact(-0.5, 1, 1), 3*se1)
}

func TestInverseGaussian(t *testing.T) {
	s := NewSource(igSeed)
	n := 100000
	x := make([]float64, n)
	for i := range x {
		x[i] = InverseGaussian(s, 0.5, 1)
	}
	m, se := MeanSE(x)
	var v float64
	for _, y := range x {
		v += (y - m) * (y - m)
	}
	v /= float64(n - 1)
	t.Logf("inverse Gaussian, a = 1, mu = 0.5: mean %.4f (se %.4f), variance %.4f", m, se, v)
	near(t, "mean", m, 2, 3*se)
	// the excess kurtosis of the law is 15 a^{-1} mu^{-1} = 30
	near(t, "variance", v, 8, 3*8*math.Sqrt(32/float64(n)))
}

func TestQuadratic(t *testing.T) {
	x := QuadraticSample(NewSource(quadSeed), 10000, 1000, -0.5)
	m, se := MeanSE(x)
	t.Logf("E exp(-int B^2 / 2): %.4f (se %.4f)", m, se)
	near(t, "E exp(-int B^2 / 2)", m, coshOneMinus2, 3*se)
	y := QuadraticSample(NewSource(novikovSeed), 10000, 1000, 0.5)
	m2, se2 := MeanSE(y)
	t.Logf("E exp(int B^2 / 2): %.4f (se %.4f)", m2, se2)
	near(t, "E exp(int B^2 / 2)", m2, cosOneMinus2, 3*se2)
}

func TestDrift(t *testing.T) {
	for _, T := range []float64{1, 10, 100} {
		x := DriftEstimates(NewSource(driftSeed), 10000, 0.5, T)
		m, se := MeanSE(x)
		v := se * se * float64(len(x))
		t.Logf("T = %g: mean of X_T/T %.4f (se %.4f), variance %.4f, 1/T = %.4f", T, m, se, v, 1/T)
		near(t, "mean", m, 0.5, 3*se)
		near(t, "variance times T", v*T, 1, 3*math.Sqrt(2/float64(len(x))))
	}
}
