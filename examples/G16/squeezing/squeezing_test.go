package squeezing

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

func TestShadow(t *testing.T) {
	for _, a := range []float64{0, 1, 2} {
		g := func(q1, q2 float64) float64 { return a*q2 + 4*q1*q1 }
		near(t, "shadow area", ShadowArea(g, 1200), math.Pi*math.Sqrt(1+a*a), 2e-4)
	}
	wild := func(q1, q2 float64) float64 { return math.Sin(5*q1*q2) + q2*q2 }
	if ShadowArea(wild, 1200) < math.Pi {
		t.Error("a shear has a shadow smaller than pi")
	}
	// The slice at q1 = .9 for a = 0: distance of the two boundary curves.
	least := math.Inf(1)
	y := 4*0.81 + math.Sqrt(0.19)
	for q := 0.7; q < 1; q += 1e-5 {
		least = min(least, math.Hypot(q-0.9, 4*q*q-math.Sqrt(1-q*q)-y))
	}
	near(t, "thickness", least, 0.0823, 1e-4)
	top := 0.0
	for q := 0.0; q < 1; q += 1e-4 {
		top = max(top, 4*q*q+math.Sqrt(1-q*q))
	}
	near(t, "top of the strip", top, 4.0625, 1e-6)
}

func TestLinearFlows(t *testing.T) {
	// The shadow of p1 -> p1 + t q2 is an ellipse of the area pi sqrt(1+t^2).
	near(t, "ellipse", ShadowArea(func(_, q2 float64) float64 { return 3 * q2 }, 1200), math.Pi*math.Sqrt(10), 1e-3)
	near(t, "volume", math.Pi*math.Pi/2, 4.93, 0.005)
}

func TestSlowFunction(t *testing.T) {
	a, w, m := math.Pi*1.44, 0.2, 3.5
	near(t, "area", a, 4.524, 5e-4)
	near(t, "integral", a-3*w, 3.924, 5e-4)
	f := func(u float64) float64 { return Frequency(u, a, w, m) }
	near(t, "maximum", Integral(f, 0, a, 100000), m, 1e-8)
	theta := 0.0
	for u := 0.0; u < a; u += 1e-3 {
		theta = max(theta, f(u))
	}
	near(t, "theta", theta, 0.892, 5e-4)
	near(t, "period", 1/theta, 1.121, 5e-4)
}

func TestConstants(t *testing.T) {
	c := Choose(3.5, 0.2, 0.5, 2)
	near(t, "l", c.L, 0.0948, 5e-5)
	near(t, "C", c.C, 62.28, 5e-3)
	near(t, "S0", c.S0, 0.0252, 5e-5)
	near(t, "beta", c.Beta, 0.0396, 5e-5)
	near(t, "rho^2", c.Rho2, 16.71, 5e-3)
	near(t, "bound", math.Pi*c.Rho2, 52.49, 5e-3)
	near(t, "kappa", c.Kappa, 0.4, 1e-12)
	p := math.Pi + 0.2
	near(t, "slope", p, 3.3416, 5e-5)
	near(t, "f joins the line", Growth(1+c.L-1e-12, 3.5, 0.2), p*(1+c.L), 1e-7)
	for s := 1.0; s < 1.2; s += 1e-3 {
		if Growth(s, 3.5, 0.2) < p*s-1e-9 {
			t.Fatal("f is below the line at", s)
		}
	}
	near(t, "beta for delta 1, m 4", Choose(4, 0.2, 1, 2).Beta, 0.240, 5e-4)
}

func random(n, bigN, from int, r *rand.Rand) Loop {
	x := NewLoop(n, bigN)
	for j := range x {
		for k := from; k <= bigN; k++ {
			s := 1 / math.Pow(max(1, math.Abs(float64(k))), 2*r.Float64())
			x[j][k+bigN] = complex(s*r.NormFloat64(), s*r.NormFloat64())
		}
	}
	return x
}

