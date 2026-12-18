package convex

import (
	"math"
	"math/big"
	"math/rand"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

func nearVec(x, y []float64, tol float64) bool {
	for i := range x {
		if !near(x[i], y[i], tol) {
			return false
		}
	}
	return true
}

func TestProjectSimplex(t *testing.T) {
	cases := []struct{ y, want []float64 }{
		{[]float64{1, 1, 1}, []float64{1.0 / 3, 1.0 / 3, 1.0 / 3}},
		{[]float64{0.5, 1.5, -1}, []float64{0, 1, 0}},
		{[]float64{0.2, 0.3, 0.5}, []float64{0.2, 0.3, 0.5}}, // a point of the simplex stays
		{[]float64{2, 1, 0, -1}, []float64{1, 0, 0, 0}},
		{[]float64{0.6, 0.6, 0}, []float64{0.5, 0.5, 0}},
	}
	for _, c := range cases {
		if got := ProjectSimplex(c.y); !nearVec(got, c.want, 1e-15) {
			t.Errorf("P(%v) = %v, want %v", c.y, got, c.want)
		}
	}
}

// The obtuse angle criterion ⟨y − P(y), z − P(y)⟩ ≤ 0 for all z in the simplex: it suffices to test the vertices eᵢ.
func TestProjectSimplexCriterion(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 200; trial++ {
		n := 2 + r.Intn(6)
		y := make([]float64, n)
		for i := range y {
			y[i] = 3 * r.NormFloat64()
		}
		x := ProjectSimplex(y)
		s := 0.0
		for _, v := range x {
			if v < 0 {
				t.Fatalf("negative coordinate in %v", x)
			}
			s += v
		}
		if !near(s, 1, 1e-12) {
			t.Fatalf("sum %v", s)
		}
		for i := 0; i < n; i++ {
			d := 0.0
			for j := range y {
				e := 0.0
				if j == i {
					e = 1
				}
				d += (y[j] - x[j]) * (e - x[j])
			}
			if d > 1e-12 {
				t.Fatalf("criterion fails at e_%d: %v", i, d)
			}
		}
	}
}

func TestProjectBoxBall(t *testing.T) {
	if got := ProjectBall([]float64{3, 4}, []float64{0, 0}, 1); !nearVec(got, []float64{0.6, 0.8}, 1e-15) {
		t.Errorf("ball: %v", got)
	}
	if got := ProjectBall([]float64{0.3, 0.4}, []float64{0, 0}, 1); !nearVec(got, []float64{0.3, 0.4}, 0) {
		t.Errorf("ball, inside: %v", got)
	}
	lo, hi := []float64{0, 0, 0}, []float64{1, 1, 1}
	if got := ProjectBox([]float64{2, -1, 0.5}, lo, hi); !nearVec(got, []float64{1, 0, 0.5}, 0) {
		t.Errorf("box: %v", got)
	}
}

// Projection is nonexpansive: ‖P(x) − P(y)‖ ≤ ‖x − y‖.
func TestNonexpansive(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 500; trial++ {
		x := []float64{3 * r.NormFloat64(), 3 * r.NormFloat64(), 3 * r.NormFloat64()}
		y := []float64{3 * r.NormFloat64(), 3 * r.NormFloat64(), 3 * r.NormFloat64()}
		d := Norm2(sub(x, y))
		for name, P := range map[string]func([]float64) []float64{
			"simplex": ProjectSimplex,
			"ball":    func(v []float64) []float64 { return ProjectBall(v, []float64{0, 0, 0}, 1) },
			"box":     func(v []float64) []float64 { return ProjectBox(v, []float64{-1, 0, 0}, []float64{1, 2, 1}) },
		} {
			if e := Norm2(sub(P(x), P(y))); e > d*(1+1e-12) {
				t.Fatalf("%s: %v > %v", name, e, d)
			}
		}
	}
}

func TestHull2D(t *testing.T) {
	pts := []Point{{1, 1}, {1, -1}, {-1, 1}, {-1, -1}, {0, 2}, {0, 0}, {1, 0}}
	h := Hull2D(pts)
	want := []Point{{-1, -1}, {1, -1}, {1, 1}, {0, 2}, {-1, 1}}
	if len(h) != len(want) {
		t.Fatalf("hull %v", h)
	}
	for i := range h {
		if h[i] != want[i] {
			t.Fatalf("hull %v, want %v", h, want)
		}
	}
}

// The cube [−1, 1]³ has 6 facets and 8 vertices, each with 3 active constraints.
func TestVerticesCube(t *testing.T) {
	A := [][]int64{{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}}
	b := []int64{1, 1, 1, 1, 1, 1}
	V := Vertices(A, b)
	if len(V) != 8 {
		t.Fatalf("%d vertices", len(V))
	}
	for _, v := range V {
		if len(Active(A, b, v)) != 3 {
			t.Errorf("vertex %v has %d active constraints", v, len(Active(A, b, v)))
		}
	}
}

// The unit cube cut by x + y + z ≤ 5/2 (written 2x + 2y + 2z ≤ 5) has 7 facets and 10 vertices: the 7 corners of
// the cube other than (1, 1, 1), and the 3 points where the plane meets the edges at (1, 1, 1).
func TestVerticesCutCube(t *testing.T) {
	A := [][]int64{{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}, {2, 2, 2}}
	b := []int64{1, 0, 1, 0, 1, 0, 5}
	V := Vertices(A, b)
	if len(V) != 10 {
		t.Fatalf("%d vertices", len(V))
	}
	half := big.NewRat(1, 2)
	cut := 0
	for _, v := range V {
		for _, c := range v {
			if c.Cmp(half) == 0 {
				cut++
			}
		}
	}
	if cut != 3 {
		t.Errorf("%d coordinates equal to 1/2, want 3", cut)
	}
	// The number of triples tried is C(7, 3) = 35.
	if binom(7, 3) != 35 {
		t.Error("binomial")
	}
	// The check against the hull: each of the 7 inequalities is active at the vertices of one face, with 5, 4 and 3
	// vertices, so each is a facet; the faces have 3·5 + 3·4 + 3 = 30 vertex incidences, so E = 15 and V − E + F = 2.
	want := []int{5, 4, 5, 4, 5, 4, 3}
	inc := 0
	for i := range A {
		c := 0
		for _, v := range V {
			for _, a := range Active(A, b, v) {
				if a == i {
					c++
				}
			}
		}
		if c != want[i] {
			t.Errorf("facet %d has %d vertices, want %d", i, c, want[i])
		}
		inc += c
	}
	if E := inc / 2; len(V)-E+len(A) != 2 {
		t.Errorf("Euler: V = %d, E = %d, F = %d", len(V), E, len(A))
	}
}

func binom(n, k int) int {
	if k == 0 {
		return 1
	}
	return binom(n-1, k-1) * n / k
}

// The diet problem of the chapter: its feasible region has the vertices (0, 4), (1, 2), (3/2, 3/2) and (6, 0).
// Its region is unbounded, so these are its extreme points but not a description of the whole region.
func TestVerticesDiet(t *testing.T) {
	A := [][]int64{{-2, -1}, {-1, -1}, {-1, -3}, {-1, 0}, {0, -1}}
	b := []int64{-4, -3, -6, 0, 0}
	V := Vertices(A, b)
	want := map[string]bool{"0,4,": true, "1,2,": true, "3/2,3/2,": true, "6,0,": true}
	if len(V) != 4 {
		t.Fatalf("%d vertices: %v", len(V), V)
	}
	for _, v := range V {
		if !want[key(v)] {
			t.Errorf("unexpected vertex %s", key(v))
		}
	}
}

// The columns (1, 0), (1, 1), (0, 1) generate the nonnegative quadrant. b = (1, −1) is outside it, and the
// certificate is y = (0, 1): Aᵀy = (0, 1, 1) ≥ 0 and bᵀy = −1 < 0.
func TestFarkasCertificate(t *testing.T) {
	A := [][]float64{{1, 1, 0}, {0, 1, 1}}
	ok, _, y := Farkas(A, []float64{1, -1}, 1e-12)
	if ok {
		t.Fatal("found a solution")
	}
	if !nearVec(y, []float64{0, 1}, 1e-12) {
		t.Errorf("y = %v", y)
	}
	ok, x, _ := Farkas(A, []float64{2, 3}, 1e-12)
	if !ok || !nearVec(mulVec(A, x), []float64{2, 3}, 1e-12) {
		t.Errorf("solvable case: %v %v", ok, x)
	}
	for _, v := range x {
		if v < 0 {
			t.Errorf("x = %v", x)
		}
	}
}

// The diet with a budget: 2x + y ≥ 4, x + y ≥ 3, x + 3y ≥ 6, 3x + 2y ≤ 6, x, y ≥ 0 has no solution. In the form
// Ax ≤ b the certificate is u = (1, 1, 0, 1, 0, 0) ≥ 0 with Aᵀu = 0 and bᵀu = −1 < 0: the first two demands add up
// to 3x + 2y ≥ 7.
func TestDietBudgetCertificate(t *testing.T) {
	A := [][]float64{{-2, -1}, {-1, -1}, {-1, -3}, {3, 2}, {-1, 0}, {0, -1}}
	b := []float64{-4, -3, -6, 6, 0, 0}
	u := []float64{1, 1, 0, 1, 0, 0}
	for j := 0; j < 2; j++ {
		if s := Dot(col(A, j), u); s != 0 {
			t.Errorf("(Aᵀu)_%d = %v", j, s)
		}
	}
	if s := Dot(b, u); s != -1 {
		t.Errorf("bᵀu = %v", s)
	}
	// The same certificate from the cone form: Aᵀu = 0, bᵀu = −1, u ≥ 0 is solvable exactly when the system is not.
	M := [][]float64{make([]float64, 6), make([]float64, 6), make([]float64, 6)}
	for i := range A {
		M[0][i], M[1][i], M[2][i] = A[i][0], A[i][1], b[i]
	}
	ok, w, _ := Farkas(M, []float64{0, 0, -1}, 1e-12)
	if !ok {
		t.Fatal("no certificate found")
	}
	for j := 0; j < 2; j++ {
		if !near(Dot(col(A, j), w), 0, 1e-12) {
			t.Errorf("certificate %v", w)
		}
	}
	if !near(Dot(b, w), -1, 1e-12) {
		t.Errorf("certificate %v", w)
	}
}

// A random check of NNLS: Aᵀr ≤ 0 and xᵀ(Aᵀr) = 0 at the answer, the conditions of the projection onto a cone.
func TestNNLSConditions(t *testing.T) {
	rr := rand.New(rand.NewSource(5))
	for trial := 0; trial < 200; trial++ {
		m, k := 3, 1+rr.Intn(3)
		A := make([][]float64, m)
		for i := range A {
			A[i] = make([]float64, k)
			for j := range A[i] {
				A[i][j] = rr.NormFloat64()
			}
		}
		b := []float64{rr.NormFloat64(), rr.NormFloat64(), rr.NormFloat64()}
		x, r := NNLS(A, b, 1e-12)
		for j := 0; j < k; j++ {
			g := Dot(col(A, j), r)
			if x[j] < 0 || g > 1e-9 || math.Abs(x[j]*g) > 1e-9 {
				t.Fatalf("trial %d: x = %v, Aᵀr = %v", trial, x, g)
			}
		}
	}
}

// The unit cube cut by x + y + z ≤ 2 (exr:cvxs-vertices-compute): the plane goes through three corners, so it
// removes (1, 1, 1) and adds no vertex. There are 7 vertices and 7 facets, and the three corners on the plane have 4
// active constraints each, so 4 of the 35 triples give each of them and 16 triples give a vertex.
func TestExerciseCornerCut(t *testing.T) {
	A := [][]int64{{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}, {1, 1, 1}}
	b := []int64{1, 0, 1, 0, 1, 0, 2}
	V := Vertices(A, b)
	if len(V) != 7 {
		t.Fatalf("%d vertices", len(V))
	}
	degenerate := 0
	for _, v := range V {
		if len(Active(A, b, v)) == 4 {
			degenerate++
		}
	}
	if degenerate != 3 {
		t.Errorf("%d vertices with 4 active constraints, want 3", degenerate)
	}
	hits := 0
	for i := 0; i < 7; i++ {
		for j := i + 1; j < 7; j++ {
			for k := j + 1; k < 7; k++ {
				if x := solveRows(A, b, []int{i, j, k}); x != nil && feasible(A, b, x) {
					hits++
				}
			}
		}
	}
	if hits != 16 {
		t.Errorf("%d triples give a vertex, want 16", hits)
	}
	want := []int{3, 4, 3, 4, 3, 4, 3}
	inc := 0
	for i := range A {
		c := 0
		for _, v := range V {
			for _, a := range Active(A, b, v) {
				if a == i {
					c++
				}
			}
		}
		if c != want[i] {
			t.Errorf("facet %d has %d vertices, want %d", i, c, want[i])
		}
		inc += c
	}
	if E := inc / 2; E != 12 || len(V)-E+len(A) != 2 {
		t.Errorf("Euler: V = %d, E = %d, F = %d", len(V), E, len(A))
	}
}

// The certificate of exr:cvxs-farkas-compute: b = (0, −1, 0) is outside the cone of the four columns. NNLS gives
// x = (0, 0, 5/9, 1/9), the projection p = (2/9, −5/9, 4/9) and y = p − b = (2/9)(1, 2, 2), with Aᵀy = (10/9, 2/3, 0, 0)
// and bᵀy = −4/9.
func TestExerciseFarkasCertificate(t *testing.T) {
	A := [][]float64{{1, -1, 0, 2}, {2, 1, -1, 0}, {0, 1, 1, -1}}
	b := []float64{0, -1, 0}
	ok, _, y := Farkas(A, b, 1e-12)
	if ok {
		t.Fatal("found a solution")
	}
	if !nearVec(y, []float64{2.0 / 9, 4.0 / 9, 4.0 / 9}, 1e-12) {
		t.Errorf("y = %v", y)
	}
	x, _ := NNLS(A, b, 1e-12)
	if !nearVec(x, []float64{0, 0, 5.0 / 9, 1.0 / 9}, 1e-12) {
		t.Errorf("x = %v", x)
	}
	if !nearVec([]float64{Dot(col(A, 0), y), Dot(col(A, 1), y), Dot(col(A, 2), y), Dot(col(A, 3), y)}, []float64{10.0 / 9, 2.0 / 3, 0, 0}, 1e-12) {
		t.Error("Aᵀy")
	}
	if !near(Dot(b, y), -4.0/9, 1e-12) {
		t.Errorf("bᵀy = %v", Dot(b, y))
	}
}
