package mcmc

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

// All tests use fixed seeds, so they give the same result on every run. Unless a test says otherwise, the
// tolerances are at least four standard errors, and the chi-squared tests use the 0.999 quantile.

func src(a, b uint64) *rand.Rand { return rand.New(rand.NewPCG(a, b)) }

// chi2Uniform tests that the numbers u in [0, 1) are uniform, with 20 bins. The 0.999 quantile of the
// chi-squared law with 19 degrees of freedom is 43.82.
func chi2Uniform(t *testing.T, name string, u []float64) {
	t.Helper()
	const k = 20
	var c [k]float64
	for _, v := range u {
		b := int(v * k)
		if b < 0 {
			b = 0
		}
		if b >= k {
			b = k - 1
		}
		c[b]++
	}
	e := float64(len(u)) / k
	s := 0.0
	for _, x := range c {
		s += (x - e) * (x - e) / e
	}
	if s > 43.82 {
		t.Errorf("%s: chi-squared %.2f > 43.82", name, s)
	}
}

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

func threeStates() ([]*big.Rat, [][]*big.Rat) {
	pi := RatRow(6, 1, 2, 3)
	h := big.NewRat(1, 2)
	z := new(big.Rat)
	return pi, [][]*big.Rat{{z, h, h}, {h, z, h}, {h, h, z}}
}

// checkExact checks in rational arithmetic that P is stochastic, that π P = π, and detailed balance.
func checkExact(t *testing.T, name string, pi []*big.Rat, P [][]*big.Rat) {
	t.Helper()
	n := len(pi)
	one := big.NewRat(1, 1)
	for i := 0; i < n; i++ {
		s := new(big.Rat)
		for j := 0; j < n; j++ {
			if P[i][j].Sign() < 0 {
				t.Errorf("%s: P(%d,%d) < 0", name, i, j)
			}
			s.Add(s, P[i][j])
		}
		if s.Cmp(one) != 0 {
			t.Errorf("%s: row %d sums to %v", name, i, s)
		}
	}
	for j := 0; j < n; j++ {
		s := new(big.Rat)
		for i := 0; i < n; i++ {
			s.Add(s, new(big.Rat).Mul(pi[i], P[i][j]))
		}
		if s.Cmp(pi[j]) != 0 {
			t.Errorf("%s: (πP)(%d) = %v, want %v", name, j, s, pi[j])
		}
		for i := 0; i < n; i++ {
			a := new(big.Rat).Mul(pi[i], P[i][j])
			b := new(big.Rat).Mul(pi[j], P[j][i])
			if a.Cmp(b) != 0 {
				t.Errorf("%s: detailed balance fails at (%d,%d)", name, i, j)
			}
		}
	}
}

func TestExactInvariance(t *testing.T) {
	pi, q := threeStates()
	checkExact(t, "Metropolis 3", pi, FiniteMH(pi, q, MetropolisRule))
	checkExact(t, "Barker 3", pi, FiniteMH(pi, q, BarkerRule))
	// A proposal that is not symmetric, with a zero entry, on five states.
	pi5 := RatRow(20, 1, 3, 5, 4, 7)
	q5 := [][]*big.Rat{
		RatRow(10, 0, 5, 2, 3, 0),
		RatRow(10, 1, 0, 1, 4, 4),
		RatRow(10, 2, 2, 0, 3, 3),
		RatRow(10, 3, 3, 3, 0, 1),
		RatRow(10, 0, 6, 1, 3, 0),
	}
	checkExact(t, "Metropolis 5", pi5, FiniteMH(pi5, q5, MetropolisRule))
	checkExact(t, "Barker 5", pi5, FiniteMH(pi5, q5, BarkerRule))
}

