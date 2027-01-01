package sir

import (
	"math"
	"testing"
)

// near reports whether got is within tol of want, relative to the size of want when it is above 1.
func near(got, want, tol float64) bool {
	return math.Abs(got-want) <= tol*math.Max(1, math.Abs(want))
}

func check(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !near(got, want, tol) {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

// The town of Section 4.1: 10 000 people, one infected, R0 = 2.
func TestTown(t *testing.T) {
	s0, i0 := 0.9999, 1e-4
	check(t, "infected in the end", 10000*(1-FinalSize(2, s0, i0)), 7968.46, 0.01)
	check(t, "ill at the peak", 10000*Peak(2, s0, i0), 1534.76, 0.01)
	s, i := Run(2.0/7, 1.0/7, s0, i0, 0.01, 40000)
	k, top := 0, 0.0
	for j, v := range i {
		if v > top {
			k, top = j, v
		}
	}
	check(t, "peak of the solution", 10000*top, 1534.76, 0.01)
	check(t, "day of the peak", float64(k)*0.01, 63.5, 0.05)
	check(t, "s at day 400", s[len(s)-1], FinalSize(2, s0, i0), 1e-9)
}

// The first integral s + i - ln(s)/R0 stays constant along the computed solution.
func TestFirstIntegral(t *testing.T) {
	for _, c := range [][3]float64{{0.3, 0.1, 0.99}, {2.0 / 7, 1.0 / 7, 0.9999}, {0.5, 0.4, 0.5}} {
		beta, gamma, s0 := c[0], c[1], c[2]
		i0 := 1 - s0
		s, i := Run(beta, gamma, s0, i0, 0.01, 30000)
		h0 := s0 + i0 - gamma/beta*math.Log(s0)
		for k := range s {
			check(t, "first integral", s[k]+i[k]-gamma/beta*math.Log(s[k]), h0, 1e-9)
		}
	}
}

// The limit 1 - z = exp(-R0 z), the bound R0 s_inf < 1, and the case R0 = 1.
func TestFinalSizes(t *testing.T) {
	for _, c := range [][2]float64{{1.5, 0.5828}, {2, 0.7968}, {2.5, 0.8926}, {3, 0.9405}} {
		check(t, "z", 1-FinalSize(c[0], 1, 0), c[1], 5e-5)
	}
	for _, r0 := range []float64{0.5, 1, 1.5, 2, 4, 10} {
		for _, s0 := range []float64{0.2, 0.5, 0.9, 0.999} {
			for _, i0 := range []float64{1e-6, 1e-3, 1e-1 * (1 - s0)} {
				x := FinalSize(r0, s0, i0)
				if !(x > 0 && x < s0 && r0*x < 1) {
					t.Errorf("R0 %g s0 %g i0 %g: s_inf %g", r0, s0, i0, x)
				}
				check(t, "final equation", math.Log(s0/x), r0*(s0+i0-x), 1e-9)
			}
		}
	}
	check(t, "R0 = 1, s0 = 1", FinalSize(1, 1, 0), 1, 1e-3)
	check(t, "R0 = 1.01", 1-FinalSize(1.01, 1, 0), 0.019736, 1e-5)
}

// Three kernels A with R0 = 2 and the same start give the same final size: an exponential law
// of the infectious time with the mean 1 (the SIR model), a fixed infectious time 1, and the
// kernel 8 x exp(-2 x) of a gamma law of shape 2 for the generation interval.
func TestThreeLaws(t *testing.T) {
	i0, s0 := 1e-3, 1-1e-3
	laws := map[string]func(float64) float64{
		"exponential": func(x float64) float64 { return 2 * math.Exp(-x) },
		"fixed":       fixed,
		"gamma":       func(x float64) float64 { return 8 * x * math.Exp(-2*x) },
	}
	want := FinalSize(2, s0, i0)
	for name, a := range laws {
		s := Kermack(a, func(x float64) float64 { return i0 * a(x) }, s0, 0.01, 8000)
		check(t, name, s[len(s)-1], want, 2e-3)
	}
}

// Section 4.4: one growth rate r = 0.1 and the mean 7 days give two numbers R0.
func TestGrowth(t *testing.T) {
	r := 0.1
	check(t, "exponential", 1+r*7, 1.7, 1e-12)
	check(t, "uniform on [6, 8]", math.Exp(7*r)*r/math.Sinh(r), 2.0104, 5e-5)
}

// Section 4.5: numbers like those of measles, R0 = 16, 1/gamma = 7 days, a life of 75 years.
func TestEndemic(t *testing.T) {
	mu, gamma := 1/(75*365.0), 1/7.0
	s, i, re, w := Endemic(16*(gamma+mu), gamma, mu)
	check(t, "S*", s, 1.0/16, 1e-12)
	check(t, "I*", i, 15*mu/(16*(gamma+mu)), 1e-12)
	check(t, "period in days", 2*math.Pi/w, 710.46, 0.01)
	check(t, "real part", re, -8*mu, 1e-15)
}

// Section 4.6: Ross's mosquito; the next-generation matrix gives the square root of his number.
func TestMosquito(t *testing.T) {
	m, a, b, p, pp := math.Log(3)/10, math.Log(2)/90, math.Log(8.0/7), 0.25, 1.0/3
	check(t, "threshold n*/N", a*m/(b*b*p*pp), 0.56943, 1e-5)
	for _, ratio := range []float64{0.5, 1, 2} {
		k := [][]float64{{0, b * pp / m}, {b * p * ratio / a, 0}}
		check(t, "rho squared", math.Pow(SpectralRadius(k), 2), b*b*p*pp*ratio/(a*m), 1e-9)
	}
}

// Section 4.7: an active and a careful half of a town.
func TestGroups(t *testing.T) {
	k := [][]float64{{2, 1}, {1, 0.5}}
	check(t, "R0", SpectralRadius(k), 2.5, 1e-12)
	z := FinalGroups(k)
	check(t, "active", z[0], 0.92349, 1e-5)
	check(t, "careful", z[1], 0.72340, 1e-5)
	for i := range 2 {
		check(t, "equation", z[i], 1-math.Exp(-k[i][0]*z[0]-k[i][1]*z[1]), 1e-12)
	}
	z1 := FinalGroups([][]float64{{0.6, 0.3}, {0.3, 0.2}})
	check(t, "rho < 1", z1[0]+z1[1], 0, 1e-6)
}

// Section 4.8: the gamma law, and the 46.3 percent of Britton, Ball and Trapman.
func TestHeterogeneity(t *testing.T) {
	for _, c := range [][3]float64{{0.5, 0.4571, 0.7247}, {1, 0.3675, 0.6}, {2, 0.2632, 0.4417}} {
		check(t, "threshold", GammaThreshold(2.5, c[0]), c[1], 5e-5)
		check(t, "final size", GammaFinal(2.5, c[0]), c[2], 5e-5)
	}
	a, pi := []float64{0.5, 1, 2}, []float64{0.25, 0.5, 0.25}
	for _, c := range [][2]float64{{2, 0.377}, {2.5, 0.463}, {3, 0.525}} {
		check(t, "h_D", ActivityHerd(c[0], a, pi), c[1], 5e-4)
	}
}

// fixed is the kernel of a fixed infectious time 1 with R0 = 2. At the jump it takes the
// mean of the two sides, so that the trapezoid rule of Kermack keeps its order.
func fixed(x float64) float64 {
	switch {
	case x < 1:
		return 2
	case x == 1:
		return 1
	}
	return 0
}
