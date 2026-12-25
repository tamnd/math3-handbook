package rigidbody

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g within %g", what, got, want, tol)
	}
}

var body = Vec{1, 2, 3}

// The rate of growth near the middle axis, from two states of a computed motion.
func TestGrowthRate(t *testing.T) {
	near(t, "rate", GrowthRate(body, 1), 0.57735, 5e-6)
	near(t, "one turn", math.Exp(2*math.Pi*GrowthRate(body, 1)), 38, 0.5)
	// The growing direction: I3 w3 has the size of sqrt(I1 I3) w1, and the opposite sign.
	w := Vec{1e-8, 1, -1e-8 / math.Sqrt(3)}
	for i := 0; i < 10000; i++ {
		w = EulerStep(body, w, 1e-3)
	}
	near(t, "measured rate", math.Log(w[0]/1e-8)/10, 0.57735, 1e-5)
	for axis := 0; axis < 3; axis += 2 {
		w := Vec{1e-3 / math.Sqrt2, 1e-3 / math.Sqrt2, 1e-3 / math.Sqrt2}
		w[axis] = 1
		worst := 0.0
		for i := 0; i < 100000; i++ {
			w = EulerStep(body, w, 1e-3)
			d := w
			d[axis] -= 1
			worst = math.Max(worst, math.Sqrt(Dot(d, d)))
		}
		t.Logf("axis %d: largest error %.4g", axis+1, worst)
		if worst > 2e-3 {
			t.Errorf("axis %d: error %g", axis+1, worst)
		}
	}
}

func TestDrift(t *testing.T) {
	for _, w := range []Vec{{1, 1, 1}, {0.001, 1, 0}, {1, 0.1, 0.1}} {
		dE, dM := Drift(body, w, 1e-3, 100000)
		t.Logf("start %v: drift of E %.2g, of |M|^2 %.2g", w, dE, dM)
		if dE > 1e-11 || dM > 1e-11 {
			t.Errorf("drift %g, %g", dE, dM)
		}
	}
	a, _ := Drift(body, Vec{1, 1, 1}, 0.1, 1000)
	b, _ := Drift(body, Vec{1, 1, 1}, 0.05, 2000)
	t.Logf("drift of E over time 100: h=0.1 %.3g, h=0.05 %.3g, ratio %.2f", a, b, a/b)
	near(t, "drift, h = 0.1", a, 3.3e-5, 5e-7)
	near(t, "drift, h = 0.05", b, 1.0e-6, 5e-8)
}

func TestFlipTime(t *testing.T) {
	for _, c := range []struct{ eps, want float64 }{{1e-3, 28.73}, {1e-2, 20.75}, {1e-1, 12.76}} {
		w := Vec{c.eps, 1, 0}
		m := Momentum(body, w)
		f := FlipTime(body, 2*Energy(body, w), Dot(m, m))
		ts := FlipTimes(body, w, 1e-3, 3)
		t.Logf("eps %g: formula %.6f, computed %.6f %.6f %.6f, log %.6f", c.eps, f, ts[0], ts[1], ts[2],
			2*math.Sqrt(3)*math.Log(4/c.eps))
		near(t, "formula", f, c.want, 0.005)
		if c.eps == 1e-3 {
			near(t, "formula, all digits", f, 28.731424, 5e-7)
		}
		for i, x := range ts {
			near(t, "computed", x, float64(i+1)*f, 1e-4)
		}
	}
	// Twice the angular velocity: half the time.
	near(t, "double speed", FlipTimes(body, Vec{2e-3, 2, 0}, 1e-3, 1)[0], 28.731424/2, 1e-4)
	// The separatrix: w2 = tanh(t/sqrt 3) never comes back.
	s := math.Sqrt(3)
	w := Vec{1, 0, 1 / s}
	for i := 1; i <= 5000; i++ {
		w = EulerStep(body, w, 1e-3)
	}
	near(t, "tanh", w[1], math.Tanh(5/math.Sqrt(3)), 1e-10)
}

