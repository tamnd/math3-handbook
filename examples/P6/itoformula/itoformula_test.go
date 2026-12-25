package itoformula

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

// The seed of the path in the worked example of Section 3.1 and in
// fig:itof-taylor.
const pathSeed = 2026

func TestExpTerms(t *testing.T) {
	b := NewSource(pathSeed).Path(2000, 1)
	change, first, second := ExpTerms(b, 1)
	t.Logf("B_1 = %.4f, e^B_1 - 1 = %.4f, sum f'(B) dB = %.4f, sum f''(B) dt/2 = %.4f, gap = %.4f",
		b[2000], change, first, second, change-first-second)
	near(t, "Ito's formula", first+second, change, 0.02)
	if change-first < 0.3 {
		t.Errorf("the chain rule gap %.4f is too small", change-first)
	}
	// On a coarser grid of the same path the error is larger, but still small.
	coarse := make([]float64, 201)
	for k := range coarse {
		coarse[k] = b[10*k]
	}
	c2, f2, s2 := ExpTerms(coarse, 1)
	t.Logf("200 steps: change %.4f, first %.4f, second %.4f", c2, f2, s2)
	near(t, "Ito's formula, 200 steps", f2+s2, c2, 0.1)
}

func TestMoments(t *testing.T) {
	m, se := Moments(NewSource(7), 200000)
	t.Logf("E B_1^4 = %.4f (se %.4f), E B_1^6 = %.4f (se %.4f), E e^B_1 = %.4f (se %.4f)",
		m[0], se[0], m[1], se[1], m[2], se[2])
	near(t, "E B_1^4", m[0], 3, 3*se[0])
	near(t, "E B_1^6", m[1], 15, 3*se[1])
	near(t, "E e^B_1", m[2], math.Exp(0.5), 3*se[2])
	for k, want := range []float64{1, 1, 3, 15, 105} {
		near(t, "(2k-1)!!", DoubleFactorial(k), want, 0)
	}
}

func TestBesselMean(t *testing.T) {
	s := NewSource(5)
	const paths = 4000
	for _, d := range []int{2, 3, 5} {
		var sum, sum2 float64
		for i := 0; i < paths; i++ {
			r := BesselPath(s, d, 100, 1, 1)
			q := r[100] * r[100]
			sum += q
			sum2 += q * q
		}
		m := sum / paths
		se := math.Sqrt((sum2/paths - m*m) / (paths - 1))
		t.Logf("d = %d: mean of R_1^2 = %.4f (se %.4f), want %d", d, m, se, 1+d)
		near(t, "E R_1^2", m, float64(1+d), 3*se)
	}
}

func TestAnnulus(t *testing.T) {
	near(t, "exact, d = 3", AnnulusExact(3, 0.5, 4, 1), 3.0/7, 1e-12)
	near(t, "exact, d = 2", AnnulusExact(2, 0.5, 4, 1), 2.0/3, 1e-12)
	s := NewSource(3)
	for _, d := range []int{2, 3, 5} {
		p, se := Annulus(s, d, 0.5, 4, 1, 1e-6, 100000)
		want := AnnulusExact(d, 0.5, 4, 1)
		t.Logf("d = %d: inner first %.4f (se %.4f), exact %.4f", d, p, se, want)
		near(t, "annulus", p, want, 3*se)
	}
}

// TestMomentsSizes is the computation of the exercise on sample moments: the
// standard errors shrink like the predicted sqrt(96/n) and sqrt(10170/n).
func TestMomentsSizes(t *testing.T) {
	for _, n := range []int{1000, 10000, 100000, 1000000} {
		m, se := Moments(NewSource(11), n)
		t.Logf("n = %d: E B_1^4 = %.4f (se %.4f, predicted %.4f), E B_1^6 = %.4f (se %.4f, predicted %.4f)",
			n, m[0], se[0], math.Sqrt(96/float64(n)), m[1], se[1], math.Sqrt(10170/float64(n)))
		near(t, "E B_1^4", m[0], 3, 4*math.Sqrt(96/float64(n)))
		near(t, "E B_1^6", m[1], 15, 4*math.Sqrt(10170/float64(n)))
	}
}
