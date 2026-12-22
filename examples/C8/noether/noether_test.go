package noether

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C8/kepler"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.12g, want %.12g within %g", what, got, want, tol)
	}
}

// the three bodies of ex:symn-three-bodies
var (
	m3 = []float64{3, 2, 1}
	x3 = []kepler.Vec{{0, 0, 0}, {2, 1, 0}, {-1, 2, 1}}
	v3 = []kepler.Vec{{0, 0, 0}, {-1, 1, 0}, {-1, 0, 1}}
)

func TestThreeBodies(t *testing.T) {
	p, l, k, e := Integrals(m3, x3, v3, 0, Gravity(m3))
	t.Log(p, l, k, e)
	for i := range p {
		near(t, "momentum", p[i], []float64{-3, 2, 1}[i], 0)
		near(t, "angular momentum", l[i], []float64{2, 0, 8}[i], 0)
		near(t, "center", k[i], []float64{3, 4, 1}[i], 0)
	}
	near(t, "energy", e, 3-6/math.Sqrt(5)-3/math.Sqrt(6)-2/math.Sqrt(11), 1e-14)
	near(t, "energy", e, -1.51105, 5e-6)
	var l3, e3 []float64
	for _, n := range []int{250, 500, 1000} {
		dp, dl, dk, de := Errors(m3, x3, v3, 5/float64(n), n)
		t.Log(n, dp, dl, dk, de)
		near(t, "momentum is kept", dp, 0, 1e-12)
		near(t, "center is kept", dk, 0, 1e-12)
		l3, e3 = append(l3, dl), append(e3, de)
	}
	for i, w := range []float64{8.83e-9, 4.84e-10, 2.86e-11} {
		near(t, "printed error of M", l3[i], w, 0.006*w)
	}
	for i, w := range []float64{1.76e-8, 1.21e-9, 7.91e-11} {
		near(t, "printed error of E", e3[i], w, 0.006*w)
	}
	for i := 0; i < 2; i++ {
		a, b := l3[i]/l3[i+1], e3[i]/e3[i+1]
		t.Log("factors", a, b)
		near(t, "printed factor of M", a, []float64{18.2, 16.9}[i], 0.05)
		near(t, "printed factor of E", b, []float64{14.6, 15.3}[i], 0.05)
	}
}

// TestLongRun shows that the error of the angular momentum falls faster on a
// longer run with nearer passes: a drift of order h^5 then hides the order 4.
func TestLongRun(t *testing.T) {
	_, a, _, _ := Errors(m3, x3, v3, 0.02, 500)
	_, b, _, _ := Errors(m3, x3, v3, 0.01, 1000)
	t.Log("long run", a, b, a/b)
	near(t, "factor on the long run", a/b, 28.3, 0.05)
}

func TestSpherical(t *testing.T) {
	// start at the height of the center with the horizontal velocity 1
	const h = 0.001
	y := []float64{1, 0, 0, 0, 1, 0}
	low, tLow, phi := 0.0, 0.0, 0.0
	last := 0.0
	for i := 1; i <= 40000; i++ {
		y = RK4(Spherical, y, h)
		near(t, "M_z", y[0]*y[4]-y[1]*y[3], 1, 1e-8)
		near(t, "length", y[0]*y[0]+y[1]*y[1]+y[2]*y[2], 1, 1e-8)
		if y[2] > 1e-9 {
			t.Fatal("above the center")
		}
		d := math.Atan2(y[1], y[0])
		phi += math.Remainder(d-last, 2*math.Pi)
		last = d
		if y[2] < low && tLow == 0 {
			low = y[2]
		} else if tLow == 0 {
			tLow = float64(i) * h
			t.Log("lowest", low, "at", tLow, "phi", phi)
		}
	}
	u := (math.Sqrt(17) - 1) / 4
	t.Log("cos", u, "angle", math.Acos(u), math.Acos(u)*180/math.Pi)
	near(t, "lowest", -low, u, 1e-6)
	near(t, "angle in degrees", math.Acos(u)*180/math.Pi, 38.67, 0.005)
	// the period of theta and the turn of phi by the midpoint rule after the
	// substitution u = u2 sin^2 s
	n, period, turn := 2000, 0.0, 0.0
	u3 := (1 + math.Sqrt(17)) / 4
	for i := 0; i < n; i++ {
		s := (float64(i) + 0.5) * math.Pi / 2 / float64(n)
		w := u * math.Sin(s) * math.Sin(s)
		d := 4 * math.Pi / 2 / float64(n) / math.Sqrt(2*(w+u3))
		period += d
		turn += d / (1 - w*w)
	}
	t.Log("period", period, "turn", turn, turn*180/math.Pi)
	near(t, "period", period, 3.4731, 5e-5)
	near(t, "turn in degrees", turn*180/math.Pi, 279.5, 0.05)
	near(t, "time to the lowest point", tLow, period/2, 2e-3)
}

