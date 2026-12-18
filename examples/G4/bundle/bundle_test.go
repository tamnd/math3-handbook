package bundle

import (
	"fmt"
	"math"
	"math/rand"
	"testing"
)

// randomSphere returns a random point of S^2 that passes the test in.
func randomSphere(rng *rand.Rand, in func(Vec3) bool) Vec3 {
	for {
		p := Vec3{rng.NormFloat64(), rng.NormFloat64(), rng.NormFloat64()}
		r := math.Sqrt(p[0]*p[0] + p[1]*p[1] + p[2]*p[2])
		p = Vec3{p[0] / r, p[1] / r, p[2] / r}
		if in(p) {
			return p
		}
	}
}

func maxDiff(A, B Mat2) float64 {
	d := 0.0
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			d = math.Max(d, math.Abs(A[i][j]-B[i][j]))
		}
	}
	return d
}

// The charts are inverse to their Psi, and the transition of a chart with itself is the identity.
func TestCharts(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	charts := []Chart{North, South, Graph(0, 1), Graph(0, -1), Graph(1, 1), Graph(1, -1), Graph(2, 1), Graph(2, -1)}
	for _, c := range charts {
		for k := 0; k < 200; k++ {
			p := randomSphere(rng, c.In)
			q := c.Psi(c.Phi(p))
			for i := 0; i < 3; i++ {
				if math.Abs(q[i]-p[i]) > 1e-9 {
					t.Fatalf("%s: Psi(Phi(p)) = %v, p = %v", c.Name, q, p)
				}
			}
			if d := maxDiff(Transition(c, c, p), Mat2{{1, 0}, {0, 1}}); d > 1e-9 {
				t.Fatalf("%s: g_aa(p) differs from I by %g at %v", c.Name, d, p)
			}
		}
	}
}

// The transition from North to South agrees with the Jacobian of the inversion u -> u/|u|^2.
func TestStereographicTransition(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	worst := 0.0
	for k := 0; k < 1000; k++ {
		p := randomSphere(rng, func(p Vec3) bool { return math.Abs(p[2]) < 0.95 })
		worst = math.Max(worst, maxDiff(Transition(North, South, p), InversionJacobian(North.Phi(p))))
	}
	if worst > 1e-12 {
		t.Fatalf("the transition differs from the Jacobian of the inversion by %g", worst)
	}
	// At u = (1, 0), on the equator, the transition is the reflection diag(-1, 1).
	g := Transition(North, South, Vec3{1, 0, 0})
	if maxDiff(g, Mat2{{-1, 0}, {0, 1}}) > 1e-15 {
		t.Fatalf("g at (1, 0, 0) is %v", g)
	}
}

// The cocycle condition g_ca = g_cb g_ba at random points of three triple overlaps of graph charts, and of a triple
// overlap of the two stereographic charts with a graph chart.
func TestCocycle(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	triples := [][3]Chart{
		{Graph(0, 1), Graph(1, 1), Graph(2, 1)},
		{Graph(0, -1), Graph(1, 1), Graph(2, -1)},
		{Graph(2, -1), Graph(0, 1), Graph(1, -1)},
		{North, South, Graph(0, 1)},
	}
	for _, tr := range triples {
		a, b, c := tr[0], tr[1], tr[2]
		// Stay away from the edges of the charts, where the graph charts divide by sqrt(1 - |u|^2) near 0.
		in := func(p Vec3) bool {
			far := math.Min(math.Abs(p[0]), math.Min(math.Abs(p[1]), math.Abs(p[2]))) > 0.1
			return a.In(p) && b.In(p) && c.In(p) && far
		}
		worst := 0.0
		for k := 0; k < 1000; k++ {
			worst = math.Max(worst, CocycleDefect(a, b, c, randomSphere(rng, in)))
		}
		fmt.Printf("cocycle %s %s %s: largest defect %.1e\n", a.Name, b.Name, c.Name, worst)
		if worst > 1e-9 {
			t.Fatalf("%s %s %s: the cocycle condition fails by %g", a.Name, b.Name, c.Name, worst)
		}
	}
	// The transition of two charts that do not overlap the third would mean nothing, so the test only samples
	// points of the triple overlap. A wrong product order g_ba g_cb fails: check that it does at one point.
	a, b, c := Graph(0, 1), Graph(1, 1), Graph(2, 1)
	p := Vec3{0.6, 0.48, 0.64}
	if d := maxDiff(Transition(a, c, p), Mul(Transition(a, b, p), Transition(b, c, p))); d < 1e-3 {
		t.Fatalf("the reversed product also passes, by %g", d)
	}
}

