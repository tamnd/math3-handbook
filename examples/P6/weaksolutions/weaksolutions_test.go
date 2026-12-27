package weaksolutions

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

// The seeds of the worked examples of Chapter 6 and of its figures.
const (
	tanakaSeed  = 2027 // ex:wsol-tanaka-path, fig:wsol-tanaka and fig:wsol-reflection
	varSeed     = 61   // the variance of B_1 in Section 6.8
	schemeSeed  = 62   // ex:wsol-scheme-law and fig:wsol-tightness
	computeSeed = 63   // exr:wsol-compute
	genSeed     = 65   // ex:wsol-generator-sample and fig:wsol-generator
)

func TestTanakaPath(t *testing.T) {
	const n = 2000
	x := NewSource(tanakaSeed).Path(n, 1)
	b := TanakaB(x)
	var sq, back float64
	for k := 0; k < n; k++ {
		d := b[k+1] - b[k]
		sq += d * d
		back += Sgn(x[k]) * d // the left sum of sgn(X) dB, which is X_1 - X_0
	}
	minus := make([]float64, n+1)
	for k := range x {
		minus[k] = -x[k]
	}
	bm := TanakaB(minus)
	lo, hi := 0.0, 0.0
	for _, v := range b {
		lo, hi = math.Min(lo, v), math.Max(hi, v)
	}
	t.Logf("X_1 = %.4f, B_1 = %.4f, min B = %.4f, max B = %.4f, sum of squares = %.4f", x[n], b[n], lo, hi, sq)
	t.Logf("B from -X minus B from X at t = 1: %.4f, and 2 X_h = %.4f", bm[n]-b[n], 2*x[1])
	near(t, "the left sum of sgn(X) dB", back, x[n], 1e-12)
	near(t, "the gap of the two B", bm[n]-b[n], 2*x[1], 1e-12)
	near(t, "sum of squares", sq, 1, 0.1)
}

func TestTanakaVariance(t *testing.T) {
	const paths, steps = 20000, 500
	s := NewSource(varSeed)
	ends := make([]float64, paths)
	for i := range ends {
		ends[i] = TanakaB(s.Path(steps, 1))[steps]
	}
	m1, m2, below := Moments(ends, 1)
	_, se := MeanSE(ends)
	se2 := math.Sqrt(2.0 / paths)
	t.Logf("mean %.4f (se %.4f), variance %.4f (se %.4f), P(B_1 <= 1) = %.4f", m1, se, m2-m1*m1, se2, below)
	near(t, "mean", m1, 0, 3*se)
	near(t, "variance", m2-m1*m1, 1, 3*se2)
}

func sqrtSigma(x float64) float64 { return 1 + math.Min(1, math.Sqrt(math.Abs(x))) }
func zero(float64) float64        { return 0 }

// squaresSE returns the standard error of the mean of the squares of xs.
func squaresSE(xs []float64) float64 {
	sq := make([]float64, len(xs))
	for i, x := range xs {
		sq[i] = x * x
	}
	_, se := MeanSE(sq)
	return se
}

func TestSchemeLaw(t *testing.T) {
	s := NewSource(schemeSeed)
	var last float64
	for _, steps := range []int{4, 16, 64, 256} {
		ends := EulerEnds(s, zero, sqrtSigma, 0, 1, steps, 100000)
		m1, m2, below := Moments(ends, 1)
		t.Logf("h = 1/%d: E X_1 = %.4f, E X_1^2 = %.4f (se %.4f), P(X_1 <= 1) = %.4f", steps, m1, m2, squaresSE(ends), below)
		if steps == 256 {
			near(t, "E X_1^2 at h = 1/256 against h = 1/64", m2, last, 0.05)
		}
		last = m2
	}
}

func TestComputeExercise(t *testing.T) {
	b := func(x float64) float64 { return math.Sin(x) }
	sigma := func(x float64) float64 { return 2 + math.Cos(x) }
	s := NewSource(computeSeed)
	var last float64
	for k := 2; k <= 8; k++ {
		steps := 1 << k
		ends := EulerEnds(s, b, sigma, 1, 1, steps, 100000)
		m1, m2, below := Moments(ends, 1)
		_, se := MeanSE(ends)
		t.Logf("h = 2^-%d: E X_1 = %.4f (se %.4f), E X_1^2 = %.4f (se %.4f), P(X_1 <= 1) = %.4f", k, m1, se, m2, squaresSE(ends), below)
		if k == 8 {
			near(t, "E X_1 at h = 2^-8 against 2^-7", m1, last, 0.05)
		}
		last = m1
	}
}

func TestGenerator(t *testing.T) {
	ou := func(x float64) float64 { return -x }
	one := func(float64) float64 { return 1 }
	fs := []struct {
		name  string
		f, lf Coefficient
	}{
		{"x^2", func(x float64) float64 { return x * x }, func(x float64) float64 { return 1 - 2*x*x }},
		{"x", func(x float64) float64 { return x }, func(x float64) float64 { return -x }},
		{"cos x", math.Cos, func(x float64) float64 { return x*math.Sin(x) - math.Cos(x)/2 }},
	}
	s := NewSource(genSeed)
	for _, c := range fs {
		m := Generator(s, ou, one, c.f, c.lf, 1, 1, 256, 20000)
		mean, se := MeanSE(m)
		t.Logf("f = %s: mean of f(X_1) - f(1) - int Lf ds = %.4f (se %.4f)", c.name, mean, se)
		near(t, "mean for f = "+c.name, mean, 0, 3*se+0.01)
	}
}
