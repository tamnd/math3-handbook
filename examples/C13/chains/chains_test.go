package chains

import (
	"math"
	"math/rand/v2"
	"testing"
)

// All tests use fixed seeds, so they give the same result on every run. Unless a test says otherwise, the
// tolerances are at least four standard errors.

func src(a, b uint64) *rand.Rand { return rand.New(rand.NewPCG(a, b)) }

func meanSE(x []float64) (float64, float64) {
	m, q := 0.0, 0.0
	for _, v := range x {
		m += v
	}
	m /= float64(len(x))
	for _, v := range x {
		q += (v - m) * (v - m)
	}
	return m, math.Sqrt(q / float64(len(x)-1) / float64(len(x)))
}

// The law of X_100 from x = 3 is N(3ρ^100, 1 - ρ^200), which is N(0, 1) to within 10^-4. A χ² test with ten
// cells of probability 1/10 each, on 20000 independent chains, must stay below 27.88, the 0.999 quantile of χ²
// with 9 degrees of freedom.
func TestAR1InvariantChiSquare(t *testing.T) {
	a := AR1{0.9}
	r := src(2026, 610)
	const n = 20000
	var cells [10]int
	for range n {
		x := 3.0
		for range 100 {
			x = a.Step(x, r)
		}
		k := min(int(10*NormCDF(x)), 9)
		cells[k]++
	}
	chi := 0.0
	for _, c := range cells {
		d := float64(c) - n/10.0
		chi += d * d / (n / 10.0)
	}
	if chi > 27.88 {
		t.Fatalf("chi-square %.2f above 27.88; cells %v", chi, cells)
	}
}

// The law at the time n from x is N(ρ^n x, 1 - ρ^(2n)): check the mean and the variance at n = 10.
func TestAR1LawAtTimeN(t *testing.T) {
	a := AR1{0.9}
	r := src(2026, 611)
	xs := make([]float64, 200000)
	for i := range xs {
		x := 3.0
		for range 10 {
			x = a.Step(x, r)
		}
		xs[i] = x
	}
	m, se := meanSE(xs)
	want := 3 * math.Pow(0.9, 10)
	if math.Abs(m-want) > 5*se {
		t.Fatalf("mean %.5f, want %.5f, se %.5f", m, want, se)
	}
	v := 0.0
	for _, x := range xs {
		v += (x - m) * (x - m)
	}
	v /= float64(len(xs) - 1)
	vw := 1 - math.Pow(0.9, 20)
	if math.Abs(v-vw) > 6*vw*math.Sqrt(2/float64(len(xs))) {
		t.Fatalf("variance %.5f, want %.5f", v, vw)
	}
}

// The coin and the two branches give back P(x, ·): for x in C, ε ν + (1 - ε) R(x, ·) = P(x, ·). Check the mean
// ρx and the variance 1 - ρ² of the mixture at x = 0.7, with C = [-1, 1].
func TestSplitMixtureIsP(t *testing.T) {
	a := AR1{0.9}
	c := 1.0
	eps := a.MinorEps(c)
	r := src(2026, 612)
	xs := make([]float64, 400000)
	for i := range xs {
		y := r.Float64() < eps
		xs[i], _ = a.SplitStep(0.7, y, c, eps, r)
	}
	m, se := meanSE(xs)
	if math.Abs(m-0.63) > 5*se {
		t.Fatalf("mean %.5f, want 0.63, se %.5f", m, se)
	}
	v := 0.0
	for _, x := range xs {
		v += (x - m) * (x - m)
	}
	v /= float64(len(xs) - 1)
	if math.Abs(v-0.19) > 6*0.19*math.Sqrt(2/float64(len(xs))) {
		t.Fatalf("variance %.5f, want 0.19", v)
	}
}

// g is below the density of P(x, ·) for |x| <= c, and its mass is ε.
func TestMinorization(t *testing.T) {
	a := AR1{0.9}
	c := 1.0
	for i := 0; i <= 40; i++ {
		x := -c + 2*c*float64(i)/40
		for j := 0; j <= 400; j++ {
			y := -5 + 10*float64(j)/400
			if a.MinorDensity(c, y) > a.Density(x, y)*(1+1e-12) {
				t.Fatalf("g(%.3f) > p(%.3f, %.3f)", y, x, y)
			}
		}
	}
	h, s := 1e-4, 0.0
	for y := -10 + h/2; y < 10; y += h {
		s += a.MinorDensity(c, y) * h
	}
	if math.Abs(s-a.MinorEps(c)) > 1e-8 {
		t.Fatalf("mass of g %.10f, eps %.10f", s, a.MinorEps(c))
	}
}

