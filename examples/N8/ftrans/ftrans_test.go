package ftrans

import (
	"math"
	"testing"
)

// round returns x rounded to d decimals.
func round(x float64, d int) float64 {
	p := math.Pow(10, float64(d))
	return math.Round(x*p) / p
}

// Section 5.4: the Gaussian e^{-pi x^2} has the transform e^{-pi} = 0.0432139
// at xi = 1, and the quadrature on [-40, 40] finds it.
func TestGaussian(t *testing.T) {
	if round(math.Exp(-math.Pi), 7) != 0.0432139 {
		t.Fatal("e^{-pi}")
	}
	v := Transform(Gauss, 1, 40, 80000)
	if math.Abs(real(v)-math.Exp(-math.Pi)) > 1e-12 || math.Abs(imag(v)) > 1e-12 {
		t.Errorf("hat g(1) = %v", v)
	}
}

// Section 5.1: the transform of e^{-|x|} at 0 is 2, the integral of e^{-|x|}.
func TestExpAtZero(t *testing.T) {
	v := real(Transform(Exp, 0, 40, 80000))
	if round(v, 5) != 2 || ExpHat(0) != 2 {
		t.Errorf("hat f(0) = %.8f", v)
	}
}

// exr:ftr-trapezoid: on [-40, 40] with h = 0.01 the trapezoid transform of
// e^{-|x|} exceeds 2/(1 + 4 pi^2 xi^2) by h^2/6 = 1.6667e-5, within 2e-8, at
// each of the ten points, and it equals the closed form h (1 - q^2)/(1 - 2 q
// cos(2 pi h xi) + q^2) to 1e-12. At 0 the closed form is h coth(h/2) = 2.0000167.
func TestTrapezoidError(t *testing.T) {
	h := 0.01
	for k := 0; k < 10; k++ {
		xi := 0.25 * float64(k)
		T := real(Transform(Exp, xi, 40, 8000))
		if math.Abs(T-ExpTrapezoidExact(xi, h)) > 1e-12 {
			t.Errorf("xi = %v: closed form", xi)
		}
		if e := T - ExpHat(xi); math.Abs(e-h*h/6) > 2e-8 {
			t.Errorf("xi = %v: error %.4e, want h^2/6", xi, e)
		}
	}
	if round(h/math.Tanh(h/2), 7) != 2.0000167 || round(h*h/6, 9) != 1.6667e-5 {
		t.Error("h coth(h/2)")
	}
}

// alg:ftr-table: the five pairs of Section 5.7 agree with the quadrature at
// xi = 0, 0.25, ..., 2.25.
// Section 5.7: the largest errors of the table are 1.7e-6, 1.7e-7, below
// 1e-14, 6.4e-5 = 2/(pi A) and 3.3e-7.
func TestTable(t *testing.T) {
	want := []float64{1.67e-6, 1.67e-7, 0, 6.37e-5, 3.33e-7}
	tol := []float64{1e-8, 1e-9, 1e-14, 1e-7, 1e-9}
	for i, e := range Table() {
		if math.Abs(e-want[i]) > tol[i] {
			t.Errorf("%s: error %.3e", Pairs[i].Name, e)
		}
	}
	if math.Abs(2/(math.Pi*10000)-6.37e-5) > 1e-7 {
		t.Error("2/(pi A)")
	}
	if CauchyHat(0.5) != math.Exp(-math.Pi) {
		t.Error("e^{-2 pi |xi|} at 1/2")
	}
}

// Section 5.1 and fig:ftr-opening: L c_n of e^{-|x|} for the period L is
// (1 - (-1)^n e^{-L/2}) 2/(1 + 4 pi^2 (n/L)^2). At n = 0 it is 1.7293 for
// L = 4 and 1.9993 for L = 16.
func TestPeriodCoefficients(t *testing.T) {
	for _, L := range []float64{4, 16} {
		for n := 0; n <= 12; n++ {
			q := PeriodCoefficient(L, n, 40000)
			if math.Abs(q-PeriodCoefficientExact(L, n)) > 1e-6 {
				t.Errorf("L = %v, n = %d: %.8f", L, n, q)
			}
		}
	}
	if round(PeriodCoefficientExact(4, 0), 4) != 1.7293 || round(PeriodCoefficientExact(16, 0), 4) != 1.9993 ||
		round(PeriodCoefficientExact(4, 1), 4) != 0.6549 || round(PeriodCoefficientExact(16, 3), 4) != 0.8378 {
		t.Error("values")
	}
}

