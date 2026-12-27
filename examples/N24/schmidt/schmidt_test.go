package schmidt

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

// about checks the relative error.
func about(t *testing.T, name string, got, want, rel float64) {
	t.Helper()
	near(t, name, got, want, rel*math.Abs(want))
}

func gauss(x, y float64) float64   { return math.Exp(-(x - y) * (x - y)) }
func expxy(x, y float64) float64   { return math.Exp(x * y) }
func minimum(x, y float64) float64 { return math.Min(x, y) }

// step is the kernel of the operator V of integration.
func step(x, y float64) float64 {
	switch {
	case x > y:
		return 1
	case x == y:
		return 0.5
	}
	return 0
}

func distance(r Rule, f, g []float64) float64 {
	d := make([]float64, len(f))
	for i := range d {
		d[i] = f[i] - g[i]
	}
	return r.Norm(d)
}

func values(r Rule, f func(float64) float64) []float64 {
	v := make([]float64, len(r.X))
	for i, x := range r.X {
		v[i] = f(x)
	}
	return v
}

// apply returns the values of Kf at the nodes of r.
func apply(k func(x, y float64) float64, r Rule, f []float64) []float64 {
	g := make([]float64, len(r.X))
	for i, x := range r.X {
		for j, y := range r.X {
			g[i] += r.W[j] * k(x, y) * f[j]
		}
	}
	return g
}

// noise adds to g uniform random numbers between -eps and eps.
func noise(g []float64, eps float64) []float64 {
	r := rand.New(rand.NewSource(1))
	h := append([]float64(nil), g...)
	for i := range h {
		h[i] += eps * (2*r.Float64() - 1)
	}
	return h
}

func TestGauss(t *testing.T) {
	r := Gauss(5, 0, 2)
	s := 0.0
	for i, x := range r.X {
		s += r.W[i] * math.Pow(x, 9)
	}
	near(t, "integral of x^9 on [0, 2]", s, 102.4, 1e-11)
}

// The two lists of Section 3.1.
func TestTwoLists(t *testing.T) {
	g := Gauss(30, 0, 1)
	s := Singular(gauss, g, g)
	for n, want := range []float64{.86484168, .12621863, .0085586432, .00036901172, 1.1739531e-5, 2.967462e-7, 6.2288625e-9} {
		about(t, "s of the Gaussian kernel", s.S[n], want, 1e-6)
	}
	m := Midpoint(400, 0, 1)
	s = Singular(minimum, m, m)
	for n := range 5 {
		exact := math.Pow((float64(n)+0.5)*math.Pi, -2)
		near(t, "s of min(x, y)", s.S[n], exact, 2e-6)
		// The mean of e_n(x)^2 is 1, and the shape is a sine.
		w := (float64(n) + 0.5) * math.Pi
		sign := 1.0
		if s.Right[n][0] < 0 {
			sign = -1
		}
		near(t, "eigenfunction", sign*s.Right[n][100], math.Sqrt2*math.Sin(w*m.X[100]), 1e-3)
	}
}

// The eigenvalues of -(d/dx)^2 u + 10xu = lambda u with u(0) = u(1) = 0.
func TestPotential(t *testing.T) {
	const n = 60
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			d, s := float64(i-j), float64(i+j+2)
			if i == j {
				a[i][j] = s*s/4*math.Pi*math.Pi + 5
			} else if (i-j)%2 != 0 {
				a[i][j] = -20 / (math.Pi * math.Pi) * (1/(d*d) - 1/(s*s))
			}
		}
	}
	_, s, _ := SVD(a)
	for i, want := range []float64{14.760099, 44.510924, 93.845926, 162.925610, 251.748040} {
		near(t, "eigenvalue", s[n-1-i], want, 2e-6)
		m := float64(i + 1)
		if d := s[n-1-i] - m*m*math.Pi*math.Pi; d < 0 || d > 10 {
			t.Errorf("shift %g", d)
		}
	}
}

