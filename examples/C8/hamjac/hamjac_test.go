package hamjac

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C8/kepler"
)

// The running orbit: m = k = 1, x0 = (1, 0, 0), v0 = (0, 1.2, 0).
var (
	x0 = kepler.Vec{1, 0, 0}
	v0 = kepler.Vec{0, 1.2, 0}
)

// tilted is v0 turned by 30 degrees about the x1-axis.
var tilted = kepler.Vec{0, 1.2 * math.Cos(math.Pi/6), 0.6}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func coulomb(r float64) float64 { return -1 / r }

func TestQuadratureRunning(t *testing.T) {
	period := kepler.OrbitElements(1, 1, x0, v0).Period
	for _, c := range []struct {
		n        int
		dth, tol float64
	}{{1, 2.62e-3, 5e-6}, {2, -7.60e-4, 5e-7}, {4, -2.35e-6, 5e-9}, {8, -2e-11, 5e-12}, {20, 0, 1e-12}} {
		s, th := Quadrature(1, coulomb, -0.28, 1.2, 1, 18.0/7, math.Pi, c.n)
		near(t, "2t - T", 2*s-period, 0, 1e-12)
		near(t, "2t", 2*s, 14.993321, 5e-7)
		near(t, "2 theta - 2 pi", 2*th-2*math.Pi, c.dth, c.tol)
	}
}

func TestQuadratureInside(t *testing.T) {
	// For U = -1/r the variable s is the eccentric anomaly.
	el := kepler.OrbitElements(1, 1, x0, v0)
	n := 2 * math.Pi / el.Period
	for _, s1 := range []float64{0.3, 1, 2, 3} {
		s, th := Quadrature(1, coulomb, -0.28, 1.2, 1, 18.0/7, s1, 40)
		near(t, "l", n*s, s1-0.44*math.Sin(s1), 1e-12)
		x := kepler.Position(el.Axis, el.Ecc, n, s)
		near(t, "theta", th, math.Atan2(x[1], x[0]), 1e-11)
	}
}

func TestQuadratureRosette(t *testing.T) {
	u := func(r float64) float64 { return -1/r - 0.05/(r*r) }
	rmax := 67.0 / 33
	near(t, "Ueff(1)", u(1)+0.72, -0.33, 1e-12)
	near(t, "Ueff(rmax)", u(rmax)+0.72/(rmax*rmax), -0.33, 1e-12)
	s, th := Quadrature(1, u, -0.33, 1.2, 1, rmax, math.Pi, 20)
	near(t, "2t", 2*s, 11.718283, 5e-7)
	near(t, "2 theta", 2*th, 6.513414, 5e-7)
	near(t, "turn", 2*th-2*math.Pi, 0.230229, 5e-7)
}

func TestVariablesRunning(t *testing.T) {
	if _, err := Variables(1, 1, x0, v0); err == nil {
		t.Error("an orbit in the plane x3 = 0 has no Delaunay variables")
	}
	if _, err := Variables(1, 1, x0, kepler.Vec{0, 0.6, 0.8}); err == nil {
		t.Error("a circular orbit has no Delaunay variables")
	}
	if _, err := Variables(1, 1, x0, kepler.Vec{0, 1, 2}); err == nil {
		t.Error("a hyperbola has no Delaunay variables")
	}
	if _, err := Variables(1, 1, x0, kepler.Vec{0.5, 0, 0}); err == nil {
		t.Error("a motion on a line has no Delaunay variables")
	}
	d, err := Variables(1, 1, x0, tilted)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "Lambda", d.Lambda, 1.336306, 5e-7)
	near(t, "Lambda^2", d.Lambda*d.Lambda, 25.0/14, 1e-12)
	near(t, "H", -1/(2*d.Lambda*d.Lambda), -0.28, 1e-12)
	near(t, "M", d.M, 1.2, 1e-12)
	near(t, "M3", d.M3, 1.039230, 5e-7)
	for _, a := range []float64{d.L, d.G, d.H} {
		near(t, "sin of an angle", math.Sin(a), 0, 1e-12)
		near(t, "cos of an angle", math.Cos(a), 1, 1e-12)
	}
	rate := math.Pow(d.Lambda, -3)
	period := kepler.OrbitElements(1, 1, x0, tilted).Period
	near(t, "rate", rate, 0.419066, 5e-7)
	near(t, "2 pi/T", 2*math.Pi/period, rate, 1e-12)
	near(t, "T/4", period/4, 3.748330, 5e-7)
	near(t, "a", 25.0/14, 1.785714, 5e-7)
}