func TestFourthPowers(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for i := 0; i < 10000; i++ {
		x := random(1+i%2, 1+i%6, 1, r)
		s := x.Action() / math.Pi
		if q := x.Fourth(4*6+1) / (s * s); q > 1+1e-12 {
			t.Fatal("quotient above 1:", q)
		}
	}
	x := NewLoop(1, 2)
	x[0][3], x[0][4] = 1, 1
	near(t, "fourth power", x.Fourth(9), 6, 1e-12)
	near(t, "right side", math.Pow(x.Action()/math.Pi, 2), 9, 1e-12)
	for s := 2; s < 200; s++ {
		w := 0.0
		for k := 1; k < s; k++ {
			w += 1 / float64(k*(s-k))
		}
		if w > 1+1e-12 {
			t.Error("weight above 1 for", s)
		}
	}
}

func TestActions(t *testing.T) {
	for k, want := range map[int]float64{1: math.Pi, -1: -math.Pi, 2: 2 * math.Pi} {
		x := NewLoop(1, 2)
		x[0][k+2] = 1
		near(t, "action", x.Action(), want, 1e-12)
		s, steps := 0.0, 4000 // the integral of p dq as a sum
		for i := 0; i < steps; i++ {
			a, b := x.At(float64(i) / float64(steps))[0], x.At(float64(i+1) / float64(steps))[0]
			s += (imag(a) + imag(b)) / 2 * (real(b) - real(a))
		}
		near(t, "integral of p dq", s, want, 1e-4)
	}
	x := NewLoop(1, 1)
	x[0][0], x[0][1], x[0][2] = 1, 3, 2
	near(t, "action of the check", x.Action(), 3*math.Pi, 1e-12)
}

func TestGradient(t *testing.T) {
	p := Planar{4, 0.5, 0.2}
	r := rand.New(rand.NewSource(2))
	for i := 0; i < 20; i++ {
		x := random(1, 8, -8, r)
		for j := range x[0] {
			x[0][j] *= 0.2
		}
		g := p.Gradient(x)
		for j := range g {
			const h = 1e-5
			d := (p.Value(Shift(x, j, h)) - p.Value(Shift(x, j, -h))) / (2 * h)
			if k := j/2 - 8; k != 0 {
				d /= 2 * math.Pi * math.Abs(float64(k))
			}
			near(t, "gradient", g[j], d, 2e-5)
		}
	}
}

func TestOrbit(t *testing.T) {
	round := Planar{4, 0.5, 0}
	s, v := round.RayMaximum(8)
	near(t, "ray", s, 0.46, 1e-9)
	near(t, "value on the ray", v, 0.60255, 1e-5)
	near(t, "radius for c = 0", cmplx.Abs(round.Orbit(8)[0][9]), 0.460402, 1e-6)
	near(t, "value for c = 0", round.Value(round.Orbit(8)), 0.602557, 1e-6)
	p := Planar{4, 0.5, 0.2}
	x := p.Orbit(8)
	for _, r := range p.Residual(x) {
		near(t, "residual", r, 0, 1e-10)
	}
	near(t, "value", p.Value(x), 0.606893, 1e-6)
	near(t, "x_1", cmplx.Abs(x[0][9]), 0.461327, 1e-6)
	near(t, "x_0", real(x[0][8]), -0.043315, 1e-6)
	near(t, "x_2", cmplx.Abs(x[0][10]), 0.021657, 1e-6)
	top := 0.0
	for i := 0; i < 1000; i++ {
		top = max(top, cmplx.Abs(x.At(float64(i) / 1000)[0]))
	}
	near(t, "largest radius", top, 0.48497, 1e-5)
	z := x.At(0)[0]
	near(t, "return", cmplx.Abs(p.Flow(z, 4000)-z), 0, 1e-8)
}

func TestPackings(t *testing.T) {
	r2 := []float64{1, 1. / 2, 1. / 2, 1. / 2, 2. / 5, 2. / 5, 3. / 8, 6. / 17, 1. / 3}
	want := []float64{1, 1. / 2, 3. / 4, 1, 4. / 5, 24. / 25, 63. / 64, 288. / 289, 1}
	for i, r := range r2 {
		k := float64(i + 1)
		near(t, "fraction", k*r*r, want[i], 1e-12)
		if k > 1 && want[i] > k/4+1e-12 {
			t.Error("two ball bound fails for", k)
		}
	}
}
