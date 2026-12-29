package feynmankac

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

// The seeds of the worked examples and exercises of Chapter 12 and of its
// figures.
const (
	arcsineSeed = 121 // ex:fkac-arcsine-fraction
	fkSeed      = 122 // ex:fkac-quadratic and exr:fkac-compute; the first paths are fig:fkac-killing
	exitSeed    = 123 // ex:fkac-disk and fig:fkac-exit
	ouSeed      = 124 // ex:fkac-ou-density
	langSeed    = 125 // ex:fkac-double-well and fig:fkac-langevin
	revSeed     = 126 // fig:fkac-reversal and exr:fkac-reversal-score
	kacSeed     = 127 // fig:fkac-kac
)

func TestConstants(t *testing.T) {
	t.Logf("P(A_1 <= 0.1) = %.4f", ArcsineCDF(0.1))
	t.Logf("P(0.45 <= A_1 <= 0.55) = %.4f", ArcsineCDF(0.55)-ArcsineCDF(0.45))
	t.Logf("P(A_1 <= 0.01) = %.4f", ArcsineCDF(0.01))
	t.Logf("(cosh sqrt 2)^(-1/2) = %.4f, (cosh 1)^(-1/2) = %.4f", QuadraticExact(1), QuadraticExact(0.5))
	t.Logf("E_0 e^(-tau) on (-1, 1) = %.4f", ExitLaplace(1))
	m, v := OUExact(1, 1)
	t.Logf("Ornstein-Uhlenbeck from 1 at t = 1: mean %.4f, variance %.4f", m, v)
	for _, s := range []float64{0.1, 0.5, 3} {
		m, v := OUExact(1, s)
		t.Logf("  at t = %.1f: mean %.4f, variance %.4f", s, m, v)
	}
	t.Logf("E_0 tau in the unit disk = %.4f", BallExit(0, 1, 2))
	near(t, "ArcsineCDF(0.1)", ArcsineCDF(0.1), 0.2048, 5e-5)
	near(t, "QuadraticExact(1)", QuadraticExact(1), 0.6776, 5e-5)
	near(t, "ExitLaplace(1)", ExitLaplace(1), 0.4591, 5e-5)
	near(t, "OU mean", m, 0.3679, 5e-5)
	near(t, "OU variance", v, 0.4323, 5e-5)
}

func TestArcsineFraction(t *testing.T) {
	p, se := ArcsineFraction(arcsineSeed, 1<<14, 10000, 0.1)
	t.Logf("fraction of 10000 paths with A_1 <= 0.1: %.4f, standard error %.4f", p, se)
	near(t, "fraction", p, ArcsineCDF(0.1), 3*se)
}

func TestKacTransform(t *testing.T) {
	lambdas := []float64{0, 0.5, 1, 2, 4, 8}
	mean, se := KacSimulated(kacSeed, 1<<12, 4000, 1, lambdas)
	for i, l := range lambdas {
		t.Logf("lambda = %.1f: simulated %.4f (se %.4f), exact %.4f", l, mean[i], se[i], KacTransform(1, l))
		if l > 0 {
			near(t, "Kac transform", mean[i], KacTransform(1, l), 3*se[i])
		}
	}
}

func zero(float64) float64     { return 0 }
func one(float64) float64      { return 1 }
func square(x float64) float64 { return x * x }

func TestFeynmanKac(t *testing.T) {
	m, se := FeynmanKacMC(fkSeed, zero, one, square, one, 0, 1, 1000, 10000)
	t.Logf("E exp(-int B^2) by simulation: %.4f, standard error %.4f, exact %.4f", m, se, QuadraticExact(1))
	near(t, "simulation", m, QuadraticExact(1), 3*se)
}

func TestImplicit(t *testing.T) {
	xs, u := Implicit(square, one, 6, 1200, 2000, 1)
	j := len(xs) / 2
	t.Logf("implicit scheme: u(1, %.1f) = %.5f, exact %.5f, error %.1e", xs[j], u[j], QuadraticExact(1), u[j]-QuadraticExact(1))
	near(t, "scheme", u[j], QuadraticExact(1), 1e-3)
	_, u2 := Implicit(square, one, 6, 1200, 4000, 1)
	t.Logf("with 4000 time steps: u(1, 0) = %.5f, error %.1e", u2[j], u2[j]-QuadraticExact(1))
}

func TestDiskExit(t *testing.T) {
	for _, x := range []float64{0, 0.5} {
		m, se := MeanExit(exitSeed, x, 2.5e-5, 4000)
		t.Logf("from (%.1f, 0): mean exit time %.4f, standard error %.4f, exact %.4f", x, m, se, BallExit(x, 1, 2))
		near(t, "mean exit time", m, BallExit(x, 1, 2), 3*se)
	}
}

func TestOU(t *testing.T) {
	m, v, se := OUSimulate(ouSeed, 1, 1, 1000, 10000)
	em, ev := OUExact(1, 1)
	t.Logf("Ornstein-Uhlenbeck at t = 1: mean %.4f (se %.4f), variance %.4f, exact %.4f and %.4f", m, se, v, em, ev)
	near(t, "mean", m, em, 3*se)
	near(t, "variance", v, ev, 3*ev*math.Sqrt(2.0/10000))
}

func TestLangevin(t *testing.T) {
	path := Langevin(langSeed, DoubleWellGrad, 0, 0.005, 2000000)
	var s2, pos float64
	for _, x := range path[1:] {
		s2 += x * x
		if x > 0 {
			pos++
		}
	}
	n := float64(len(path) - 1)
	Z, m2 := GibbsMean(DoubleWell, square, -3, 3, 6000)
	t.Logf("double well: Z = %.4f, E x^2 = %.4f; the path: mean of x^2 %.4f, fraction above 0 %.4f", Z, m2, s2/n, pos/n)
	near(t, "mean of x^2", s2/n, m2, 0.03)
	near(t, "fraction above 0", pos/n, 0.5, 0.05)
}

func TestReverse(t *testing.T) {
	const particles = 2000
	_, end := Reverse(revSeed, 3, 0.01, 3000, particles)
	var a, a2, pos float64
	for _, y := range end {
		a += math.Abs(y)
		a2 += y * y
		if y > 0 {
			pos++
		}
	}
	a /= particles
	sd := math.Sqrt(a2/particles - a*a)
	p := pos / particles
	t.Logf("reversed equation: mean of |Y| %.4f, sd of |Y| %.4f, fraction above 0 %.4f; e^(-0.01) = %.4f, sqrt(1 - e^(-0.02)) = %.4f",
		a, sd, p, math.Exp(-0.01), math.Sqrt(1-math.Exp(-0.02)))
	near(t, "mean of |Y|", a, math.Exp(-0.01), 0.02)
	near(t, "fraction above 0", p, 0.5, 3*math.Sqrt(0.25/particles))
}
