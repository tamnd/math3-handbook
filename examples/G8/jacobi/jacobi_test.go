package jacobi

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G8/curvature"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.12g, want %.12g (tolerance %g)", name, got, want, tol)
	}
}

// speed returns v divided by its length at x.
func speed(g Metric, x, v []float64) []float64 {
	h, _, _ := curvature.Riemann(g, x)
	return normal(h, v)
}

// TestModels: in constant curvature A = sn_k(t) times the unit matrix, in the dimensions 2 and 3.
func TestModels(t *testing.T) {
	for _, m := range []struct {
		name string
		g    Metric
		sn   func(float64) float64
	}{
		{"sphere", curvature.SphereMetric, math.Sin},
		{"Euclidean", curvature.EuclideanMetric, func(t float64) float64 { return t }},
		{"hyperbolic", curvature.HyperbolicMetric, math.Sinh},
	} {
		for _, x := range [][]float64{{1.2, 0.3}, {1.1, 1.2, 0.3}} {
			v := speed(m.g, x, []float64{0.3, 0.7, 0.4}[:len(x)])
			worst := 0.0
			s := Start(m.g, x, v)
			for i := 1; i <= 8; i++ {
				s = Integrate(m.g, s, 0.25, 40)
				for a := range s.A {
					for c := range s.A {
						want := 0.0
						if a == c {
							want = m.sn(0.25 * float64(i))
						}
						worst = math.Max(worst, math.Abs(s.A[a][c]-want))
					}
				}
			}
			t.Logf("%s, dimension %d: largest error of A up to t = 2 is %.1e", m.name, len(x), worst)
			near(t, m.name, worst, 0, 1e-9)
		}
	}
}

// TestSpheroid: along the equator of the half axes 1, 1, c the first conjugate point is at c pi.
func TestSpheroid(t *testing.T) {
	for _, c := range []float64{0.5, 1, 2} {
		got, ok := Conjugate(curvature.Spheroid(c), []float64{math.Pi / 2, 0}, []float64{0, 1}, 8, 400)
		t.Logf("c = %g: %.8f, c pi = %.8f", c, got, c*math.Pi)
		near(t, "equator", got, c*math.Pi, 1e-6)
		if !ok {
			t.Error("no conjugate point found")
		}
	}
	if math.Abs(2*math.Pi-6.28319) > 1e-5 {
		t.Error("the number of the text is wrong")
	}
}

// TestWronskian: <J', V> - <J, V'> is constant for all pairs of fields, also for fields that do not vanish at the
// start. In matrices it is B^T A - A^T B.
func TestWronskian(t *testing.T) {
	for _, m := range []struct {
		name string
		g    Metric
		x, v []float64
	}{
		{"spheroid", curvature.Spheroid(1.6), []float64{1.2, 0.1}, []float64{0.4, 0.5}},
		{"Berger sphere", curvature.Berger(0.6), []float64{0.7, 0.2, 0.1}, []float64{0.3, 0.8, -0.5}},
		{"projective plane", curvature.ProjectivePlane, []float64{0.3, -0.2, 0.4, 0.1}, []float64{0.5, 0.9, -0.4, 0.6}},
	} {
		s := Start(m.g, m.x, speed(m.g, m.x, m.v))
		n := len(s.A)
		// 2(n - 1) fields: first those with J(0) = 0, then those with J'(0) = 0
		s.A, s.B = zero(n, 2*n), zero(n, 2*n)
		for a := range n {
			s.B[a][a], s.A[a][n+a] = 1, 1
		}
		w := func(s State, c, d int) float64 {
			sum := 0.0
			for a := range s.A {
				sum += s.B[a][c]*s.A[a][d] - s.A[a][c]*s.B[a][d]
			}
			return sum
		}
		first, worst := s, 0.0
		for range 5 {
			s = Integrate(m.g, s, 0.4, 50)
			for c := range 2 * n {
				for d := range 2 * n {
					worst = math.Max(worst, math.Abs(w(s, c, d)-w(first, c, d)))
				}
			}
		}
		t.Logf("%s: the Wronskians change by at most %.1e up to t = 2", m.name, worst)
		near(t, m.name, worst, 0, 1e-9)
	}
}

