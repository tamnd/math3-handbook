package flows

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func dist(a, b Point) float64 { return math.Hypot(a[0]-b[0], a[1]-b[1]) }

func TestTorusFixedPoints(t *testing.T) {
	h, x := Torus(0.06)
	for _, z := range []Point{{0, 0}, {0.5, 0}, {0, 0.5}, {0.5, 0.5}} {
		if d := dist(Flow(x, z, 50), z); d > 1e-12 {
			t.Errorf("critical point %v moves by %g", z, d)
		}
	}
	// Away from the four critical points each point moves.
	const m = 100
	for i := 0; i < m; i++ {
		for j := 0; j < m; j++ {
			z := Point{float64(i) / m, float64(j) / m}
			w := Flow(x, z, 50)
			near(t, "energy", h(w), h(z), 1e-7)
			r := math.Hypot(math.Sin(2*math.Pi*z[0]), math.Sin(2*math.Pi*z[1]))
			if r > 1e-9 && dist(w, z) < 0.2*r*0.06*2*math.Pi {
				t.Errorf("point %v moves by %g only", z, dist(w, z))
			}
		}
	}
}

func TestEnergyFine(t *testing.T) {
	h, x := Torus(0.06)
	for i := 0; i < 20; i++ {
		z := Point{0.05 * float64(i), 0.013 * float64(i)}
		near(t, "energy", h(Flow(x, z, 400)), h(z), 1e-10)
	}
}

func TestFlux(t *testing.T) {
	a, b := 0.3, -0.2
	up := func(s float64) Point { return Point{0, s} }
	right := func(s float64) Point { return Point{s, 0} }
	shift := func(t float64, z Point) Point { return Point{z[0] + t*a, z[1] + t*b} }
	near(t, "shift, up", Flux(shift, up, 20), a, 1e-12)
	near(t, "shift, right", Flux(shift, right, 20), -b, 1e-12)
	wave := func(t float64, z Point) Point {
		return Point{z[0] + t*(a+math.Sin(2*math.Pi*z[1])), z[1]}
	}
	near(t, "wave, up", Flux(wave, up, 40), a, 1e-12)
	near(t, "wave, right", Flux(wave, right, 40), 0, 1e-12)
	// A Hamiltonian flow sweeps no area in total.
	_, x := Torus(0.06)
	flow := func(t float64, z Point) Point {
		if t == 0 {
			return z
		}
		return Flow(func(_ float64, w Point) Point {
			v := x(0, w)
			return Point{t * v[0], t * v[1]}
		}, z, 40)
	}
	bent := func(s float64) Point { return Point{0.1 + 0.2*math.Sin(2*math.Pi*s), s} }
	// The sum over cells has an error of the order 1/n^2.
	near(t, "flow, bent loop, n = 60", Flux(flow, bent, 60), 0, 2e-4)
	near(t, "flow, bent loop, n = 240", Flux(flow, bent, 240), 0, 1e-5)
}

func TestTwoRotations(t *testing.T) {
	// The flow of H = c u_3 is the counterclockwise turn with the speed c.
	r := 1 / math.Sqrt(3)
	for _, u := range []Vec{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {0.6, 0, 0.8}} {
		got := Rotate(Vec{0, 0, 1}, math.Pi/2, Rotate(Vec{1, 0, 0}, math.Pi/2, u))
		want := Rotate(Vec{r, r, r}, 2*math.Pi/3, u)
		for j := range got {
			near(t, "component", got[j], want[j], 1e-14)
		}
	}
}

func TestRigidBody(t *testing.T) {
	b := Body{1, 2, 3}
	for _, eta := range []Vec{{0.9, 0.3, 0.1}, {0.1, 0.2, 0.9}, {0.01, 1, 0}, {0.5, 0.5, 0.5}} {
		e, c := b.Energy(eta), Dot(eta, eta)
		w := eta
		for i := 0; i < 20000; i++ {
			w = b.Step(w, 0.01)
			if math.Abs(b.Energy(w)-e) > 1e-10 || math.Abs(Dot(w, w)-c) > 1e-10 {
				t.Fatalf("integrals drift at step %d", i)
			}
		}
	}
	// The six equilibria do not move.
	for j := 0; j < 3; j++ {
		for _, s := range []float64{1, -1} {
			var eta Vec
			eta[j] = s
			if b.Step(eta, 0.1) != eta {
				t.Errorf("equilibrium %v moves", eta)
			}
		}
	}
}

func TestPeriod(t *testing.T) {
	// The orbits pass the two saddles slowly. The period grows by
	// 4 log(10) sqrt(12) = 31.906 if the distance delta is divided by 10.
	b := Body{1, 2, 3}
	want := []float64{41.375, 73.413, 105.321}
	for i, d := range []float64{1e-1, 1e-2, 1e-3} {
		got := b.Period(Vec{d, math.Sqrt(1 - d*d), 0}, 0.002)
		near(t, "period", got, want[i], 2e-3)
	}
	near(t, "growth", want[2]-want[1], 4*math.Log(10)*math.Sqrt(12), 4e-3)
}

func TestExtension(t *testing.T) {
	x := FieldOf(Extended)
	for i := 0; i < 24; i++ {
		c, s := math.Cos(float64(i)*math.Pi/12), math.Sin(float64(i)*math.Pi/12)
		for _, r := range []float64{0, 0.5, 1, 1.15} {
			z := Point{r * c, r * s}
			if d := dist(Flow(x, z, 200), Shears(1, z)); d > 1e-8 {
				t.Errorf("point %v misses its place by %g", z, d)
			}
		}
		if z := (Point{6 * c, 6 * s}); Flow(x, z, 50) != z {
			t.Errorf("far point %v moves", z)
		}
	}
}
