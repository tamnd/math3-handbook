package sde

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

// The mean and the median of S_1 in Section 5.1.
func TestGBMMeanMedian(t *testing.T) {
	mean, median := GBMMeanMedian(100, 0.05, 0.2, 1)
	t.Logf("mean %.4f, median %.4f", mean, median)
	near(t, "mean", mean, 105.13, 0.005)
	near(t, "median", median, 103.05, 0.005)
	// The sample mean and median of exact draws agree.
	s := NewSource(1)
	const n = 200000
	var sum float64
	below := 0
	path := GBMExact(100, 0.05, 0.2, 0.5, []float64{0.3, -0.1})
	near(t, "GBMExact", path[2], 100*math.Exp(0.03+0.2*0.2), 1e-9)
	for i := 0; i < n; i += 2 {
		z, w := s.Normals()
		for _, y := range []float64{z, w} {
			x := 100 * math.Exp(0.05-0.02+0.2*y)
			sum += x
			if x < median {
				below++
			}
		}
	}
	t.Logf("sample mean %.4f, fraction below the median %.4f", sum/n, float64(below)/n)
	near(t, "sample mean", sum/n, mean, 0.15)
	near(t, "fraction below the median", float64(below)/n, 0.5, 0.005)
}

// The stationary variance 1/2 of the Ornstein-Uhlenbeck process with
// theta = 1 and sigma = 1 in Section 5.6.
func TestOUVariance(t *testing.T) {
	m, v := OUVariance(NewSource(3), 1, 1, 2, 10, 0.5, 20000)
	t.Logf("from 2 at t = 10: sample mean %.4f, sample variance %.4f, exact mean %.6f", m, v, 2*math.Exp(-10))
	near(t, "mean", m, 2*math.Exp(-10), 0.02)
	near(t, "variance", v, 0.5, 0.02)
	_, v1 := OUVariance(NewSource(4), 1, 1, 0, 1, 0.5, 20000)
	t.Logf("from 0 at t = 1: sample variance %.4f, exact %.4f", v1, (1-math.Exp(-2))/2)
	near(t, "variance at t = 1", v1, (1-math.Exp(-2))/2, 0.02)
}

// The strong errors of Section 5.9 and of the exercise with compute=true.
func TestGBMErrors(t *testing.T) {
	ks := []int{4, 5, 6, 7, 8, 9, 10}
	hs := make([]float64, len(ks))
	for i, k := range ks {
		hs[i] = math.Ldexp(1, -k)
	}
	e, m := GBMErrors(NewSource(5), 100, 0.05, 0.2, 1, ks, 4000)
	for i, k := range ks {
		exact := EulerGBMError(100, 0.05, 0.2, 1, 1<<k)
		lead := 100 * 0.04 * math.Exp(0.07) * math.Sqrt(hs[i]/2)
		ratio := 1.0
		if i > 0 {
			ratio = e[i-1] / e[i]
		}
		t.Logf("h = 2^-%d: Euler %.4f (exact %.4f, leading %.4f, ratio %.3f), Milstein %.5f", k, e[i], exact, lead, ratio, m[i])
		near(t, "Euler against the exact error", e[i]/exact, 1, 0.08)
	}
	se, sm := Slope(hs, e), Slope(hs, m)
	t.Logf("slopes: Euler %.3f, Milstein %.3f", se, sm)
	if se < 0.4 || se > 0.6 {
		t.Errorf("the Euler slope %.3f is not between 0.4 and 0.6", se)
	}
	if sm < 0.8 || sm > 1.2 {
		t.Errorf("the Milstein slope %.3f is not between 0.8 and 1.2", sm)
	}
	// The exercise: mu = 1, sigma = 1, s0 = 1.
	e2, m2 := GBMErrors(NewSource(6), 1, 1, 1, 1, ks, 4000)
	for i, k := range ks {
		t.Logf("exercise h = 2^-%d: Euler %.4f (exact %.4f), Milstein %.4f", k, e2[i], EulerGBMError(1, 1, 1, 1, 1<<k), m2[i])
	}
	t.Logf("exercise slopes: Euler %.3f, Milstein %.3f", Slope(hs, e2), Slope(hs, m2))
	if s := Slope(hs, e2); s < 0.4 || s > 0.6 {
		t.Errorf("the exercise Euler slope %.3f is not between 0.4 and 0.6", s)
	}
}

// The grid Picard iterates of dX = X dB agree with the scheme of Euler and
// Maruyama at the first n grid points after n steps, and the iterates
// converge to it.
func TestPicard(t *testing.T) {
	const n = 2000
	h := 1.0 / n
	w := NewSource(7).Increments(n, h)
	id := func(x float64) float64 { return x }
	zero := func(float64) float64 { return 0 }
	iter := Picard(zero, id, 1, h, w, 12)
	dB := make([][]float64, n)
	for k := range w {
		dB[k] = []float64{w[k]}
	}
	em := EulerMaruyama(func(x []float64) []float64 { return []float64{0} },
		func(x []float64) [][]float64 { return [][]float64{{x[0]}} }, []float64{1}, h, dB)
	for i := 1; i <= 12; i++ {
		for k := 0; k <= i; k++ {
			near(t, "iterate at an early grid point", iter[i][k], em[k][0], 1e-12)
		}
	}
	gap := func(x []float64) float64 {
		g := 0.0
		for k := range x {
			g = math.Max(g, math.Abs(x[k]-em[k][0]))
		}
		return g
	}
	for i := 0; i <= 12; i += 2 {
		t.Logf("iterate %d: largest distance to the scheme %.2e", i, gap(iter[i]))
	}
	if gap(iter[12]) > 1e-3 {
		t.Errorf("the 12th iterate is %.2e away from the scheme", gap(iter[12]))
	}
}

// The scheme in d = 2 with m = 2 for two uncoupled equations gives the
// scheme of each, and the scheme of Milstein with sigma = 0 is the scheme of
// Euler for the ordinary equation.
func TestDimensions(t *testing.T) {
	const n = 64
	h := 1.0 / n
	s := NewSource(8)
	w1, w2 := s.Increments(n, h), s.Increments(n, h)
	dB := make([][]float64, n)
	for k := range dB {
		dB[k] = []float64{w1[k], w2[k]}
	}
	b := func(x []float64) []float64 { return []float64{0.5 * x[0], -x[1]} }
	sig := func(x []float64) [][]float64 { return [][]float64{{0.3 * x[0], 0}, {0, 1}} }
	two := EulerMaruyama(b, sig, []float64{1, 2}, h, dB)
	x, y := 1.0, 2.0
	for k := 0; k < n; k++ {
		x, y = x+0.5*x*h+0.3*x*w1[k], y-y*h+w2[k]
	}
	near(t, "first component", two[n][0], x, 1e-12)
	near(t, "second component", two[n][1], y, 1e-12)
	zero := func(x []float64) []float64 { return []float64{0} }
	ode := Milstein(func(x []float64) []float64 { return []float64{-x[0]} }, zero, zero, []float64{1}, h, w1)
	near(t, "ordinary Euler", ode[n][0], math.Pow(1-h, n), 1e-12)
}