// The kernel e^{xy}: singular values, best degenerate kernels, Taylor.
func TestExponential(t *testing.T) {
	g := Gauss(30, 0, 1)
	s := Singular(expxy, g, g)
	for n, want := range []float64{1.3530302, .10598322, .0035607491, 7.6379714e-5, 1.2127587e-6} {
		about(t, "s of e^{xy}", s.S[n], want, 1e-6)
	}
	best := []float64{.106043, .00356157, 7.63893e-5, 1.21286e-6}
	sup := []float64{.382088, .0196634, .000559061, 1.08969e-5}
	taylor := []float64{.454017, .128387, .0292177, .00549856}
	for m := 1; m <= 4; m++ {
		sum, tsum, top := 0.0, 0.0, 0.0
		for i, x := range g.X {
			for j, y := range g.X {
				d, p, term := expxy(x, y), expxy(x, y), 1.0
				for n := range m {
					d -= s.S[n] * s.Left[n][i] * s.Right[n][j]
					p -= term
					term *= x * y / float64(n+1)
				}
				sum += g.W[i] * g.W[j] * d * d
				tsum += g.W[i] * g.W[j] * p * p
				top = max(top, math.Abs(d))
			}
		}
		about(t, "best error", math.Sqrt(sum), best[m-1], 1e-5)
		about(t, "greatest error at the nodes", top, sup[m-1], 0.03)
		about(t, "Taylor error", math.Sqrt(tsum), taylor[m-1], 1e-5)
	}
}

// The kernels (x-y)_+^r/r! of Section 3.4 and the kernel |x - y| on [-1, 1].
func TestSmooth(t *testing.T) {
	m := Midpoint(200, 0, 1)
	want := [][]float64{{.63662, .212207, .127324, .0909457}, {.28441, .045383, .016208, .0082716}, {.090811, .0090268, .0020689, .00075223}}
	fact := 1.0
	for r, list := range want {
		if r > 0 {
			fact *= float64(r)
		}
		s := Singular(func(x, y float64) float64 {
			if r == 0 {
				return step(x, y)
			}
			return math.Pow(max(x-y, 0), float64(r)) / fact
		}, m, m)
		for n, w := range list {
			about(t, "s of a kernel with a jump", s.S[n], w, 1e-3)
		}
		for n := 1; n < 30; n++ {
			p := float64(r) + 0.5
			if s.S[n]*math.Pow(float64(n+1), p) > s.S[n-1]*math.Pow(float64(n), p) {
				t.Errorf("r = %d: n^{r+1/2}s_n does not fall at n = %d", r, n+1)
			}
		}
		n := 20.0
		about(t, "(pi n)^{r+1}s_n", s.S[19]*math.Pow(math.Pi*n, float64(r+1)), 1+float64(r+1)*0.5/n, 0.03)
	}
	m = Midpoint(300, -1, 1)
	s := Singular(func(x, y float64) float64 { return math.Abs(x - y) }, m, m)
	for n, w := range []float64{1.38962, .810577, .255402, .0900707} {
		about(t, "s of |x-y|", s.S[n], w, 1e-3)
	}
	for _, n := range []float64{2, 10, 20} { // the exact s_n for even n
		about(t, "n^2 s_n of |x-y|", n*n*s.S[int(n)-1], 8*n*n/math.Pow((n-1)*math.Pi, 2), 5e-3)
	}
}

// The kernel 1/(1+(x-y)^2) with poles at y + i and y - i.
func TestPole(t *testing.T) {
	g := Gauss(60, -1, 1)
	s := Singular(func(x, y float64) float64 { return 1 / (1 + (x-y)*(x-y)) }, g, g)
	for n, want := range []float64{1.425, .4106, .1186, .03305, .009272, .002566, .0007144} {
		about(t, "s", s.S[n], want, 5e-4)
	}
	about(t, "s_10", s.S[9], 1.513e-5, 5e-4)
	m := math.Inf(1)
	for _, y := range g.X { // the sum of the half axes for the pole y + i
		z := complex(y, 1)
		w := z + sqrt(z*z-1)
		r := math.Hypot(real(w), imag(w))
		m = min(m, max(r, 1/r))
	}
	near(t, "least sum of the half axes", m, 1+math.Sqrt2, 1e-3)
}

func sqrt(z complex128) complex128 {
	r := math.Hypot(real(z), imag(z))
	re := math.Sqrt((r + real(z)) / 2)
	im := math.Copysign(math.Sqrt((r-real(z))/2), imag(z))
	return complex(re, im)
}