// alg:ftr-inverse and fig:ftr-inversion: the inversion integral of
// 2/(1 + 4 pi^2 xi^2) over [-R, R] at x = 0 is (2/pi) arctan(2 pi R), which
// is 0.8995 for R = 1 and 0.9747 for R = 4. At x = 1 and R = 64 it is within
// 1e-3 of e^{-1}.
func TestInverse(t *testing.T) {
	for _, R := range []float64{1, 4} {
		v := real(Inverse(ExpHat, 0, R, 20000))
		w := 2 / math.Pi * math.Atan(2*math.Pi*R)
		if math.Abs(v-w) > 1e-8 {
			t.Errorf("R = %v: %.8f, want %.8f", R, v, w)
		}
	}
	if round(2/math.Pi*math.Atan(2*math.Pi), 4) != 0.8995 || round(2/math.Pi*math.Atan(8*math.Pi), 4) != 0.9747 {
		t.Error("arctan values")
	}
	if v := real(Inverse(ExpHat, 1, 64, 400000)); math.Abs(v-math.Exp(-1)) > 1e-3 {
		t.Errorf("x = 1: %.6f", v)
	}
}

// Section 5.7: the integral of (sin pi xi/pi xi)^2 is 1. Over [-1000, 1000]
// the integral misses about 1/(1000 pi^2) = 1.0e-4.
func TestSincSquare(t *testing.T) {
	v := real(Inverse(TriangleHat, 0, 1000, 2000000))
	if miss := 1 - v; miss < 0.9e-4 || miss > 1.1e-4 {
		t.Errorf("integral %.7f", v)
	}
}

// Section 5.7 and fig:ftr-ball: the transform of the unit disc is
// J_1(2 pi rho)/rho, with the value pi at 0, the first zero at
// rho = j_{1,1}/(2 pi) = 0.6098 with j_{1,1} = 3.8317060, and the least value
// -0.4156 near rho = 0.817. The series of J_1 agrees with its integral, and
// the transform agrees with the integral over the chords of the disc.
func TestDisc(t *testing.T) {
	for z := 0.5; z <= 12; z += 0.5 {
		if math.Abs(J1(z)-J1Integral(z, 2000)) > 1e-12 {
			t.Errorf("J_1(%v)", z)
		}
	}
	for rho := 0.0; rho <= 3; rho += 0.125 {
		if math.Abs(DiscTransform(rho)-DiscChord(rho, 4000)) > 1e-9 {
			t.Errorf("rho = %v: %.10f vs %.10f", rho, DiscTransform(rho), DiscChord(rho, 4000))
		}
	}
	z := FirstZero()
	if round(z, 7) != 3.831706 || round(z/(2*math.Pi), 4) != 0.6098 {
		t.Errorf("first zero %.8f", z)
	}
	lo, at := 0.0, 0.0
	for rho := 0.5; rho <= 1.2; rho += 1e-5 {
		if v := DiscTransform(rho); v < lo {
			lo, at = v, rho
		}
	}
	if round(lo, 4) != -0.4156 || round(at, 3) != 0.817 {
		t.Errorf("least value %.5f at %.5f", lo, at)
	}
}

// Section 5.7: the transform of e^{-|x|} on R^n is
// 2^n pi^{(n-1)/2} Gamma((n+1)/2) (1 + 4 pi^2 |xi|^2)^{-(n+1)/2}. For n = 1
// it is 2/(1 + 4 pi^2 xi^2), and at 0 it is 2 pi for n = 2 and 8 pi for n = 3,
// the integrals of e^{-|x|} by polar coordinates.
func TestExpRn(t *testing.T) {
	for _, rho := range []float64{0, 0.3, 1, 2} {
		if math.Abs(ExpTransformRn(1, rho)-ExpHat(rho)) > 1e-14 {
			t.Errorf("n = 1, rho = %v", rho)
		}
	}
	if math.Abs(ExpTransformRn(2, 0)-2*math.Pi) > 1e-13 || math.Abs(ExpTransformRn(3, 0)-8*math.Pi) > 1e-13 {
		t.Error("values at 0")
	}
}

// Section 5.7: the inversion integral of the box over [-100, 100] is 0.9980,
// 0.4995 and 0.00068 at x = 0, 1/2 and 1.
func TestDirichlet(t *testing.T) {
	want := []float64{0.9980, 0.4995, 0.00068}
	digits := []int{4, 4, 5}
	for i, x := range []float64{0, 0.5, 1} {
		v := real(Inverse(Sinc, x, 100, 200000))
		if round(v, digits[i]) != want[i] {
			t.Errorf("x = %v: %.6f", x, v)
		}
	}
}

// chk:ftr-schwartz: the seminorm of e^{-pi x^2} with alpha = 1, beta = 0 is
// the maximum of x e^{-pi x^2}, at x = (2 pi)^{-1/2}, with the value
// (2 pi)^{-1/2} e^{-1/2} = 0.24197. A scan of [0, 3] agrees.
func TestSeminormGaussian(t *testing.T) {
	x0 := 1 / math.Sqrt(2*math.Pi)
	v := x0 * math.Exp(-math.Pi*x0*x0)
	if round(v, 5) != 0.24197 || math.Abs(v-x0*math.Exp(-0.5)) > 1e-15 {
		t.Errorf("max = %.8f", v)
	}
	best := 0.0
	for k := 0; k <= 300000; k++ {
		x := float64(k) * 1e-5
		best = math.Max(best, x*Gauss(x))
	}
	if math.Abs(best-v) > 1e-9 {
		t.Errorf("scan max = %.10f", best)
	}
}
