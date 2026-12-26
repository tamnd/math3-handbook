package maxima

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

// The seeds of the worked examples of Chapter 4 and of its figures.
const (
	pathSeed  = 2026 // the path of Sections 2.1 and 3.1, and of fig:bdg-sgn-integral
	sgnSeed   = 41   // ex:bdg-sgn-sample and fig:bdg-histogram
	supSeed   = 46   // ex:bdg-sup-values, on [0, 1]
	sup4Seed  = 45   // ex:bdg-sup-values, on [0, 4]
	exitSeed  = 47   // ex:bdg-exit-time
	halfSeed  = 44   // ex:bdg-cauchy-half and fig:bdg-cauchy
	gridSeed  = 48   // exr:bdg-grid-bias
	sqrtTwoPi = 0.7978845608028654
)

func TestSgnPath(t *testing.T) {
	b := NewSource(pathSeed).Path(2000, 1)
	y := SgnIntegral(b)
	var bracket float64
	for k := 0; k < 2000; k++ {
		bracket += (y[k+1] - y[k]) * (y[k+1] - y[k])
	}
	t.Logf("B_1 = %.4f, Y_1 = %.4f, |B_1| = %.4f, sum of squares of Y = %.4f", b[2000], y[2000], math.Abs(b[2000]), bracket)
	near(t, "squares of Y and of B", bracket, 1, 0.1)
}

func TestSgnSample(t *testing.T) {
	y := SgnSample(NewSource(sgnSeed), 10000, 1000)
	m, se := MeanSE(y)
	var v, q, below float64
	for _, x := range y {
		v += x * x
		q += x * x * x * x
		if x <= 1 {
			below++
		}
	}
	n := float64(len(y))
	v, q, below = v/n, q/n, below/n
	t.Logf("mean %.4f (se %.4f), mean square %.4f, fourth moment %.4f, P(Y <= 1) = %.4f", m, se, v, q, below)
	near(t, "mean", m, 0, 3*se)
	near(t, "mean square", v, 1, 3*math.Sqrt(2/n))
	near(t, "fourth moment", q, 3, 3*math.Sqrt(96/n))
	near(t, "P(Y <= 1)", below, 0.8413447, 3*math.Sqrt(0.8413*0.1587/n))
}

func TestSup(t *testing.T) {
	_, _, sup1, abs1 := SupSample(NewSource(supSeed), 100000, 100, 1)
	m1, se1 := MeanSE(sup1)
	a1, sa1 := MeanSE(abs1)
	_, _, sup4, _ := SupSample(NewSource(sup4Seed), 100000, 100, 4)
	m4, se4 := MeanSE(sup4)
	t.Logf("E sup B on [0,1] = %.4f (se %.4f), want %.4f", m1, se1, sqrtTwoPi)
	t.Logf("E sup |B| on [0,1] = %.4f (se %.4f), want %.4f", a1, sa1, math.Sqrt(math.Pi/2))
	t.Logf("E sup B on [0,4] = %.4f (se %.4f), want %.4f", m4, se4, 2*sqrtTwoPi)
	near(t, "E sup B, [0, 1]", m1, sqrtTwoPi, 3*se1)
	near(t, "E sup |B|, [0, 1]", a1, math.Sqrt(math.Pi/2), 3*sa1)
	near(t, "E sup B, [0, 4]", m4, 2*sqrtTwoPi, 3*se4)
}

func TestGridBias(t *testing.T) {
	for i, n := range []int{100, 1000, 10000} {
		_, g, _, a := SupSample(NewSource(gridSeed+uint64(i)), 4000, n, 1)
		mg, seg := MeanSE(g)
		d := make([]float64, len(g))
		for j := range d {
			d[j] = a[j] - g[j]
		}
		m, se := MeanSE(d)
		c := 0.5826 / math.Sqrt(float64(n))
		t.Logf("n = %d: grid mean %.4f (se %.4f), bias %.4f (se %.4f), 0.5826/sqrt(n) = %.4f", n, mg, seg, m, se, c)
		near(t, "grid bias", m, c, 3*se+0.1*c)
	}
}

func TestExit(t *testing.T) {
	taus := ExitSample(NewSource(exitSeed), 20000, 1e-4)
	m, se := MeanSE(taus)
	t.Logf("E tau = %.4f (se %.4f)", m, se)
	near(t, "E tau", m, 1, 3*se+1e-4)
	inv := make([]float64, len(taus))
	for i, tau := range taus {
		inv[i] = 1 / math.Sqrt(tau)
	}
	mi, sei := MeanSE(inv)
	t.Logf("E tau^(-1/2) = %.4f (se %.4f), want %.4f", mi, sei, math.Sqrt(math.Pi/2))
	near(t, "E tau^(-1/2)", mi, math.Sqrt(math.Pi/2), 3*sei+1e-3)
	for _, lam := range []float64{0.5, 1, 2, 4} {
		l, sl := Laplace(taus, lam)
		t.Logf("lambda = %.1f: mean of exp(-lambda tau) = %.4f (se %.4f), 1/cosh = %.4f", lam, l, sl, LaplaceExact(lam))
		near(t, "Laplace transform", l, LaplaceExact(lam), 3*sl+1e-3)
	}
}

func TestHalfPlane(t *testing.T) {
	xs := HalfPlaneSample(NewSource(halfSeed), 100000, 1e-9)
	p, se := Fraction(xs, 1)
	p3, se3 := Fraction(xs, 3)
	t.Logf("P(|X| <= 1) = %.4f (se %.4f), P(|X| <= 3) = %.4f (se %.4f), want 0.5 and %.4f", p, se, p3, se3, 2/math.Pi*math.Atan(3))
	near(t, "P(|X| <= 1)", p, 0.5, 3*se)
	near(t, "P(|X| <= 3)", p3, 2/math.Pi*math.Atan(3), 3*se3)
}

func TestFormulas(t *testing.T) {
	near(t, "integral of 1/cosh", SechIntegral(1, 60, 60000), math.Pi/2, 1e-9)
	near(t, "E sup |B|", SupAbsMoment(1), math.Sqrt(math.Pi/2), 1e-9)
	near(t, "E (sup |B|)^2", SupAbsMoment(2), 2*0.915965594177219, 1e-9)
	near(t, "1/cosh(sqrt 2)", LaplaceExact(1), 0.4591, 1e-4)
	t.Logf("E sup|B| = %.4f, E (sup|B|)^2 = %.4f, E (sup|B|)^4 = %.4f, 1/cosh(sqrt(2)) = %.4f",
		SupAbsMoment(1), SupAbsMoment(2), SupAbsMoment(4), LaplaceExact(1))
}