// For V(x) = |x| and C = [-1, 1], the gap is b ≈ 0.094 at ρ = 0.9, and PV(x) - |x| <= -b on a grid of |x| > 1.
// The closed form of PV agrees with a Monte Carlo mean.
func TestGap(t *testing.T) {
	a := AR1{0.9}
	b := a.Gap(1)
	if math.Abs(b-0.094) > 0.0005 {
		t.Fatalf("gap %.5f", b)
	}
	for i := 1; i <= 900; i++ {
		x := 1 + float64(i)/100
		if a.PV(x)-x > -b+1e-12 || a.PV(-x)-x > -b+1e-12 {
			t.Fatalf("PV(%.2f) - %.2f = %.5f > -b", x, x, a.PV(x)-x)
		}
	}
	r := src(2026, 613)
	xs := make([]float64, 400000)
	for i := range xs {
		xs[i] = math.Abs(a.Step(1, r))
	}
	m, se := meanSE(xs)
	if math.Abs(m-a.PV(1)) > 5*se {
		t.Fatalf("PV(1) by simulation %.5f, closed form %.5f", m, a.PV(1))
	}
}

// The mean hitting time of [-1, 1] from x = 3 is below the bound V(3)/b = 3/b, and the mean return time from
// x = 1 is below 1 + PV(1)/b: the means plus four standard errors are below the bounds.
func TestReturnTimeBound(t *testing.T) {
	a := AR1{0.9}
	b := a.Gap(1)
	r := src(2026, 614)
	xs := make([]float64, 100000)
	for i := range xs {
		xs[i] = float64(a.HitTime(3, 1, r))
	}
	m, se := meanSE(xs)
	if m+4*se > 3/b {
		t.Fatalf("E_3 tau = %.3f (se %.3f) not below 3/b = %.3f", m, se, 3/b)
	}
	for i := range xs {
		xs[i] = float64(a.ReturnTime(1, 1, r))
	}
	m, se = meanSE(xs)
	if m+4*se > 1+a.PV(1)/b {
		t.Fatalf("E_1 tau+ = %.3f (se %.3f) not below %.3f", m, se, 1+a.PV(1)/b)
	}
}

// The mean cycle length is 1/(ε π(C)) with π(C) = 2Φ(1) - 1. The plan of the chapter asks for agreement within
// three standard errors; with this seed it holds. The cycle estimate of π(x²) = 1 is checked within four.
func TestCycleLength(t *testing.T) {
	a := AR1{0.9}
	c := 1.0
	r := src(2026, 615)
	ls, zs := a.Cycles(3, c, func(x float64) float64 { return x * x }, 20000, r)
	fl := make([]float64, len(ls))
	for i, l := range ls {
		fl[i] = float64(l)
	}
	m, se := meanSE(fl)
	want := 1 / (a.MinorEps(c) * (2*NormCDF(1) - 1))
	if math.Abs(m-want) > 3*se {
		t.Fatalf("mean cycle length %.3f, want %.3f, se %.3f", m, want, se)
	}
	th, tse := RatioEstimate(ls, zs)
	if math.Abs(th-1) > 4*tse {
		t.Fatalf("cycle estimate of pi(x^2) %.4f, se %.4f", th, tse)
	}
}

// The regenerative estimate of the asymptotic variance of the mean of X_k is E(Z - θL)²/E L, and for f(x) = x it
// must be (1 + ρ)/(1 - ρ) = 19 at ρ = 0.9; the tolerance is 10%, about four standard errors at this size.
func TestCycleVariance(t *testing.T) {
	a := AR1{0.9}
	r := src(2026, 616)
	ls, zs := a.Cycles(0, 1, func(x float64) float64 { return x }, 40000, r)
	q, sl := 0.0, 0.0
	for i := range ls {
		q += zs[i] * zs[i]
		sl += float64(ls[i])
	}
	s2 := q / sl
	if math.Abs(s2-19) > 1.9 {
		t.Fatalf("asymptotic variance %.3f, want 19", s2)
	}
}

// The coupling time T of the Doeblin chain has P(T > n) = (1 - ε)^n = 12^-n; check n = 1 and n = 2 on 10^5 pairs
// within four standard errors.
func TestCouplingTime(t *testing.T) {
	r := src(2026, 617)
	const n = 100000
	var g1, g2 int
	for range n {
		T := CoupleTime(0, 1, r)
		if T > 1 {
			g1++
		}
		if T > 2 {
			g2++
		}
	}
	for k, g := range []int{g1, g2} {
		p := math.Pow(1-LinEps, float64(k+1))
		se := math.Sqrt(p * (1 - p) / n)
		if math.Abs(float64(g)/n-p) > 4*se {
			t.Fatalf("P(T > %d) = %.5f, want %.5f", k+1, float64(g)/n, p)
		}
	}
	_, _, meet := Couple(0, 1, 20, src(2026, 618))
	if meet > 20 {
		t.Fatalf("no meeting in 20 steps")
	}
}