// TestProjectivePlane: the three fields that vanish at a point are sin(2t)/2 once and sin t twice, so the
// determinant is sin(2t) sin^2(t)/2, and the first conjugate point is at pi/2.
func TestProjectivePlane(t *testing.T) {
	g := Metric(curvature.ProjectivePlane)
	x := []float64{0.6, 0.1, -0.2, 0.3}
	v := speed(g, x, []float64{0.2, 0.9, 0.5, -0.3})
	s, worst := Start(g, x, v), 0.0
	for i := 1; i <= 15; i++ {
		s = Integrate(g, s, 0.1, 20)
		u := 0.1 * float64(i)
		worst = math.Max(worst, math.Abs(det(s.A)-math.Sin(2*u)*math.Sin(u)*math.Sin(u)/2))
	}
	t.Logf("CP^2: largest error of the determinant up to t = 1.5 is %.1e", worst)
	near(t, "determinant", worst, 0, 1e-8)
	got, _ := Conjugate(g, x, v, 2, 120)
	t.Logf("CP^2: first conjugate point at %.8f, pi/2 = %.8f", got, math.Pi/2)
	near(t, "first conjugate point", got, math.Pi/2, 1e-6)
}

// TestNoSignChange: on S^3 the determinant is sin^2 t. It touches 0 at pi, and the algorithm does not see it. In
// flat and hyperbolic space there is no conjugate point at all.
func TestNoSignChange(t *testing.T) {
	x, v := []float64{1.1, 1.2, 0.3}, []float64{0.5, 0.4, 0.8}
	for _, g := range []Metric{curvature.SphereMetric, curvature.EuclideanMetric, curvature.HyperbolicMetric} {
		got, ok := Conjugate(g, x, speed(g, x, v), 4, 40)
		if ok {
			t.Errorf("a change of sign at %g", got)
		}
	}
	s := Integrate(curvature.SphereMetric, Start(curvature.SphereMetric, x, speed(curvature.SphereMetric, x, v)), math.Pi, 300)
	t.Logf("S^3: the determinant at pi is %.1e", det(s.A))
	near(t, "determinant at pi", det(s.A), 0, 1e-12)
}

// TestCharts: the ellipsoid in R^3 and a metric in a chart give the same first conjugate points.
func TestCharts(t *testing.T) {
	c := 1.4
	e := Ellipsoid{1, 1, c}
	p := 1.2
	for _, a := range []float64{0, 0.3, 0.6} {
		x := e.Point(p, 0)
		got, _ := e.First(x, e.Direction(x, a), 0.01)
		// in the chart: the unit vector with the angle a from the direction of q
		w := math.Sqrt(math.Cos(p)*math.Cos(p) + c*c*math.Sin(p)*math.Sin(p))
		v := []float64{-math.Sin(a) / w, math.Cos(a) / math.Sin(p)}
		want, _ := Conjugate(curvature.Spheroid(c), []float64{p, 0}, v, 6, 200)
		t.Logf("angle %.1f: %.8f in R^3, %.8f in the chart", a, got, want)
		near(t, "first conjugate point", got, want, 1e-6)
	}
}

