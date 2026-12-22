package geodesics

import (
	"math"
	"os"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G8/connection"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.12g, want %.12g (tolerance %g)", name, got, want, tol)
	}
}

// onSphere returns the point of R^3 with the coordinates x = (phi, theta), and the vector with the components v.
func onSphere(x, v []float64) (p, u [3]float64) {
	sp, cp := math.Sincos(x[0])
	st, ct := math.Sincos(x[1])
	p = [3]float64{sp * ct, sp * st, cp}
	u = [3]float64{cp*ct*v[0] - sp*st*v[1], cp*st*v[0] + sp*ct*v[1], -sp * v[0]}
	return p, u
}

func TestSphere(t *testing.T) {
	t.Parallel()
	x, v := []float64{1.1, 0.3}, []float64{0.6, 0.8 / math.Sin(1.1)}
	near(t, "speed", Speed(connection.Sphere, x, v), 1, 1e-15)
	p, u := onSphere(x, v)
	miss := func(n int) float64 {
		y, _ := Flow(connection.Sphere, x, v, 3, n)
		q, _ := onSphere(y, v)
		s := 0.0
		for i := range q {
			d := q[i] - math.Cos(3)*p[i] - math.Sin(3)*u[i]
			s += d * d
		}
		return math.Sqrt(s)
	}
	last := miss(25)
	for _, n := range []int{50, 100, 200, 400} {
		m := miss(n)
		t.Logf("sphere, time 3, %d steps: distance to the great circle %.2e, ratio %.2f", n, m, last/m)
		if last/m < 13 || last/m > 19 {
			t.Errorf("%d steps: the error falls by the factor %.2f", n, last/m)
		}
		last = m
	}
	near(t, "great circle", last, 0, 1e-8)
}

// TestSpeed follows a geodesic of the ellipsoid of Chapter 2 with three axes. There only the speed is constant.
func TestSpeed(t *testing.T) {
	t.Parallel()
	g := connection.Ellipsoid(2, 1.5, 1)
	x, v := []float64{1.2, 0.4}, []float64{0.2, 0.5}
	s0 := Speed(g, x, v)
	for range 20 {
		x, v = Flow(g, x, v, 0.5, 160)
		near(t, "speed on the ellipsoid", Speed(g, x, v), s0, 1e-9)
	}
	t.Logf("ellipsoid: speed %.12f at the time 0 and %.12f at the time 10", s0, Speed(g, x, v))
}

// TestClairaut follows geodesics of the torus with the radii 2 and 1. They start at the outer equator with the angle a
// against the meridian, so c = 3 sin a.
func TestClairaut(t *testing.T) {
	t.Parallel()
	for _, c := range []float64{0, 0.8, 1.5, 2.5} {
		w := c / 9
		x, v := []float64{0, 0}, []float64{math.Sqrt(1 - c*c/9), w}
		low := 3.0
		for range 1000 {
			x, v = Flow(Torus, x, v, 0.02, 2)
			f := 2 + math.Cos(x[0])
			low = math.Min(low, f)
			near(t, "speed on the torus", Speed(Torus, x, v), 1, 1e-9)
			near(t, "Clairaut on the torus", f*f*v[1], c, 1e-9)
		}
		t.Logf("torus: c = %.1f, smallest distance from the axis %.5f, end r = %.4f, theta = %.4f", c, low, x[0], x[1])
		near(t, "smallest distance", low, math.Max(c, 1), 1e-3)
	}
}

func TestHalfPlane(t *testing.T) {
	t.Parallel()
	for _, c := range [][4]float64{{0, 1, 1, 1}, {0, 1, 0, 2}, {-0.5, 0.7, 1.2, 1.9}, {0, 1, 2, 0.5}} {
		p, q := []float64{c[0], c[1]}, []float64{c[2], c[3]}
		v, _ := Shoot(connection.HalfPlane, p, q, plus(q, -1, p), 20, 20, 1e-6)
		v, misses := Shoot(connection.HalfPlane, p, q, v, 200, 20, 1e-11)
		dx, dy := q[0]-p[0], q[1]-p[1]
		want := math.Acosh(1 + (dx*dx+dy*dy)/(2*p[1]*q[1]))
		got := Speed(connection.HalfPlane, p, v)
		t.Logf("half-plane (%g, %g) to (%g, %g): %.10f, formula %.10f, v = (%.5f, %.5f), miss %.1e", c[0], c[1], c[2], c[3],
			got, want, v[0], v[1], misses[len(misses)-1])
		near(t, "distance", got, want, 1e-8)
	}
}

