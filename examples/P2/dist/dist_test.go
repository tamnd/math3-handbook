package dist

import (
	"math"
	"testing"
)

// rel returns the relative error of got against want.
func rel(got, want float64) float64 {
	if want == 0 {
		return math.Abs(got)
	}
	return math.Abs(got-want) / math.Abs(want)
}

func check(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if rel(got, want) > tol || math.IsNaN(got) {
		t.Errorf("%s = %.15g, want %.15g (relative error %.2g)", name, got, want, rel(got, want))
	}
}

// checkAbs compares with an absolute tolerance, for references that lose
// digits by a subtraction.
func checkAbs(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol || math.IsNaN(got) {
		t.Errorf("%s = %.15g, want %.15g", name, got, want)
	}
}

func TestIncompleteGammaClosedForms(t *testing.T) {
	for _, x := range []float64{0.01, 0.5, 1, 2.5, 7, 20, 60} {
		check(t, "P(1, x)", RegIncGamma(1, x), -math.Expm1(-x), 1e-13)
		check(t, "Q(1, x)", RegIncGammaUpper(1, x), math.Exp(-x), 1e-13)
		check(t, "P(1/2, x)", RegIncGamma(0.5, x), math.Erf(math.Sqrt(x)), 1e-13)
		check(t, "Q(1/2, x)", RegIncGammaUpper(0.5, x), math.Erfc(math.Sqrt(x)), 1e-12)
	}
}

// poissonTail returns P(V > x) for V chi-squared with an even number k of
// degrees of freedom: the sum over j < k/2 of e^(-x/2) (x/2)^j / j!.
func poissonTail(x float64, k int) float64 {
	term, sum := math.Exp(-x/2), 0.0
	for j := 0; j < k/2; j++ {
		sum += term
		term *= x / 2 / float64(j+1)
	}
	return sum
}

func TestChiSquaredEvenDegrees(t *testing.T) {
	for _, k := range []int{2, 4, 10, 30} {
		for _, x := range []float64{0.3, 1, 4, 9, 25, 60, 120} {
			check(t, "ChiSquaredSF", ChiSquaredSF(x, float64(k)), poissonTail(x, k), 1e-12)
			checkAbs(t, "ChiSquaredCDF", ChiSquaredCDF(x, float64(k)), 1-poissonTail(x, k), 1e-14)
		}
	}
}

func TestIncompleteBetaClosedForms(t *testing.T) {
	for _, x := range []float64{0.001, 0.1, 0.37, 0.5, 0.8, 0.999} {
		check(t, "I_x(3, 1)", RegIncBeta(3, 1, x), x*x*x, 1e-13)
		check(t, "I_x(1, 4.5)", RegIncBeta(1, 4.5, x), -math.Expm1(4.5*math.Log1p(-x)), 1e-13)
		check(t, "I_x(1/2, 1/2)", RegIncBeta(0.5, 0.5, x), 2/math.Pi*math.Asin(math.Sqrt(x)), 1e-13)
		checkAbs(t, "symmetry", RegIncBeta(2.5, 7, x), 1-RegIncBeta(7, 2.5, 1-x), 1e-14)
	}
}

func TestTClosedForms(t *testing.T) {
	for _, x := range []float64{-30, -3, -1, -0.2, 0, 0.5, 2, 12.7} {
		check(t, "t_1 CDF", TCDF(x, 1), 0.5+math.Atan(x)/math.Pi, 1e-13)
		check(t, "t_2 CDF", TCDF(x, 2), 0.5+x/(2*math.Sqrt(x*x+2)), 1e-13)
		s := x / math.Sqrt(3)
		t3 := 0.5 + (s/(1+s*s)+math.Atan(s))/math.Pi
		checkAbs(t, "t_3 CDF", TCDF(x, 3), t3, 1e-14)
	}
}

func TestTableValues(t *testing.T) {
	// the values of the plan, to four digits
	round := func(v float64) float64 { return math.Round(v*1000) / 1000 }
	if v := round(UpperT(0.025, 10)); v != 2.228 {
		t.Errorf("t(10, 0.025) = %v, want 2.228", v)
	}
	if v := round(UpperChiSquared(0.05, 1)); v != 3.841 {
		t.Errorf("chi2(1, 0.05) = %v, want 3.841", v)
	}
	if v := round(UpperF(0.05, 3, 20)); v != 3.098 {
		t.Errorf("F(3, 20, 0.05) = %v, want 3.098", v)
	}
	// more points of the usual tables
	if v := round(UpperT(0.025, 30)); v != 2.042 {
		t.Errorf("t(30, 0.025) = %v, want 2.042", v)
	}
	if v := round(UpperChiSquared(0.05, 10)); v != 18.307 {
		t.Errorf("chi2(10, 0.05) = %v, want 18.307", v)
	}
	if v := round(UpperF(0.01, 5, 10)); v != 5.636 {
		t.Errorf("F(5, 10, 0.01) = %v, want 5.636", v)
	}
}

