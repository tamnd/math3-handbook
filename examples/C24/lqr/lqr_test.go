package lqr

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C24/linsys"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func m1(x float64) linsys.Matrix { return linsys.Matrix{{x}} }

func doubleIntegrator(rho float64) (a, b, q, r linsys.Matrix) {
	a = linsys.Matrix{{0, 1}, {0, 0}}
	b = linsys.Matrix{{0}, {1}}
	q = linsys.Matrix{{1, 0}, {0, 0}}
	r = m1(rho)
	return
}

// broom returns the cart of eq:stbz-cart with Q = diag(1, qz, 1, qz).
func broom(rho, qz float64) (a, b, q, r linsys.Matrix) {
	a = linsys.Matrix{{0, 1, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 1}, {0, 0, 9.81, 0}}
	b = linsys.Matrix{{0}, {1}, {0}, {-1}}
	q = linsys.Matrix{{1, 0, 0, 0}, {0, qz, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, qz}}
	r = m1(rho)
	return
}

func TestDoubleIntegrator(t *testing.T) {
	for _, rho := range []float64{1, 0.01, 100} {
		a, b, q, r := doubleIntegrator(rho)
		x := StableSolution(a, b, q, r, 60)
		near(t, "p11", x[0][0], math.Sqrt2*math.Pow(rho, 0.25), 1e-9)
		near(t, "p12", x[0][1], math.Sqrt(rho), 1e-9)
		near(t, "p22", x[1][1], math.Sqrt2*math.Pow(rho, 0.75), 1e-9)
		k := Gain(b, r, x)
		t.Logf("rho=%g K=%.6f", rho, k)
	}
	a, b, q, r := doubleIntegrator(1)
	path := RiccatiPath(a, b, q, r, linsys.New(2, 2), 10, 2000)
	p := path[len(path)-1]
	near(t, "P_10(0) p11", p[0][0], math.Sqrt2, 1e-5)
	for _, tau := range []float64{1, 2, 3, 4, 5} {
		pt := path[int(tau*200)]
		t.Logf("tau=%g P=%.6f", tau, pt)
	}
}

// TestBroom checks that the stable subspace, Kleinman's iteration and a long
// horizon give the same solution, and prints the gains of ex:lqrg-broom.
func TestBroom(t *testing.T) {
	for _, c := range []struct{ rho, qz float64 }{{1, 0}, {0.01, 0}, {0.1, 0}, {1, 1}} {
		a, b, q, r := broom(c.rho, c.qz)
		x := StableSolution(a, b, q, r, 80)
		if n := Norm(Ric(a, b, q, r, x)); n > 1e-8 {
			t.Errorf("residual %g", n)
		}
		k := Gain(b, r, x)
		f := linsys.Matrix{}
		for i := range a {
			row := make([]float64, 4)
			for j := range row {
				row[j] = a[i][j] + b[i][0]*k[0][j]
			}
			f = append(f, row)
		}
		roots := Roots(CharPoly(f))
		t.Logf("rho=%g qz=%g K=%.6f roots=%.4f", c.rho, c.qz, k[0], roots)
		for _, z := range roots {
			if real(z) >= 0 {
				t.Errorf("unstable root %v", z)
			}
		}
		// Kleinman from the Chapter 4 gains for the roots -1, -1, -2, -2.
		k1 := 4 / 9.81
		k2 := 12 / 9.81
		k0 := linsys.Matrix{{k1, k2, 13 + k1 + 9.81, 6 + k2}}
		f0 := linsys.Matrix{}
		for i := range a {
			row := make([]float64, 4)
			for j := range row {
				row[j] = a[i][j] + b[i][0]*k0[0][j]
			}
			f0 = append(f0, row)
		}
		cp := CharPoly(f0)
		for i, w := range []float64{6, 13, 12, 4} {
			near(t, "Chapter 4 polynomial", cp[i], w, 1e-9)
		}
		ps := Kleinman(a, b, q, r, k0, 30)
		near(t, "Kleinman vs subspace", Norm(lin(1, ps[len(ps)-1], -1, x)), 0, 1e-8)
		if c.qz == 0 && c.rho == 1 {
			for i, p := range ps[:8] {
				t.Logf("kleinman i=%d err=%.3e", i, Norm(lin(1, p, -1, x)))
			}
		}
		path := RiccatiPath(a, b, q, r, linsys.New(4, 4), 40, 8000)
		near(t, "horizon vs subspace", Norm(lin(1, path[len(path)-1], -1, x)), 0, 1e-8)
	}
}

