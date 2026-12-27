package hulls

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

// The two tori of the text in the domain |z| < 2, |w| < 2, |zw| < 2.
var tori = []Radii{{1, 1.9}, {1.9, 1}}

func TestSeparate(t *testing.T) {
	j, k, ok := Separate(tori, Radii{1.5, 1.5}, 60)
	if !ok || j != 1 || k != 1 {
		t.Errorf("at (1.5, 1.5) got %d, %d, %v", j, k, ok)
	}
	if j, k, ok := Separate(tori, Radii{1.3, 1.4}, 60); ok {
		t.Errorf("at (1.3, 1.4) got the monomial %d, %d", j, k)
	}
	// The torus |z| = 1, |w| = 2 in C^2: its hull is the closed bidisc.
	torus := []Radii{{1, 2}}
	if _, _, ok := Separate(torus, Radii{1, 0}, 40); ok {
		t.Error("the point (1, 0) must not be separated")
	}
	if j, k, _ := Separate(torus, Radii{1.01, 0}, 40); j != 1 || k != 0 {
		t.Error("z must separate the point (1.01, 0)")
	}
}

// On a grid, the monomials and the logarithms give the same answer, for
// points that are not too close to the boundary of the hull.
func TestLogHull(t *testing.T) {
	for i := 0; i <= 40; i++ {
		for l := 0; l <= 40; l++ {
			a := Radii{float64(i) / 20, float64(l) / 20}
			_, _, out := Separate(tori, a, 60)
			if in := InLogHull(tori, a); in && out {
				t.Errorf("%v is in the hull, but a monomial separates it", a)
			}
			b := Radii{a[0] * 1.02, a[1] * 1.02}
			if _, _, out := Separate(tori, b, 60); !out && !InLogHull(tori, a) {
				t.Errorf("no monomial separates %v", b)
			}
		}
	}
}

func TestEllipsoid(t *testing.T) {
	d := []int{10, 20, 40, 80}
	in := []float64{0.874, 0.767, 0.603, 0.364}
	out := []float64{1.143, 1.306, 1.705, 2.953}
	for i := range d {
		near(t, "term inside", LargestTerm(Radii{0.6, 0.88}, d[i]), in[i], 5e-4)
		near(t, "term outside", LargestTerm(Radii{0.6, 0.91}, d[i]), out[i], 5e-4)
	}
	near(t, "boundary", math.Pow(1-0.36, 0.25), 0.8944, 5e-5)
	// The formula for the supremum against a search on the boundary.
	for _, e := range [][2]int{{1, 0}, {0, 3}, {1, 1}, {2, 5}, {7, 3}} {
		best := 0.0
		for i := 0; i <= 10000; i++ {
			x := float64(i) / 10000
			r := Radii{math.Sqrt(x), math.Sqrt(math.Sqrt(1 - x))}
			best = math.Max(best, monomial(r, e[0], e[1]))
		}
		near(t, "sup", SupEllipsoid(e[0], e[1]), best, 1e-6)
	}
}

func TestPolyhedron(t *testing.T) {
	if n := Components(1.2, 100); n != 1 {
		t.Errorf("bound 1.2: %d components", n)
	}
	if n := Components(0.9, 100); n != 2 {
		t.Errorf("bound 0.9: %d components", n)
	}
}
