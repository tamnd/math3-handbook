package zeta

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

const euler = 0.57721566490153286061

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if !(math.Abs(got-want) <= eps) {
		t.Errorf("%s = %.12g, want %.12g within %g", name, got, want, eps)
	}
}

func TestBernoulli(t *testing.T) {
	want := map[int]float64{0: 1, 1: -0.5, 2: 1.0 / 6, 3: 0, 4: -1.0 / 30, 10: 5.0 / 66, 12: -691.0 / 2730}
	for n, w := range want {
		near(t, "B", Bernoulli(n), w, 1e-15)
	}
	near(t, "B_3(1/4)", PeriodicBernoulli(3, 5.25), 1.0/64-1.5/16+0.125, 1e-15)
	near(t, "B_2(1/2)", PeriodicBernoulli(2, -0.5), -1.0/12, 1e-15)
}

// The special values of N5 and of the chapter.
func TestValues(t *testing.T) {
	near(t, "ζ(2)", real(Zeta(2)), math.Pi*math.Pi/6, 1e-13)
	near(t, "ζ(4)", real(Zeta(4)), math.Pow(math.Pi, 4)/90, 1e-13)
	near(t, "ζ(3)", real(Zeta(3)), 1.2020569031595943, 1e-13)
	near(t, "ζ(0)", real(Zeta(0)), -0.5, 1e-13)
	near(t, "ζ(-1)", real(Zeta(-1)), -1.0/12, 1e-13)
	near(t, "ζ(-2)", cmplx.Abs(Zeta(-2)), 0, 1e-13)
	near(t, "ζ(-3)", real(Zeta(-3)), 1.0/120, 1e-13)
	near(t, "ζ(1/2)", real(Zeta(0.5)), -1.4603545088095868, 1e-12)
	near(t, "|ζ(1/2+100i)|", cmplx.Abs(Zeta(0.5+100i)), 2.692697, 5e-7)
	h := 1e-3
	d := (8*real(Zeta(complex(h, 0))-Zeta(complex(-h, 0))) - real(Zeta(complex(2*h, 0))-Zeta(complex(-2*h, 0)))) / (12 * h)
	near(t, "ζ'(0)", d, -math.Log(2*math.Pi)/2, 1e-10)
}

// The bound of thm:anzf-zeta-em is above the true error at 200 points.
func TestBound(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for i := 0; i < 200; i++ {
		s := complex(-3+7*r.Float64(), 120*r.Float64()-60)
		N, K := 5+r.Intn(20), 2+r.Intn(8)
		v, bound := EulerMaclaurin(s, N, K)
		exact, tiny := EulerMaclaurin(s, 90, 20)
		if err := cmplx.Abs(v - exact); err > bound+tiny+1e-10*(1+cmplx.Abs(exact)) {
			t.Errorf("s = %v, N = %d, K = %d: error %g, bound %g", s, N, K, err, bound)
		}
	}
	// For real s the bound is the first term that is left out.
	v, bound := EulerMaclaurin(3, 1, 0)
	if e := real(Zeta(3)) - real(v); e < 0 || e > bound {
		t.Errorf("ζ(3) with N = 1, K = 0: error %g, bound %g", e, bound)
	}
	// With K = k the formula is exact at 1 - 2k, for N = 1.
	for k := 1; k <= 8; k++ {
		v, bound := EulerMaclaurin(complex(float64(1-2*k), 0), 1, k)
		near(t, "ζ(1-2k)", real(v), -Bernoulli(2*k)/float64(2*k), 1e-13)
		near(t, "bound", bound, 0, 0)
	}
}