func TestKleinmanScalar(t *testing.T) {
	ps := Kleinman(m1(1), m1(1), m1(3), m1(1), m1(-2), 5)
	for i, w := range []float64{3.5, 3.05, 3.000609756097561, 3.0000000929} {
		near(t, "p_i", ps[i][0][0], w, 1e-9)
	}
	for i, p := range ps {
		t.Logf("p_%d = %.12f", i, p[0][0])
	}
	ps = Kleinman(m1(1), m1(1), m1(0), m1(1), m1(-2), 3)
	for _, p := range ps {
		near(t, "q = 0", p[0][0], 2, 1e-12)
	}
}

func TestDiscreteScalar(t *testing.T) {
	a, b, q, r := m1(2), m1(1), m1(1), m1(1)
	p := m1(0)
	want := []float64{0, 1, 3, 4, 4.2, 55.0 / 13, 72.0 / 17}
	for i, w := range want {
		near(t, "F^k(0)", p[0][0], w, 1e-12)
		if i < len(want)-1 {
			p = RiccatiMap(a, b, q, r, p)
		}
	}
	for k := 0; k < 40; k++ {
		p = RiccatiMap(a, b, q, r, p)
	}
	near(t, "fixed point", p[0][0], 2+math.Sqrt(5), 1e-12)
	near(t, "gain", DiscreteGain(a, b, r, p)[0][0], -(1+math.Sqrt(5))/2, 1e-12)
}

func TestGradient(t *testing.T) {
	a, b, q, r, s0 := m1(2), m1(1), m1(1), m1(1), m1(1)
	for _, c := range []struct{ k, cost, grad float64 }{{-2.5, 29.0 / 3, -19.5556}, {-2, 5, -4}, {-1.2, 6.7778, 23.4568}} {
		pol := Evaluate(a, b, q, r, s0, m1(c.k))
		near(t, "C", pol.Cost, c.cost, 1e-4)
		near(t, "C'", pol.Grad[0][0], c.grad, 1e-4)
	}
	// Against a difference quotient in a 2 by 2 case.
	a2 := linsys.Matrix{{1, 0.5}, {0, 0.8}}
	b2 := linsys.Identity(2)
	q2 := linsys.Matrix{{2, 0.3}, {0.3, 1}}
	r2 := linsys.Matrix{{1, 0}, {0, 3}}
	s2 := linsys.Matrix{{1, 0.2}, {0.2, 0.5}}
	k := linsys.Matrix{{-0.9, -0.4}, {0.1, -0.5}}
	pol := Evaluate(a2, b2, q2, r2, s2, k)
	h := 1e-6
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			kp := lin(1, k, 0, k)
			km := lin(1, k, 0, k)
			kp[i][j] += h
			km[i][j] -= h
			d := (Evaluate(a2, b2, q2, r2, s2, kp).Cost - Evaluate(a2, b2, q2, r2, s2, km).Cost) / (2 * h)
			near(t, "gradient entry", pol.Grad[i][j], d, 1e-5)
		}
	}
}

func TestDescentScalar(t *testing.T) {
	a, b, q, r, s0 := m1(2), m1(1), m1(1), m1(1), m1(1)
	costs := Descent(a, b, q, r, s0, m1(-2.5), 0.05, 11)
	cstar := Trace(Stein(m1(2+DiscreteGain(a, b, r, m1(2+math.Sqrt(5)))[0][0]), m1(1+math.Pow((1+math.Sqrt(5))/2, 2))))
	near(t, "C*", cstar, 2+math.Sqrt(5), 1e-12)
	for j, c := range costs {
		t.Logf("j=%d C-C*=%.4g", j, c-cstar)
	}
	if costs[11]-cstar > 2e-10 {
		t.Errorf("slow descent")
	}
}

func TestNonconvex(t *testing.T) {
	a := linsys.New(2, 2)
	i2 := linsys.Identity(2)
	for _, s := range []float64{2, 3} {
		k := linsys.Matrix{{0, s}, {0, 0}}
		near(t, "cost", Evaluate(a, i2, i2, i2, i2, k).Cost, 2*(1+s*s), 1e-12)
	}
	k := linsys.Matrix{{0, 0.5}, {0.8, 0}}
	near(t, "section", Evaluate(a, i2, i2, i2, i2, k).Cost, 2*(1.25)*(1.64)/(1-0.16), 1e-12)
}
