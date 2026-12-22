package regularity

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N11/fem"
)

// order returns the slope of the errors between two meshes with steps 1/n and 1/2n.
func order(coarse, fine float64) float64 { return math.Log2(coarse / fine) }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.4f, want %.4f", name, got, want)
	}
}

func TestOrders(t *testing.T) {
	for _, c := range []struct {
		name       string
		mesh       func(n int) fem.Mesh
		l2, energy float64
		tol        float64
	}{
		{"uniform", fem.Corner, 4.0 / 3, 2.0 / 3, 0.05},
		{"graded", func(n int) fem.Mesh { return Graded(fem.Corner(n), 2) }, 2, 1, 0.1},
	} {
		u, grad := Corner()
		var l, e float64
		for _, n := range []int{4, 8, 16, 32, 64} {
			m := c.mesh(n)
			a, b := Errors(m, Harmonic(m, u), u, grad)
			t.Logf("%s n=%d L2 %.6f (%.3f) energy %.5f (%.3f)", c.name, n, a, order(l, a), b, order(e, b))
			if n == 64 {
				near(t, c.name+" order in L2", order(l, a), c.l2, c.tol)
				near(t, c.name+" order in energy", order(e, b), c.energy, c.tol)
			}
			l, e = a, b
		}
	}
}

// In the unit square the orders are 2 and 1.
func TestSquare(t *testing.T) {
	u := func(x, y float64) float64 { return math.Sin(math.Pi*x) * math.Sin(math.Pi*y) }
	grad := func(x, y float64) (float64, float64) {
		return math.Pi * math.Cos(math.Pi*x) * math.Sin(math.Pi*y), math.Pi * math.Sin(math.Pi*x) * math.Cos(math.Pi*y)
	}
	var l, e float64
	for _, n := range []int{4, 8, 16, 32, 64} {
		m := fem.Square(n)
		a, b := Errors(m, m.Solve(func(x, y float64) float64 { return 2 * math.Pi * math.Pi * u(x, y) }), u, grad)
		t.Logf("square n=%d L2 %.6f (%.3f) energy %.5f (%.3f)", n, a, order(l, a), b, order(e, b))
		if n == 64 {
			near(t, "order in L2", order(l, a), 2, 0.05)
			near(t, "order in energy", order(e, b), 1, 0.05)
		}
		l, e = a, b
	}
}

// The energy in the unit sector is pi/2 for every angle.
func TestRings(t *testing.T) {
	for _, omega := range []float64{math.Pi / 2, 2 * math.Pi / 3, math.Pi, 3 * math.Pi / 2, 1.9 * math.Pi} {
		alpha := math.Pi / omega
		first, second := Rings(CornerFunction(omega), omega, 8)
		sum := 0.0
		for j, v := range first {
			sum += v
			t.Logf("omega=%.4f j=%d energy %.5f second %.5f", omega, j, v, second[j])
		}
		q := math.Pow(2, -2*alpha)
		near(t, "energy", sum, math.Pi/2*(1-math.Pow(q, 8)), 2e-3)
		near(t, "quotient of the energies", first[5]/first[4], q, 1e-3)
		if alpha != 1 && alpha != 2 {
			near(t, "quotient of the second derivatives", second[5]/second[4], 4*q, 1e-2)
			exact := omega * alpha * alpha * (1 - alpha) * (math.Pow(2, 2-2*alpha) - 1)
			near(t, "second derivatives in the outer ring", second[0]/exact, 1, 1e-2)
		}
	}
}

// All triangles of the graded mesh keep their orientation and an angle of at
// least 15 degrees, and the area of the domain stays 3.
func TestGraded(t *testing.T) {
	m := Graded(fem.Corner(16), 2)
	area, smallest := 0.0, math.Pi
	for _, s := range m.T {
		for i := range s {
			a, b, c := m.P[s[i]], m.P[s[(i+1)%3]], m.P[s[(i+2)%3]]
			cross := (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
			dot := (b[0]-a[0])*(c[0]-a[0]) + (b[1]-a[1])*(c[1]-a[1])
			if cross <= 0 {
				t.Fatal("a triangle was turned over")
			}
			smallest = math.Min(smallest, math.Atan2(cross, dot))
			area += cross / 6
		}
	}
	near(t, "area", area, 3, 1e-9)
	t.Logf("smallest angle %.2f degrees", smallest*180/math.Pi)
	if smallest < 15*math.Pi/180 {
		t.Errorf("smallest angle %.3f", smallest)
	}
}

// With the grading g the order in the energy norm is min(1, 2g/3), as long as
// this is not close to 1.
func TestGrading(t *testing.T) {
	const g = 1.25
	u, grad := Corner()
	var e float64
	for _, n := range []int{4, 8, 16, 32} {
		m := Graded(fem.Corner(n), g)
		_, b := Errors(m, Harmonic(m, u), u, grad)
		t.Logf("n=%d energy %.5f (%.3f)", n, b, order(e, b))
		if n == 32 {
			near(t, "order in energy", order(e, b), 2*g/3, 0.05)
		}
		e = b
	}
}
