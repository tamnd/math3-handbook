package variation

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G8/curvature"
	"github.com/tamnd/math3-handbook/examples/G8/jacobi"
)

func diagonal(k ...float64) func(float64) [][]float64 {
	m := make([][]float64, len(k))
	for i := range m {
		m[i] = make([]float64, len(k))
		m[i][i] = k[i]
	}
	return func(float64) [][]float64 { return m }
}

func index(t *testing.T, r func(float64) [][]float64, length float64, n int) int {
	t.Helper()
	i, ok := Index(r, length, n)
	if !ok {
		t.Errorf("length %g: a pivot is almost 0", length)
	}
	return i
}

// TestIndexSphere: a geodesic of length L on S^n has the index n - 1 times the number of j >= 1 with j pi < L.
func TestIndexSphere(t *testing.T) {
	t.Parallel()
	for _, c := range []struct {
		length float64
		want   int
	}{{3, 0}, {4, 2}, {7, 4}, {10, 6}} {
		if got := index(t, diagonal(1, 1), c.length, 200); got != c.want {
			t.Errorf("S^3, length %g: index %d, want %d", c.length, got, c.want)
		}
	}
	if got := index(t, diagonal(1, 1, 1), 7, 200); got != 6 {
		t.Errorf("S^4, length 7: index %d, want 6", got)
	}
	// the matrix goes from 0 to 2 negative eigenvalues at a length a little above pi
	a, b := 3.0, 3.5
	for b-a > 1e-9 {
		if m := (a + b) / 2; index(t, diagonal(1, 1), m, 200) == 0 {
			a = m
		} else {
			b = m
		}
	}
	t.Logf("S^3, 200 pieces: the first negative eigenvalue appears at the length pi + %.2e", b-math.Pi)
	if d := b - math.Pi; d < 0 || d > 4e-5 {
		t.Errorf("the change is at pi + %g", d)
	}
}

// TestIndexProjectivePlane: conjugate points at pi/2 (once), at pi (three times), at 3 pi/2.
func TestIndexProjectivePlane(t *testing.T) {
	t.Parallel()
	for _, c := range []struct {
		length float64
		want   int
	}{{1.5, 0}, {2, 1}, {3, 1}, {4, 4}, {5, 5}} {
		if got := index(t, diagonal(4, 1, 1), c.length, 200); got != c.want {
			t.Errorf("CP^2, length %g: index %d, want %d", c.length, got, c.want)
		}
	}
	g := jacobi.Metric(curvature.ProjectivePlane)
	x, v := []float64{0.3, -0.2, 0.4, 0.1}, []float64{0.5, 0.9, -0.4, 0.6}
	h, _, _ := curvature.Riemann(g, x)
	s := 0.0
	for i := range v {
		for j := range v {
			s += h[i][j] * v[i] * v[j]
		}
	}
	for i := range v {
		v[i] /= math.Sqrt(s)
	}
	for _, c := range []struct {
		length float64
		want   int
	}{{2, 1}, {4, 4}} {
		if got := index(t, Along(g, x, v), c.length, 40); got != c.want {
			t.Errorf("CP^2 from the metric, length %g: index %d, want %d", c.length, got, c.want)
		}
	}
}

func TestCutTorus(t *testing.T) {
	t.Parallel()
	fan := NewFan(Torus, 0.75, 72, 30)
	worst, n := 0.0, 0
	for i := range 144 {
		a := 2 * math.Pi * (float64(i) + 0.3) / 144
		c, _, ok := fan.Cut(a)
		want := 0.5 / math.Max(math.Abs(math.Cos(a)), math.Abs(math.Sin(a)))
		if !ok {
			t.Errorf("direction %.4f: no cut point", a)
			continue
		}
		worst, n = math.Max(worst, math.Abs(c-want)), n+1
	}
	t.Logf("torus: largest error of %d cut distances %.1e", n, worst)
	if worst > 1e-9 {
		t.Errorf("the error is %g", worst)
	}
}

func ellipsoid() (jacobi.Ellipsoid, [3]float64) {
	e := jacobi.Ellipsoid{1, 1.2, 1.5}
	return e, e.Point(1.1, 0.5)
}

// TestCutEllipsoid: in 20 directions the cut point comes before the conjugate point, the partner b has the same cut
// distance, and a + b is constant.
func TestCutEllipsoid(t *testing.T) {
	t.Parallel()
	e, p := ellipsoid()
	fan := NewFan(Ellipsoid(e, p, 0.05), 4.2, 90, 60)
	lo, hi, gap, n, sum, spread := 9.0, 0.0, 9.0, 20, 0.0, 0.0
	for i := range n {
		a := 2 * math.Pi * float64(i) / float64(n)
		rho, _ := e.First(p, e.Direction(p, a), 0.01)
		c, b, ok := fan.Cut(a)
		if !ok || c > rho {
			t.Errorf("direction %.4f: cut point %v at %.6f, conjugate point at %.6f", a, ok, c, rho)
		}
		if i%5 == 0 {
			back, _, ok := fan.Cut(b)
			if !ok || math.Abs(back-c) > 1e-8 {
				t.Errorf("directions %.4f and %.4f: cut distances %.10f and %.10f", a, b, c, back)
			}
			t.Logf("direction %.4f: cut distance %.5f, partner %.4f, conjugate distance %.5f", a, c, b, rho)
		}
		if i == 0 {
			sum = a + b
		}
		spread = math.Max(spread, apart(a+b, sum))
		lo, hi, gap = math.Min(lo, c), math.Max(hi, c), math.Min(gap, rho-c)
	}
	t.Logf("%d directions: cut distances from %.5f to %.5f, rho - c is at least %.5f", n, lo, hi, gap)
	t.Logf("a + b = %.6f modulo 2 pi, up to %.1e", math.Mod(sum, 2*math.Pi), spread)
	// at the two directions with a = b the cut point is the conjugate point
	for _, a := range []float64{sum / 2, sum/2 + math.Pi} {
		rho, _ := e.First(p, e.Direction(p, a), 0.01)
		c, b, ok := fan.Cut(a + 0.05)
		t.Logf("direction %.4f: conjugate distance %.5f; direction %.4f: cut distance %.5f, partner %.4f (%v)", a, rho, a+0.05, c, b, ok)
	}
	c1, _, _ := fan.Cut(1)
	c2, _, _ := NewFan(Ellipsoid(e, p, 0.025), 4.2, 90, 60).Cut(1)
	t.Logf("direction 1: %.10f with the step 0.05, %.10f with 0.025", c1, c2)
	if math.Abs(c1-c2) > 1e-6 {
		t.Errorf("the step changes the cut distance by %g", c1-c2)
	}
}

// TestIndexEllipsoid is the compute exercise: the length at which the matrix gets its first negative eigenvalue,
// against the first conjugate point, for ten directions.
func TestIndexEllipsoid(t *testing.T) {
	t.Parallel()
	e, p := ellipsoid()
	for i := range 10 {
		a := 2 * math.Pi * float64(i) / 10
		rho, _ := e.First(p, e.Direction(p, a), 0.01)
		lo, hi := rho-0.1, rho+0.1
		for hi-lo > 1e-6 {
			if m := (lo + hi) / 2; index(t, CurvatureAlong(e, p, a, 0.05), m, 200) == 0 {
				lo = m
			} else {
				hi = m
			}
		}
		t.Logf("direction %.4f: conjugate point %.6f, first negative eigenvalue %.6f, difference %.1e", a, rho, hi, hi-rho)
		if d := hi - rho; d < -1e-6 || d > 2e-4 {
			t.Errorf("direction %.4f: the difference is %g", a, d)
		}
	}
}