// The upper triangular matrix with the entries 1/j of Section 3.6.
func TestWeyl(t *testing.T) {
	const n = 8
	a := make([][]float64, n)
	for j := range a {
		a[j] = make([]float64, n)
		for i := range j + 1 {
			a[j][i] = 1 / float64(j+1)
		}
	}
	_, s, _ := SVD(a)
	want := []float64{1.37978, .70577, .41104, .27008, .19091, .14094, .10640, .08013}
	prodS := []float64{1.37978, .973807, .400277, .108108, .0206391, .00290887, .0003095, 2.48016e-5}
	pm, ps, sm, ss, qm, qs := 1.0, 1.0, 0.0, 0.0, 0.0, 0.0
	for j := range s {
		mu := 1 / float64(j+1)
		pm, ps = pm*mu, ps*s[j]
		sm, ss = sm+mu, ss+s[j]
		qm, qs = qm+mu*mu, qs+s[j]*s[j]
		near(t, "s of the matrix", s[j], want[j], 6e-6)
		about(t, "product", ps, prodS[j], 1e-5)
		if pm > ps*(1+1e-12) || sm > ss || qm > qs {
			t.Errorf("Weyl's inequality fails at %d", j+1)
		}
	}
	about(t, "equal products", pm, ps, 1e-12)
	near(t, "sums", ss, 3.28506, 1e-5)
	near(t, "squares", qs, 2.717857, 1e-5)
	near(t, "squares of the eigenvalues", qm, 1.527422, 1e-5)
}

// The table of Section 3.7: f(y) = y, the Gaussian kernel, errors 1e-6.
func TestPicard(t *testing.T) {
	r := Gauss(30, 0, 1)
	f := values(r, func(y float64) float64 { return y })
	g := values(r, func(x float64) float64 {
		return x*math.Sqrt(math.Pi)/2*(math.Erf(x)+math.Erf(1-x)) + (math.Exp(-x*x)-math.Exp(-(1-x)*(1-x)))/2
	})
	s := Singular(gauss, r, r)
	h := noise(g, 1e-6)
	about(t, "delta", distance(r, g, h), 4.8385e-7, 1e-4)
	exact := []float64{.290, .0356, .0173, .00115, .000540, 2.44e-5}
	noisy := []float64{.290, .0356, .0173, .00115, .00917, .469}
	for m := 1; m <= 6; m++ {
		about(t, "error, exact data", distance(r, s.Truncate(g, m), f), exact[m-1], 6e-3)
		about(t, "error, noisy data", distance(r, s.Truncate(h, m), f), noisy[m-1], 6e-3)
	}
	c, d := s.Coefficients(g), s.Coefficients(h)
	about(t, "g_6/s_6", math.Abs(c[5])/s.S[5], .000539, 2e-3)
	about(t, "noisy g_8/s_8", math.Abs(d[7])/s.S[7], 64.41, 1e-3)
}

// The derivative of a function with errors, Section 3.8.
func TestDerivative(t *testing.T) {
	r := Midpoint(200, 0, 1)
	f := values(r, func(x float64) float64 { return 1 - x*x })
	g := apply(step, r, f)
	s := Singular(step, r, r)
	h := noise(g, 0.01)
	about(t, "delta", distance(r, g, h), .00554286, 1e-5)
	for _, c := range [][2]float64{{1e-6, 1.7303}, {1e-5, .6209}, {1e-4, .1565}, {1e-3, .0329}, {5e-3, .0155}, {1e-2, .0210}, {1e-1, .1465}, {1, .5202}} {
		about(t, "error", distance(r, s.Tikhonov(h, c[0]), f), c[1], 4e-3)
	}
	worst := 0.0
	for i := 1; i < len(h); i++ {
		worst = max(worst, math.Abs((h[i]-h[i-1])*200-(f[i]+f[i-1])/2))
	}
	about(t, "error of the difference quotient", worst, 3.765, 1e-2)
	for _, c := range [][3]float64{{1e-1, .10008, .20066}, {1e-2, .015763, .054856}, {1e-3, .005076, .012819}, {1e-4, .0022882, .0028494}} {
		h = noise(g, c[0])
		d := distance(r, g, h)
		e1, e2 := distance(r, s.Tikhonov(h, d), f), distance(r, s.Tikhonov(h, math.Pow(d, 2.0/3)), f)
		about(t, "error for alpha = delta", e1, c[1], 1e-3)
		about(t, "error for alpha = delta^{2/3}", e2, c[2], 1e-3)
		if e1 > (1+2/math.Sqrt(3))/2*math.Sqrt(d) || e2 > 2.5*math.Pow(d, 2.0/3) {
			t.Errorf("an error is over the bound of prop:hske-rates")
		}
	}
}