func TestPeskunExample(t *testing.T) {
	pi, q := threeStates()
	M := FiniteMH(pi, q, MetropolisRule)
	B := FiniteMH(pi, q, BarkerRule)
	for i := range M {
		for j := range M {
			if i != j && M[i][j].Cmp(B[i][j]) < 0 {
				t.Errorf("Metropolis below Barker at (%d,%d)", i, j)
			}
		}
	}
	// The matrices printed in Section 7.7.
	wantM := [][]*big.Rat{RatRow(12, 0, 6, 6), RatRow(12, 3, 3, 6), RatRow(6, 1, 2, 3)}
	wantB := [][]*big.Rat{RatRow(120, 35, 40, 45), RatRow(30, 5, 16, 9), RatRow(40, 5, 8, 27)}
	for i := range M {
		for j := range M {
			if M[i][j].Cmp(wantM[i][j]) != 0 || B[i][j].Cmp(wantB[i][j]) != 0 {
				t.Errorf("entry (%d,%d): M %v B %v", i, j, M[i][j], B[i][j])
			}
		}
	}
	pf := []float64{1.0 / 6, 2.0 / 6, 3.0 / 6}
	mean := pf[1] + 2*pf[2]
	near(t, "Var_pi(x)", pf[1]+4*pf[2]-mean*mean, 5.0/9, 1e-12)
	near(t, "23/45", 23.0/45, 0.511, 5e-4)
	near(t, "23/44", 23.0/44, 0.523, 5e-4)
	near(t, "5/9", 5.0/9, 0.556, 5e-4)
	r := src(2026, 77)
	for k := 0; k < 200; k++ {
		f := []float64{r.NormFloat64(), r.NormFloat64(), r.NormFloat64()}
		if vm, vb := AsymVar(ToFloat(M), pf, f), AsymVar(ToFloat(B), pf, f); vm > vb+1e-12 {
			t.Errorf("f = %v: Metropolis %.6f > Barker %.6f", f, vm, vb)
		}
	}
	// The exact values of the text: 23/45 and 1 for f(x) = x, 1/4 and 23/44 for the indicator of the state 2.
	near(t, "M f=x", AsymVar(ToFloat(M), pf, []float64{0, 1, 2}), 23.0/45, 1e-12)
	near(t, "B f=x", AsymVar(ToFloat(B), pf, []float64{0, 1, 2}), 1, 1e-12)
	near(t, "M f=1{2}", AsymVar(ToFloat(M), pf, []float64{0, 0, 1}), 0.25, 1e-12)
	near(t, "B f=1{2}", AsymVar(ToFloat(B), pf, []float64{0, 0, 1}), 23.0/44, 1e-12)
}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g", name, got, want)
	}
}

func TestAsymVarTwoState(t *testing.T) {
	// For two states with P(0,1) = a and P(1,0) = b, σ² of the indicator of 1 is π0 π1 (1+λ)/(1-λ), λ = 1-a-b.
	for _, ab := range [][2]float64{{0.3, 0.5}, {0.9, 0.8}, {0.05, 0.1}} {
		a, b := ab[0], ab[1]
		P := [][]float64{{1 - a, a}, {b, 1 - b}}
		p0, p1 := b/(a+b), a/(a+b)
		l := 1 - a - b
		near(t, "two states", AsymVar(P, []float64{p0, p1}, []float64{0, 1}), p0*p1*(1+l)/(1-l), 1e-12)
	}
}

func TestGibbsMarginal(t *testing.T) {
	// From independent draws of π, one sweep: the slope of X1 on X0 is ρ², the residual variance 1 - ρ⁴, and
	// (X1, Y1) has the law π again.
	for _, rho := range []float64{0.9, 0.5} {
		r := src(2026, 75)
		n := 200000
		sxy, sxx := 0.0, 0.0
		x0s, x1s := make([]float64, n), make([]float64, n)
		u, v := make([]float64, n), make([]float64, n)
		s := math.Sqrt(1 - rho*rho)
		for k := 0; k < n; k++ {
			x := r.NormFloat64()
			y := rho*x + s*r.NormFloat64()
			x1, y1 := GibbsSystematic(rho, x, y, r)
			sxy += x * x1
			sxx += x * x
			x0s[k], x1s[k] = x, x1
			u[k] = NormCDF(x1)
			v[k] = NormCDF((y1 - rho*x1) / s)
		}
		slope := sxy / sxx
		se := math.Sqrt((1 - math.Pow(rho, 4)) / sxx)
		near(t, "slope", slope, rho*rho, 4*se)
		res := make([]float64, n)
		for k := range res {
			e := x1s[k] - rho*rho*x0s[k]
			res[k] = e * e
		}
		m, sem := meanSE(res)
		near(t, "residual variance", m, 1-math.Pow(rho, 4), 4*sem)
		chi2Uniform(t, "Gibbs x", u)
		chi2Uniform(t, "Gibbs y given x", v)
		// The random scan also keeps π.
		for k := 0; k < n; k++ {
			x := r.NormFloat64()
			y := rho*x + s*r.NormFloat64()
			x1, y1 := GibbsRandom(rho, x, y, r)
			u[k] = NormCDF(x1)
			v[k] = NormCDF((y1 - rho*x1) / s)
		}
		chi2Uniform(t, "random scan x", u)
		chi2Uniform(t, "random scan y given x", v)
	}
}

