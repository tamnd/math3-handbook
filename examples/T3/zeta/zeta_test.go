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
		exact := Zeta(s)
		if err := cmplx.Abs(v - exact); err > bound+1e-10*(1+cmplx.Abs(exact)) {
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
		a, _ := EulerMaclaurin(s, 30, 20)
		b, _ := EulerMaclaurin(1-s, 30, 20)
		near(t, "ζ(s) - X(s)ζ(1-s)", cmplx.Abs(a-Factor(s)*b), 0, 1e-8*(1+cmplx.Abs(a)))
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
	// The missing pairs give a factor near exp(-(t² + 1/4) (0.0230957 - sum)).
	tail := math.Exp(-(400.25) * (-B - sum))
	near(t, "ξ(1/2+20i)", XiProduct(20, z[:200])*tail/real(Xi(0.5+20i)), 1, 0.01)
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

// The eleven points of prop:anzf-no-low-zero, with N = 20 and K = 6.
func TestNoLowZero(t *testing.T) {
	p := []float64{14, 14.2, 21.1, 25.1, 30.5, 33, 37.6, 41, 43.4, 48.1, 49.8}
	used := 0.0
	for i, u := range p {
		sign, want := SignZ(u, 20, 6), 1-2*((i+1)%2)
		if sign != want {
			t.Errorf("sign of Z(%g) = %d, want %d", u, sign, want)
		}
		v, b := EulerMaclaurin(complex(0.5, u), 20, 6)
		t.Logf("%5.1f  %.5f  bound %.1e  Z = %.5f", u, v, b, HardyZ(u))
		if i > 0 {
			used += 1 / (0.25 + u*u)
		}
	}
	left := 1 + euler/2 - math.Log(4*math.Pi)/2 - used
	t.Logf("used %.7f left %.7f, 2/197 = %.7f, 2/196.25 = %.7f", used, left, 2.0/197, 2/196.25)
	if left > 0.0097 {
		t.Errorf("left %g", left)
	}
}

// The numbers in the tables of the chapter; run with -v to see them.
func TestTables(t *testing.T) {
	if !testing.Verbose() {
		t.Skip("prints the tables only")
	}
	for _, u := range []float64{10, 100, 1000} {
		t.Logf("t = %g: |ζ| at 2: %.4f, at 1/2: %.4f, at -1: %.4f; (t/2π)^{3/2} = %.4f", u, cmplx.Abs(Zeta(complex(2, u))),
			cmplx.Abs(Zeta(complex(0.5, u))), cmplx.Abs(Zeta(complex(-1, u))), math.Pow(u/2/math.Pi, 1.5))
	}
	theta := func(x float64) float64 {
		s := 1.0
		for n := 1.0; n < 200; n++ {
			s += 2 * math.Exp(-math.Pi*n*n*x)
		}
		return s
	}
	near(t, "θ(1/4)", theta(0.25), 2.000014, 5e-7)
	t.Logf("θ(1) = %.10f θ(0.1) = %.10f θ(10)-1 = %.3g θ(4) = %.8f", theta(1), theta(0.1), theta(10)-1, theta(4))
	v2, b2 := EulerMaclaurin(2, 2, 1)
	t.Logf("ζ(2), N = 2, K = 1: %.7f error %.3g bound %.3g", real(v2), real(Zeta(2)-v2), b2)
	s := 0.5 + 100i
	exact, _ := EulerMaclaurin(s, 200, 20)
	for _, x := range []float64{25, 50, 51.5, 100, 400, 1600} {
		e := cmplx.Abs(exact - Approximation(s, x))
		sum := cmplx.Abs(exact - Approximation(s, x) + Power(x, s-1)/(s-1))
		t.Logf("x = %g: error %.5f, times √x %.4f; without the second term %.4f", x, e, e*math.Sqrt(x), sum)
	}
	for _, K := range []int{1, 5, 10, 15} {
		for _, N := range []int{10, 20, 40, 60, 80} {
			v, b := EulerMaclaurin(s, N, K)
			t.Logf("t = 100, K = %d, N = %d: error %.2e bound %.2e", K, N, cmplx.Abs(v-exact), b)
		}
	}
	for _, z := range []complex128{1, 2, 10, 1 + 5i, 0.5 + 10i, -3 + 3i, -10 + 10i} {
		t.Logf("z = %v: log Γ = %.6f, main %.6f, error %.6f, 1/(12|z|) = %.6f", z, LogGamma(z), StirlingMain(z),
			cmplx.Abs(LogGamma(z)-StirlingMain(z)), 1/(12*cmplx.Abs(z)))
	}
	for _, u := range []float64{1, 5, 10, 50} {
		t.Logf("|Γ(1/2+%gi)| / (√2π e^{-πt/2}) = %.6f; |Γ(-1+it)| ratio %.6f, |Γ(2+it)| ratio %.6f", u,
			cmplx.Abs(Gamma(complex(0.5, u)))/(math.Sqrt(2*math.Pi)*math.Exp(-math.Pi*u/2)),
			cmplx.Abs(Gamma(complex(-1, u)))/(math.Sqrt(2*math.Pi)*math.Pow(u, -1.5)*math.Exp(-math.Pi*u/2)),
			cmplx.Abs(Gamma(complex(2, u)))/(math.Sqrt(2*math.Pi)*math.Pow(u, 1.5)*math.Exp(-math.Pi*u/2)))
		t.Logf("|X| / size at -1, 1/4, 2: %.6f %.6f %.6f", cmplx.Abs(Factor(complex(-1, u)))/math.Pow(u/2/math.Pi, 1.5),
			cmplx.Abs(Factor(complex(0.25, u)))/math.Pow(u/2/math.Pi, 0.25),
			cmplx.Abs(Factor(complex(2, u)))/math.Pow(u/2/math.Pi, -1.5))
	}
	largest := map[float64]float64{10: 1.55, 100: 4.48, 1000: 9.41}
	for _, T := range []float64{10, 100, 1000} {
		best, at, one, at1 := 0.0, 0.0, 0.0, 0.0
		for u := 1.0; u <= T; u += 0.02 {
			if a := cmplx.Abs(Zeta(complex(0.5, u))); a > best {
				best, at = a, u
			}
			if a := cmplx.Abs(Zeta(complex(1, u))); a > one && u >= 2 {
				one, at1 = a, u
			}
		}
		near(t, "max |ζ(1/2+it)|", best, largest[T], 5e-3)
		t.Logf("max |ζ(1/2+it)| for 1 <= t <= %g: %.4f at %.2f, T^{1/4} = %.4f; on σ = 1, t >= 2: %.4f at %.2f, log T = %.4f",
			T, best, at, math.Pow(T, 0.25), one, at1, math.Log(T))
	}
	near(t, "mean square on the critical line, T = 10", MeanSquare(0.5, 10, 0.02), 0.9711, 1e-4)
	near(t, "mean square on the critical line, T = 100", MeanSquare(0.5, 100, 0.02), 2.9737, 1e-4)
	near(t, "mean square on the critical line, T = 1000", MeanSquare(0.5, 1000, 0.02), 5.2165, 1e-4)
	for _, sigma := range []float64{0.5, 0.75, 1, 2} {
		for _, T := range []float64{10, 100, 1000} {
			t.Logf("mean of |ζ(%g+it)|² to T = %g: %.4f, ζ(2σ) = %.4f, log T = %.3f", sigma, T, MeanSquare(sigma, T, 0.02),
				real(Zeta(complex(2*sigma+1e-15, 0))), math.Log(T))
		}
	}
	for _, K := range []int{5, 10, 20, 30} {
		N := LeastN(0.5+1000i, K, 5e-11)
		v, b := EulerMaclaurin(0.5+1000i, N, K)
		t.Logf("ζ(1/2+1000i), K = %d: N = %d, value %.12f, bound %.3g, |ζ| = %.12f", K, N, v, b, cmplx.Abs(v))
	}
	zeros := Zeros(1, 400, 0.05)
	t.Logf("first zeros %.6f; 200th %.6f", zeros[:10], zeros[199])
	for _, n := range []int{1, 5, 10, 20, 100, 200} {
		sum := 0.0
		for _, g := range zeros[:n] {
			sum += 1 / (0.25 + g*g)
		}
		t.Logf("%d pairs: %.7f; product at t = 5: %.6f, at 10: %.6f", n, sum, XiProduct(5, zeros[:n]), XiProduct(10, zeros[:n]))
	}
	for _, u := range []float64{0, 5, 10, 14} {
		t.Logf("ξ(1/2+%gi) = %.8f", u, real(Xi(complex(0.5, u))))
	}
	t.Logf("B = %.12f, ζ(3/2) = %.6f, ζ(1/4) = %.6f, ζ(3/4) = %.6f, ζ'(0) = %.7f", math.Log(4*math.Pi)/2-1-euler/2,
		real(Zeta(1.5)), real(Zeta(0.25)), real(Zeta(0.75)), -math.Log(2*math.Pi)/2)
}

// TestPrintedZeros proves the six printed places of the first ten zeros: the
// sign of Z is certain on both sides of each printed number, and it changes.
func TestPrintedZeros(t *testing.T) {
	for _, g := range []float64{14.134725, 21.022040, 25.010858, 30.424876, 32.935062,
		37.586178, 40.918719, 43.327073, 48.005151, 49.773832} {
		left, right := SignZ(g-5e-7, 40, 10), SignZ(g+5e-7, 40, 10)
		if left*right != -1 {
			t.Errorf("zero near %g: signs %d and %d", g, left, right)
		}
	}
}

// TestLeastN checks the table of Section 2.9.
func TestLeastN(t *testing.T) {
	for K, want := range map[int]int{1: 14831, 2: 1125, 3: 347, 5: 115, 10: 45, 15: 33, 20: 28, 30: 24} {
		if got := LeastN(0.5+100i, K, 1e-10); got != want {
			t.Errorf("K = %d: least N = %d, want %d", K, got, want)
		}
	}
	for K, want := range map[int]int{5: 1341, 10: 484, 20: 279} {
		if got := LeastN(0.5+1000i, K, 5e-11); got != want {
			t.Errorf("height 1000, K = %d: least N = %d, want %d", K, got, want)
		}
	}
	v, bound := EulerMaclaurin(3, 10, 5)
	near(t, "ζ(3)", real(v), 1.2020569031595942, 2e-14)
	if bound > 2e-14 {
		t.Errorf("bound for ζ(3) is %g", bound)
	}
	v, bound = EulerMaclaurin(3, 2, 1)
	near(t, "ζ(3) from two terms", real(v), 1.203125, 1e-12)
	t.Logf("ζ(3), N = 2, K = 1: bound %.6f", bound)
	t.Logf("|Γ(3+100i)|: log10 = %.6f", real(LogGamma(3+100i))/math.Ln10)
}