// TestCusps: the conjugate loci of points of ellipsoids with three axes have four cusps. The first ellipsoid is that
// of the figure. For an umbilic point all geodesics meet again in one point after the same length.
func TestCusps(t *testing.T) {
	for _, c := range []struct {
		e    Ellipsoid
		p, q float64
	}{{Ellipsoid{1, 1.2, 1.5}, 1.1, 0.5}, {Ellipsoid{1, 1.2, 1.5}, 0.4, 2}, {Ellipsoid{2, 1.5, 1}, 1.2, 0.2}, {Ellipsoid{1, 1.1, 3}, 0.9, 0.7},
		// the ends of the three axes, and two points near the umbilic point below, which has p = 0.6351 and q = 0
		{Ellipsoid{1, 1.2, 1.5}, math.Pi / 2, 0}, {Ellipsoid{1, 1.2, 1.5}, math.Pi / 2, math.Pi / 2}, {Ellipsoid{1, 1.2, 1.5}, 0, 0},
		{Ellipsoid{1, 1.2, 1.5}, 0.7, 0}, {Ellipsoid{1, 1.2, 1.5}, 0.64, 0.01}} {
		x := c.e.Point(c.p, c.q)
		rho := c.e.Lengths(x, 180, 0.04)
		// every other direction: now a maximum can lie halfway between two directions with equal lengths
		var half []float64
		for i := 0; i < 180; i += 2 {
			half = append(half, rho[i])
		}
		lo, hi := bounds(rho)
		t.Logf("half axes %v, point (%.4f, %.4f, %.4f): lengths from %.5f to %.5f, %d cusps", c.e, x[0], x[1], x[2], lo, hi, Cusps(rho))
		if Cusps(rho) != 4 || Cusps(half) != 4 {
			t.Errorf("%d cusps, and %d with half of the directions", Cusps(rho), Cusps(half))
		}
	}
	// the umbilic points of 1, 1.2, 1.5 lie in the plane y = 0, with x^2 = a^2(a^2 - b^2)/(a^2 - c^2)
	e := Ellipsoid{1, 1.2, 1.5}
	u := math.Sqrt((1 - 1.44) / (1 - 2.25))
	x := [3]float64{u, 0, 1.5 * math.Sqrt(1-u*u)}
	var rho []float64
	worst := 0.0
	for i := range 60 {
		r, y := e.First(x, e.Direction(x, 2*math.Pi*float64(i)/60), 0.005)
		rho = append(rho, r)
		d := add(y, 1, x)
		worst = math.Max(worst, math.Sqrt(dot(d, d)))
	}
	lo, hi := bounds(rho)
	t.Logf("umbilic point (%.5f, 0, %.5f): lengths from %.8f to %.8f, at most %.1e from the point -x", x[0], x[2], lo, hi, worst)
	near(t, "umbilic point", worst, 0, 1e-6)
	near(t, "lengths at an umbilic point", hi-lo, 0, 1e-6)
}

// TestHundred is the Compute exercise: 100 geodesics on the ellipsoid with the half axes 1, 1.2 and 1.5. The least
// and the largest curvature are a^2/(b^2 c^2) and c^2/(a^2 b^2).
func TestHundred(t *testing.T) {
	e := Ellipsoid{1, 1.2, 1.5}
	kmin, kmax := math.Inf(1), 0.0
	for i := range 41 {
		for j := range 40 {
			k := e.Curvature(e.Point(math.Pi*float64(i)/40, math.Pi*float64(j)/20))
			kmin, kmax = math.Min(kmin, k), math.Max(kmax, k)
		}
	}
	near(t, "least curvature", kmin, 1/(1.44*2.25), 1e-12)
	near(t, "largest curvature", kmax, 2.25/1.44, 1e-12)
	frac := func(s float64) float64 { return s - math.Floor(s) }
	lo, hi, mean, change := math.Inf(1), 0.0, 0.0, 0.0
	for i := 1; i <= 100; i++ {
		x := e.Point(math.Acos(1-2*(float64(i)-0.5)/100), 2*math.Pi*frac(float64(i)*math.Sqrt2))
		v := e.Direction(x, 2*math.Pi*frac(float64(i)*math.Sqrt(3)))
		r, _ := e.First(x, v, 0.01)
		r2, _ := e.First(x, v, 0.005)
		change = math.Max(change, math.Abs(r-r2))
		lo, hi, mean = math.Min(lo, r), math.Max(hi, r), mean+r/100
	}
	t.Logf("100 geodesics: from %.5f to %.5f, mean %.5f; the bounds are %.5f and %.5f; half the step changes at most %.1e",
		lo, hi, mean, math.Pi/math.Sqrt(kmax), math.Pi/math.Sqrt(kmin), change)
	if lo < math.Pi/math.Sqrt(kmax) || hi > math.Pi/math.Sqrt(kmin) {
		t.Error("a length outside of the bounds")
	}
	near(t, "half the step", change, 0, 1e-7)
}

func bounds(a []float64) (lo, hi float64) {
	lo, hi = a[0], a[0]
	for _, x := range a {
		lo, hi = math.Min(lo, x), math.Max(hi, x)
	}
	return lo, hi
}
