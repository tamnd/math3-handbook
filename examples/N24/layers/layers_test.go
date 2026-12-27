package layers

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

// about tests a number that the text prints with two digits.
func about(t *testing.T, name string, got, want float64) {
	t.Helper()
	near(t, name, got/want, 1, 0.06)
}

func exact(x, y float64) float64 { return math.Exp(x) * math.Cos(y) }

func (q Nodes) sample(f func(x, y float64) float64) []float64 {
	v := make([]float64, len(q.X))
	for i := range v {
		v[i] = f(q.X[i], q.Y[i])
	}
	return v
}

func one(x, y float64) float64 { return 1 }

// The table of Section 5.1 and the system for two nodes.
func TestOpening(t *testing.T) {
	c := Ellipse(2, 1)
	for _, r := range []struct {
		n    int
		a, b float64
	}{{8, 2.7e-3, 7.8}, {16, 2.7e-3, 2.2}, {32, 3.8e-6, .32}, {64, 1.6e-11, 8.5e-3}, {128, 0, 6.4e-6}} {
		q := c.Nodes(r.n)
		phi := q.Dirichlet(q.sample(exact))
		a := math.Abs(q.Double(phi, .5, .3) - exact(.5, .3))
		b := math.Abs(q.Double(phi, 1.9, 0) - exact(1.9, 0))
		t.Logf("N = %3d: %.2e %.2e", r.n, a, b)
		if r.n == 128 {
			near(t, "error", a, 0, 1e-14)
		} else {
			about(t, "error at (.5, .3)", a, r.a)
		}
		about(t, "error at (1.9, 0)", b, r.b)
	}
	q := c.Nodes(2)
	phi := q.Dirichlet(q.sample(one))
	near(t, "phi for N = 2", phi[0], -8.0/9, 1e-14)
	near(t, "u(0) for N = 2", q.Double(phi, 0, 0), 4.0/9, 1e-14)
	for _, n := range []int{64, 512} {
		q := c.Nodes(n)
		e := q.Double(q.Dirichlet(q.sample(exact)), 1.99, 0) - exact(1.99, 0)
		t.Logf("N = %d: error %.3g at (1.99, 0)", n, e)
	}
}

// The kernel on an ellipse is a function of the sum of the parameters.
func TestKernel(t *testing.T) {
	q := Ellipse(2, 1).Nodes(24)
	for i := range 24 {
		for j := range 24 {
			s := 2 * math.Pi * float64(i+j) / 24
			near(t, "kernel", q.Kernel(i, j)*q.Speed[j], -1/(math.Pi*(5-3*math.Cos(s))), 1e-13)
		}
	}
}

// Gauss's lemma, with the value -1/2 on the curve.
func TestGauss(t *testing.T) {
	for _, c := range []Curve{Ellipse(2, 1), Star(.3, 5)} {
		q := c.Nodes(256)
		o := q.sample(one)
		near(t, "inside", q.Double(o, .1, .2), -1, 1e-12)
		near(t, "outside", q.Double(o, 3, 1), 0, 1e-12)
		s := 0.0
		for j := range o {
			s += q.Kernel(7, j) * q.W[j]
		}
		near(t, "on the curve", s, -.5, 1e-12)
	}
}

// The table of Section 5.5.
func TestDensity(t *testing.T) {
	q := Ellipse(2, 1).Nodes(64)
	phi := q.Dirichlet(q.sample(exact))
	near(t, "phi(2, 0)", phi[0], -11.0749, 5e-5)
	near(t, "phi(0, 1)", phi[16], .5096, 5e-5)
	near(t, "phi(-2, 0)", phi[32], .4814, 5e-5)
}

func TestNeumann(t *testing.T) {
	q := Ellipse(2, 1).Nodes(64)
	g := make([]float64, 64)
	for i := range g {
		g[i] = math.Exp(q.X[i]) * (math.Cos(q.Y[i])*q.NX[i] - math.Sin(q.Y[i])*q.NY[i])
	}
	psi := q.Neumann(g)
	near(t, "charge", q.Integral(psi), 0, 1e-12)
	near(t, "constant", exact(.5, .3)-q.Single(psi, .5, .3), 1.9029098945, 1e-10)
	near(t, "difference", q.Single(psi, .5, .3)-q.Single(psi, 0, 0), exact(.5, .3)-1, 1e-10)
}

func TestExterior(t *testing.T) {
	q := Ellipse(2, 1).Nodes(64)
	phi, lim := q.Exterior(q.sample(func(x, y float64) float64 { return x * x }))
	near(t, "limit", lim, 2, 1e-12)
	z := 1 + math.Sqrt(2.0/3)
	near(t, "u(3, 0)", q.Double(phi, 3, 0)+lim, 2+2/(z*z), 1e-9)
	near(t, "u(3, 0)", q.Double(phi, 3, 0)+lim, 2.60612, 5e-6)
	near(t, "u(3, 2)", q.Double(phi, 3, 2)+lim, 2.09983, 5e-6)
}

// square returns the rounded square e^{it} - e^{-3it}/9 of Section 5.7.
func square() Curve {
	return Curve{
		P: func(t float64) (float64, float64) {
			return math.Cos(t) - math.Cos(3*t)/9, math.Sin(t) + math.Sin(3*t)/9
		},
		D: func(t float64) (float64, float64) {
			return -math.Sin(t) + math.Sin(3*t)/3, math.Cos(t) + math.Cos(3*t)/3
		},
		E: func(t float64) (float64, float64) {
			return -math.Cos(t) + math.Cos(3*t), -math.Sin(t) - math.Sin(3*t)
		},
	}
}

