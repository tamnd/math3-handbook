package tempered

import (
	"math"
	"math/cmplx"
	"testing"
)

const pi = math.Pi

// want fails unless x rounds to w at d decimals.
func want(t *testing.T, name string, x float64, d int, w float64) {
	t.Helper()
	p := math.Pow(10, float64(d))
	if r := math.Round(x*p) / p; math.Abs(r-w) > 1e-9/p {
		t.Errorf("%s = %.*f, want %.*f", name, d+4, x, d, w)
	}
}

func gauss(x float64) float64 { return math.Exp(-pi * x * x) }

// Section 8.1 and fig:tdis-opening: the integral of G_d phi for
// phi = e^{-pi x^2} is (1 + d)^(-1/2) = 0.7071, 0.8944, 0.9701 for
// d = 1, 1/4, 1/16, and G_d(0) = 1, 2, 4.
func TestGaussKernel(t *testing.T) {
	for i, d := range []float64{1, 0.25, 0.0625} {
		g := func(x float64) float64 { return math.Exp(-pi*x*x/d) / math.Sqrt(d) }
		want(t, "height", g(0), 12, []float64{1, 2, 4}[i])
		v := Simpson(func(x float64) float64 { return g(x) * gauss(x) }, -6, 6, 6000)
		if math.Abs(v-1/math.Sqrt(1+d)) > 1e-12 {
			t.Errorf("d = %g: %.15f", d, v)
		}
		want(t, "pairing", v, 4, []float64{0.7071, 0.8944, 0.9701}[i])
	}
}

// Section 8.2 and fig:tdis-not-tempered: the integral of e^x psi is 0.6389,
// and the pairing of e^x with e^{-k/2} psi(x - k) is e^{k/2} times that, with
// the values 1.7367, 4.7207, 12.8323, 34.8818 for k = 2, 4, 6, 8.
func TestNotTempered(t *testing.T) {
	want(t, "integral", Simpson(func(x float64) float64 { return math.Exp(x) * UnitBump(x) }, 0, 1, 4000), 4, 0.6389)
	for i, k := range []float64{2, 4, 6, 8} {
		v := Simpson(func(x float64) float64 {
			return math.Exp(x) * math.Exp(-k/2) * UnitBump(x-k)
		}, k, k+1, 4000)
		want(t, "pairing", v, 4, []float64{1.7367, 4.7207, 12.8323, 34.8818}[i])
	}
}

// Section 8.4 and alg:tdis-pairing: T = 1 + 2 cos 2 pi x has the transform
// delta_0 + delta_1 + delta_{-1}. For phi(x) = e^{-pi (x - 1/2)^2} both sides
// are 2 e^{-pi/4} + e^{-9 pi/4} = 0.912728.
func TestPairing(t *testing.T) {
	phi := func(x float64) complex128 { return complex(gauss(x-0.5), 0) }
	phihat := func(x float64) complex128 {
		return complex(gauss(x), 0) * cmplx.Exp(complex(0, -pi*x))
	}
	left := Pair(func(x float64) complex128 { return complex(1+2*math.Cos(2*pi*x), 0) }, nil, phihat, 6, 240)
	right := Pair(nil, []Delta{{0, 1}, {1, 1}, {-1, 1}}, phi, 0, 0)
	if cmplx.Abs(left-right) > 1e-14 {
		t.Errorf("%v and %v", left, right)
	}
	want(t, "value", real(right), 6, 0.912728)
	want(t, "closed form", 2*math.Exp(-pi/4)+math.Exp(-9*pi/4), 6, 0.912728)
}

// Section 8.4: the transform of x^2 is -delta”/(4 pi^2). For the Gaussian
// both sides are 1/(2 pi) = 0.159155.
func TestSquare(t *testing.T) {
	left := Simpson(func(x float64) float64 { return x * x * gauss(x) }, -8, 8, 8000)
	h := 1e-3
	second := (gauss(h) - 2*gauss(0) + gauss(-h)) / (h * h)
	if math.Abs(left+second/(4*pi*pi)) > 1e-6 {
		t.Errorf("%.9f and %.9f", left, -second/(4*pi*pi))
	}
	want(t, "x^2", left, 6, 0.159155)
	// exr:tdis-square: (x - 1)^2 with the Gaussian is 1 + 1/(2 pi).
	want(t, "(x-1)^2", Simpson(func(x float64) float64 { return (x - 1) * (x - 1) * gauss(x) }, -8, 8, 8000), 6, 1.159155)
}

// Section 8.4 and prop:tdis-principal-value, with phi = x e^{-pi x^2} and
// phi^ = -i xi e^{-pi xi^2}: sgn(phi^) = -i/pi, and (1/(pi i)) pv(phi) = -i/pi
// since pv(phi) = 1. Also pv(phi^) = -i, and -pi i sgn(phi) = -i.
func TestSign(t *testing.T) {
	phi := func(x float64) float64 { return x * gauss(x) }
	sgn := 2 * Simpson(phi, 0, 8, 8000)
	if math.Abs(sgn-1/pi) > 1e-12 {
		t.Errorf("sgn(phi) = %.15f", sgn)
	}
	if v := PV(phi, 8, 8000); math.Abs(v-1) > 1e-9 {
		t.Errorf("pv(phi) = %.12f", v)
	}
}