// The density (4 + 2y)/5 is invariant for Lin, g is below every P(x, ·) with the mass 11/12, and the exact
// distance d_TV(P^n(x, ·), π) is below (1 - ε)^n. At x = 0 and n = 1 it is 1/20.
func TestLinExact(t *testing.T) {
	h := 1e-4
	for _, y := range []float64{0, 0.3, 0.5, 0.9, 1} {
		s := 0.0
		for x := h / 2; x < 1; x += h {
			s += LinPi(x) * LinDensity(x, y) * h
		}
		if math.Abs(s-LinPi(y)) > 1e-7 {
			t.Fatalf("piP(%.1f) = %.8f, pi = %.8f", y, s, LinPi(y))
		}
	}
	s := 0.0
	for y := h / 2; y < 1; y += h {
		s += LinG(y) * h
		for _, x := range []float64{0, 0.25, 0.5, 1} {
			if LinG(y) > LinDensity(x, y)+1e-12 {
				t.Fatalf("g above P(%.2f, .) at %.4f", x, y)
			}
		}
	}
	if math.Abs(s-LinEps) > 1e-7 {
		t.Fatalf("mass of g %.8f", s)
	}
	if math.Abs(LinTV(0, 1)-0.05) > 1e-12 {
		t.Fatalf("TV at n = 1: %.6f", LinTV(0, 1))
	}
	for _, x := range []float64{0, 0.5, 1} {
		for n := 1; n <= 8; n++ {
			if LinTV(x, n) > math.Pow(1-LinEps, float64(n)) {
				t.Fatalf("TV(%.1f, %d) = %.3g above the bound", x, n, LinTV(x, n))
			}
		}
	}
	// the distance against a direct quadrature of the density of P^2(0, ·)
	q := 0.0
	for y := h / 2; y < 1; y += h {
		p2 := 0.0
		for x := h / 2; x < 1; x += h {
			p2 += LinDensity(0, x) * LinDensity(x, y) * h
		}
		q += math.Max(p2-LinPi(y), 0) * h
	}
	if math.Abs(q-LinTV(0, 2)) > 1e-6 {
		t.Fatalf("TV(0, 2): quadrature %.8f, formula %.8f", q, LinTV(0, 2))
	}
}

// The mixture of ν and the residual kernel gives back P(x, ·) for Lin: check the mean (1/2 + x/3)/(1 + x/2).
func TestLinSplit(t *testing.T) {
	r := src(2026, 619)
	x := 0.3
	xs := make([]float64, 400000)
	for i := range xs {
		if r.Float64() < LinEps {
			xs[i] = LinNu(r)
		} else {
			xs[i] = LinResidual(x, r)
		}
	}
	m, se := meanSE(xs)
	want := (0.5 + x/3) / (1 + x/2)
	if math.Abs(m-want) > 5*se {
		t.Fatalf("mean %.5f, want %.5f", m, want)
	}
}

// TestTextNumbers checks the exact numbers that the text of Chapter 6 quotes.
func TestTextNumbers(t *testing.T) {
	a := AR1{Rho: 0.9}
	near := func(name string, got, want, tol float64) {
		t.Helper()
		if math.Abs(got-want) > tol {
			t.Errorf("%s = %.8g, want %.8g", name, got, want)
		}
	}
	near("s", a.S(), 0.43589, 5e-6)
	near("eps(1/2)", a.MinorEps(0.5), 0.3019, 5e-5)
	near("eps(1)", a.MinorEps(1), 0.03895, 5e-6)
	near("eps(2)", a.MinorEps(2), 3.636e-5, 5e-8)
	near("g(0)", a.MinorDensity(1, 0), 0.1086, 5e-5)
	near("peak", normPDF(0, 0, a.S()), 0.9152, 5e-5)
	near("pi(C)", 2*NormCDF(1)-1, 0.682689, 5e-7)
	near("1/(eps pi(C))", 1/(a.MinorEps(1)*(2*NormCDF(1)-1)), 37.61, 5e-3)
	near("mean at 30", 3*math.Pow(0.9, 30), 0.1272, 5e-5)
	near("var at 30", 1-math.Pow(0.9, 60), 0.9982, 5e-5)
	near("PV(1)", a.PV(1), 0.90621, 5e-6)
	near("b", a.Gap(1), 0.09379, 5e-6)
	near("3/b", 3/a.Gap(1), 31.99, 5e-3)
	near("1+PV(1)/b", 1+a.PV(1)/a.Gap(1), 10.66, 5e-3)
	near("lambda2", LinLambda2(), 0.05465, 5e-6)
	near("TV(0,1)", LinTV(0, 1), 0.05, 1e-9)
	near("TV(1,1)", LinTV(1, 1), 1.0/30, 1e-9)
	near("TV(0,2)", LinTV(0, 2), 2.733e-3, 5e-7)
}
