package variational

import (
	"math"
	"testing"
)

const g = 9.81

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.9g, want %.9g", name, got, want)
	}
}

func integral(f func(float64) float64, a, b float64) float64 {
	n := 20000
	h, s := (b-a)/float64(n), 0.0
	for i := 0; i < n; i++ {
		s += f(a + (float64(i)+0.5)*h)
	}
	return s * h
}

// cycloidTime is the descent time from the parameter t0 to t1 on the cycloid
// of radius r, from rest at t0.
func cycloidTime(r, t0, t1 float64, n int) float64 {
	w := t1 - t0
	return DescentTime(
		func(s float64) float64 { return r * w * (1 - math.Cos(t0+w*s)) },
		func(s float64) float64 { return r * w * math.Sin(t0+w*s) },
		func(s float64) float64 { return r * (math.Cos(t0) - math.Cos(t0+w*s)) },
		g, n)
}

func lineTime(a, b float64, n int) float64 {
	return DescentTime(
		func(s float64) float64 { return a },
		func(s float64) float64 { return b },
		func(s float64) float64 { return b * s }, g, n)
}

func TestDescentTimes(t *testing.T) {
	near(t, "line", lineTime(math.Pi, 2, 2000), 1.18904, 5e-6)
	near(t, "line formula", math.Sqrt((math.Pi*math.Pi+4)/g), 1.18904, 5e-6)
	near(t, "cycloid formula", math.Pi/math.Sqrt(g), 1.00303, 5e-6)
	// The cycloid with the parameter th = pi sqrt(s), so y'(0) = pi^2/2 > 0.
	near(t, "cycloid", DescentTime(
		func(s float64) float64 {
			return (1 - math.Cos(math.Pi*math.Sqrt(s))) * math.Pi / (2 * math.Sqrt(s))
		},
		func(s float64) float64 { return math.Sin(math.Pi*math.Sqrt(s)) * math.Pi / (2 * math.Sqrt(s)) },
		func(s float64) float64 { return 1 - math.Cos(math.Pi*math.Sqrt(s)) }, g, 2000), 1.00303, 5e-6)
	near(t, "ratio", 1.18904/1.00303, 1.185, 5e-4)
	// Circular arc with a vertical tangent at the start, center (R, 0).
	R := (math.Pi*math.Pi + 4) / (2 * math.Pi)
	ph := math.Acos(1 - math.Pi/R)
	near(t, "R", R, 2.20742, 5e-6)
	near(t, "arc end x", R*(1-math.Cos(ph)), math.Pi, 1e-12)
	near(t, "arc end y", R*math.Sin(ph), 2, 1e-12)
	arc := DescentTime(
		func(s float64) float64 { return R * ph * math.Sin(ph*s) },
		func(s float64) float64 { return R * ph * math.Cos(ph*s) },
		func(s float64) float64 { return R * math.Sin(ph*s) }, g, 2000)
	near(t, "arc", arc, 1.02848, 5e-6)
	// The parabola y = 2 sqrt(x/pi), by x = pi s^2, y = 2 s.
	par := DescentTime(
		func(s float64) float64 { return 2 * math.Pi * s },
		func(s float64) float64 { return 2 },
		func(s float64) float64 { return 2 * s }, g, 2000)
	near(t, "parabola", par, 1.01287, 5e-6)
}

func TestCycloidArc(t *testing.T) {
	th, r := CycloidArc(math.Pi, 2)
	near(t, "th", th, math.Pi, 1e-9)
	near(t, "r", r, 1, 1e-9)
	th, r = CycloidArc(1, 1)
	near(t, "th(1,1)", th, 2.412011, 5e-7)
	near(t, "r(1,1)", r, 0.572917, 5e-7)
	near(t, "T(1,1)", th*math.Sqrt(r/g), 0.582895, 5e-7)
	near(t, "line(1,1)", lineTime(1, 1, 2000), 0.638551, 5e-7)
	th, r = CycloidArc(5, 1)
	near(t, "th(5,1)", th, 4.594586, 5e-7)
	near(t, "r(5,1)", r, 0.894830, 5e-7)
	near(t, "lowest", 2*r, 1.789660, 5e-7)
	near(t, "T(5,1)", th*math.Sqrt(r/g), 1.387657, 5e-7)
	near(t, "line(5,1)", lineTime(5, 1, 2000), 2.302328, 5e-7)
	near(t, "end x", r*(th-math.Sin(th)), 5, 1e-9)
}

func TestFirstIntegral(t *testing.T) {
	// y(1 + y'^2) = 2r on the cycloid.
	for _, th := range []float64{0.1, 1, 2, 3, 4, 6} {
		dy := math.Sin(th) / (1 - math.Cos(th))
		near(t, "y(1+y'^2)", (1-math.Cos(th))*(1+dy*dy), 2, 1e-9)
	}
}

func TestTautochrone(t *testing.T) {
	want := math.Pi * math.Sqrt(1/g)
	near(t, "half swing", want, 1.00303, 5e-6)
	for _, t0 := range []float64{0.5, 1, 2, 3} {
		near(t, "tautochrone", cycloidTime(1, t0, math.Pi, 4000), want, 1e-6)
	}
}