func TestGibbsVariance(t *testing.T) {
	// The batch-means estimate of σ² for the mean of x along one path, against (1+ρ²)/(1-ρ²). With 100 batches
	// the estimate has a relative standard error of about sqrt(2/99) = 0.14, so the tolerance is 0.5.
	rho := 0.9
	r := src(2026, 75)
	n := 1000000
	xs := make([]float64, n)
	x, y := 0.0, 0.0
	for k := range xs {
		x, y = GibbsSystematic(rho, x, y, r)
		xs[k] = x
	}
	_, se := BatchMeans(xs, 100)
	want := (1 + rho*rho) / (1 - rho*rho)
	near(t, "n se^2 / sigma^2", float64(n)*se*se/want, 1, 0.5)
	near(t, "acf(1)", ACF(xs, 1)[1], rho*rho, 0.005)
}

func TestSlice(t *testing.T) {
	r := src(2026, 76)
	n := 200000
	u := make([]float64, n)
	w := make([]float64, n)
	lf := func(x float64) float64 {
		if x < 0 {
			return math.Inf(-1)
		}
		return -x
	}
	ln := func(x float64) float64 { return -x * x / 2 }
	z := make([]float64, n)
	for k := 0; k < n; k++ {
		x := r.ExpFloat64()
		u[k] = 1 - math.Exp(-SliceExp(x, r))
		w[k] = 1 - math.Exp(-SliceStep(lf, x, 1, 10, r))
		g := r.NormFloat64()
		z[k] = NormCDF(SliceStep(ln, g, 0.5, 4, r))
	}
	chi2Uniform(t, "slice exp", u)
	chi2Uniform(t, "stepping out exp", w)
	chi2Uniform(t, "stepping out normal", z)
	// The conditional mean E[x' | x] = (x + 1)/2: the slope of x' on x is 1/2.
	sxy, sxx, sx, sy := 0.0, 0.0, 0.0, 0.0
	for k := 0; k < n; k++ {
		x := r.ExpFloat64()
		y := SliceExp(x, r)
		sx += x
		sy += y
		sxy += x * y
		sxx += x * x
	}
	nn := float64(n)
	slope := (sxy - sx*sy/nn) / (sxx - sx*sx/nn)
	near(t, "slice slope", slope, 0.5, 0.01)
}

func TestIndependence(t *testing.T) {
	r := src(2026, 73)
	n := 200000
	for _, beta := range []float64{0.5, 2} {
		u := make([]float64, n)
		for k := 0; k < n; k++ {
			x := r.ExpFloat64() + r.ExpFloat64()
			y, _ := IndepStep(x, beta, r)
			u[k] = 1 - math.Exp(-y)*(1+y)
		}
		chi2Uniform(t, "independence sampler", u)
	}
	// The rejection mass at x = 2 for β = 1/2 against the fraction of rejections from x = 2.
	rej := make([]float64, n)
	for k := range rej {
		if _, ok := IndepStep(2, 0.5, r); !ok {
			rej[k] = 1
		}
	}
	m, se := meanSE(rej)
	near(t, "r(2)", IndepReject(2, 0.5, 120, 200000), m, 4*se)
	// Doeblin: P(x, ·) ≥ π/M with M = sup w = 4/e, attained at x = 2.
	near(t, "sup w", GammaW(2, 0.5), 4/math.E, 1e-12)
	for x := 0.01; x < 30; x += 0.01 {
		if GammaW(x, 0.5) > 4/math.E+1e-12 {
			t.Fatalf("w(%g) > 4/e", x)
		}
	}
}

