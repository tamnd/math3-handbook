package mest

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.6f, want %.6f", name, got, want)
	}
}

func sd(x []float64) float64 {
	m, s := Mean(x), 0.0
	for _, v := range x {
		s += (v - m) * (v - m)
	}
	return math.Sqrt(s / float64(len(x)-1))
}

// huberEq is the estimating equation of Huber's estimator with the cut c.
func huberEq(c float64) Equation[float64] {
	return func(x float64, th []float64) ([]float64, Mat) {
		d := 0.0
		if math.Abs(x-th[0]) <= c {
			d = -1
		}
		return []float64{Clip(x-th[0], c)}, Mat{{d}}
	}
}

func TestNewcomb(t *testing.T) {
	x := Newcomb
	if len(x) != 66 {
		t.Fatalf("%d values", len(x))
	}
	var rest []float64
	for _, v := range x {
		if v > 0 {
			rest = append(rest, v)
		}
	}
	near(t, "mean", Mean(x), 26.21, 0.005)
	near(t, "median", Median(x), 27, 0)
	near(t, "mean of 64", Mean(rest), 27.75, 1e-12)
	near(t, "MAD", MAD(x), 3, 0)
	near(t, "se mean", sd(x)/math.Sqrt(66), 1.32, 0.005)
	near(t, "sd", sd(x), 10.75, 0.005)
	near(t, "sd of 64", sd(rest), 5.08, 0.005)

	s := 1.4826 * MAD(x)
	near(t, "scale", s, 4.448, 0.0005)
	c := 1.345 * s
	near(t, "cut", c, 5.982, 0.0005)
	path := Huber(x, Median(x), c, 60)
	last := path[len(path)-1]
	near(t, "Huber", last, 27.38, 0.005)
	t.Logf("path %.5f last %.6f", path[:8], last)
	near(t, "after 4 rounds", path[4], last, 0.0005)
	for i := 1; i < len(path); i++ {
		if a, b := Criterion(x, path[i-1], c), Criterion(x, path[i], c); b > a+1e-9 {
			t.Errorf("round %d: the criterion grows from %v to %v", i, a, b)
		}
	}
	t.Logf("criterion %.4f %.4f %.4f %.4f %.4f", Criterion(x, path[0], c), Criterion(x, path[1], c), Criterion(x, path[2], c), Criterion(x, path[3], c), Criterion(x, last, c))
	z, err := Solve(x, huberEq(c), []float64{27})
	if err != nil {
		t.Fatal(err)
	}
	near(t, "zero", z[0], last, 1e-9)
	v, err := Sandwich(x, huberEq(c), z)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "se Huber", math.Sqrt(v[0][0]), 0.64, 0.005)
	out := 0
	for _, w := range x {
		if math.Abs(w-last) > c {
			out++
		}
	}
	t.Logf("outside the cut: %d, sd %.4f, se %.4f, weights %.4f %.4f", out, sd(x), math.Sqrt(v[0][0]), c/math.Abs(-44-last), c/math.Abs(-2-last))
}

func TestHuberConstants(t *testing.T) {
	want := []struct{ eps, k, v, med float64 }{
		{0.01, 1.945, 1.065, 1.603}, {0.05, 1.398, 1.256, 1.740},
		{0.1, 1.140, 1.490, 1.939}, {0.2, 0.862, 2.046, 2.454},
	}
	for _, w := range want {
		k := Constant(w.eps)
		near(t, "k", k, w.k, 0.0005)
		near(t, "variance", Largest(k, w.eps), w.v, 0.0005)
		near(t, "median", math.Pi/2/((1-w.eps)*(1-w.eps)), w.med, 0.0005)
		// The value of the game is 1/I, where I = E psi^2 at the least
		// favorable law, which equals (1 - eps)(2 Phi(k) - 1).
		near(t, "information", Largest(k, w.eps)*(1-w.eps)*(2*Phi(k)-1), 1, 1e-9)
	}
	p := 2*Phi(1.345) - 1
	near(t, "efficiency", p*p/Second(1.345), 0.950, 0.0005)
	near(t, "bound of the influence", 1.345/p, 1.637, 0.0005)
	near(t, "Cauchy", math.Pi*math.Pi/4, 2.467, 0.0005)
	near(t, "Cauchy efficiency", 8/(math.Pi*math.Pi), 0.811, 0.0005)
	near(t, "variance 1.345 at eps 0.1", Largest(1.345, 0.1), 1.501, 0.0005)
	near(t, "median bias 0.1", math.Sqrt2*math.Erfinv(2*(1/(2*0.9))-1), 0.140, 0.0005)
}

func TestExpectile(t *testing.T) {
	// tau E(X - e)^+ = (1 - tau) E(e - X)^+ for the standard normal law.
	tau := 0.9
	up := func(e float64) float64 { return Density(e) - e*Phi(-e) }
	g := func(e float64) float64 { return tau*up(e) - (1-tau)*(e+up(e)) }
	lo, hi := -5.0, 5.0
	for range 200 {
		if m := (lo + hi) / 2; g(m) > 0 {
			lo = m
		} else {
			hi = m
		}
	}
	near(t, "expectile", lo, 0.8616, 0.00005)
	// E((X-e)^+)^2 = (1+e^2) Phi(-e) - e phi(e), and the same for the left part.
	right := (1+lo*lo)*Phi(-lo) - lo*Density(lo)
	left := (1 + lo*lo) - right
	s := tau*tau*right + (1-tau)*(1-tau)*left
	v := tau*Phi(-lo) + (1-tau)*Phi(lo)
	near(t, "variance", s/(v*v), 1.512, 0.0005)
	t.Logf("S %.5f V %.5f", s, v)
}

