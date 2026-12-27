package representation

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

// The seeds of the worked examples of Chapter 8 and of its figures.
const (
	cubeSeed    = 2028 // ex:mrep-cube, fig:mrep-cube and fig:mrep-malliavin
	martSeed    = 81   // fig:mrep-martingale and fig:mrep-digital
	innerSeed   = 82   // the inner simulation of ex:mrep-cube-clark-ocone and fig:mrep-malliavin
	computeSeed = 83   // exr:mrep-compute
	maxSeed     = 84   // the check of exr:mrep-maximum
	momentSeed  = 85   // the second moment of the integrand of B_1^3
)

func TestCube(t *testing.T) {
	const n = 1000
	b := NewSource(cubeSeed).Path(n, 1)
	sums := LeftSums(Cube, b, 1)
	lo, hi := math.Inf(1), math.Inf(-1)
	for k := 0; k <= n; k++ {
		v := Cube(float64(k)/n, b[k])
		lo, hi = math.Min(lo, v), math.Max(hi, v)
	}
	b1 := b[n]
	t.Logf("B_1 = %.4f, B_1^3 = %.4f, left sum = %.4f, integrand from %.4f to %.4f, ends at %.4f",
		b1, b1*b1*b1, sums[n], lo, hi, Cube(1, b1))
	near(t, "the left sum of 3(B^2 + 1 - s) dB", sums[n], b1*b1*b1, 0.1)
	near(t, "E[B_1^3 | F_1]", CubeMartingale(1, b1), b1*b1*b1, 1e-12)
	near(t, "E[B_1^3 | F_0]", CubeMartingale(0, 0), 0, 1e-12)
}

func TestCubeRefine(t *testing.T) {
	// One fine path, read on grids of 250, 1000 and 16000 steps.
	const fine = 16000
	b := NewSource(cubeSeed+1).Path(fine, 1)
	want := b[fine] * b[fine] * b[fine]
	var errs []float64
	for _, n := range []int{250, 1000, 16000} {
		c := make([]float64, n+1)
		for k := range c {
			c[k] = b[k*(fine/n)]
		}
		e := LeftSums(Cube, c, 1)[n] - want
		errs = append(errs, e)
		t.Logf("%5d steps: left sum minus B_1^3 = %.5f", n, e)
	}
	if math.Abs(errs[2]) > 0.05 {
		t.Errorf("the left sum on the finest grid is off by %.4f", errs[2])
	}
}

func TestCubeMoment(t *testing.T) {
	// E int_0^1 9 (B_s^2 + 1 - s)^2 ds = 9 (2/3 + 1) = 15 = E B_1^6.
	const paths, n = 20000, 200
	s := NewSource(momentSeed)
	var sum, sq float64
	for i := 0; i < paths; i++ {
		b := s.Path(n, 1)
		var v float64
		for k := 0; k < n; k++ {
			h := Cube((float64(k)+0.5)/n, 0.5*(b[k]+b[k+1]))
			v += h * h / n
		}
		sum += v
		sq += v * v
	}
	m := sum / paths
	se := math.Sqrt((sq/paths - m*m) / paths)
	t.Logf("E int H^2 ds = %.3f (se %.3f), want 15", m, se)
	near(t, "E int H^2", m, 15, 4*se+0.1)
}

func TestExp(t *testing.T) {
	const n = 1000
	b := NewSource(cubeSeed).Path(n, 1)
	sums := LeftSums(Exp, b, 1)
	want := math.Exp(b[n]) - math.Exp(0.5)
	t.Logf("exp(B_1) = %.4f, exp(1/2) = %.4f, left sum = %.4f", math.Exp(b[n]), math.Exp(0.5), sums[n])
	near(t, "the left sum of exp(B + (1 - s)/2) dB", sums[n], want, 0.05)
}

func TestHermite(t *testing.T) {
	c3 := HermiteCoefficients(3)
	c4 := HermiteCoefficients(4)
	for j, w := range []float64{0, -3, 0, 1} {
		near(t, "coefficient of He_3", c3[j], w, 0)
	}
	for j, w := range []float64{3, 0, -6, 0, 1} {
		near(t, "coefficient of He_4", c4[j], w, 0)
	}
	for _, x := range []float64{-2.5, -0.3, 0, 1.7} {
		for n := 0; n <= 8; n++ {
			c := HermiteCoefficients(n)
			var p float64
			for j := len(c) - 1; j >= 0; j-- {
				p = p*x + c[j]
			}
			near(t, "He_n by the recurrence and by the coefficients", Hermite(n, x), p, 1e-9*(1+math.Abs(p)))
		}
	}
	// E He_n(Z) He_m(Z) = n! if n = m and 0 otherwise, by the midpoint rule on [-12, 12].
	const steps = 24000
	h := 24.0 / steps
	for n := 0; n <= 5; n++ {
		for m := 0; m <= 5; m++ {
			var s float64
			for k := 0; k < steps; k++ {
				x := -12 + (float64(k)+0.5)*h
				s += Hermite(n, x) * Hermite(m, x) * Density(x) * h
			}
			want := 0.0
			if n == m {
				want = Factorial(n)
			}
			near(t, "E He_n He_m", s, want, 1e-8)
		}
	}
	t.Logf("He_3 = %v, He_4 = %v, He_3(1.5) = %.4f", c3, c4, Hermite(3, 1.5))
}

