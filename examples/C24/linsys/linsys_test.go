package linsys

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

// ex:ctrb-pendulum-determinant with l1 = 1 m, l2 = 0.5 m and g = 9.81.
func TestPendulumDeterminant(t *testing.T) {
	g := 9.81
	pend := func(l1, l2 float64) (Matrix, Matrix) {
		a := Matrix{{0, 1, 0, 0}, {g / l1, 0, 0, 0}, {0, 0, 0, 1}, {0, 0, g / l2, 0}}
		b := Matrix{{0}, {-1 / l1}, {0}, {-1 / l2}}
		return a, b
	}
	a, b := pend(1, 0.5)
	near(t, "det", Det(Ctrb(a, b)), 384.9444, 1e-9)
	l1, l2 := 1.0, 0.5
	near(t, "formula", g*g*(l1-l2)*(l1-l2)/math.Pow(l1*l2, 4), 384.9444, 1e-9)
	a, b = pend(1, 1)
	if r := Rank(Ctrb(a, b), 1e-9); r != 2 {
		t.Errorf("rank for equal rods = %d, want 2", r)
	}
	a, b = pend(2, 3)
	near(t, "det for 2 m and 3 m", Det(Ctrb(a, b)), 0.07425625, 1e-12)
}

// ex:ctrb-tanks with the inflow in the middle: rank 2.
func TestTanks(t *testing.T) {
	a := Matrix{{-1, 1, 0}, {1, -2, 1}, {0, 1, -1}}
	if r := Rank(Ctrb(a, Matrix{{0}, {1}, {0}}), 1e-9); r != 2 {
		t.Errorf("rank = %d, want 2", r)
	}
	if r := Rank(Ctrb(a, Matrix{{1}, {0}, {0}}), 1e-9); r != 3 {
		t.Errorf("rank with the inflow at the end = %d, want 3", r)
	}
}

// ex:ctrb-double-integrator and sec:ctrb-cost: W_T and its inverse.
func TestDoubleIntegrator(t *testing.T) {
	a := Matrix{{0, 1}, {0, 0}}
	b := Matrix{{0}, {1}}
	for _, T := range []float64{0.5, 1, 2} {
		w := Gramian(a, b, T, 200)
		near(t, "W11", w[0][0], T*T*T/3, 1e-12)
		near(t, "W12", w[0][1], T*T/2, 1e-12)
		near(t, "W22", w[1][1], T, 1e-12)
		near(t, "move", Energy(a, b, T, []float64{0, 0}, []float64{1, 0}, 200), 12/(T*T*T), 1e-9)
		near(t, "speed", Energy(a, b, T, []float64{0, 0}, []float64{0, 1}, 200), 4/T, 1e-9)
	}
	for _, T := range []float64{0.01, 0.1, 1} {
		lam := MinEigenvalue(Gramian(a, b, T, 200))
		if lam < T*T*T/16 || lam > T*T*T/12 {
			t.Errorf("lambda_min(W_%g) = %g is outside [T^3/16, T^3/12]", T, lam)
		}
	}
}

// exr:ctrb-triple-integrator: lambda_min(W_T) / T^5 tends to 1/720.
func TestShortTimeExponent(t *testing.T) {
	a := Matrix{{0, 1, 0}, {0, 0, 1}, {0, 0, 0}}
	b := Matrix{{0}, {0}, {1}}
	for _, c := range []struct{ T, want, tol float64 }{{1, 0.0011015, 1e-6}, {0.1, 0.00138542, 1e-7}, {0.01, 0.00138885, 1e-7}} {
		w := Gramian(a, b, c.T, 200)
		near(t, "det W_T", Det(w), math.Pow(c.T, 9)/8640, 1e-6*math.Pow(c.T, 9)/8640)
		near(t, "lambda_min / T^5", MinEigenvalue(w)/math.Pow(c.T, 5), c.want, c.tol)
	}
	l1 := MinEigenvalue(Gramian(a, b, 0.02, 200))
	l2 := MinEigenvalue(Gramian(a, b, 0.01, 200))
	near(t, "exponent", math.Log2(l1/l2), 5, 0.01)
}

// ex:ctrb-satellite: the tangential thruster.
func TestSatellite(t *testing.T) {
	a := Matrix{{0, 1, 0, 0}, {3, 0, 0, 2}, {0, 0, 0, 1}, {0, -2, 0, 0}}
	b := Matrix{{0}, {0}, {0}, {1}}
	c := Ctrb(a, b)
	want := []float64{0, -2, -4, 0}
	for i := range want {
		near(t, "A^3 b", c[i][3], want[i], 0)
	}
	near(t, "det", Det(c), -12, 1e-12)
	if r := Rank(Ctrb(a, Matrix{{0}, {1}, {0}, {0}}), 1e-9); r != 3 {
		t.Errorf("rank with the radial thruster = %d, want 3", r)
	}
	x0, x1 := []float64{0, 0, 0, 0}, []float64{0, 0, 1, 0}
	near(t, "energy at T = 1", Energy(a, b, 1, x0, x1, 2000), 10953.49, 0.05)
	near(t, "energy at T = 2", Energy(a, b, 2, x0, x1, 2000), 80.021, 1e-3)
	near(t, "energy at T = 6", Energy(a, b, 6, x0, x1, 2000), 0.019600, 1e-6)
	r := Energy(a, b, 0.125, x0, x1, 2000) / Energy(a, b, 0.25, x0, x1, 2000)
	near(t, "factor", r, 128.1, 0.05)
}

// chk:ctrb-cost, question 3: W_infinity for diag(-1, -2) and b = (1, 1).
func TestInfiniteGramian(t *testing.T) {
	a := Matrix{{-1, 0}, {0, -2}}
	b := Matrix{{1}, {1}}
	w := Gramian(a, b, 40, 40000)
	near(t, "W11", w[0][0], 0.5, 1e-9)
	near(t, "W12", w[0][1], 1.0/3, 1e-9)
	near(t, "W22", w[1][1], 0.25, 1e-9)
	near(t, "det", Det(w), 1.0/72, 1e-9)
}
