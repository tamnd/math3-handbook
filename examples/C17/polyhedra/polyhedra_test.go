package polyhedra

import (
	"math"
	"math/rand/v2"
	"testing"
	"time"
)

// cube returns the system 0 <= x_j <= 1 in R^d.
func cube(d int) System {
	var s System
	for j := 0; j < d; j++ {
		up := make([]int64, d)
		up[j] = 1
		lo := make([]int64, d)
		lo[j] = -1
		s.A = append(s.A, up, lo)
		s.B = append(s.B, 1, 0)
	}
	return s
}

func find(t *testing.T, vs []Vertex, num ...int64) int {
	k := Index(vs, num, 1)
	if k < 0 {
		t.Fatalf("vertex %v not found", num)
	}
	return k
}

func TestCube(t *testing.T) {
	for d := 2; d <= 5; d++ {
		s := cube(d)
		vs, vsr := s.Walk()
		adj := s.Graph(vs)
		if len(vs) != 1<<d || Diameter(adj) != d {
			t.Errorf("d=%d: %d vertices, diameter %d", d, len(vs), Diameter(adj))
		}
		zero := make([]int64, d)
		one := make([]int64, d)
		e1 := make([]int64, d)
		for j := range one {
			one[j] = 1
		}
		e1[0] = 1
		u, w, a := find(t, vs, zero...), find(t, vs, one...), find(t, vs, e1...)
		facets := s.Facets(vs, vsr)
		if len(facets) != 2*d || !IsSpindle(vs, facets, u, w) || IsSpindle(vs, facets, u, a) {
			t.Errorf("d=%d: facets %d, spindle tests wrong", d, len(facets))
		}
	}
}

func TestCrossPolytope(t *testing.T) {
	var s System
	for m := 0; m < 8; m++ {
		row := []int64{1, 1, 1}
		for j := 0; j < 3; j++ {
			if m>>j&1 == 1 {
				row[j] = -1
			}
		}
		s.A = append(s.A, row)
		s.B = append(s.B, 1)
	}
	vs, vsr := s.Walk()
	adj := s.Graph(vs)
	facets := s.Facets(vs, vsr)
	top, bottom := find(t, vs, 0, 0, 1), find(t, vs, 0, 0, -1)
	e1, e2 := find(t, vs, 1, 0, 0), find(t, vs, 0, 1, 0)
	if len(vs) != 6 || len(facets) != 8 || Diameter(adj) != 2 {
		t.Fatalf("octahedron: %d vertices, %d facets", len(vs), len(facets))
	}
	if !IsSpindle(vs, facets, top, bottom) || IsSpindle(vs, facets, e1, e2) {
		t.Errorf("octahedron: wrong spindle tests")
	}
}

// TestVolumeProgram checks the program of the volume: maximize 3x1 + 2x2
// with x1 + x2 <= 4, x1 + 3x2 <= 6, x1 <= 3 and x >= 0.
func TestVolumeProgram(t *testing.T) {
	s := System{
		A: [][]int64{{1, 1}, {1, 3}, {1, 0}, {-1, 0}, {0, -1}},
		B: []int64{4, 6, 3, 0, 0},
	}
	vs := s.Vertices()
	if len(vs) != 4 || Diameter(s.Graph(vs)) != 2 {
		t.Fatalf("got %v", vs)
	}
	best, arg := int64(math.MinInt64), -1
	for k, v := range vs {
		if val := 3*v.Num[0] + 2*v.Num[1]; v.Den == 1 && val > best {
			best, arg = val, k
		}
	}
	if best != 11 || vs[arg].String() != "(3, 1)" || len(vs[arg].Tight) != 3 {
		t.Errorf("optimum %d at %v", best, vs[arg])
	}
	// The dual prices y = (2 - 3t, t, 1 + 2t), 0 <= t <= 2/3, have the value
	// 11. For t = 1/3 all three are positive: strict complementarity.
	for _, y := range [][3]float64{{2, 0, 1}, {1, 1.0 / 3, 5.0 / 3}, {0, 2.0 / 3, 7.0 / 3}} {
		r1 := y[0] + y[1] + y[2] - 3
		r2 := y[0] + 3*y[1] - 2
		val := 4*y[0] + 6*y[1] + 3*y[2]
		if math.Abs(r1) > 1e-12 || math.Abs(r2) > 1e-12 || math.Abs(val-11) > 1e-12 {
			t.Errorf("prices %v: reduced costs %v %v, value %v", y, r1, r2, val)
		}
	}
}