func TestChaosVariances(t *testing.T) {
	for _, n := range []int{0, 1, 2, 3, 4, 5, 6, 8, 12, 20} {
		t.Logf("n = %2d: 1/n! = %.6f, sum to n = %.10f, tail = %.6e, error = %.6f", n, 1/Factorial(n), PartialE(n), Tail(n), math.Sqrt(Tail(n)))
	}
	near(t, "sum 1/k! to 20", PartialE(20), math.E, 1e-15)
	for _, n := range []int{0, 2, 4, 8} {
		near(t, "partial sum plus tail", PartialE(n)+Tail(n), math.E, 1e-15)
	}
	near(t, "the variance of exp(B_1 - 1/2)", math.E-1, PartialE(20)-1, 1e-14)
	for _, x := range []float64{-1.2, 0.4, 2} {
		near(t, "ChaosCut at order 30", ChaosCut(30, x), math.Exp(x-0.5), 1e-10)
		var s float64
		for k := 0; k <= 5; k++ {
			s += Hermite(k, x) / Factorial(k)
		}
		near(t, "ChaosCut at order 5", ChaosCut(5, x), s, 1e-12)
	}
}

func TestCutError(t *testing.T) {
	const m = 1000000
	s := NewSource(computeSeed)
	for _, n := range []int{2, 4, 8} {
		got, se := CutError(n, m, s)
		want := math.Sqrt(Tail(n))
		// The standard error of the root, from that of the mean square.
		ser := se / (2 * want)
		// The mean square by the midpoint rule on [-16, 16], and the part of it from |x| > 3.
		const steps = 64000
		h := 32.0 / steps
		var all, far float64
		for k := 0; k < steps; k++ {
			x := -16 + (float64(k)+0.5)*h
			d := math.Exp(x-0.5) - ChaosCut(n, x)
			v := d * d * Density(x) * h
			all += v
			if math.Abs(x) > 3 {
				far += v
			}
		}
		t.Logf("n = %d: simulated %.6f (se %.6f), exact %.6f, by quadrature %.6f, share of |x| > 3: %.3f",
			n, got, ser, want, math.Sqrt(all), far/all)
		near(t, "the mean square by quadrature", all, Tail(n), 1e-9)
		if n < 8 {
			near(t, "the error of the cut expansion", got, want, 4*ser)
		} else {
			// The error of order 8 lives in the far tail, so the simulation sees it badly.
			near(t, "the error of the cut expansion", got, want, 0.35*want)
		}
	}
}

func TestConditional(t *testing.T) {
	src := NewSource(innerSeed)
	g := func(x float64) float64 { return 3 * x * x } // D_t B_1^3 = 3 B_1^2
	for _, c := range [][2]float64{{0, 0}, {0.5, 0.3}, {0.9, -1.1}} {
		m, se := Conditional(g, c[0], c[1], 20000, src)
		t.Logf("t = %.1f, b = %.1f: simulated %.4f (se %.4f), closed form %.4f", c[0], c[1], m, se, Cube(c[0], c[1]))
		near(t, "E[3 B_1^2 | B_t = b]", m, Cube(c[0], c[1]), 4*se)
	}
}

func TestDigital(t *testing.T) {
	// E phi(B_t/sqrt(1-t))^2/(1-t) = 1/(2 pi sqrt(1 - t^2)), whose integral over [0, 1) is 1/4.
	src := NewSource(martSeed + 100)
	for _, tt := range []float64{0.3, 0.8} {
		const n = 200000
		var s1, s2 float64
		for k := 0; k < n; k += 2 {
			z, y := src.Normals()
			for _, x := range [2]float64{z, y} {
				v := Digital(tt, math.Sqrt(tt)*x)
				s1 += v * v
				s2 += v * v * v * v
			}
		}
		m := s1 / n
		se := math.Sqrt((s2/n - m*m) / n)
		want := 1 / (2 * math.Pi * math.Sqrt(1-tt*tt))
		t.Logf("t = %.1f: E H_t^2 = %.5f (se %.5f), formula %.5f", tt, m, se, want)
		near(t, "E H_t^2", m, want, 4*se)
	}
	// int_0^1 dt / (2 pi sqrt(1 - t^2)) with t = sin u.
	const k = 100000
	var s float64
	for i := 0; i < k; i++ {
		u := (float64(i) + 0.5) * math.Pi / 2 / k
		tt := math.Sin(u)
		s += math.Cos(u) / (2 * math.Pi * math.Sqrt(1-tt*tt)) * math.Pi / 2 / k
	}
	near(t, "E int H^2", s, 0.25, 1e-9)
	near(t, "the martingale at time 0", DigitalMartingale(0, 0), 0.5, 1e-15)
	for _, x := range []float64{0, 0.1, 0.3} {
		t.Logf("x = %.1f: integrand at t = 0.9, 0.99, 0.999: %.4f %.4f %.4f", x, Digital(0.9, x), Digital(0.99, x), Digital(0.999, x))
	}
}

func TestMaximum(t *testing.T) {
	// max B on the grid minus the left sum of 2(1 - Phi((S - B)/sqrt(1 - t))) dB is
	// close to E max B = sqrt(2/pi) on every path.
	const paths, n = 400, 4000
	src := NewSource(maxSeed)
	var s1, s2 float64
	for i := 0; i < paths; i++ {
		b := src.Path(n, 1)
		var top, sum float64
		for k := 0; k < n; k++ {
			top = math.Max(top, b[k])
			sum += MaxIntegrand(float64(k)/n, top, b[k]) * (b[k+1] - b[k])
		}
		top = math.Max(top, b[n])
		v := top - sum
		s1 += v
		s2 += v * v
	}
	m := s1 / paths
	sd := math.Sqrt(s2/paths - m*m)
	t.Logf("max minus the integral: mean %.4f, standard deviation %.4f, sqrt(2/pi) = %.4f", m, sd, math.Sqrt(2/math.Pi))
	near(t, "the constant of the maximum", m, math.Sqrt(2/math.Pi), 0.03)
	if sd > 0.1 {
		t.Errorf("the constant varies by %.4f between paths", sd)
	}
}