func area(c, l float64) float64 {
	return 2 * math.Pi * c * (l + c/2*math.Sinh(2*l/c))
}

func TestCatenary(t *testing.T) {
	c, c1, ok := Catenaries(0.5)
	if !ok {
		t.Fatal("no catenary at 0.5")
	}
	near(t, "c", c, 0.848338, 5e-7)
	near(t, "c1", c1, 0.235095, 5e-7)
	near(t, "through", c*math.Cosh(0.5/c), 1, 1e-12)
	near(t, "through", c1*math.Cosh(0.5/c1), 1, 1e-12)
	near(t, "A", area(c, 0.5), 5.991797, 5e-7)
	near(t, "A integral", integral(func(x float64) float64 {
		y, d := c*math.Cosh(x/c), math.Sinh(x/c)
		return 2 * math.Pi * y * math.Sqrt(1+d*d)
	}, -0.5, 0.5), 5.991797, 5e-7)
	near(t, "A1", area(c1, 0.5), 6.845655, 5e-7)
	near(t, "disks", 2*math.Pi, 6.283185, 5e-7)
	c, _, _ = Catenaries(0.6)
	near(t, "A(0.6)", area(c, 0.6), 6.999643, 5e-7)
	us := bisect(func(u float64) float64 { return u*math.Tanh(u) - 1 }, 1, 2)
	near(t, "u*", us, 1.199679, 5e-7)
	near(t, "l*", us/math.Cosh(us), 0.662743, 5e-7)
	if _, _, ok := Catenaries(0.66274); !ok {
		t.Error("catenary expected at 0.66274")
	}
	if _, _, ok := Catenaries(0.66275); ok {
		t.Error("catenary at 0.66275")
	}
}

// secondVariation is the integral of h'^2 - h^2 for h = sin(pi t/T).
func secondVariation(T float64) float64 {
	return integral(func(x float64) float64 {
		s, c := math.Sincos(math.Pi * x / T)
		return math.Pi*math.Pi/(T*T)*c*c - s*s
	}, 0, T)
}

func TestSecondVariation(t *testing.T) {
	near(t, "T=1", secondVariation(1), 4.434802, 5e-7)
	near(t, "T=4", secondVariation(4), -0.766299, 5e-7)
	if secondVariation(3.1) <= 0 || secondVariation(3.2) >= 0 {
		t.Error("no change of sign between 3.1 and 3.2")
	}
	near(t, "T=pi", secondVariation(math.Pi), 0, 1e-9)
	for _, T := range []float64{1, 4} {
		q := func(x float64) float64 { return math.Sin(x) / math.Sin(T) }
		s := integral(func(x float64) float64 {
			d := math.Cos(x) / math.Sin(T)
			return (d*d - q(x)*q(x)) / 2
		}, 0, T)
		near(t, "action", s, map[float64]float64{1: 0.321046, 4: 0.431846}[T], 5e-7)
		near(t, "cot", s, 0.5/math.Tan(T), 1e-7)
	}
	near(t, "varied action T=4", 0.431846-0.766299/2, 0.048696, 5e-7)
	near(t, "varied action T=1", 0.321046+4.434802/2, 2.538447, 5e-7)
}

func id(q float64) float64  { return q }
func one(q float64) float64 { return 1 }

func oscillatorError(T float64, n int) (float64, int, []float64, error) {
	q, neg, err := DiscretePath(id, one, 0, 1, T, n)
	if err != nil {
		return 0, 0, nil, err
	}
	e := 0.0
	for j, v := range q {
		e = math.Max(e, math.Abs(v-math.Sin(T*float64(j)/float64(n))/math.Sin(T)))
	}
	return e, neg, q, nil
}

func TestDiscreteOscillator(t *testing.T) {
	half := func(q float64) float64 { return q * q / 2 }
	for _, c := range []struct {
		T        float64
		n, neg   int
		err, act float64
	}{
		{1, 10, 0, 6.58e-5, 0.320351},
		{1, 200, 0, 1.65e-7, 0.321045},
		{4, 10, 1, 3.58e-2, 0.400418},
		{4, 200, 1, 9.05e-5, 0.431766},
	} {
		e, neg, q, err := oscillatorError(c.T, c.n)
		if err != nil {
			t.Fatal(err)
		}
		s := DiscreteAction(half, q, c.T/float64(c.n))
		if neg != c.neg {
			t.Errorf("negative pivots %d, want %d", neg, c.neg)
		}
		near(t, "error", e, c.err, 0.006*c.err)
		near(t, "discrete action", s, c.act, 5e-7)
	}
	e, _, _, _ := oscillatorError(1, 200)
	if e > 1e-4 {
		t.Errorf("error %g", e)
	}
}