func diff(a, b float64) float64 { return math.Remainder(a-b, 2*math.Pi) }

func TestVariablesAlongMotion(t *testing.T) {
	// Two periods of the tilted orbit: only l changes, at a constant rate.
	period := kepler.OrbitElements(1, 1, x0, tilted).Period
	const steps = 8000
	h := 2 * period / steps
	s := kepler.State{X: x0, V: tilted}
	for i := 1; i <= steps; i++ {
		s = kepler.Step(kepler.Newton(1), s, h)
		d, err := Variables(1, 1, s.X, s.V)
		if err != nil {
			t.Fatal(err)
		}
		near(t, "l", diff(d.L, float64(i)*h*2*math.Pi/period), 0, 1e-8)
		near(t, "g", diff(d.G, 0), 0, 1e-8)
		near(t, "h", diff(d.H, 0), 0, 1e-8)
		near(t, "Lambda", d.Lambda, math.Sqrt(25.0/14), 1e-8)
	}
}

func TestVariablesCanonical(t *testing.T) {
	// The matrix D of the map satisfies D^T J D = J at states of masses
	// other than 1.
	const m, k = 1.7, 2.3
	for _, z := range [][6]float64{
		{1, 0.3, -0.4, 0.2, 1.5, 0.9}, {-0.7, 1.1, 0.5, -1.2, 0.3, -1.1}, {0.4, -1.3, 0.8, 1.1, 0.7, 0.2}} {
		at := func(z [6]float64) [6]float64 {
			d, err := Variables(m, k, kepler.Vec{z[0], z[1], z[2]}, kepler.Vec{z[3], z[4], z[5]})
			if err != nil {
				t.Fatal(err)
			}
			return [6]float64{d.L, d.G, d.H, d.Lambda, d.M, d.M3}
		}
		var jac [6][6]float64
		const h = 1e-3
		for j := range z {
			val := func(c float64) [6]float64 { y := z; y[j] += c * h; return at(y) }
			a, b, c, d := val(1), val(-1), val(2), val(-2)
			for i := range jac {
				e1, e2 := a[i]-b[i], c[i]-d[i]
				if i < 3 {
					e1, e2 = diff(a[i], b[i]), diff(c[i], d[i])
				}
				jac[i][j] = (8*e1 - e2) / (12 * h)
			}
		}
		for r := 0; r < 6; r++ {
			for s := 0; s < 6; s++ {
				var w float64
				for i := 0; i < 3; i++ {
					w += jac[i][r]*jac[i+3][s] - jac[i+3][r]*jac[i][s]
				}
				want := 0.0
				if s == r+3 {
					want = 1
				} else if r == s+3 {
					want = -1
				}
				near(t, "form", w, want, 1e-7)
			}
		}
	}
}