func TestWorkedValues(t *testing.T) {
	exact, _ := EulerMaclaurin(0.5+100i, 200, 20)
	v, b := EulerMaclaurin(0.5+100i, 40, 10)
	if e := cmplx.Abs(v - exact); e > 3e-10 {
		t.Errorf("N = 40, K = 10: error %g", e)
	}
	t.Logf("ζ(1/2+100i) = %.10f, modulus %.10f; N = 40, K = 10: value %.10f error %.3g bound %.3g",
		exact, cmplx.Abs(exact), v, cmplx.Abs(v-exact), b)
	v, b = EulerMaclaurin(0.5+100i, 20, 5)
	near(t, "error for N = 20, K = 5", cmplx.Abs(v-exact), 0.0135, 5e-5)
	t.Logf("N = 20, K = 5: value %.6f error %.4g bound %.4g", v, cmplx.Abs(v-exact), b)
	near(t, "|Γ(1/2+10i)|", cmplx.Abs(Gamma(0.5+10i)), 3.7775e-7, 5e-12)
	near(t, "|Γ(1/2+10i)| exact", cmplx.Abs(Gamma(0.5+10i))/math.Sqrt(math.Pi/math.Cosh(10*math.Pi)), 1, 1e-12)
	z := 1 + 5i
	near(t, "Stirling at 1+5i", cmplx.Abs(LogGamma(z)-StirlingMain(z)), 0.01636, 5e-6)
	near(t, "Γ(1/2)", real(Gamma(0.5)), math.Sqrt(math.Pi), 1e-13)
	near(t, "Γ(10)", real(Gamma(10))/362880, 1, 1e-13)
}

func TestFactor(t *testing.T) {
	for _, s := range []complex128{0.5 + 7i, -1 + 30i, 0.25 + 0.3i, 0.5, 2 + 40i, -3.5 + 2i, 0.75 + 0.9i} {
		a, _ := EulerMaclaurin(s, 60, 20)
		b, _ := EulerMaclaurin(1-s, 60, 20)
		near(t, "ζ(s) - X(s)ζ(1-s)", cmplx.Abs(a-Factor(s)*b), 0, 1e-10*(1+cmplx.Abs(a)))
		near(t, "ξ(s) - ξ(1-s)", cmplx.Abs(Xi(s)-Xi(1-s)), 0, 1e-12*(1+cmplx.Abs(Xi(s))))
	}
	near(t, "|X(1/2+20i)|", cmplx.Abs(Factor(0.5+20i)), 1, 1e-12)
}

func TestZeros(t *testing.T) {
	want := []float64{14.134725142, 21.022039639, 25.010857580, 30.424876126, 32.935061588, 37.586178159, 40.918719012,
		43.327073281, 48.005150881, 49.773832478}
	z := Zeros(1, 50, 0.1)
	if len(z) != len(want) {
		t.Fatalf("%d zeros below 50, want 10", len(z))
	}
	for i := range z {
		near(t, "γ", z[i], want[i], 1e-9)
	}
	z = Zeros(1, 400, 0.05)
	if len(z) < 200 {
		t.Fatalf("%d zeros below 400", len(z))
	}
	B := math.Log(4*math.Pi)/2 - 1 - euler/2
	near(t, "-B", -B, 0.0230957, 5e-8)
	sum := 0.0
	for _, g := range z[:200] {
		sum += 1 / (0.25 + g*g)
	}
	near(t, "200 pairs", sum, 0.0210349, 5e-8)
	near(t, "ξ(1/2+20i)", XiProduct(20, z[:200])/real(Xi(0.5+20i)), 1, 0.9)
}

func TestAllZerosBelow1000(t *testing.T) {
	if testing.Short() {
		t.Skip("long")
	}
	if n := len(Zeros(1, 1000, 0.05)); n != 649 {
		t.Errorf("%d zeros below 1000, want 649", n)
	}
}

func TestRiemannSiegel(t *testing.T) {
	for _, u := range []float64{50, 100, 500, 1000, 3000} {
		m, c := RiemannSiegel(u)
		z := HardyZ(u)
		t.Logf("t = %g: Z = %.8f, main %.6f, corrected %.6f", u, z, m, c)
		near(t, "main sum", m, z, 1.5*math.Pow(u, -0.25))
		near(t, "corrected", c, z, 1.5*math.Pow(u, -0.75))
	}
}