func TestLieStep(t *testing.T) {
	w, r := Vec{1, 1, 1}, Identity
	for i := 0; i < 100000; i++ {
		w, r = LieStep(body, w, r, 0.01)
	}
	t.Logf("defect of R after 1e5 steps: %.2g", Defect(r))
	if Defect(r) > 1e-12 {
		t.Errorf("defect %g", Defect(r))
	}
	// The spatial momentum R M over time 100.
	drift := func(h float64) (dm, dr, dn float64) {
		w, r := Vec{1, 1, 1}, Identity
		v, s := w, r
		m0 := Momentum(body, w)
		for i := 0; i < int(math.Round(100/h)); i++ {
			w, r = LieStep(body, w, r, h)
			v, s = NaiveStep(body, v, s, h)
			dm = math.Max(dm, Norm(Add(r.Apply(Momentum(body, w)), -1, m0)))
			dr = math.Max(dr, Defect(r))
			dn = math.Max(dn, Defect(s))
		}
		return
	}
	a, da, na := drift(0.1)
	b, db, nb := drift(0.05)
	t.Logf("h=0.1: |RM-M0| %.4g, defect %.2g, naive defect %.4g", a, da, na)
	t.Logf("h=0.05: |RM-M0| %.4g, defect %.2g, naive defect %.4g; ratio %.3f", b, db, nb, a/b)
	near(t, "order 2", a/b, 4, 0.2)
	near(t, "naive defect", na, 4.4e-4, 5e-6)
	near(t, "momentum, h = 0.1", a, 8.6e-3, 5e-5)
	near(t, "momentum, h = 0.05", b, 2.1e-3, 5e-5)
	// A constant angular velocity: the step is exact.
	w, r = Vec{0, 0, 2}, Identity
	for i := 0; i < 7; i++ {
		w, r = LieStep(body, w, r, 0.5)
	}
	near(t, "exact", r[0][0], math.Cos(7), 1e-14)
	if d := Defect(Exp(Vec{})); d != 0 {
		t.Errorf("Exp(0): %g", d)
	}
}

func TestQuatStep(t *testing.T) {
	w, r := Vec{1, 1, 1}, Identity
	v, q := w, Quat{1}
	for i := 0; i < 1000; i++ {
		w, r = LieStep(body, w, r, 0.01)
		v, q = QuatStep(body, v, q, 0.01)
	}
	s := q.Rotation()
	for i := range s {
		for j := range s[i] {
			near(t, "entry", s[i][j], r[i][j], 1e-12)
		}
	}
}

// The free symmetric body: the body turns by R(m, |M| t/I1) R0 R(e3, -(I3-I1) w3 t/I1).
func TestSymmetric(t *testing.T) {
	I := Vec{2, 2, 3}
	w0 := Vec{0.6, 0, 1}
	w, r := w0, Identity
	h, n := 1e-3, 5000
	for i := 0; i < n; i++ {
		w, r = LieStep(I, w, r, h)
	}
	tm := h * float64(n)
	m := Momentum(I, w0)
	k := tm / I[0]
	want := Exp(Vec{k * m[0], k * m[1], k * m[2]}).Mul(Exp(Vec{0, 0, -(I[2] - I[0]) * w0[2] * k}))
	for i := range want {
		for j := range want[i] {
			near(t, "entry", r[i][j], want[i][j], 1e-6)
		}
	}
	a := (I[2] - I[0]) / I[0] * w0[2] * tm
	near(t, "w1", w[0], 0.6*math.Cos(a), 1e-10)
	near(t, "w2", w[1], 0.6*math.Sin(a), 1e-10)
}

// The top I1 = 1, I3 = 1/2, m g l = 1, M3 = 3 let go at 60 degrees.
func TestTop(t *testing.T) {
	top := Top{1, 0.5, 1, 1.5, 3}
	y := []float64{0, math.Pi / 3, 0, 0}
	lo, hi := top.Range(y, 1e-3, 20000)
	deg := 180 / math.Pi
	t.Logf("range %.4f to %.4f degrees", lo*deg, hi*deg)
	near(t, "low", lo*deg, 60, 1e-6)
	near(t, "high", hi*deg, 72.70, 0.005)
	near(t, "root", math.Cos(hi), (9-math.Sqrt(61))/4, 1e-6)
	// One nutation: the first return of theta to a least value.
	z := append([]float64{}, y...)
	z = RK4(top.Field, z, 1e-3)
	tm := 1e-3
	for k := 0; k < 2; {
		u := RK4(top.Field, z, 1e-3)
		if u[3]*z[3] <= 0 {
			k++
		}
		z, tm = u, tm+1e-3
	}
	t.Logf("nutation period %.4f, precession %.4f rad, mean rate %.4f, energy error %.2g", tm, z[0], z[0]/tm,
		top.Energy(z)-top.Energy(y))
	near(t, "nutation period", tm, 2.28, 0.005)
	near(t, "precession", z[0], 0.79, 0.005)
	near(t, "energy", top.Energy(z), top.Energy(y), 1e-10)
}