// Section 8.6 and alg:tdis-comb: the comb of Z paired with e^{-pi x^2} is
// 1.0864348 on both sides, equal to pi^{1/4}/Gamma(3/4), and for the lattice
// (1/2)Z both sides are 2.0000139.
func TestComb(t *testing.T) {
	for i, a := range []float64{1, 0.5} {
		l, r := CombPair(gauss, gauss, a, 20)
		if math.Abs(l-r) > 1e-14 {
			t.Errorf("a = %g: %.15f and %.15f", a, l, r)
		}
		want(t, "comb", l, 7, []float64{1.0864348, 2.0000139}[i])
	}
	want(t, "gamma", math.Pow(pi, 0.25)/math.Gamma(0.75), 7, 1.0864348)
}

// fig:tdis-delta: the partial sum of e^{2 pi i k x} over |k| <= n is 2n + 1 at
// the integers, and sin((2n+1) pi x)/sin(pi x) elsewhere.
func TestPartialSum(t *testing.T) {
	for _, n := range []int{2, 8} {
		for _, x := range []float64{0.1, 0.37, 1.2} {
			s := 1.0
			for k := 1; k <= n; k++ {
				s += 2 * math.Cos(2*pi*float64(k)*x)
			}
			if math.Abs(s-math.Sin(float64(2*n+1)*pi*x)/math.Sin(pi*x)) > 1e-12 {
				t.Errorf("n = %d, x = %g", n, x)
			}
		}
	}
}

// exr:tdis-delta-compute: the partial sums paired with the bump differ from
// 1 by 3.1e-3, 6.8e-4, 3.0e-5, 4.0e-7 for N = 4, 8, 16, 32.
func TestDeltaCompute(t *testing.T) {
	for i, n := range []int{4, 8, 16, 32} {
		s := 0.0
		for k := -n; k <= n; k++ {
			s += Simpson(func(x float64) float64 { return Bump(x) * math.Cos(2*pi*float64(k)*x) }, -1, 1, 4000)
		}
		e := math.Abs(s - 1)
		p := math.Pow(10, math.Floor(math.Log10(e))-1)
		if w := []float64{3.1e-3, 6.8e-4, 3.0e-5, 4.0e-7}[i]; math.Abs(math.Round(e/p)*p-w) > 1e-3*w {
			t.Errorf("N = %d: error %.3e, want %.1e", n, e, w)
		}
	}
}

// Section 8.7 and alg:tdis-sobolev: the H^1 norm of e^{-pi x^2} is
// (2^(-1/2) (1 + 1/(4 pi)))^(1/2) = 0.873714, and the bound of
// thm:tdis-sobolev-embedding is sqrt(pi) times that, 1.5486. For the box the
// values with a = 4 at s = 1 grow: 1.38 and 2.16 for n = 256 and 1024, and at
// s = 1/4 they are 1.03 and 1.05.
func TestSobolev(t *testing.T) {
	v := SobolevNorm(gauss, 1, 8, 256)
	want(t, "H^1", v, 6, 0.873714)
	want(t, "closed form", math.Sqrt((1+1/(4*pi))/math.Sqrt2), 6, 0.873714)
	want(t, "bound", math.Sqrt(pi)*v, 4, 1.5486)
	want(t, "L^2", SobolevNorm(gauss, 0, 8, 256), 6, 0.840896)
	box := func(x float64) float64 {
		switch y := math.Abs(x); {
		case y < 0.5:
			return 1
		case y == 0.5:
			return 0.5
		}
		return 0
	}
	for i, n := range []int{256, 1024} {
		want(t, "box, s = 1", SobolevNorm(box, 1, 4, n), 2, []float64{1.38, 2.16}[i])
		want(t, "box, s = 1/4", SobolevNorm(box, 0.25, 4, n), 2, []float64{1.03, 1.05}[i])
	}
}

// Section 8.8, fig:tdis-helmholtz and prop:tdis-helmholtz: e^{-r}/(4 pi r) has
// the integral 1 over R^3 and the transform 1/(1 + 4 pi^2 rho^2); its value at
// r = 1 is 0.0293, and 1/(4 pi) = 0.0796.
func TestHelmholtz(t *testing.T) {
	for _, rho := range []float64{0.05, 0.3, 1} {
		v := Simpson(func(r float64) float64 {
			return math.Sin(2*pi*rho*r) * math.Exp(-r) / (2 * pi * rho)
		}, 0, 40, 40000)
		if math.Abs(v-1/(1+4*pi*pi*rho*rho)) > 1e-9 {
			t.Errorf("rho = %g: %.12f", rho, v)
		}
	}
	want(t, "integral", Simpson(func(r float64) float64 { return r * math.Exp(-r) }, 0, 40, 40000), 9, 1)
	want(t, "E(1)", math.Exp(-1)/(4*pi), 4, 0.0293)
	want(t, "Newton", 1/(4*pi), 4, 0.0796)
}

// exr:tdis-chirp: e^{i pi x^2} has the transform e^{i pi/4} e^{-i pi xi^2}.
// With phi = e^{-pi x^2}, both sides are (1 - i)^(-1/2) = e^{i pi/8} 2^(-1/4).
func TestChirp(t *testing.T) {
	g := func(x float64) complex128 { return complex(gauss(x), 0) }
	left := Pair(func(x float64) complex128 { return cmplx.Exp(complex(0, pi*x*x)) }, nil, g, 6, 1200)
	right := cmplx.Exp(complex(0, pi/4)) * Pair(func(x float64) complex128 { return cmplx.Exp(complex(0, -pi*x*x)) }, nil, g, 6, 1200)
	exact := cmplx.Exp(complex(0, pi/8)) * complex(math.Pow(2, -0.25), 0)
	if cmplx.Abs(left-exact) > 1e-13 || cmplx.Abs(right-exact) > 1e-13 {
		t.Errorf("%v, %v, %v", left, right, exact)
	}
}