// TestPowerOfTwo solves x_1 = 2, x_{i+1} = 2 x_i, written as inequalities.
func TestPowerOfTwo(t *testing.T) {
	const n = 10
	var s System
	add := func(row []int64, b int64) {
		s.A = append(s.A, row)
		s.B = append(s.B, b)
		neg := make([]int64, n)
		for j := range row {
			neg[j] = -row[j]
		}
		s.A = append(s.A, neg)
		s.B = append(s.B, -b)
	}
	r := make([]int64, n)
	r[0] = 1
	add(r, 2)
	for i := 0; i+1 < n; i++ {
		r := make([]int64, n)
		r[i], r[i+1] = 2, -1
		add(r, 0)
	}
	num, den, ok := s.solve([]int{0, 2, 4, 6, 8, 10, 12, 14, 16, 18})
	if !ok || den != 1 || num[n-1] != 1<<n {
		t.Errorf("x_n = %d/%d", num[n-1], den)
	}
}

// TestSantos checks the 5-spindle of Santos: 48 facets, 322 vertices, and
// the length 6 between e5 and -e5.
func TestSantos(t *testing.T) {
	start := time.Now()
	s := SantosSpindle()
	vs, vsr := s.Walk()
	facets := s.Facets(vs, vsr)
	adj := s.Graph(vs)
	u, w := find(t, vs, 0, 0, 0, 0, 1), find(t, vs, 0, 0, 0, 0, -1)
	if len(vs) != 322 || len(facets) != 48 {
		t.Errorf("%d vertices, %d facets", len(vs), len(facets))
	}
	if !IsSpindle(vs, facets, u, w) {
		t.Errorf("not a spindle")
	}
	if l := Distances(adj, u)[w]; l != 6 {
		t.Errorf("length %d", l)
	}
	if len(vsr) != 0 {
		t.Errorf("unbounded")
	}
	t.Logf("Santos spindle: %d vertices, %d facets, %v", len(vs), len(facets), time.Since(start))
}

// TestKleeWalkup checks the unbounded polyhedron of Klee and Walkup in the
// form of Stephen and Yusun: dimension 4, 8 facets, diameter 5.
func TestKleeWalkup(t *testing.T) {
	s := System{
		A: [][]int64{{6, 3, 0, -1}, {3, 6, -1, 0}, {35, 45, -6, -3}, {45, 35, -3, -6},
			{-1, 0, 0, 0}, {0, -1, 0, 0}, {0, 0, -1, 0}, {0, 0, 0, -1}},
		B: []int64{1, 1, 8, 8, 0, 0, 0, 0},
	}
	vs, vsr := s.Walk()
	adj := s.Graph(vs)
	facets := s.Facets(vs, vsr)
	if len(facets) != 8 || len(vsr) == 0 || Diameter(adj) != 5 {
		t.Errorf("%d vertices, %d facets, %d rays, diameter %d",
			len(vs), len(facets), len(vsr), Diameter(adj))
	}
	t.Logf("Klee-Walkup: %d vertices, %d rays", len(vs), len(vsr))
}

// spindle3 is a 3-spindle with the apices 0 and (0, 0, 2). Four facets pass
// through 0 and three through (0, 0, 2).
func spindle3() System {
	return System{
		A: [][]int64{{1, 0, -1}, {-1, 0, -1}, {0, 1, -1}, {0, -1, -1},
			{2, 0, 1}, {-1, 2, 1}, {-1, -2, 1}},
		B: []int64{0, 0, 0, 0, 2, 2, 2},
	}
}

// TestDStep runs one step of the strong d-step construction on spindle3 and
// checks that the result is a 4-spindle with 8 facets and a larger length.
func TestDStep(t *testing.T) {
	s := spindle3()
	vs, vsr := s.Walk()
	facets := s.Facets(vs, vsr)
	u, v := find(t, vs, 0, 0, 0), find(t, vs, 0, 0, 2)
	if len(facets) != 7 || !IsSpindle(vs, facets, u, v) {
		t.Fatalf("spindle3: %d facets", len(facets))
	}
	l := Distances(s.Graph(vs), u)[v]
	w := DStep(s, 0, 4, 1, 100, 1, 100)
	ws, wsr := w.Walk()
	wf := w.Facets(ws, wsr)
	wu, wv := find(t, ws, 0, 0, 0, 0), find(t, ws, 0, 0, 2, 0)
	wl := Distances(w.Graph(ws), wu)[wv]
	if len(wf) != 8 || !IsSpindle(ws, wf, wu, wv) || wl < l+1 || len(wsr) != 0 {
		t.Errorf("step: %d facets, length %d from %d", len(wf), wl, l)
	}
	// The wedge alone keeps the length and is not a spindle for these apices.
	x := Wedge(s, 4)
	xs, xsr := x.Walk()
	xf := x.Facets(xs, xsr)
	xu, xv := find(t, xs, 0, 0, 0, 2), find(t, xs, 0, 0, 2, 0)
	if IsSpindle(xs, xf, xu, xv) {
		t.Errorf("the wedge should not be a spindle")
	}
	t.Logf("spindle3: %d vertices, length %d; step: %d vertices, length %d; wedge: %d vertices, length %d",
		len(vs), l, len(ws), wl, len(xs), Distances(x.Graph(xs), xu)[xv])
}