func TestDiscretePendulum(t *testing.T) {
	v := bisect(func(v float64) float64 { return Shoot(math.Sin, 0, v, 2, 2000) - 1 }, 0.5, 1.9)
	mid := Shoot(math.Sin, 0, v, 1, 1000)
	near(t, "v", v, 0.996148, 5e-7)
	near(t, "q(1)", mid, 0.844485, 5e-7)
	for _, c := range []struct {
		n       int
		mid, v0 float64
	}{
		{20, 0.844864, 0.995157},
		{200, 0.844489, 0.996138},
	} {
		q, neg, err := DiscretePath(math.Sin, math.Cos, 0, 1, 2, c.n)
		if err != nil || neg != 0 {
			t.Fatal(err, neg)
		}
		h := 2 / float64(c.n)
		near(t, "discrete q(1)", q[c.n/2], c.mid, 5e-7)
		near(t, "discrete v", (q[1]-q[0])/h+h/2*math.Sin(q[0]), c.v0, 5e-7)
	}
}

func TestRefract(t *testing.T) {
	x, T := Refract(1, 1, 2, 1, 0.75)
	s1, s2 := x/math.Hypot(x, 1), (2-x)/math.Hypot(2-x, 1)
	near(t, "x", x, 1.270505, 5e-7)
	near(t, "sin1", s1, 0.785794, 5e-7)
	near(t, "sin2", s2, 0.589345, 5e-7)
	near(t, "ratio", s1/s2, 4.0/3, 1e-10)
	near(t, "time", T, 3.267251, 5e-7)
	near(t, "straight", math.Sqrt2+math.Sqrt2/0.75, 3.299832, 5e-7)
}

func TestJacobiKepler(t *testing.T) {
	// Jacobi length of the orbit E = -0.28, a = 25/14, e = 0.44, by the
	// eccentric anomaly u: r = a(1 - e cos u), ds = a sqrt(1 - e^2 cos^2 u) du.
	a, e, E := 25.0/14, 0.44, -0.28
	l := integral(func(u float64) float64 {
		r := a * (1 - e*math.Cos(u))
		return math.Sqrt(2*(E+1/r)) * a * math.Sqrt(1-e*e*math.Cos(u)*math.Cos(u))
	}, 0, 2*math.Pi)
	near(t, "Jacobi length", l, 8.396260, 5e-7)
	near(t, "2 pi sqrt a", 2*math.Pi*math.Sqrt(a), 8.396260, 5e-7)
	period := 2 * math.Pi * math.Sqrt(a*a*a)
	near(t, "period", period, 14.993321, 5e-7)
	near(t, "action", 8.396260+0.28*14.993321, 12.594390, 5e-7)
	near(t, "boundary radius", 1/0.28, 3.571429, 5e-7)
	near(t, "rmax", a*(1+e), 2.571429, 5e-7)
	near(t, "speed at 1", math.Sqrt(2*(E+1)), 1.2, 1e-12)
}

func TestIsoperimetric(t *testing.T) {
	near(t, "half disk", math.Pi/2, 1.570796, 5e-7)
	near(t, "rectangle", math.Pi*math.Pi/8, 1.233701, 5e-7)
}

func TestNotStationary(t *testing.T) {
	// S(t + s t(1-t)) = 1/3 - s/12 + 3 s^2/20 for the oscillator on [0, 1].
	act := func(s float64) float64 {
		return integral(func(x float64) float64 {
			d, q := 1+s*(1-2*x), x+s*x*(1-x)
			return (d*d - q*q) / 2
		}, 0, 1)
	}
	for _, s := range []float64{-1, 0, 5.0 / 18, 1} {
		near(t, "S(s)", act(s), 1.0/3-s/12+3*s*s/20, 1e-8)
	}
	near(t, "least", act(5.0/18), 0.321759, 5e-7)
	near(t, "least formula", 1.0/3-5.0/432, 0.321759, 5e-7)
}

func TestChecks(t *testing.T) {
	th, r := CycloidArc(math.Pi/2-1, 1)
	near(t, "quarter th", th, math.Pi/2, 1e-9)
	near(t, "quarter time", th*math.Sqrt(r/g), 0.501517, 5e-7)
	h := func(x float64) float64 {
		s, c := math.Sincos(math.Pi * x / 2)
		return math.Pi*math.Pi/4*c*c - s*s
	}
	near(t, "I, k=2", integral(h, 0, 4), 2.934802, 5e-7)
	near(t, "action, k=2", integral(h, 0, 4)/2, 1.467401, 5e-7)
	near(t, "action, k=1", secondVariation(4)/2, -0.383150, 5e-7)
	near(t, "critical angle", math.Asin(0.75)*180/math.Pi, 48.590, 5e-4)
	near(t, "constraint", integral(func(x float64) float64 { return 6 * x * (1 - x) }, 0, 1), 1, 1e-8)
}

func TestErrorOrder(t *testing.T) {
	for _, T := range []float64{1, 4} {
		a, _, _, _ := oscillatorError(T, 10)
		b, _, _, _ := oscillatorError(T, 200)
		near(t, "ratio over 400", a/b/400, 1, 0.02)
	}
}