func TestRWMAndMALAInvariance(t *testing.T) {
	r := src(2026, 72)
	n := 200000
	ux := make([]float64, n)
	uy := make([]float64, n)
	um := make([]float64, n)
	y := make([]float64, 2)
	grad := func(x, g []float64) { g[0] = -x[0] }
	for k := 0; k < n; k++ {
		x := r.NormFloat64()
		z := []float64{x, x*x + r.NormFloat64()}
		RWMStep(BananaLog, z, BananaLog(z), 1.5, y, r)
		ux[k] = NormCDF(z[0])
		uy[k] = NormCDF(z[1] - z[0]*z[0])
		w := []float64{r.NormFloat64()}
		MALAStep(GaussLog, grad, w, 0.8, r)
		um[k] = NormCDF(w[0])
	}
	chi2Uniform(t, "banana x", ux)
	chi2Uniform(t, "banana y - x^2", uy)
	chi2Uniform(t, "MALA", um)
}

func TestGaussianAcceptance(t *testing.T) {
	// E min(1, e^W) = 2Φ(-sqrt(v)/2) for W ~ N(-v/2, v).
	r := src(2026, 79)
	n := 400000
	for _, v := range []float64{0.25, 1, 5.66} {
		a := make([]float64, n)
		for k := range a {
			w := -v/2 + math.Sqrt(v)*r.NormFloat64()
			a[k] = math.Min(1, math.Exp(w))
		}
		m, se := meanSE(a)
		near(t, "lemma", m, 2*NormCDF(-math.Sqrt(v)/2), 4*se)
	}
	// a_d(ℓ) by quadrature against the definition at d = 10, by Monte Carlo over R.
	for _, l := range []float64{1, 2.38} {
		a := make([]float64, n)
		for k := range a {
			s := 0.0
			for i := 0; i < 10; i++ {
				z := r.NormFloat64()
				s += z * z
			}
			a[k] = 2 * NormCDF(-l/2*math.Sqrt(s/10))
		}
		m, se := meanSE(a)
		near(t, "a_10", AccD(l, 10), m, 4*se)
	}
	// The bound |a_d(ℓ) - 2Φ(-ℓ/2)| ≤ (ℓ/sqrt(2π)) sqrt(2/d).
	for _, d := range []int{1, 10, 100, 1000} {
		for _, l := range []float64{0.5, 1, 2.38, 4, 8} {
			if e := math.Abs(AccD(l, d) - AccLimit(l)); e > l/math.Sqrt(2*math.Pi)*math.Sqrt(2/float64(d)) {
				t.Errorf("d %d l %g: error %.4g above the bound", d, l, e)
			}
		}
	}
	// The chain at d = 1000 from a stationary start.
	d, steps := 1000, 20000
	r = src(2026, 78)
	x := make([]float64, d)
	for i := range x {
		x[i] = r.NormFloat64()
	}
	y := make([]float64, d)
	lx := GaussLog(x)
	ind := make([]float64, steps)
	for k := range ind {
		var ok bool
		lx, ok = RWMStep(GaussLog, x, lx, 2.38/math.Sqrt(float64(d)), y, r)
		if ok {
			ind[k] = 1
		}
	}
	m, se := BatchMeans(ind, 50)
	near(t, "chain acceptance d=1000", m, AccD(2.38, 1000), 4*se)
}