// TestRandomPolytopes computes diameters of random 3-polytopes and checks
// the bound n - d of Hirsch, which holds in dimension 3.
func TestRandomPolytopes(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 2026))
	for trial := 0; trial < 20; trial++ {
		// The box -20 <= x_j <= 20 keeps the polytope bounded.
		var s System
		for j := 0; j < 3; j++ {
			up, lo := make([]int64, 3), make([]int64, 3)
			up[j], lo[j] = 1, -1
			s.A = append(s.A, up, lo)
			s.B = append(s.B, 20, 20)
		}
		for i := 0; i < 14; i++ {
			s.A = append(s.A, []int64{r.Int64N(11) - 5, r.Int64N(11) - 5, r.Int64N(11) - 5})
			s.B = append(s.B, 10)
		}
		vs, vsr := s.Walk()
		n := len(s.Facets(vs, vsr))
		if diam := Diameter(s.Graph(vs)); diam < 0 || diam > n-3 {
			t.Errorf("trial %d: diameter %d with %d facets", trial, diam, n)
		}
	}
}

func TestTodd(t *testing.T) {
	for _, c := range SpecialCases() {
		d, n := c[0], c[1]
		if lhs, rhs := ToddStep(d, n), ToddBound(d, n); lhs > rhs {
			t.Errorf("d=%d n=%d: %v > %v", d, n, lhs, rhs)
		} else {
			t.Logf("d=%d n=%d: %v <= %.2f", d, n, lhs, rhs)
		}
	}
	// The general step: m + 2 <= m^(log2 3)/3 for m >= 10 (d = 3), and
	// 3/d + 1/d^2 <= 1 for d >= 4.
	for m := 10; m <= 1000; m++ {
		if float64(m+2) > math.Pow(float64(m), math.Log2(3))/3 {
			t.Errorf("d=3, m=%d", m)
		}
	}
}

func TestEllipsoid(t *testing.T) {
	for n := 1; n <= 60; n++ {
		if VolumeRatio(n) >= math.Exp(-1/(2*float64(n)+2)) {
			t.Errorf("n=%d: ratio %v", n, VolumeRatio(n))
		}
	}
	// Three steps in the plane: x1 >= 1, x2 >= 1, x1 + x2 <= 4 from the disk
	// of radius 8. The steps cut with rows 1, 2 and 3 in turn.
	A := [][]float64{{-1, 0}, {0, -1}, {1, 1}}
	b := []float64{-1, -1, 4}
	trace, ok := Feasible(A, b, 8, 10)
	if !ok || len(trace) != 4 {
		t.Fatalf("ok=%v after %d steps", ok, len(trace)-1)
	}
	for k, e := range trace {
		t.Logf("E_%d: center %.4f, Q %.4f", k, e.C, e.Q)
	}
	// The new ellipsoid contains the half of the old one: test points.
	r := rand.New(rand.NewPCG(1, 2))
	e := Ellipsoid{C: []float64{0.3, -0.2, 0.1}, Q: [][]float64{{2, 0.5, 0}, {0.5, 1, 0.2}, {0, 0.2, 0.5}}}
	c := []float64{1, -2, 0.5}
	f := e.Cut(c)
	for i := 0; i < 2000; i++ {
		x := []float64{r.Float64()*4 - 2, r.Float64()*4 - 2, r.Float64()*4 - 2}
		if inside(e, x) && dotf(c, x) <= dotf(c, e.C) && !inside(f, x) {
			t.Fatalf("point %v of the half is not in the new ellipsoid", x)
		}
	}
}

func dotf(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

// inside solves Q z = x - C by Gaussian elimination and tests <x - C, z> <= 1.
func inside(e Ellipsoid, x []float64) bool {
	n := len(x)
	m := make([][]float64, n)
	for i := range m {
		m[i] = append(append([]float64(nil), e.Q[i]...), x[i]-e.C[i])
	}
	for k := 0; k < n; k++ {
		for i := k + 1; i < n; i++ {
			f := m[i][k] / m[k][k]
			for j := k; j <= n; j++ {
				m[i][j] -= f * m[k][j]
			}
		}
	}
	z := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := m[i][n]
		for j := i + 1; j < n; j++ {
			s -= m[i][j] * z[j]
		}
		z[i] = s / m[i][i]
	}
	return dotf(z, []float64{x[0] - e.C[0], x[1] - e.C[1], x[2] - e.C[2]}) <= 1+1e-12
}
