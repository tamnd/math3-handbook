package zeta

import (
	"math"
	"math/cmplx"
	"testing"
)

// Γ(n) = (n - 1)! for n = 1, ..., 15, and Γ(1/2) = √π.
func TestGammaFactorial(t *testing.T) {
	f := 1.0
	for n := 1; n <= 15; n++ {
		got := Gamma(complex(float64(n), 0))
		if math.Abs(real(got)/f-1) > 1e-13 || math.Abs(imag(got)) > 1e-9 {
			t.Errorf("Gamma(%d) = %v, want %v", n, got, f)
		}
		f *= float64(n)
	}
	if got := Gamma(0.5); cmplx.Abs(got-complex(math.Sqrt(math.Pi), 0)) > 1e-14 {
		t.Errorf("Gamma(1/2) = %v", got)
	}
}

// The reflection branch: Γ(-1/2) = -2√π, and Γ(z)Γ(1 - z) sin(πz) = π.
func TestGammaReflection(t *testing.T) {
	if got := Gamma(-0.5); cmplx.Abs(got-complex(-2*math.Sqrt(math.Pi), 0)) > 1e-13 {
		t.Errorf("Gamma(-1/2) = %v", got)
	}
	for _, z := range []complex128{complex(0.3, 0.7), complex(-2.5, 1), complex(0.1, -3)} {
		p := Gamma(z) * Gamma(1-z) * cmplx.Sin(math.Pi*z)
		if cmplx.Abs(p-complex(math.Pi, 0)) > 1e-12 {
			t.Errorf("reflection at %v: %v", z, p)
		}
	}
}

// |Γ(1/2 + it)|^2 = π/cosh(πt), and Γ(z + 1) = zΓ(z) off the real line.
func TestGammaCritical(t *testing.T) {
	for _, s := range []float64{0.5, 1, 3, 7} {
		g := cmplx.Abs(Gamma(complex(0.5, s)))
		want := math.Pi / math.Cosh(math.Pi*s)
		if math.Abs(g*g/want-1) > 1e-12 {
			t.Errorf("t = %v: %v, want %v", s, g*g, want)
		}
	}
	z := complex(2.3, -1.7)
	if r := Gamma(z+1) / (z * Gamma(z)); cmplx.Abs(r-1) > 1e-13 {
		t.Errorf("recursion ratio %v", r)
	}
}

// ζ(2) = π²/6, ζ(4) = π⁴/90, ζ(0) = -1/2, ζ(-1) = -1/12, ζ(-2) = 0.
func TestZetaValues(t *testing.T) {
	cases := []struct {
		s, want float64
	}{
		{2, math.Pi * math.Pi / 6},
		{4, math.Pow(math.Pi, 4) / 90},
		{0, -0.5},
		{-1, -1.0 / 12},
		{-3, 1.0 / 120},
		{0.5, -1.4603545088095868},
	}
	for _, c := range cases {
		got := Zeta(complex(c.s, 0), 40)
		if cmplx.Abs(got-complex(c.want, 0)) > 1e-12 {
			t.Errorf("zeta(%v) = %v, want %v", c.s, got, c.want)
		}
	}
	if got := Zeta(-2, 40); cmplx.Abs(got) > 1e-14 {
		t.Errorf("zeta(-2) = %v", got)
	}
}

// Z is real valued: the imaginary part of e^{iθ}ζ(1/2 + it) vanishes.
func TestHardyZReal(t *testing.T) {
	for _, s := range []float64{3, 10, 20, 35} {
		g := Gamma(complex(0.25, s/2))
		phase := g / complex(cmplx.Abs(g), 0) * cmplx.Exp(complex(0, -s/2*math.Log(math.Pi)))
		v := phase * Zeta(complex(0.5, s), 60)
		if math.Abs(imag(v)) > 1e-10 {
			t.Errorf("t = %v: %v", s, v)
		}
	}
}

// The zeros of ζ on the critical line with 0 < t < 40.
func TestCriticalZeros(t *testing.T) {
	want := []float64{14.134725142, 21.022039639, 25.010857580, 30.424876126, 32.935061588, 37.586178159}
	got := CriticalZeros(1, 40, 0.1, 60)
	if len(got) != len(want) {
		t.Fatalf("got %v", got)
	}
	for i := range want {
		if math.Abs(got[i]-want[i]) > 1e-8 {
			t.Errorf("zero %d: %v, want %v", i, got[i], want[i])
		}
	}
}
