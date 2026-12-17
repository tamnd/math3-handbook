package manifold

import (
	"math"
	"testing"
)

// The inverse of f(x, y) = (x/2, 2y - 7x^2/4) is (2x, y/2 + 7x^2/2). Its
// unstable manifold at 0 is the stable set y = x^2 of f.
func TestParabola(t *testing.T) {
	g := func(z Vec) Vec { return Vec{2 * z[0], z[1]/2 + 3.5*z[0]*z[0]} }
	J := Jacobian(g, Vec{})
	l1, l2, v1, _, ok := Eigen(J)
	if !ok || math.Abs(l1-2) > 1e-8 || math.Abs(l2-0.5) > 1e-8 || math.Abs(math.Abs(v1[0])-1) > 1e-8 {
		t.Fatalf("eigen: %v %v %v %v", l1, l2, v1, ok)
	}
	for _, s := range []float64{1e-3, -1e-3} {
		c, err := Unstable(g, Vec{}, Vec{1, 0}, l1, s, 0.01, 11, 20)
		if err != nil {
			t.Fatal(err)
		}
		end := c[len(c)-1]
		if math.Abs(end[0]) < 2 {
			t.Errorf("branch ends at %v", end)
		}
		for _, z := range c {
			if d := math.Abs(z[1] - z[0]*z[0]); d > 1e-6 {
				t.Fatalf("|y - x^2| = %g at %v", d, z)
			}
		}
	}
}

// The unstable manifold of the saddle p+ of the Hénon map: the image of
// each point lies on the computed curve, which winds through the attractor.
func TestHenon(t *testing.T) {
	a, b := 1.4, 0.3
	f := Henon(a, b)
	p := HenonFixed(a, b)
	if q := f(p); Dist(q, p) > 1e-14 {
		t.Fatalf("not fixed: %v", q)
	}
	l1, l2, v1, _, ok := Eigen(Jacobian(f, p))
	if !ok || math.Abs(l1+1.9237) > 1e-4 || math.Abs(l2-0.1559) > 1e-4 {
		t.Fatalf("eigenvalues %v %v", l1, l2)
	}
	c, err := Unstable(f, p, v1, l1, 1e-4, 0.002, 10, 30)
	if err != nil {
		t.Fatal(err)
	}
	c2, err := Unstable(f, p, v1, l1, -1e-4, 0.002, 10, 30)
	if err != nil {
		t.Fatal(err)
	}
	t.Logf("points %d, length %g", len(c), Length(c))
	if L := Length(c); L < 10 {
		t.Errorf("length %g", L)
	}
	// images of the first part of the curve lie on the curve
	worst := 0.0
	for i := 0; i < len(c)/2; i += 25 {
		z := c[i]
		worst = math.Max(worst, DistToCurve(f(f(z)), c))
	}
	if worst > 3e-3 {
		t.Errorf("invariance error %g", worst)
	}
	// a point of the attractor, after many steps, lies near the curve
	z := Vec{0, 0}
	for i := 0; i < 1000; i++ {
		z = f(z)
	}
	if d := math.Min(DistToCurve(z, c), DistToCurve(z, c2)); d > 0.01 {
		t.Errorf("attractor point %v at distance %g", z, d)
	}
}

func TestMelnikovDuffing(t *testing.T) {
	gamma, delta, omega := 0.3, 0.25, 1.0
	f := func(z Vec) Vec { return Vec{z[1], z[0] - z[0]*z[0]*z[0]} }
	g := func(z Vec, t float64) Vec { return Vec{0, gamma*math.Cos(omega*t) - delta*z[1]} }
	for _, t0 := range []float64{0, 0.5, 1.3, 2, 4} {
		m := Melnikov(f, g, DuffingLoop, t0, 40, 4000)
		if e := Duffing(gamma, delta, omega, t0); math.Abs(m-e) > 1e-10 {
			t.Errorf("M(%v) = %v, want %v", t0, m, e)
		}
	}
	zs := Zeros(func(t0 float64) float64 { return Duffing(gamma, delta, omega, t0) }, 0, 2*math.Pi, 100)
	s := 4 * delta * math.Cosh(math.Pi*omega/2) / (3 * math.Sqrt2 * math.Pi * gamma * omega)
	want := []float64{math.Asin(s), math.Pi - math.Asin(s)}
	if len(zs) != 2 || math.Abs(zs[0]-want[0]) > 1e-12 || math.Abs(zs[1]-want[1]) > 1e-12 {
		t.Errorf("zeros %v, want %v", zs, want)
	}
	// below the threshold there is no zero
	if zs := Zeros(func(t0 float64) float64 { return Duffing(0.15, delta, omega, t0) }, 0, 2*math.Pi, 100); len(zs) != 0 {
		t.Errorf("zeros %v for small forcing", zs)
	}
}

// The forced pendulum θ” + sin θ = εγ cos ωt has M(t0) = 2πγ sech(πω/2) cos ωt0.
func TestMelnikovPendulum(t *testing.T) {
	f := func(z Vec) Vec { return Vec{z[1], -math.Sin(z[0])} }
	g := func(z Vec, t float64) Vec { return Vec{0, math.Cos(t)} }
	q := func(t float64) Vec { return Vec{2 * math.Atan(math.Sinh(t)), 2 / math.Cosh(t)} }
	for _, t0 := range []float64{0, 0.7, 2} {
		m := Melnikov(f, g, q, t0, 40, 4000)
		if e := 2 * math.Pi / math.Cosh(math.Pi/2) * math.Cos(t0); math.Abs(m-e) > 1e-10 {
			t.Errorf("M(%v) = %v, want %v", t0, m, e)
		}
	}
}

func TestErrors(t *testing.T) {
	if _, err := Unstable(Henon(1.4, 0.3), Vec{}, Vec{1, 0}, 0.5, 1e-3, 0.1, 3, 5); err != ErrNotSaddle {
		t.Errorf("err = %v", err)
	}
	if _, _, _, _, ok := Eigen([2][2]float64{{0, -1}, {1, 0}}); ok {
		t.Error("rotation has real eigenvalues")
	}
}