func TestTwoCenters(t *testing.T) {
	c := TwoCenters{1, 0.2, 1}
	for _, o := range []struct {
		x, v              kepler.Vec
		t1, e, etol, f    float64
		chmin, chmax, cmn float64
	}{
		{kepler.Vec{2, 0, 0}, kepler.Vec{0.4, 0.8, 0}, 20, -2.0 / 3, 1e-12, -0.506667, 1, 2.152996, 0.458301},
		{kepler.Vec{2.2, 0, 0}, kepler.Vec{0, 1.1, 0}, 40, -0.290833, 5e-7, 1.232367, 1.926074, 2.2, -1},
	} {
		s := kepler.State{X: o.x, V: o.v}
		e0, f0 := c.Integrals(s.X, s.V)
		near(t, "E", e0, o.e, o.etol)
		near(t, "F", f0, o.f, 5e-7)
		// The bounds are zeros of the right sides of the separated equations.
		root := func(b, c, sign float64) float64 { return (-b + sign*math.Sqrt(b*b+4*e0*c)) / (2 * e0) }
		eta := func(z float64) float64 { return f0 + 0.8*z - e0*z*z }
		near(t, "chmax", root(1.2, f0, -1), o.chmax, 5e-7)
		if o.chmin > 1 {
			near(t, "chmin", root(1.2, f0, 1), o.chmin, 5e-7)
			for z := -1.0; z <= 1; z += 0.01 {
				if eta(z) <= 0 {
					t.Errorf("Y(%g) = %g", z, eta(z))
				}
			}
		} else {
			near(t, "cmn", (0.8-math.Sqrt(0.64+4*e0*f0))/(2*e0), o.cmn, 5e-7)
		}
		const h = 0.002
		lo, hi, co := 9.0, 0.0, 9.0
		for i := 1; i <= int(math.Round(o.t1/h)); i++ {
			s = kepler.Step(c.Force, s, h)
			e, f := c.Integrals(s.X, s.V)
			if math.Abs(e-e0) > 1e-8 || math.Abs(f-f0) > 1e-8 {
				t.Fatalf("step %d: E, F changed by %g, %g", i, e-e0, f-f0)
			}
			ch, ce := c.Elliptic(s.X)
			lo, hi, co = math.Min(lo, ch), math.Max(hi, ch), math.Min(co, ce)
		}
		if lo < o.chmin-1e-6 || hi > o.chmax+1e-6 || co < o.cmn-1e-6 {
			t.Errorf("the orbit leaves its region: %g %g %g", lo, hi, co)
		}
		t.Logf("cosh xi in [%.6f, %.6f], cos eta >= %.6f", lo, hi, co)
	}
}

func TestParabolic(t *testing.T) {
	// U = -1/r + 0.03 x: the energy and p_y M - x/r - b y^2/2 are constant,
	// and sigma, tau reach the bounds of the figure.
	const b = 0.03
	force := func(x kepler.Vec) kepler.Vec { return kepler.Newton(1)(x).Add(kepler.Vec{-b, 0, 0}) }
	inv := func(s kepler.State) (float64, float64) {
		r := s.X.Norm()
		am := s.X.Cross(s.V)[2]
		return s.V.Dot(s.V)/2 - 1/r + b*s.X[0], s.V[1]*am - s.X[0]/r - b*s.X[1]*s.X[1]/2
	}
	s := kepler.State{X: x0, V: kepler.Vec{0.2, 1.05, 0}}
	e0, c0 := inv(s)
	var sig, tau float64
	for i := 0; i < 12500; i++ {
		s = kepler.Step(force, s, 0.002)
		e, c := inv(s)
		near(t, "E", e, e0, 1e-8)
		near(t, "second integral", c, c0, 1e-8)
		sig = math.Max(sig, math.Sqrt(s.X.Norm()+s.X[0]))
		tau = math.Max(tau, math.Sqrt(s.X.Norm()-s.X[0]))
	}
	beta := -c0
	p := func(z float64) float64 { return e0*z*z + 1 - b/2*z*z*z*z + beta }
	q := func(z float64) float64 { return e0*z*z + 1 + b/2*z*z*z*z - beta }
	near(t, "p_sigma^2/2", p(1.444627), 0, 6e-7)
	near(t, "p_tau^2/2", q(1.770447), 0, 5e-7)
	near(t, "sigma", sig, 1.444627, 5e-7)
	near(t, "tau", tau, 1.770447, 5e-7)
}
