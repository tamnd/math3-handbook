package symplectic

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.12g, want %.12g within %g", what, got, want, tol)
	}
}

func run(m Method, h, end float64) float64 {
	_, e := EnergyError(m, PendulumEnergy, Velocity, Pendulum, []float64{1, 0}, h, int(math.Round(end/h)))
	return e
}

// driftKick is the symplectic Euler method in the other order.
func driftKick(gradT, gradU Field, z []float64, h float64) []float64 {
	n := len(z) / 2
	w := append([]float64(nil), z...)
	for i, v := range gradT(w[n:]) {
		w[i] += h * v
	}
	for i, g := range gradU(w[:n]) {
		w[n+i] -= h * g
	}
	return w
}

// TestEnergyErrors checks the table of Section 8.6 and the powers of h.
func TestEnergyErrors(t *testing.T) {
	for _, c := range []struct {
		name            string
		m               Method
		h, end, want, d float64
	}{
		{"explicit Euler", ExplicitEuler, 0.1, 10, 0.540, 5e-4},
		{"explicit Euler", ExplicitEuler, 0.2, 10, 1.32, 5e-3},
		{"symplectic Euler", SymplecticEuler, 0.1, 10, 0.0226, 5e-5},
		{"symplectic Euler", SymplecticEuler, 0.2, 10, 0.0473, 5e-5},
		{"symplectic Euler", SymplecticEuler, 0.1, 1e4, 0.0226, 5e-5},
		{"symplectic Euler", SymplecticEuler, 0.2, 1e4, 0.0473, 5e-5},
		{"the other symplectic Euler", driftKick, 0.1, 1e4, 0.0226, 5e-5},
		{"the other symplectic Euler", driftKick, 0.2, 1e4, 0.0473, 5e-5},
		{"Störmer-Verlet", StormerVerlet, 0.1, 10, 1.06e-3, 5e-6},
		{"Störmer-Verlet", StormerVerlet, 0.2, 10, 4.24e-3, 5e-6},
		{"Störmer-Verlet", StormerVerlet, 0.1, 1e3, 1.06e-3, 5e-6},
		{"Störmer-Verlet", StormerVerlet, 0.2, 1e3, 4.25e-3, 5e-6},
		{"Störmer-Verlet", StormerVerlet, 0.1, 1e4, 1.06e-3, 5e-6},
		{"Störmer-Verlet", StormerVerlet, 0.2, 1e4, 4.25e-3, 5e-6},
		{"Runge-Kutta", RK4, 0.1, 10, 5.27e-7, 5e-10},
		{"Runge-Kutta", RK4, 0.2, 10, 1.54e-5, 5e-8},
		{"Runge-Kutta", RK4, 0.1, 1e3, 4.59e-5, 5e-8},
		{"Runge-Kutta", RK4, 0.2, 1e3, 1.46e-3, 5e-6},
		{"Runge-Kutta", RK4, 0.1, 1e4, 4.58e-4, 5e-7},
		{"Runge-Kutta", RK4, 0.2, 1e4, 1.44e-2, 5e-5},
	} {
		e := run(c.m, c.h, c.end)
		t.Logf("%s h=%g t=%g: %.6g", c.name, c.h, c.end, e)
		near(t, c.name, e, c.want, c.d)
	}
	for _, h := range []float64{0.1, 0.2} {
		if e := run(ExplicitEuler, h, 1e3); e < 40 {
			t.Errorf("explicit Euler with h = %g: the energy error up to 1000 is only %g", h, e)
		}
		if e := run(ExplicitEuler, h, 1e4); e < 100 {
			t.Errorf("explicit Euler with h = %g: the energy error is only %g", h, e)
		}
	}
	// the prediction h^2((1 - cos 1)/6 + sin^2(1)/24) of exr:cano-modified-hamiltonian
	c := (1-math.Cos(1))/6 + math.Sin(1)*math.Sin(1)/24
	near(t, "constant", c, 0.1061, 5e-5)
	for _, h := range []float64{0.05, 0.1, 0.2} {
		near(t, "prediction", run(StormerVerlet, h, 1e3)/(h*h), c, 0.6*h*h)
	}
}

// TestSeparatrix finds when explicit Euler carries the pendulum over the top.
func TestSeparatrix(t *testing.T) {
	for _, c := range [][2]float64{{0.1, 26.6}, {0.2, 14.6}} {
		z, h := []float64{1, 0}, c[0]
		i := 0
		for PendulumEnergy(z) <= 1 {
			z = ExplicitEuler(Velocity, Pendulum, z, h)
			i++
		}
		near(t, "time of H > 1", float64(i)*h, c[1], 1e-9)
	}
}