func TestTextNumbers(t *testing.T) {
	rho := 0.9
	near(t, "sigma2(0.9)", (1+rho*rho)/(1-rho*rho), 9.53, 5e-3)
	rho = 0.99
	near(t, "sigma2(0.99)", (1+rho*rho)/(1-rho*rho), 99.50, 5e-3)
	near(t, "conditional sd", math.Sqrt(1-rho*rho), 0.141, 5e-4)
	near(t, "sqrt(1.99)", math.Sqrt(1+rho), 1.411, 5e-4)
	near(t, "1+0.81", 1+0.9*0.9, 1.81, 1e-12)
	near(t, "1-0.81", 1-0.9*0.9, 0.19, 1e-12)
	// The random scan: σ² = (3 + 5ρ²)/(1 - ρ²) per single update, 705/19 at ρ = 9/10.
	if got, want := RandomScanVar(big.NewRat(9, 10)), big.NewRat(705, 19); got.Cmp(want) != 0 {
		t.Errorf("random scan sigma^2 at 9/10: %s, want %s", got.RatString(), want.RatString())
	}
	rho = 0.9
	near(t, "random scan per update", (3+5*rho*rho)/(1-rho*rho), 37.1, 5e-2)
	near(t, "random scan per two updates", (3+5*rho*rho)/(1-rho*rho)/2, 18.6, 5e-2)
	near(t, "705/19", 705.0/19, (3+5*rho*rho)/(1-rho*rho), 1e-12)
	near(t, "3 + 5 * 0.81", 3+5*0.81, 7.05, 1e-12)
	// The same value from the eigenvalues (1 ± ρ)/2 of A, with the eigenvectors (1, 1) and (1, -1). In the
	// inner product of π, f(x, y) = x has the weights c_± = (1 ± ρ)/2 on them, and σ² = Σ c_i (1 + λ_i)/(1 - λ_i).
	for _, q := range []float64{0.1, 0.5, 0.9, 0.99} {
		l1, l2 := (1+q)/2, (1-q)/2
		eig := (1+q)/2*(1+l1)/(1-l1) + (1-q)/2*(1+l2)/(1-l2)
		near(t, "random scan by eigenvalues", eig, (3+5*q*q)/(1-q*q), 1e-9)
		rq, _ := RandomScanVar(new(big.Rat).SetFloat64(q)).Float64()
		near(t, "random scan exact against formula", rq, (3+5*q*q)/(1-q*q), 1e-9)
	}
	near(t, "relative se of batch means", math.Sqrt(2.0/99), 0.14, 5e-3)
	near(t, "M", 4/math.E, 1.4715, 5e-5)
	near(t, "eps", math.E/4, 0.6796, 5e-5)
	near(t, "r(2), beta 2", IndepReject(2, 2, 60, 200000), 0.9013, 5e-5)
	near(t, "r(8), beta 2", IndepReject(8, 2, 60, 200000), 0.999916, 5e-7)
	near(t, "r(5), beta 2", IndepReject(5, 2, 60, 200000), 0.9974, 5e-5)
	near(t, "holding time at 8", 1/(1-IndepReject(8, 2, 60, 200000)), 11944, 1)
	near(t, "se ratio", 0.093/0.006, 15, 0.6)
	// Section 7.2: r(1) for π = N(0, 1) and the proposal N(1, 1). In closed form, the accepted mass is
	// P(-1 <= Y <= 1) for Y ~ N(1, 1) plus e^{1/4}/√2 times the mass of {|y| > 1} under N(1/2, 1/2).
	acc1 := NormCDF(0) - NormCDF(-2) + math.Exp(0.25)/math.Sqrt2*(NormCDF(-0.5/math.Sqrt(0.5))+NormCDF(-1.5/math.Sqrt(0.5)))
	near(t, "r(1) closed form", GaussRWReject(1), 1-acc1, 1e-8)
	near(t, "r(1)", GaussRWReject(1), 0.2897, 5e-5)
	near(t, "rho^4", math.Pow(0.9, 4), 0.6561, 1e-12)
	// Solutions: the bound 2Φ(-3) of the mixture exercise, and the 180 moves of the opening check.
	near(t, "2Phi(-3)", 2*NormCDF(-3), 0.0027, 5e-5)
	near(t, "moves at h = 30", 0.0018*1e5, 180, 1e-9)
	lh := ArgmaxSpeed(0.5, 5)
	near(t, "lhat", lh, 2.381, 5e-4)
	near(t, "a(lhat)", AccLimit(lh), 0.2338, 5e-5)
	near(t, "a(2.38)", AccLimit(2.38), 0.2340, 5e-5)
	near(t, "a_10(2.38)", AccD(2.38, 10), 0.2615, 5e-5)
	near(t, "a_100(2.38)", AccD(2.38, 100), 0.2369, 5e-5)
	near(t, "a_1000(2.38)", AccD(2.38, 1000), 0.2343, 5e-5)
	near(t, "bound", 2.38/math.Sqrt(2*math.Pi)*math.Sqrt(2.0/1000), 0.0425, 5e-5)
	near(t, "h(lhat)", Speed(lh), 1.3257, 5e-5)
	// For d = 1, a_1(ℓ) = (2/π) arctan(2/ℓ), the angle of a wedge for a pair of independent normal variables.
	for _, l := range []float64{0.5, 1, 2.38, 4} {
		near(t, "a_1 closed form", AccD(l, 1), 2/math.Pi*math.Atan(2/l), 1e-9)
	}
	// The table of Section 7.8: l, the limit, d = 1, 10, 100, 1000, and the bound for d = 1000.
	for _, row := range [][7]float64{
		{1, 0.6171, 0.7048, 0.6279, 0.6182, 0.6172, 0.0178},
		{2.38, 0.2340, 0.4449, 0.2615, 0.2369, 0.2343, 0.0425},
		{4, 0.0455, 0.2952, 0.0734, 0.0482, 0.0458, 0.0714},
	} {
		l := row[0]
		near(t, "table limit", AccLimit(l), row[1], 5e-5)
		for i, d := range []int{1, 10, 100, 1000} {
			near(t, "table a_d", AccD(l, d), row[2+i], 5e-5)
		}
		near(t, "table bound", l/math.Sqrt(2*math.Pi)*math.Sqrt(2.0/1000), row[6], 5e-5)
	}
}