// The blurred step of the last exercise but one.
func TestBlur(t *testing.T) {
	const sigma = 0.05
	r := Midpoint(100, 0, 1)
	k := func(x, y float64) float64 {
		return math.Exp(-(x-y)*(x-y)/(2*sigma*sigma)) / (sigma * math.Sqrt(2*math.Pi))
	}
	f := values(r, func(x float64) float64 {
		if x > 0.3 && x < 0.6 {
			return 1
		}
		return 0
	})
	s := Singular(k, r, r)
	g := apply(k, r, f)
	for _, c := range [][3]float64{{1e-1, .0316, .1374}, {1e-2, .000178, .1040}, {1e-3, 1e-5, .09583}} {
		h := noise(g, c[0])
		about(t, "error at the best alpha", distance(r, s.Tikhonov(h, c[1]), f), c[2], 4e-3)
	}
	about(t, "error for alpha = 1e-8", distance(r, s.Tikhonov(noise(g, .1), 1e-8), f), 22.78, 4e-3)
}

// The iteration of Section 3.9.
func TestPositive(t *testing.T) {
	g := Gauss(30, 0, 1)
	lows := []float64{1.000777, 1.317994, 1.350219, 1.352810, 1.353013}
	highs := []float64{1.716729, 1.376849, 1.354867, 1.353174, 1.353041}
	for n := range lows {
		lo, hi, _ := Positive(expxy, g, n+1)
		near(t, "lower bound", lo, lows[n], 1e-6)
		near(t, "upper bound", hi, highs[n], 1e-6)
	}
	lo, hi, u := Positive(expxy, g, 14)
	near(t, "eigenvalue", lo, 1.3530302, 1e-7)
	near(t, "eigenvalue", hi, 1.3530302, 1e-7)
	near(t, "u near 0", u[0], .555959, 1e-4)
	lo, hi, _ = Positive(func(x, y float64) float64 { return 1 + x*y }, g, 14)
	near(t, "eigenvalue of 1+xy", lo, (4+math.Sqrt(13))/6, 1e-9)
	near(t, "eigenvalue of 1+xy", hi, (4+math.Sqrt(13))/6, 1e-9)
}

// TestMinimum checks the numbers for min(x, y) in the text.
func TestMinimum(t *testing.T) {
	tail := func(n int) float64 {
		sum := 0.0
		for j := 400000; j > n; j-- {
			sum += math.Pow((float64(j)-0.5)*math.Pi, -4)
		}
		return math.Sqrt(sum)
	}
	if tail(1507) > 1e-6 || tail(1506) < 1e-6 {
		t.Errorf("1507 is not the least number of products: %g, %g", tail(1506), tail(1507))
	}
	for i, want := range []float64{.0491014, .0195730, .0109678, .00720290, .00518137} {
		about(t, "best error", tail(i+1), want, 1e-5)
	}
	for _, c := range [][2]float64{{10, 8.3e-4}, {20, 2.1e-4}, {40, 5.2e-5}, {80, 1.3e-5}} {
		r := Midpoint(int(c[0]), 0, 1)
		about(t, "error of s_1", Singular(minimum, r, r).S[0]-4/(math.Pi*math.Pi), c[1], 1e-2)
	}
	for _, c := range [][2]float64{{1, 1.8508}, {2, 6.4126}, {2.4, 46.293}} {
		about(t, "u(1)", 1/math.Cos(math.Sqrt(c[0])), c[1], 1e-4)
	}
}

// TestBestAlpha checks the table of the exercise on a blurred step.
func TestBestAlpha(t *testing.T) {
	const sigma = 0.05
	r := Midpoint(100, 0, 1)
	k := func(x, y float64) float64 {
		return math.Exp(-(x-y)*(x-y)/(2*sigma*sigma)) / (sigma * math.Sqrt(2*math.Pi))
	}
	f := values(r, func(x float64) float64 {
		if x > 0.3 && x < 0.6 {
			return 1
		}
		return 0
	})
	s := Singular(k, r, r)
	g := apply(k, r, f)
	for _, c := range [][5]float64{{.1, .05503, .1372, .1420, .1691}, {.01, .005503, .1038, .1162, .1123}, {.001, .0005503, .0957, .1027, .1293}} {
		h := noise(g, c[0])
		d := distance(r, g, h)
		best := math.Inf(1)
		for i := -32; i <= 0; i++ {
			best = min(best, distance(r, s.Tikhonov(h, math.Pow(10, float64(i)/4)), f))
		}
		about(t, "delta", d, c[1], 1e-3)
		about(t, "smallest error", best, c[2], 1e-3)
		about(t, "error for alpha = delta", distance(r, s.Tikhonov(h, d), f), c[3], 1e-3)
		about(t, "error for alpha = delta^2", distance(r, s.Tikhonov(h, d*d), f), c[4], 1e-3)
	}
}
