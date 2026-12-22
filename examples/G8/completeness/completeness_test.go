package completeness

import (
	"math"
	"math/rand/v2"
	"os"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G8/connection"
	"github.com/tamnd/math3-handbook/examples/G8/geodesics"
)

// all is set with COMPLETENESS_ALL=1. The normal run leaves out what the text does not need.
var all = os.Getenv("COMPLETENESS_ALL") != ""

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.12g, want %.12g (tolerance %g)", name, got, want, tol)
	}
}

// shake moves each coordinate of each point by at most e.
func shake(r *rand.Rand, loop [][]float64, e float64) {
	for _, x := range loop {
		for j := range x {
			x[j] += e * (2*r.Float64() - 1)
		}
	}
}

func TestLengthNeverGrows(t *testing.T) {
	t.Parallel()
	r := rand.New(rand.NewPCG(8, 6))
	for _, c := range []struct {
		name string
		g    Metric
		T    Deck
		x    []float64
		n    int
		e    float64
	}{
		{"flat torus", Flat, Shift(1, 2), []float64{0, 0}, 8, 0.2},
		{"torus with a bump", Bump(0.5), Shift(1, 1), []float64{0, 0.3}, 10, 0.05},
		{"torus of revolution", geodesics.Torus, Shift(0, 2*math.Pi), []float64{2.2, 0}, 12, 0.1},
		{"hyperbolic cylinder", connection.HalfPlane, Scaling(2), []float64{0.7, 1}, 4, 0.1},
		{"horn", Horn, Shift(0, 2*math.Pi), []float64{0, 0}, 12, 0.1},
	} {
		loop := Line(c.T, c.x, c.n)
		shake(r, loop, c.e)
		sweeps, steps := 3, 4
		if all {
			sweeps, steps = 8, 6
		}
		first := Length(c.g, c.T, loop, steps)
		last := first
		for k := range sweeps {
			Sweep(c.g, c.T, loop, steps)
			next := Length(c.g, c.T, loop, steps)
			if next > last+1e-9 {
				t.Errorf("%s, sweep %d: the length grows from %.12g to %.12g", c.name, k+1, last, next)
			}
			last = next
		}
		t.Logf("%s: length %.5f before and %.5f after %d sweeps", c.name, first, last, sweeps)
	}
}

func TestFlatTorus(t *testing.T) {
	t.Parallel()
	r := rand.New(rand.NewPCG(1, 2))
	T := Shift(1, 2)
	loop := Line(T, []float64{0, 0}, 8)
	shake(r, loop, 0.2)
	l, k := Shorten(Flat, T, loop, 1, 1000, 1e-12)
	t.Logf("class (1, 2): length %.9f after %d sweeps", l, k)
	near(t, "class (1, 2)", l, math.Sqrt(5), 1e-9)
}

func TestHyperbolicCylinder(t *testing.T) {
	t.Parallel()
	T := Scaling(2)
	loop := Line(T, []float64{1, 1}, 4)
	first := Length(connection.HalfPlane, T, loop, 6)
	l, k := Shorten(connection.HalfPlane, T, loop, 3, 2000, 1e-9)
	t.Logf("from the length %.5f to %.9f after %d sweeps; x/y = %.1e", first, l, k, loop[0][0]/loop[0][1])
	near(t, "length", l, math.Log(2), 1e-6)
}

func TestTorusOfRevolution(t *testing.T) {
	if !all {
		t.Skip("runs with COMPLETENESS_ALL=1")
	}
	t.Parallel()
	T := Shift(0, 2*math.Pi)
	loop := Line(T, []float64{2, 0}, 12)
	l, k := Shorten(geodesics.Torus, T, loop, 4, 2000, 1e-9)
	t.Logf("length %.9f after %d sweeps, r = %.6f", l, k, loop[0][0])
	near(t, "inner circle", l, 2*math.Pi, 1e-7)
	near(t, "inner circle, r", loop[0][0], math.Pi, 1e-3)
}

func TestHorn(t *testing.T) {
	t.Parallel()
	T := Shift(0, 2*math.Pi)
	loop := Line(T, []float64{0, 0}, 12)
	r := loop[0][0]
	for _, k := range []int{5, 10} {
		for range k {
			Sweep(Horn, T, loop, 4)
		}
		l := Length(Horn, T, loop, 4)
		t.Logf("%d more sweeps: r = %.4f, length %.4f", k, loop[0][0], l)
		if loop[0][0] <= r || l > 2*math.Pi*math.Exp(-r) {
			t.Errorf("the loop does not go away: r = %g, length %g", loop[0][0], l)
		}
		r = loop[0][0]
	}
}

func TestBump(t *testing.T) {
	t.Parallel()
	g := Bump(0.5)
	for _, c := range []struct{ a, b, want float64 }{{1, 0, 1}, {0, 1, 1}, {1, 1, 0}} {
		m := 4
		if all {
			m = 6
		} else if c.a == 0 { // the class (0, 1) is the class (1, 0) with x and y exchanged
			continue
		}
		loop, l := Shortest(g, c.a, c.b, m, 12)
		t.Logf("class (%g, %g): length %.8f through (%.4f, %.4f)", c.a, c.b, l, loop[0][0], loop[0][1])
		if c.want > 0 {
			near(t, "length", l, c.want, 1e-9)
		} else if l <= math.Sqrt2 || l >= 2 {
			t.Errorf("length %g is not between sqrt 2 and 2", l)
		}
		for i := range loop { // no corners: the end velocity of a piece is the first velocity of the next one
			p, q := neighbours(Shift(c.a, c.b), loop, i)
			_, v := geodesics.Flow(g, p, between(g, p, loop[i], 8, 1e-10), 1, 8)
			w := between(g, loop[i], q, 8, 1e-10)
			near(t, "corner", math.Hypot(v[0]-w[0], v[1]-w[1]), 0, 1e-4)
		}
	}
	// The diagonal through the top of the bump is a closed geodesic by symmetry. The sweeps do not leave it.
	T := Shift(1, 1)
	loop := Line(T, []float64{0, 0}, 12)
	l, _ := Shorten(g, T, loop, 4, 10, 1e-9)
	n, s := 2000, 0.0
	for i := range n { // sqrt(2 + h'(x)^2) with h(x) = sin^4(pi x)/2
		x := math.Pi * (float64(i) + 0.5) / float64(n)
		s += math.Hypot(math.Sqrt2, 2*math.Pi*math.Pow(math.Sin(x), 3)*math.Cos(x)) / float64(n)
	}
	t.Logf("diagonal over the top: %.8f, integral %.8f", l, s)
	near(t, "diagonal over the top", l, s, 2e-4)
	loop = Line(T, []float64{0, 0.02}, 12)
	l, k := Shorten(g, T, loop, 4, 20, 1e-8)
	t.Logf("start at a distance from the diagonal: %.8f after %d sweeps", l, k)
	if l > s-0.01 {
		t.Errorf("the loop from a start near the diagonal has the length %g", l)
	}
}
