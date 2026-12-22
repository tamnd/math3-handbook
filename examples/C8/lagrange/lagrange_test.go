package lagrange

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12g, want %.12g within %g", what, got, want, tol)
	}
}

var start = State{2.5, 2, 0, 0}

func TestEnergyErrorOrder(t *testing.T) {
	e := []float64{EnergyError(start, 0.02, 500), EnergyError(start, 0.01, 1000), EnergyError(start, 0.005, 2000)}
	t.Log("energy errors", e, e[0]/e[1], e[1]/e[2])
	for i := 0; i < 2; i++ {
		if f := e[i] / e[i+1]; f < 12 || f > 20 {
			t.Errorf("halving the step divides the energy error by %g", f)
		}
	}
}

func TestSeparation(t *testing.T) {
	z := start
	z[0] += 1e-8
	for _, h := range []float64{0.01, 0.005, 0.001} {
		s := SeparationTime(start, z, 1e-2, h, 30)
		t.Log("separation time", h, s)
		near(t, "separation time", s, 20.545, 0.01)
	}
	near(t, "small motions stay near", SeparationTime(State{1, 1}, State{1 + 1e-8, 1}, 1e-2, 0.01, 40), -1, 0)
}

func TestNormalModes(t *testing.T) {
	// q2 = ∓√2 q1 with the frequencies √(2±√2)
	for _, s := range []float64{1, -1} {
		w2 := 2 + s*math.Sqrt2
		a := DoublePendulum(State{1e-5, -s * math.Sqrt2 * 1e-5, 0, 0})
		near(t, "first acceleration", a[2]/1e-5, -w2, 1e-8)
		near(t, "second acceleration", a[3]/1e-5, s*math.Sqrt2*w2, 1e-8)
	}
}

func TestResidual(t *testing.T) {
	const h = 1e-3
	pendulum := func(q, v []float64) float64 { return v[0]*v[0]/2 + math.Cos(q[0]) }
	var exact, wrong [][]float64
	for i := 0; i <= 8000; i++ {
		s := float64(i) * h
		exact = append(exact, []float64{Pendulum(math.Pi/2, s)})
		wrong = append(wrong, []float64{math.Pi / 2 * math.Cos(s)})
	}
	near(t, "start", Pendulum(math.Pi/2, 0), math.Pi/2, 1e-12)
	near(t, "period", Pendulum(math.Pi/2, 7.416298709205487), math.Pi/2, 1e-12)
	r := Residual(pendulum, exact, h)
	t.Log("residual of the exact motion", r, "of the cosine", Residual(pendulum, wrong, h))
	near(t, "residual", r, 0, 1e-6)
	if Residual(pendulum, wrong, h) < 0.1 {
		t.Error("the cosine is not a motion, but its residual is small")
	}
	for _, step := range []float64{0.01, 0.005} {
		y, path := start, [][]float64{}
		for i := 0.0; i*step <= 10; i++ {
			path = append(path, []float64{y[0], y[1]})
			y = RK4(DoublePendulum, y, step)
		}
		t.Log("double pendulum residual", step, Residual(DoubleLagrangian, path, step))
	}
}

func TestHoopBranch(t *testing.T) {
	const g, r = 9.81, 0.25
	lo, hi := 0.1, 100.0
	for hi-lo > 1e-12*hi {
		mid := (lo + hi) / 2
		if a, _ := HoopEquilibria(g, r, mid); len(a) == 3 {
			hi = mid
		} else {
			lo = mid
		}
	}
	near(t, "branch point", hi*hi, g/r, 1e-9)
	_, s := HoopEquilibria(g, r, 0.9*hi)
	if s[0] <= 0 || s[1] >= 0 {
		t.Error("slow hoop: the bottom must be the only minimum")
	}
	a, s := HoopEquilibria(g, r, 1.5*hi)
	if s[0] >= 0 || s[1] >= 0 || s[2] <= 0 {
		t.Error("fast hoop: the new angle must be the only minimum")
	}
	near(t, "new angle", math.Cos(a[2]), 1/2.25, 1e-12)
}

func TestMagneticCircles(t *testing.T) {
	const c = 1.75 // eB/m
	y, h := State{0, 0, 1, 0}, 1e-3
	f, angle := Charge(c, 0), 0.0
	n := 10000
	for i := 0; i < n; i++ {
		z := RK4(f, y, h)
		angle += math.Atan2(y[2]*z[3]-y[3]*z[2], y[2]*z[2]+y[3]*z[3])
		y = z
	}
	near(t, "frequency", -angle/(float64(n)*h), c, 1e-9)
	// centre (x, y) + (y', -x')/c stays at (0, -1/c)
	near(t, "centre x", y[0]+y[3]/c, 0, 1e-9)
	near(t, "centre y", y[1]-y[2]/c, -1/c, 1e-9)
	// crossed fields: the mean velocity over a period is E/B along x
	y, h = State{0, 0, 0, 0}, 2*math.Pi/c/1000
	for i := 0; i < 1000; i++ {
		y = RK4(Charge(c, 0.7), y, h)
	}
	near(t, "drift", y[0]/(1000*h), 0.7/c, 1e-9)
	near(t, "no motion along E", y[1], 0, 1e-9)
}