func TestScrew(t *testing.T) {
	y := []float64{0, 0.2, 1, 0.8}
	i0 := y[2] + y[3]/2
	for i := 0; i < 20000; i++ {
		y = RK4(Screw, y, 0.001)
		near(t, "screw integral", y[2]+y[3]/2, i0, 1e-9)
	}
}

func TestSimilar(t *testing.T) {
	// the running orbit, r = 1 and v = 1.2, and the same orbit scaled
	a := Radial(1, 1.2, 2000)
	near(t, "running period", a, 14.993321, 5e-7)
	for _, c := range []float64{1.44, 2.25} {
		b := Radial(c, 1.2/math.Sqrt(c), 2000)
		t.Log(c, a, b, b/a)
		near(t, "ratio of periods", b/a, math.Pow(c, 1.5), 1e-9)
		if c == 2.25 {
			near(t, "printed period", b, 50.60246, 5e-6)
		}
	}
}

func TestVirial(t *testing.T) {
	period := 2 * math.Pi * math.Pow(1/0.56, 1.5)
	const steps = 4000 // steps in one period
	h := period / steps
	s := kepler.State{X: kepler.Vec{1, 0, 0}, V: kepler.Vec{0, 1.2, 0}}
	f := func(s kepler.State) (float64, float64) { return s.V.Dot(s.V), 1 / s.X.Norm() }
	var kin, pot, worst float64
	k0, p0 := f(s)
	for i := 1; i <= 40*steps; i++ {
		s = kepler.Step(kepler.Newton(1), s, h)
		k1, p1 := f(s)
		kin, pot = kin+h*(k0+k1)/2, pot+h*(p0+p1)/2
		k0, p0 = k1, p1
		time := float64(i) * h
		d := math.Abs(kin-pot) / time
		if b := 0.44 * math.Sqrt(1/0.56) / time; d > b+1e-6 {
			t.Fatal("bound", time, d, b)
		}
		if i > 20*steps {
			worst = math.Max(worst, d)
		}
		if i == 20*steps || i == steps {
			t.Log("averages", i/steps, kin/time, pot/time)
			near(t, "2T", kin/time, 0.56, 1e-6)
			near(t, "-U", pot/time, 0.56, 1e-6)
		}
	}
	t.Log("worst after 20 periods", worst, 0.44*math.Sqrt(1/0.56))
	near(t, "worst", worst, 0, 0.002)
}

func TestSameEnergy(t *testing.T) {
	// the four orbits of energy -0.28 of the figure, by their nearest distance
	for _, r := range []float64{25.0 / 14, 1.3, 1, 0.5} {
		v := math.Sqrt(2 * (1/r - 0.28))
		o := kepler.OrbitElements(1, 1, kepler.Vec{r, 0, 0}, kepler.Vec{0, v, 0})
		near(t, "energy", o.E, -0.28, 1e-14)
		near(t, "axis", o.Axis, 1.785714, 5e-7)
		near(t, "period", o.Period, 14.993321, 5e-7)
		near(t, "eccentricity", o.Ecc, 1-r*0.56, 1e-7)
	}
}

func TestRestricted(t *testing.T) {
	const mu = 0.01
	want := [5][3]float64{
		{0.848079, 0, -1.583821}, {1.146765, 0, -1.577160}, {-1.004167, 0, -1.504999},
		{0.49, 0.866025, -1.495050}, {0.49, -0.866025, -1.495050},
	}
	for i, p := range Equilibria(mu) {
		g1, g2 := effectiveGradient(mu, p[0], p[1])
		near(t, "gradient", math.Hypot(g1, g2), 0, 1e-12)
		near(t, "first coordinate", p[0], want[i][0], 5.1e-7)
		near(t, "second coordinate", p[1], want[i][1], 5.1e-7)
		near(t, "energy", Effective(mu, p[0], p[1]), want[i][2], 5.1e-7)
	}
	y := []float64{0.3, 0, 0, 1.5}
	e := Jacobi(mu, y)
	for i := 0; i < 20000; i++ {
		y = RK4(Restricted(mu), y, 0.0005)
	}
	t.Log("Jacobi", e, y)
	near(t, "Jacobi", Jacobi(mu, y), e, 1e-9)
}