// The winding numbers of the rotation loops, of a constant loop and of the clutching map of TS^2.
func TestWinding(t *testing.T) {
	for _, k := range []float64{-3, -1, 0, 1, 2, 5} {
		w, s, err := Winding(Rotation(k), 64)
		if err != nil || math.Abs(w-k) > 1e-9 || s != 1 {
			t.Fatalf("rotation by %g t: w = %g, sign %d, err %v", k, w, s, err)
		}
	}
	for _, r := range []float64{0.3, 1, 2.5} {
		w, s, err := Winding(TS2Clutching(r), 100)
		fmt.Printf("TS^2 clutching on |u| = %g: winding %.12f, sign of det %d\n", r, w, s)
		if err != nil || math.Abs(w-2) > 1e-9 || s != -1 {
			t.Fatalf("r = %g: w = %g, sign %d, err %v", r, w, s, err)
		}
	}
	// The steps of the first column are 4 pi/n. For n = 3 each step reads as -2 pi/3, and the sum gives -1.
	for _, n := range []int{3, 5, 8, 100} {
		w, _, _ := Winding(TS2Clutching(1), n)
		fmt.Printf("TS^2 clutching with n = %d: %.6f\n", n, w)
		want := 2.0
		if n == 3 {
			want = -1
		}
		if math.Abs(w-want) > 1e-9 {
			t.Fatalf("n = %d: w = %g, want %g", n, w, want)
		}
	}
	// For n = 4 each true step is exactly pi, and rounding decides how it reads.
	w4, _, _ := Winding(TS2Clutching(1), 4)
	fmt.Printf("TS^2 clutching with n = 4: %.6f\n", w4)
	// The chart phi_S followed by the reflection (u1, u2) -> (u1, -u2): the clutching map becomes a loop of rotations
	// that turns the other way.
	F := Mat2{{1, 0}, {0, -1}}
	w, s, err := Winding(func(t float64) Mat2 { return Mul(F, TS2Clutching(1)(t)) }, 100)
	fmt.Printf("reflected chart: winding %.12f, sign of det %d\n", w, s)
	if err != nil || math.Abs(w+2) > 1e-9 || s != 1 {
		t.Fatalf("reflected chart: w = %g, sign %d, err %v", w, s, err)
	}
	// A product of loops in GL+(2): the winding numbers add.
	A := func(t float64) Mat2 { return Mul(Rotation(1)(t), Mat2{{2, 1}, {0, 0.5}}) }
	B := func(t float64) Mat2 { return Mul(Mat2{{1, math.Sin(t)}, {0, 1}}, Rotation(2)(t)) }
	w, _, err = Winding(func(t float64) Mat2 { return Mul(A(t), B(t)) }, 200)
	if err != nil || math.Abs(w-3) > 1e-9 {
		t.Fatalf("product: w = %g, err %v", w, err)
	}
	// A loop whose determinant changes its sign is refused.
	if _, _, err := Winding(func(t float64) Mat2 { return Mat2{{1, 0}, {0, math.Cos(t)}} }, 16); err != ErrDet {
		t.Fatalf("a loop through det = 0 gave err %v", err)
	}
}