func TestQuantileClosedForms(t *testing.T) {
	for _, a := range []float64{0.4, 0.1, 0.05, 0.025, 0.005, 1e-4, 1e-10} {
		check(t, "t_1 point", UpperT(a, 1), 1/math.Tan(math.Pi*a), 1e-10)
		check(t, "t_2 point", UpperT(a, 2), (1-2*a)/math.Sqrt(2*a*(1-a)), 1e-10)
		check(t, "chi2_2 point", UpperChiSquared(a, 2), -2*math.Log(a), 1e-10)
		z := UpperZ(a / 2)
		check(t, "chi2_1 point", UpperChiSquared(a, 1), z*z, 1e-10)
		check(t, "F(2, 20) point", UpperF(a, 2, 20), 10*math.Expm1(-0.1*math.Log(a)), 1e-10)
		check(t, "F(2, 2) point", UpperF(a, 2, 2), (1-a)/a, 1e-10)
	}
	check(t, "z(0.025)", UpperZ(0.025), 1.959963984540054, 1e-13)
	check(t, "lower t_1", TQuantile(0.1, 1), -1/math.Tan(math.Pi*0.1), 1e-12)
	check(t, "lower chi2_2", ChiSquaredQuantile(1e-6, 2), -2*math.Log1p(-1e-6), 1e-10)
}

func TestTSquaredIsF(t *testing.T) {
	for _, k := range []float64{1, 3, 10, 57} {
		for _, a := range []float64{0.1, 0.05, 0.01} {
			u := UpperT(a/2, k)
			check(t, "t^2 = F(1, k)", UpperF(a, 1, k), u*u, 1e-10)
		}
	}
}

func TestFReciprocal(t *testing.T) {
	for _, mn := range [][2]float64{{3, 7}, {5, 10}, {12, 4}} {
		m, n := mn[0], mn[1]
		check(t, "1/F", FQuantile(0.05, m, n), 1/UpperF(0.05, n, m), 1e-10)
	}
}

func TestRoundTrip(t *testing.T) {
	for _, k := range []float64{0.5, 1, 2.5, 5, 30, 200} {
		for _, p := range []float64{1e-8, 0.01, 0.3, 0.5, 0.77, 0.99} {
			check(t, "ChiSquaredCDF(quantile)", ChiSquaredCDF(ChiSquaredQuantile(p, k), k), p, 1e-12)
			check(t, "ChiSquaredSF(upper)", ChiSquaredSF(UpperChiSquared(p, k), k), p, 1e-12)
			check(t, "TCDF(quantile)", TCDF(TQuantile(p, k), k), p, 1e-12)
			check(t, "TSF(upper)", TSF(UpperT(p, k), k), p, 1e-12)
			check(t, "FCDF(quantile)", FCDF(FQuantile(p, k, 7), k, 7), p, 1e-12)
			check(t, "FSF(upper)", FSF(UpperF(p, 4, k), 4, k), p, 1e-12)
		}
	}
}

func TestLargeDegrees(t *testing.T) {
	// t_k tends to the standard normal law
	check(t, "t_1e6 point", UpperT(0.025, 1e6), UpperZ(0.025), 1e-5)
	// the chi-squared point of the table for 100 degrees of freedom
	if v := math.Round(UpperChiSquared(0.05, 100)*1000) / 1000; v != 124.342 {
		t.Errorf("chi2(100, 0.05) = %v, want 124.342", v)
	}
}

func TestDensitiesIntegrateToOne(t *testing.T) {
	// the trapezoid rule on a fine grid, after the change x = u / (1 - u)
	integral := func(f func(float64) float64) float64 {
		const n = 200000
		s := f(0) / 2 // the end point u = 0 has the weight 1/2
		for i := 1; i < n; i++ {
			u := float64(i) / n
			x := u / (1 - u)
			s += f(x) / ((1 - u) * (1 - u))
		}
		return s / n
	}
	check(t, "chi2_5 density", integral(func(x float64) float64 { return ChiSquaredPDF(x, 5) }), 1, 1e-6)
	check(t, "t_4 density", 2*integral(func(x float64) float64 { return TPDF(x, 4) }), 1, 1e-6)
	check(t, "F(4, 9) density", integral(func(x float64) float64 { return FPDF(x, 4, 9) }), 1, 1e-6)
}