func TestShootingOnEllipsoid(t *testing.T) {
	t.Parallel()
	g := connection.Ellipsoid(2, 1.5, 1)
	p, q := []float64{1.2, 0.2}, []float64{1.9, 1.7}
	v, misses := Shoot(g, p, q, plus(q, -1, p), 200, 20, 1e-11)
	for i, m := range misses {
		t.Logf("step %d: miss %.2e", i, m)
	}
	t.Logf("v = (%.6f, %.6f), length %.8f", v[0], v[1], Speed(g, p, v))
	w, _ := Shoot(g, p, q, v, 400, 20, 1e-11)
	near(t, "length with more steps", Speed(g, p, v), Speed(g, p, w), 1e-9)
	near(t, "miss", misses[len(misses)-1], 0, 1e-9)
	// the same point with theta - 2 pi: a second geodesic, around the other side
	o := []float64{q[0], q[1] - 2*math.Pi}
	w, l := Shortest(g, p, [][]float64{o}, 12, 100)
	t.Logf("other side: v = (%.6f, %.6f), length %.8f", w[0], w[1], l)
	if !(l > Speed(g, p, v)+0.1) || math.IsInf(l, 1) {
		t.Errorf("the other side is not longer, or not found: %g", l)
	}
}

// TestTwentyPairs is the Compute exercise: the shortest geodesic between twenty pairs of points, by shooting in ten
// directions, to both sides of the ellipsoid. The points stay between the angles 60 and 120 degrees from the pole.
// The poles are the ends of the longest axis, so the shortest geodesics avoid them. The coordinates are singular there.
// The normal run takes the pairs 1 and 6. With GEODESICS_ALL=1 it takes all pairs, and 24 directions for four of them.
func TestTwentyPairs(t *testing.T) {
	t.Parallel()
	all := os.Getenv("GEODESICS_ALL") != ""
	g := connection.Ellipsoid(1, 1.5, 2)
	want := []float64{0.5638, 3.2154, 1.9075, 0.6881, 2.7925, 1.5209, 0.5097, 2.9307, 1.4095, 3.6594,
		1.9337, 0.9761, 3.3523, 2.3852, 1.5979, 3.1721, 2.0668, 0.5803, 3.1843, 1.8386}
	for i := range 20 {
		if !all && i != 0 && i != 5 {
			continue
		}
		f := func(k int) float64 { _, r := math.Modf(float64(i+1)*math.Sqrt(float64(k)) + 0.5); return r }
		p := []float64{math.Pi * (1 + f(2)) / 3, 2 * math.Pi * f(3)}
		q := []float64{math.Pi * (1 + f(5)) / 3, p[1] + math.Pi*f(7)}
		qs := [][]float64{q, {q[0], q[1] - 2*math.Pi}}
		v, l := Shortest(g, p, qs, 10, 100)
		near(t, "length in the table", l, want[i], 5.1e-5)
		if all && i%5 == 0 {
			_, l2 := Shortest(g, p, qs, 24, 100)
			near(t, "24 directions", l2, l, 1e-7)
		}
		if v == nil {
			continue
		}
		// the vector leads to q itself, and not to q with theta - 2 pi
		y, _ := Flow(g, p, v, 1, 100)
		near(t, "end point", norm(plus(y, -1, q)), 0, 1e-9)
		// the straight segment in the coordinates is longer
		seg, n := 0.0, 500
		for k := range n {
			d := plus(q, -1, p)
			seg += Speed(g, plus(p, (float64(k)+0.5)/float64(n), d), d) / float64(n)
		}
		t.Logf("pair %2d: p = (%.3f, %.3f), q = (%.3f, %.3f), v = %.4f, length %.6f, segment %.6f",
			i+1, p[0], p[1], q[0], q[1], v, l, seg)
		if !(l < seg+1e-6) {
			t.Errorf("pair %d: length %g, segment %g", i+1, l, seg)
		}
	}
}