func TestCapacity(t *testing.T) {
	q := Ellipse(2, 1).Nodes(64)
	psi, _ := q.Equilibrium()
	near(t, "charge", q.Integral(psi), 1, 1e-12)
	near(t, "psi at (2, 0)", psi[0], 1/(2*math.Pi), 1e-12)
	near(t, "psi at (0, 1)", psi[16], 1/(4*math.Pi), 1e-12)
	near(t, "capacity", q.Capacity(), 1.5, 1e-12)
	near(t, "capacity of a circle", Ellipse(3, 3).Nodes(8).Capacity(), 3, 1e-12)
	near(t, "dilation", Star(.3, 5).Scale(.7).Nodes(256).Capacity(), .7*1.14037347533, 1e-9)

	q = square().Nodes(128)
	psi, v := q.Equilibrium()
	near(t, "V of the square", v, 0, 1e-12)
	near(t, "corner", psi[16], .239, 5e-4)
	near(t, "side", psi[0], .119, 5e-4)
	near(t, "corner", psi[16], 3/(4*math.Pi), 1e-9)
	near(t, "side", psi[0], 3/(8*math.Pi), 1e-9)
}

func TestSpectrum(t *testing.T) {
	s := Ellipse(1.2, .6).Nodes(64).Spectrum()
	for i, w := range []float64{-.5, -1.0 / 6, -1.0 / 18, -1.0 / 54} {
		near(t, "eigenvalue", s[i], w, 1e-12)
		if i > 0 {
			near(t, "eigenvalue", s[64-i], -w, 1e-12)
		}
	}
	s = Ellipse(.9, .3).Nodes(64).Spectrum()
	near(t, "ellipse 3, 1", s[1], -.25, 1e-10)
	near(t, "ellipse 3, 1", s[63], .25, 1e-10)
	s = Star(.3, 5).Scale(.8).Nodes(256).Spectrum()
	t.Logf("star: %.6f and %.6f", s[:5], s[251:])
	near(t, "star", s[0], -.5, 1e-9)
	near(t, "star", s[1], -.286305, 5e-6)
}

// The table for Neumann's series in Section 5.8.
func TestNeumannSeries(t *testing.T) {
	q := Ellipse(2, 1).Nodes(64)
	n := 64
	f := q.sample(exact)
	phi := q.Dirichlet(f)
	psi, _ := q.Equilibrium()
	m := 0.0
	for i := range f {
		m += f[i] * psi[i] * q.W[i]
	}
	near(t, "m(f)", m, 1.902909894538, 1e-11)
	bessel, term := 0.0, 1.0
	for k := 1; k < 20; k++ {
		bessel += term
		term *= .75 / float64(k*k)
	}
	near(t, "series for m(f)", bessel, m, 1e-11)
	twoK := func(v []float64) []float64 {
		w := make([]float64, n)
		for i := range w {
			for j := range v {
				w[i] += 2 * q.Kernel(i, j) * q.W[j] * v[j]
			}
		}
		return w
	}
	distance := func(v []float64) float64 {
		e := 0.0
		for i := range v {
			e = max(e, math.Abs(v[i]-phi[i]))
		}
		return e
	}
	want := map[int]float64{0: 1.80, 1: .512, 2: .162, 3: .0532, 4: .0176, 5: .00587, 10: 2.4e-5, 20: 4.1e-10}
	sum, d := make([]float64, n), make([]float64, n)
	for i := range f {
		sum[i], d[i] = -m, f[i]-m
	}
	for j := 0; j <= 20; j++ {
		for i := range sum {
			sum[i] -= 2 * d[i]
		}
		if w, ok := want[j]; ok {
			near(t, "error of the series", distance(sum)/w, 1, .012)
		}
		d = twoK(d)
	}
	v := make([]float64, n)
	for _, w := range []float64{3.70, 2.42, 2.07, 1.96, 1.92, 1.91} {
		v = twoK(v)
		for i := range v {
			v[i] -= 2 * f[i]
		}
		near(t, "error of the iteration", distance(v), w, .0051)
	}
}

// The table in the solution of Exercise exr:layr-star, with -v.
func TestStar(t *testing.T) {
	want := map[int][3]float64{
		16:  {.33, 0, 5.0e-3},
		32:  {.069, .11, 1.9e-3},
		64:  {1.7e-3, 1.7e-3, 2.1e-6},
		128: {9.9e-7, 5.0e-7, 6.3e-11},
	}
	for _, n := range []int{16, 32, 64, 128, 256} {
		q := Star(.3, 5).Nodes(n)
		phi := q.Dirichlet(q.sample(exact))
		var e [3]float64
		for i, p := range [][2]float64{{.5, .3}, {1.2, 0}, {0, 0}} {
			e[i] = math.Abs(q.Double(phi, p[0], p[1]) - exact(p[0], p[1]))
			if w := want[n][i]; w > 0 {
				about(t, "error", e[i], w)
			}
		}
		t.Logf("N = %3d: %.2e %.2e %.2e", n, e[0], e[1], e[2])
	}
}