// poisson is the likelihood equation of a Poisson regression on (1, x).
func poisson(d [2]float64, th []float64) ([]float64, Mat) {
	m := math.Exp(th[0] + th[1]*d[0])
	r := d[1] - m
	return []float64{r, r * d[0]}, Mat{{-m, -m * d[0]}, {-m * d[0], -m * d[0] * d[0]}}
}

func TestPoisson(t *testing.T) {
	var data [][2]float64
	for g, ys := range Breaks {
		for _, y := range ys {
			data = append(data, [2]float64{float64(g), y})
		}
	}
	a, b := Mean(Breaks[0]), Mean(Breaks[1])
	near(t, "mean low", a, 36.39, 0.005)
	near(t, "mean high", b, 21.67, 0.005)
	z, err := Solve(data, poisson, []float64{3, 0})
	if err != nil {
		t.Fatal(err)
	}
	near(t, "slope", z[1], math.Log(b/a), 1e-10)
	near(t, "slope", z[1], -0.518, 0.0005)
	_, v, _ := sums(data, poisson, z)
	inv, _ := Inverse(v)
	usual := math.Sqrt(inv[1][1] / 36)
	c, _ := Sandwich(data, poisson, z)
	near(t, "usual", usual, 0.064, 0.0005)
	near(t, "sandwich", math.Sqrt(c[1][1]), 0.136, 0.0005)
	half := 1.96 * math.Sqrt(c[1][1])
	near(t, "interval low", math.Exp(z[1]-half), 0.456, 0.0005)
	near(t, "interval high", math.Exp(z[1]+half), 0.777, 0.0005)
	phi := 0.0
	for _, d := range data {
		m := math.Exp(z[0] + z[1]*d[0])
		phi += (d[1] - m) * (d[1] - m) / m / 34
	}
	near(t, "phi", phi, 5.33, 0.005)
	near(t, "with phi", usual*math.Sqrt(phi), 0.148, 0.0005)
	t.Logf("slope %.4f usual %.4f sandwich %.4f, var %.2f %.2f", z[1], usual, math.Sqrt(c[1][1]), sd(Breaks[0])*sd(Breaks[0]), sd(Breaks[1])*sd(Breaks[1]))
}

func TestGammaCoverage(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 2026))
	for i, n := range []int{20, 50, 200} {
		usual, right, reps := 0, 0, 40000
		x := make([]float64, n)
		for range reps {
			for j := range x { // shape 2, mean 1
				x[j] = -math.Log((1-r.Float64())*(1-r.Float64())) / 2
			}
			m := Mean(x)
			s := 0.0
			for _, v := range x {
				s += (v - m) * (v - m)
			}
			s = math.Sqrt(s / float64(n))
			if math.Abs(m-1) <= 1.96*m/math.Sqrt(float64(n)) {
				usual++
			}
			if math.Abs(m-1) <= 1.96*s/math.Sqrt(float64(n)) {
				right++
			}
		}
		a, b := float64(usual)/float64(reps), float64(right)/float64(reps)
		t.Logf("n=%d usual %.4f sandwich %.4f", n, a, b)
		near(t, "usual", a, []float64{0.983, 0.990, 0.993}[i], 0.003)
		near(t, "sandwich", b, []float64{0.912, 0.934, 0.945}[i], 0.006)
	}
	near(t, "limit", 2*Phi(1.96*math.Sqrt2)-1, 0.994, 0.0005)
}

func TestMedianOfMeans(t *testing.T) {
	n, K := 1008.0, 56.0
	near(t, "bound", 2*math.Sqrt(K/n), 0.471, 0.0005)
	if math.Exp(-K/8) > 0.001 {
		t.Error("the chance is too large")
	}
	near(t, "Chebyshev", 1/math.Sqrt(n*0.001), 0.996, 0.0005)
	near(t, "Catoni", math.Sqrt(2*math.Log(2000)/(n*(1-2*math.Log(2000)/n))), 0.1237, 0.0001)
	near(t, "normal", 3.290527/math.Sqrt(n), 0.1036, 0.0001)
	near(t, "median of means", MedianOfMeans([]float64{1, 3, 10, 20, 5, 7}, 3), 6, 0)
}

func TestCauchy(t *testing.T) {
	eq := func(x float64, th []float64) ([]float64, Mat) {
		u := x - th[0]
		q := 1 + u*u
		return []float64{2 * u / q}, Mat{{(2*u*u - 2) / (q * q)}}
	}
	x := []float64{-5.1, -4.3, 0.2, 0.9, 6.4, 7.0}
	for _, w := range []struct{ start, zero float64 }{{-4.3, -4.21}, {0.5, 0.51}, {6.5, 6.34}} {
		z, err := Solve(x, eq, []float64{w.start})
		if err != nil {
			t.Fatal(err)
		}
		near(t, "zero", z[0], w.zero, 0.005)
	}
	step := Median(x)
	for _, v := range x {
		u := v - Median(x)
		step += 2.0 / 6 * 2 * u / (1 + u*u)
	}
	near(t, "one step from the median", step, 0.515, 0.0005)
	z, _ := Solve(x, eq, []float64{0.5})
	near(t, "middle zero", z[0], 0.509, 0.0005)
	near(t, "chance of a far zero", math.Exp(-1/math.Pi)/(3*math.Pi), 0.077, 0.0005)
}