// jacobian returns the derivative matrix of the map f at z by central
// differences with one step of extrapolation (error of order d^4).
func jacobian(f func([]float64) []float64, z []float64, d float64) [][]float64 {
	n := len(z)
	out := make([][]float64, n)
	for i := range out {
		out[i] = make([]float64, n)
	}
	at := func(j int, s float64) []float64 {
		w := append([]float64(nil), z...)
		w[j] += s
		return f(w)
	}
	for j := 0; j < n; j++ {
		a, b, c, e := at(j, d), at(j, -d), at(j, 2*d), at(j, -2*d)
		for i := 0; i < n; i++ {
			out[i][j] = (8*(a[i]-b[i]) - (c[i] - e[i])) / (12 * d)
		}
	}
	return out
}

func mul(a, b [][]float64) [][]float64 {
	out := make([][]float64, len(a))
	for i := range a {
		out[i] = make([]float64, len(b[0]))
		for j := range out[i] {
			for k := range b {
				out[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return out
}

func transpose(a [][]float64) [][]float64 {
	out := make([][]float64, len(a[0]))
	for i := range out {
		for j := range a {
			out[i] = append(out[i], a[j][i])
		}
	}
	return out
}

func symplecticJ(n int) [][]float64 {
	j := make([][]float64, 2*n)
	for i := range j {
		j[i] = make([]float64, 2*n)
	}
	for i := 0; i < n; i++ {
		j[i][n+i], j[n+i][i] = 1, -1
	}
	return j
}

func distance(a, b [][]float64) float64 {
	w := 0.0
	for i := range a {
		for j := range a[i] {
			w = math.Max(w, math.Abs(a[i][j]-b[i][j]))
		}
	}
	return w
}

// verletJacobian is the exact derivative of one step for the pendulum.
func verletJacobian(z []float64, h float64) [][]float64 {
	w := StormerVerlet(Velocity, Pendulum, z, h)
	kick := func(q float64) [][]float64 { return [][]float64{{1, 0}, {-h / 2 * math.Cos(q), 1}} }
	return mul(kick(w[0]), mul([][]float64{{1, h}, {0, 1}}, kick(z[0])))
}

func TestStepsAreCanonical(t *testing.T) {
	j := symplecticJ(1)
	for _, z := range [][]float64{{1, 0}, {0.3, -1.2}, {2.5, 0.7}} {
		d := verletJacobian(z, 0.2)
		num := jacobian(func(w []float64) []float64 { return StormerVerlet(Velocity, Pendulum, w, 0.2) }, z, 1e-3)
		near(t, "exact and numerical Jacobian", distance(d, num), 0, 1e-10)
		near(t, "D^T J D = J", distance(mul(transpose(d), mul(j, d)), j), 0, 1e-12)
	}
	// two degrees of freedom: Kepler in the plane
	j, z := symplecticJ(2), []float64{1, 0.2, -0.1, 1.2}
	for name, c := range map[string]struct {
		m    Method
		keep bool
	}{"symplectic Euler": {SymplecticEuler, true}, "Störmer-Verlet": {StormerVerlet, true},
		"explicit Euler": {ExplicitEuler, false}, "Runge-Kutta": {RK4, false}} {
		d := jacobian(func(w []float64) []float64 { return c.m(Velocity, Kepler, w, 0.2) }, z, 1e-3)
		e := distance(mul(transpose(d), mul(j, d)), j)
		t.Log(name, "distance of D^T J D from J:", e)
		if c.keep != (e < 1e-8) {
			t.Errorf("%s: distance %g", name, e)
		}
	}
}

func cross(a, b []float64) []float64 {
	return []float64{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}

func angular(i int) Function { return func(z []float64) float64 { return cross(z[:3], z[3:])[i] } }

const m, k = 1.7, 2.3

func energy(z []float64) float64 { p := norm(z[3:]); return p*p/(2*m) - k/norm(z[:3]) }

func lenz(z []float64) []float64 {
	a, r := cross(z[3:], cross(z[:3], z[3:])), norm(z[:3])
	for i := range a {
		a[i] = a[i]/m - k*z[i]/r
	}
	return a
}

func scaled(i int) Function {
	return func(z []float64) float64 { return math.Sqrt(m/(-2*energy(z))) * lenz(z)[i] }
}

func TestAngularMomentum(t *testing.T) {
	r := rand.New(rand.NewSource(8))
	for s := 0; s < 100; s++ {
		z := make([]float64, 6)
		for i := range z {
			z[i] = 2*r.Float64() - 1
		}
		for i := 0; i < 3; i++ {
			a, b, c := i, (i+1)%3, (i+2)%3
			near(t, "{M_a, M_b} = M_c", Bracket(angular(a), angular(b), z, 1e-4), angular(c)(z), 1e-6)
		}
	}
	// ex:cano-angular-point
	z := []float64{1, 2, 0, 0, 1, 3}
	near(t, "M1", angular(0)(z), 6, 0)
	near(t, "M2", angular(1)(z), -3, 0)
	near(t, "M3", angular(2)(z), 1, 0)
}

func TestKeplerAlgebra(t *testing.T) {
	r := rand.New(rand.NewSource(8))
	for s := 0; s < 100; {
		z := make([]float64, 6)
		for i := range z {
			z[i] = 2*r.Float64() - 1
		}
		if norm(z[:3]) < 0.3 || energy(z) > -0.1 {
			continue
		}
		s++
		mk2 := 0.0
		for i := 0; i < 3; i++ {
			a, b, c := i, (i+1)%3, (i+2)%3
			near(t, "{D_a, D_b} = M_c", Bracket(scaled(a), scaled(b), z, 1e-4), angular(c)(z), 1e-5)
			near(t, "{M_a, D_b} = D_c", Bracket(angular(a), scaled(b), z, 1e-4), scaled(c)(z), 1e-5)
			near(t, "{M_b, D_a} = -D_c", Bracket(angular(b), scaled(a), z, 1e-4), -scaled(c)(z), 1e-5)
			near(t, "{M_a, D_a} = 0", Bracket(angular(a), scaled(a), z, 1e-4), 0, 1e-5)
			near(t, "{D_a, H} = 0", Bracket(scaled(a), energy, z, 1e-4), 0, 1e-5)
			mk2 += angular(a)(z)*angular(a)(z) + scaled(a)(z)*scaled(a)(z)
		}
		near(t, "|M|^2 + |D|^2", mk2, m*k*k/(-2*energy(z)), 1e-9*mk2)
	}
}

// TestSigns checks {q^2, p^2} = 4qp, X_g f = {f, g} and
// [X_f, X_g] = -X_{f, g} for f = q^2/2 and g = p, where {f, g} = q.
func TestSigns(t *testing.T) {
	q := func(z []float64) float64 { return z[0] }
	p := func(z []float64) float64 { return z[1] }
	near(t, "{q, p}", Bracket(q, p, []float64{0.4, 0.9}, 1e-4), 1, 1e-10)
	near(t, "{q^2, p^2}", Bracket(func(z []float64) float64 { return z[0] * z[0] },
		func(z []float64) float64 { return z[1] * z[1] }, []float64{0.4, 0.9}, 1e-4), 4*0.4*0.9, 1e-10)
	// the flows: X_f = (0, -q), X_g = (1, 0), and -X_q = (0, 1)
	ff := func(z []float64, s float64) []float64 { return []float64{z[0], z[1] - s*z[0]} }
	fg := func(z []float64, s float64) []float64 { return []float64{z[0] + s, z[1]} }
	z, s := []float64{0.4, 0.9}, 1e-3
	w := fg(ff(fg(ff(z, s), s), -s), -s)
	near(t, "gap in q", (w[0]-z[0])/(s*s), 0, 1e-6)
	near(t, "gap in p", (w[1]-z[1])/(s*s), 1, 1e-6)
}

// TestKeplerRun checks the running orbit of Chapter 1 over 1000 periods.
func TestKeplerRun(t *testing.T) {
	period := 2 * math.Pi * math.Pow(1/0.56, 1.5)
	near(t, "period", period, 14.993321, 5e-7)
	for _, c := range []struct {
		n                          int
		err, turn, ten, last, tole float64
	}{{200, 4.45e-4, -3.09, 0.443, 1.59, 5e-7}, {400, 1.11e-4, -0.774, 0.111, 3.20, 5e-7}} {
		z := []float64{1, 0, 0, 1.2}
		_, first := EnergyError(StormerVerlet, KeplerEnergy, Velocity, Kepler, z, period/float64(c.n), c.n)
		y, _ := EnergyError(StormerVerlet, KeplerEnergy, Velocity, Kepler, z, period/float64(c.n), 10*c.n)
		near(t, "distance after 10 periods", math.Hypot(y[0]-1, y[1]), c.ten, 5e-4)
		z, e := EnergyError(StormerVerlet, KeplerEnergy, Velocity, Kepler, z, period/float64(c.n), 1000*c.n)
		mom := z[0]*z[3] - z[1]*z[2]
		r := math.Hypot(z[0], z[1])
		turn := math.Atan2(-z[2]*mom-z[1]/r, z[3]*mom-z[0]/r)
		t.Logf("n=%d: energy error %.4g (first period %.4g), M-1.2 = %.2g, axis turned by %.4g, distance %.4g",
			c.n, e, first, mom-1.2, turn, math.Hypot(z[0]-1, z[1]))
		near(t, "energy error", e, c.err, c.tole)
		near(t, "energy error of the first period", first, c.err, c.tole)
		near(t, "angular momentum", mom, 1.2, 1e-11)
		near(t, "turn of the axis", turn, c.turn, 5e-3)
		near(t, "distance from the exact place", math.Hypot(z[0]-1, z[1]), c.last, 5e-3)
	}
}