// The same motion from the equations in the body: Euler angles against Heavy.
func TestTopAgainstBody(t *testing.T) {
	top := Top{1, 0.5, 1, 1.5, 3}
	y := []float64{0, math.Pi / 3, 0, 0.2}
	// At psi = 0: w = (theta', phi' sin theta, phi' cos theta + psi').
	d := top.Field(y)
	s, c := math.Sincos(y[1])
	z := []float64{y[3], d[0] * s, d[0]*c + d[2], 0, s, c}
	f := Heavy(Vec{1, 1, 0.5}, Vec{0, 0, 1})
	for i := 0; i < 10000; i++ {
		y = RK4(top.Field, y, 1e-3)
		z = RK4(f, z, 1e-3)
	}
	near(t, "cos theta", math.Cos(y[1]), z[5], 1e-9)
	near(t, "g1", math.Sin(y[1])*math.Sin(y[2]), z[3], 1e-8)
}

// The sleeping top: threshold M3^2 = 4 I1 m g l = 4.
func TestSleepingTop(t *testing.T) {
	deg := 180 / math.Pi
	for _, m3 := range []float64{2.5, 2, 1.6} {
		// M3 = Mz, start at rest in theta at 0.01.
		top := Top{1, 0.5, 1, m3, m3}
		_, hi := top.Range([]float64{0, 0.01, 0, 0}, 1e-3, 40000)
		t.Logf("M3 = %g: largest angle %.4f degrees", m3, hi*deg)
		switch {
		case m3 >= 2:
			near(t, "stays", hi, 0.01, 1e-3)
		default:
			near(t, "falls", hi*deg, 73.74, 0.01)
		}
	}
	near(t, "cos of the bound", 2/(4/(1.6*1.6))-1, 0.28, 1e-12)
}

func TestKovalevskaya(t *testing.T) {
	I, mu := Vec{2, 2, 1}, 1.0
	run := func(I Vec) (k0, dk, de, dz float64) {
		f := Heavy(I, Vec{mu, 0, 0})
		y := []float64{0.5, 0.3, 1.2, 0.6, 0, 0.8}
		e := func(y []float64) float64 { return Energy(I, Vec{y[0], y[1], y[2]}) + mu*y[3] }
		z := func(y []float64) float64 {
			return Dot(Momentum(I, Vec{y[0], y[1], y[2]}), Vec{y[3], y[4], y[5]})
		}
		k0 = Kovalevskaya(mu, y)
		e0, z0 := e(y), z(y)
		for i := 0; i < 100000; i++ {
			y = RK4(f, y, 1e-3)
			dk = math.Max(dk, math.Abs(Kovalevskaya(mu, y)-k0))
			de = math.Max(de, math.Abs(e(y)-e0))
			dz = math.Max(dz, math.Abs(z(y)-z0))
		}
		return
	}
	k0, dk, de, dz := run(I)
	t.Logf("K = %.4f, changes over time 100: K %.2g, E %.2g, Mz %.2g", k0, dk, de, dz)
	near(t, "K", k0, 0.2836, 1e-12)
	if dk > 1e-9 || de > 1e-9 || dz > 1e-9 {
		t.Errorf("changes %g %g %g", dk, de, dz)
	}
	_, dk, _, _ = run(Vec{2, 2, 1.1})
	t.Logf("I3 = 1.1: change of K %.3g", dk)
	if dk < 0.1 {
		t.Errorf("K should change for I3 = 1.1: %g", dk)
	}
}