// TestSeededNumbers reproduces every number that the text quotes from a seeded run, at the printed precision.
func TestSeededNumbers(t *testing.T) {
	type want struct {
		h, acc, accse, mean, se, run1000 float64
		stay                             int
	}
	for _, w := range []want{
		{0.1, 0.928, 0.003, 1.161, 0.184, -1.51, 5},
		{2, 0.247, 0.0015, 1.043, 0.039, 1.20, 55},
		{30, 0.0018, 0.0002, 0.905, 0.113, 0, 4680},
	} {
		st := BananaRun(w.h)
		near(t, "banana acceptance", st.Acc, w.acc, 0.00051)
		near(t, "banana acceptance se", st.AccSE, w.accse, 0.00005)
		near(t, "banana mean", st.Mean, w.mean, 0.00051)
		near(t, "banana se", st.SE, w.se, 0.00051)
		near(t, "banana running mean at 1000", st.Running[0], w.run1000, 0.0051)
		if st.Stay != w.stay {
			t.Errorf("banana h = %g: longest stay %d, want %d", w.h, st.Stay, w.stay)
		}
	}
	if st := BananaRun(30); st.Running[0] != 0 {
		t.Errorf("banana h = 30 moved in its first 1000 steps")
	}
	for _, w := range []want{{0.5, 0.758, 0.0015, 2.007, 0.006, 0, 9}, {2, 0.216, 0.0072, 2.028, 0.093, 0, 1486}} {
		st := IndepRun(w.h)
		near(t, "independence acceptance", st.Acc, w.acc, 0.00051)
		near(t, "independence acceptance se", st.AccSE, w.accse, 0.00005)
		near(t, "independence mean", st.Mean, w.mean, 0.00051)
		near(t, "independence se", st.SE, w.se, 0.00051)
		if st.Stay != w.stay {
			t.Errorf("independence beta = %g: longest stay %d, want %d", w.h, st.Stay, w.stay)
		}
	}
	near(t, "9 e^-8", 9*math.Exp(-8), 0.0030, 0.00005)
	g := GibbsRun(0.9, false)
	near(t, "Gibbs 0.9 n se^2", g.NSE2, 10.26, 0.0051)
	near(t, "Gibbs 0.9 acf1", g.ACF[1], 0.810, 0.00051)
	near(t, "Gibbs 0.9 acf2", g.ACF[2], 0.657, 0.00051)
	near(t, "Gibbs 0.9 acf1 se", g.ACFSE[1], 0.0006, 0.00005)
	near(t, "Gibbs 0.9 acf2 se", g.ACFSE[2], 0.0010, 0.00005)
	// The standard error of n se^2 by the rule sqrt(2/(b - 1)) with b = 100 batches.
	rel := math.Sqrt(2.0 / 99)
	near(t, "Gibbs 0.9 se of n se^2", g.NSE2*rel, 1.5, 0.051)
	g = GibbsRun(0.99, false)
	near(t, "Gibbs 0.99 n se^2", g.NSE2, 108.6, 0.051)
	near(t, "Gibbs 0.99 se of n se^2", g.NSE2*rel, 15, 0.51)
	g = GibbsRun(0.9, true)
	near(t, "random scan n se^2 per update", g.NSE2, 28.97, 0.0051)
	near(t, "random scan se of n se^2", g.NSE2*rel, 4.1, 0.051)
	s := SliceRun(false)
	near(t, "slice mean", s.Mean, 0.9985, 0.00005)
	near(t, "slice se of the mean", s.SE, 0.0016, 0.00005)
	near(t, "slice n se^2", s.NSE2, 2.71, 0.0051)
	near(t, "slice se of n se^2", s.NSE2*rel, 0.39, 0.0051)
	near(t, "slice acf1", s.ACF[1], 0.497, 0.00051)
	near(t, "slice acf2", s.ACF[2], 0.248, 0.00051)
	near(t, "slice acf3", s.ACF[3], 0.124, 0.00051)
	for k := 1; k <= 3; k++ {
		near(t, "slice acf se", s.ACFSE[k], 0.002, 0.00051)
	}
	s = SliceRun(true)
	near(t, "stepping out n se^2", s.NSE2, 5.48, 0.0051)
	near(t, "stepping out se of n se^2", s.NSE2*rel, 0.78, 0.0051)
	near(t, "stepping out acf1", s.ACF[1], 0.598, 0.00051)
	near(t, "stepping out acf2", s.ACF[2], 0.360, 0.00051)
	near(t, "stepping out acf3", s.ACF[3], 0.218, 0.00051)
	near(t, "geometric decay 0.6", (1+0.6)/(1-0.6), 4, 1e-12)
	hd := HighDimRun()
	near(t, "d = 1000 acceptance", hd.Acc, 0.240, 0.00051)
	near(t, "d = 1000 se", hd.SE, 0.0031, 0.00005)
}

