package elliptic

import (
	"math"
	"math/cmplx"
	"testing"
)

// simpson integrates f over [a, b] with n (even) steps.
func simpson(f func(float64) float64, a, b float64, n int) float64 {
	h := (b - a) / float64(n)
	s := f(a) + f(b)
	for i := 1; i < n; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * f(a+float64(i)*h)
	}
	return s * h / 3
}

func TestDifferentialEquation(t *testing.T) {
	for _, L := range []Lattice{{1, 1i}, {1, complex(0.3, 1.1)}, {2, complex(-0.5, 0.7)}} {
		g2, g3 := L.Invariants(400)
		for _, z := range []complex128{complex(0.21, 0.13), complex(-0.3, 0.05), complex(0.1, -0.35)} {
			p, dp, ep, ed, err := L.Wp(z, 400)
			if err != nil {
				t.Fatal(err)
			}
			r := dp*dp - (4*p*p*p - g2*p - g3)
			scale := cmplx.Abs(dp*dp) + 1
			t.Logf("L %v z %v: residual %.2e, bounds %.1e %.1e", L, z, cmplx.Abs(r), ep, ed)
			if cmplx.Abs(r) > 1e-4*scale {
				t.Errorf("L %v z %v: residual %g", L, z, cmplx.Abs(r))
			}
		}
	}
}

func TestErrorBound(t *testing.T) {
	L := Lattice{1, complex(0.3, 1.1)}
	z := complex(0.2, 0.1)
	p0, d0, _, _, _ := L.Wp(z, 800)
	for _, n := range []int{25, 50, 100} {
		p, dp, ep, ed, err := L.Wp(z, n)
		if err != nil {
			t.Fatal(err)
		}
		if cmplx.Abs(p-p0) > ep || cmplx.Abs(dp-d0) > ed {
			t.Errorf("n %d: errors %g %g exceed bounds %g %g", n, cmplx.Abs(p-p0), cmplx.Abs(dp-d0), ep, ed)
		}
		t.Logf("n %d: errors %.2e %.2e, bounds %.2e %.2e", n, cmplx.Abs(p-p0), cmplx.Abs(dp-d0), ep, ed)
	}
}

func TestHalfPeriod(t *testing.T) {
	for _, b := range []float64{1, 1.7} {
		L := Lattice{1, complex(0, b)}
		e := func(z complex128) float64 {
			p, _, _, _, err := L.Wp(z, 400)
			if err != nil {
				t.Fatal(err)
			}
			return real(p)
		}
		e1, e2, e3 := e(0.5), e(complex(0.5, b/2)), e(complex(0, b/2))
		w := RealHalfPeriod(e1, e2, e3)
		t.Logf("b %g: e %.6f %.6f %.6f, half period %.8f", b, e1, e2, e3, w)
		if math.Abs(w-0.5) > 1e-5 {
			t.Errorf("b %g: half period %g, want 0.5", b, w)
		}
	}
}

func TestAGM(t *testing.T) {
	m, steps := AGM(1, math.Sqrt2)
	if math.Abs(m-1.1981402347355922) > 1e-15 || steps > 6 {
		t.Errorf("AGM(1, sqrt 2) = %.16f in %d steps", m, steps)
	}
	for _, k := range []float64{0, 0.5, math.Sqrt2 / 2, 0.99} {
		f := func(u float64) float64 { s := math.Sin(u); return 1 / math.Sqrt(1-k*k*s*s) }
		want := simpson(f, 0, math.Pi/2, 20000)
		if math.Abs(K(k)-want) > 1e-9 {
			t.Errorf("K(%g) = %.12f, Simpson %.12f", k, K(k), want)
		}
	}
}