// TestSeedMeans reproduces the means over 30 seeds that the text quotes: the stepping-out slice sampler with the
// seeds (2026, 76), ..., (2026, 105), and the random scan Gibbs sampler with the seeds (2026, 75), ..., (2026, 104).
func TestSeedMeans(t *testing.T) {
	m, sd, se := OverSeeds(76, func(b uint64) float64 { return SliceRunSeed(true, b).NSE2 })
	near(t, "stepping out, 30 seeds, mean", m, 3.96, 0.0051)
	near(t, "stepping out, 30 seeds, sd", sd, 0.58, 0.0051)
	near(t, "stepping out, 30 seeds, se", se, 0.11, 0.0051)
	near(t, "stepping out, ratio to 3", m/3, 1.3, 0.051)
	m, sd, se = OverSeeds(75, func(b uint64) float64 { return GibbsRunSeed(0.9, true, b).NSE2 })
	near(t, "random scan, 30 seeds, mean", m, 38.4, 0.051)
	near(t, "random scan, 30 seeds, sd", sd, 5.7, 0.051)
	near(t, "random scan, 30 seeds, se", se, 1.0, 0.051)
	// The exact value 705/19 lies within two standard errors of the mean over the seeds.
	near(t, "random scan, 30 seeds, against 705/19", m, 705.0/19, 2*se)
}
