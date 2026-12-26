package polyhedra

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"sort"
	"testing"
)

func str(v []*big.Rat) string {
	s := ""
	for i, x := range v {
		if i > 0 {
			s += " "
		}
		s += x.RatString()
	}
	return s
}

func rowStr(r Row) string { return str(r.A) + " <= " + r.B.RatString() }

func solve(t *testing.T, c []*big.Rat, rows []Row) *Tableau {
	t.Helper()
	tab, err := Solve(c, rows)
	if err != nil {
		t.Fatal(err)
	}
	return tab
}

// edges are the inequalities x_u + x_v ≤ 1 of the triangle, and halves is the polytope that they give with x ≥ 0.
var edges = []Row{R(1, 1, 1, 0), R(1, 0, 1, 1), R(1, 1, 0, 1)}

func withSigns(n int, rows []Row) []Row {
	out := append([]Row{}, rows...)
	for j := 0; j < n; j++ {
		a := make([]int64, n)
		a[j] = -1
		out = append(out, R(0, a...))
	}
	return out
}

// The triangle of Section 2.1: the value 3/2 at (1/2, 1/2, 1/2), with the dual solution (1/2, 1/2, 1/2). With the
// inequality x₁+x₂+x₃ ≤ 1 the value is 1, and that inequality has the multiplier 1.
func TestTriangle(t *testing.T) {
	c := Vec(1, 1, 1)
	tab := solve(t, c, edges)
	if got := tab.Z.RatString() + "; " + str(tab.X()) + "; " + str(tab.Y()); got != "3/2; 1/2 1/2 1/2; 1/2 1/2 1/2" {
		t.Error(got)
	}
	tab = solve(t, c, append(append([]Row{}, edges...), R(1, 1, 1, 1)))
	if got := tab.Z.RatString() + "; " + str(tab.Y()); got != "1; 0 0 0 1" {
		t.Error(got)
	}
	// Five corners before the repair, four after it, and then the edge inequalities are superfluous.
	if n := len(Corners(3, withSigns(3, edges))); n != 5 {
		t.Errorf("%d corners", n)
	}
	four := Corners(3, withSigns(3, append(append([]Row{}, edges...), R(1, 1, 1, 1))))
	want := map[string]bool{"0 0 0": true, "1 0 0": true, "0 1 0": true, "0 0 1": true}
	for _, v := range four {
		if !want[str(v)] {
			t.Errorf("corner %s", str(v))
		}
	}
	if len(four) != 4 || len(Corners(3, withSigns(3, []Row{R(1, 1, 1, 1)}))) != 4 {
		t.Errorf("%d corners after the repair", len(four))
	}
}

// The example of Section 2.3 with one inequality of each kind: maximize 3x₁+x₂+x₃ subject to x₁+x₂+x₃ ≤ 4,
// x₁−x₃ = 1, x₂ ≥ 1, x₁, x₂ ≥ 0 and x₃ free, as rows for (x₁, x₂, x₃⁺, x₃⁻).
func TestMixedProgram(t *testing.T) {
	rows := []Row{R(4, 1, 1, 1, -1), R(1, 1, 0, -1, 1), R(-1, -1, 0, 1, -1), R(-1, 0, -1, 0, 0)}
	tab := solve(t, Vec(3, 1, 1, -1), rows)
	x, y := tab.X(), tab.Y()
	x3 := new(big.Rat).Sub(x[2], x[3])
	y2 := new(big.Rat).Sub(y[1], y[2])
	y3 := new(big.Rat).Neg(y[3])
	got := fmt.Sprint(tab.Z.RatString(), "; ", x[0].RatString(), " ", x[1].RatString(), " ", x3.RatString(), "; ",
		y[0].RatString(), " ", y2.RatString(), " ", y3.RatString())
	if got != "8; 2 1 1; 2 1 -1" {
		t.Error(got)
	}
}

// The square pyramid has 5 corners, 8 edges and 5 facets, the prism over a triangle 6, 9 and 5.
func TestFaceCounts(t *testing.T) {
	pyramid := []Row{R(0, 0, 0, -1), R(1, 1, 0, 1), R(1, -1, 0, 1), R(1, 0, 1, 1), R(1, 0, -1, 1)}
	prism := []Row{R(0, -1, 0, 0), R(0, 0, -1, 0), R(1, 1, 1, 0), R(0, 0, 0, -1), R(1, 0, 0, 1)}
	if got := fmt.Sprint(Counts(3, Faces(3, pyramid))); got != "[5 8 5 1]" {
		t.Error("pyramid", got)
	}
	if got := fmt.Sprint(Counts(3, Faces(3, prism))); got != "[6 9 5 1]" {
		t.Error("prism", got)
	}
	if got := fmt.Sprint(Counts(3, Faces(3, withSigns(3, edges)))); got != "[5 9 6 1]" {
		t.Error("halves", got)
	}
	if got := fmt.Sprint(Counts(3, Faces(3, withSigns(3, []Row{R(1, 1, 1, 1)})))); got != "[4 6 4 1]" {
		t.Error("repaired", got)
	}
	// The apex of the pyramid is on four of the five facets.
	for _, f := range Faces(3, pyramid) {
		if f.Dim == 0 && len(f.Tight) == 4 {
			return
		}
	}
	t.Error("no corner with four tight rows")
}

func graphSets(n int, es [][2]int) [][]*big.Rat {
	var out [][]*big.Rat
	for s := 0; s < 1<<n; s++ {
		ok := true
		for _, e := range es {
			ok = ok && (s>>e[0]&1 == 0 || s>>e[1]&1 == 0)
		}
		if ok {
			v := make([]int64, n)
			for i := range v {
				v[i] = int64(s >> i & 1)
			}
			out = append(out, Vec(v...))
		}
	}
	return out
}

func facetStrings(points [][]*big.Rat) map[string]bool {
	m := map[string]bool{}
	for _, r := range Facets(points) {
		m[rowStr(r)] = true
	}
	return m
}

// The polytope of the independent sets of the triangle has four facets, that of the path with three vertices five,
// and that of the cycle with five vertices eleven.
func TestIndependentSetPolytopes(t *testing.T) {
	cases := []struct {
		n, sets, facets int
		es              [][2]int
		must            string
	}{
		{3, 4, 4, [][2]int{{0, 1}, {1, 2}, {0, 2}}, "1 1 1 <= 1"},
		{3, 5, 5, [][2]int{{0, 1}, {1, 2}}, "0 1 1 <= 1"},
		{5, 11, 11, [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 0}}, "1 1 1 1 1 <= 2"},
	}
	for _, c := range cases {
		points := graphSets(c.n, c.es)
		f := facetStrings(points)
		if len(points) != c.sets || len(f) != c.facets || !f[c.must] {
			t.Errorf("n = %d: %d sets, facets %v", c.n, len(points), f)
		}
	}
	// Without the inequality of the whole cycle the program has the value 5/2.
	tab := solve(t, Vec(1, 1, 1, 1, 1), []Row{R(1, 1, 1, 0, 0, 0), R(1, 0, 1, 1, 0, 0), R(1, 0, 0, 1, 1, 0),
		R(1, 0, 0, 0, 1, 1), R(1, 1, 0, 0, 0, 1)})
	if tab.Z.RatString() != "5/2" {
		t.Error(tab.Z.RatString())
	}
}

// The three perfect matchings of K₄ are three points of R⁶ with the distance 2, and their hull has the dimension 2.
func TestPerfectMatchingsK4(t *testing.T) {
	// the edges 12, 13, 14, 23, 24, 34
	p := [][]*big.Rat{Vec(1, 0, 0, 0, 0, 1), Vec(0, 1, 0, 0, 1, 0), Vec(0, 0, 1, 1, 0, 0)}
	if Dim(p) != 2 {
		t.Error("dimension", Dim(p))
	}
	for i := range p {
		d := new(big.Rat)
		for j := range p[i] {
			v := new(big.Rat).Sub(p[i][j], p[(i+1)%3][j])
			d.Add(d, v.Mul(v, v))
		}
		if d.RatString() != "4" {
			t.Error("squared distance", d.RatString())
		}
	}
	// The four equations x(δ(v)) = 1 with x ≥ 0 have these three corners. The rank of the equations is 4.
	eq := []Row{R(1, 1, 1, 1, 0, 0, 0), R(1, 1, 0, 0, 1, 1, 0), R(1, 0, 1, 0, 1, 0, 1), R(1, 0, 0, 1, 0, 1, 1)}
	var rows []Row
	var m [][]*big.Rat
	for _, r := range eq {
		m = append(m, r.A)
		neg := Row{B: new(big.Rat).Neg(r.B)}
		for _, v := range r.A {
			neg.A = append(neg.A, new(big.Rat).Neg(v))
		}
		rows = append(rows, r, neg)
	}
	if Rank(m) != 4 || len(Corners(6, withSigns(6, rows))) != 3 {
		t.Error("rank", Rank(m), "corners", len(Corners(6, withSigns(6, rows))))
	}
}

// The program and its dual have the same value on random programs, y is feasible for the dual, and the products of
// complementary slackness are 0.
func TestRandomDuality(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 2))
	optimal, infeasible, unbounded := 0, 0, 0
	for k := 0; k < 400; k++ {
		n, m := 1+rng.IntN(5), 1+rng.IntN(6)
		draw := func(lo, hi int) int64 { return int64(lo + rng.IntN(hi-lo+1)) }
		c := make([]int64, n)
		for j := range c {
			c[j] = draw(-3, 6)
		}
		rows := make([]Row, m)
		for i := range rows {
			a := make([]int64, n)
			for j := range a {
				a[j] = draw(-3, 5)
			}
			rows[i] = R(draw(-2, 9), a...)
		}
		tab, err := Solve(Vec(c...), rows)
		if err == ErrInfeasible {
			infeasible++
			continue
		}
		if err == ErrUnbounded {
			unbounded++
			continue
		}
		optimal++
		x, y, yb := tab.X(), tab.Y(), new(big.Rat)
		yA := Vec(make([]int64, n)...)
		for i, r := range rows {
			slack := new(big.Rat).Sub(r.B, Dot(r.A, x))
			if slack.Sign() < 0 || y[i].Sign() < 0 || slack.Mul(slack, y[i]).Sign() != 0 {
				t.Fatal("row", i)
			}
			yb.Add(yb, new(big.Rat).Mul(y[i], r.B))
			for j := range yA {
				yA[j].Add(yA[j], new(big.Rat).Mul(y[i], r.A[j]))
			}
		}
		for j := range yA {
			d := yA[j].Sub(yA[j], big.NewRat(c[j], 1))
			if d.Sign() < 0 || x[j].Sign() < 0 || d.Mul(d, x[j]).Sign() != 0 {
				t.Fatal("column", j)
			}
		}
		if yb.Cmp(tab.Z) != 0 || Dot(Vec(c...), x).Cmp(tab.Z) != 0 {
			t.Fatal("values", yb, tab.Z)
		}
	}
	if optimal < 50 || infeasible < 20 || unbounded < 20 {
		t.Error("cases", optimal, infeasible, unbounded)
	}
}

// The polyhedron P of Section 2.6 and the hull of its nine integer points.
var plane = []Row{R(3, -1, 2), R(7, 2, 1)}

var planeHull = []Row{R(1, -1, 1), R(2, 0, 1), R(4, 1, 1), R(3, 1, 0)}

func TestIntegerHull(t *testing.T) {
	var points [][]*big.Rat
	for x := int64(0); x <= 9; x++ {
		for y := int64(0); y <= 9; y++ {
			p, in := Vec(x, y), true
			for _, r := range plane {
				in = in && Dot(r.A, p).Cmp(r.B) <= 0
			}
			if in {
				points = append(points, p)
			}
		}
	}
	f := facetStrings(points)
	if len(points) != 10 || len(f) != 6 {
		t.Errorf("%d points, facets %v", len(points), f)
	}
	for _, r := range withSigns(2, planeHull) {
		if !f[rowStr(r)] {
			t.Error("missing", rowStr(r))
		}
	}
	corners := map[string]bool{}
	for _, v := range Corners(2, withSigns(2, plane)) {
		corners[str(v)] = true
	}
	for _, s := range []string{"0 0", "0 3/2", "11/5 13/5", "7/2 0"} {
		if !corners[s] || len(corners) != 4 {
			t.Error("corners", corners)
		}
	}
}

// The loop on the plane example: three rounds, with the values 61/5, 31/3 and 10.
func TestPlaneLoop(t *testing.T) {
	rounds, _, err := CuttingLoop(Vec(2, 3), plane, MostViolated(withSigns(2, planeHull)))
	if err != nil {
		t.Fatal(err)
	}
	got := ""
	for _, r := range rounds {
		got += r.Value.RatString() + " at " + str(r.X)
		if r.Cut != nil {
			got += ", add " + rowStr(*r.Cut)
		}
		got += "; "
	}
	if got != "61/5 at 11/5 13/5, add 1 1 <= 4; 31/3 at 5/3 7/3, add 0 1 <= 2; 10 at 2 2; " {
		t.Error(got)
	}
}

// The family x(S) ≤ n + (n−1) + … with one inequality for each set S: the table of Section 2.9. The coefficients of
// the objective function are from 1 to 50, and the start is x_j ≤ n. The optimal value pairs the largest coefficient
// with n, the next one with n−1, and so on.
func TestStaircaseTable(t *testing.T) {
	want := map[int][4]int{ // rounds, rows of the last program, pivots, pivots if each round starts again
		4: {4, 7, 8, 25}, 8: {10, 17, 21, 117}, 12: {22, 33, 51, 376}, 16: {35, 50, 77, 1331}, 20: {55, 74, 173, 2183},
	}
	for n, w := range want {
		rng := rand.New(rand.NewPCG(uint64(n), 1))
		c := make([]int64, n)
		for j := range c {
			c[j] = int64(1 + rng.IntN(50))
		}
		var start []Row
		for j := 0; j < n; j++ {
			a := make([]int64, n)
			a[j] = 1
			start = append(start, R(int64(n), a...))
		}
		rounds, tab, err := CuttingLoop(Vec(c...), start, Staircase)
		if err != nil {
			t.Fatal(err)
		}
		got := [4]int{len(rounds), tab.M, tab.Pivots, restart(t, Vec(c...), start, rounds)}
		if got != w {
			t.Errorf("n = %d: %v", n, got)
		}
		sort.Slice(c, func(i, j int) bool { return c[i] > c[j] })
		best := int64(0)
		for k, v := range c {
			best += v * int64(n-k)
		}
		if tab.Z.Cmp(big.NewRat(best, 1)) != 0 {
			t.Error("value", tab.Z, best)
		}
	}
}

// restart counts the pivots if each round starts again from nothing.
func restart(t *testing.T, c []*big.Rat, start []Row, rounds []Round) int {
	rows, pivots := append([]Row{}, start...), 0
	for _, r := range rounds {
		tab := solve(t, c, rows)
		if tab.Z.Cmp(r.Value) != 0 {
			t.Fatal("other value", tab.Z, r.Value)
		}
		pivots += tab.Pivots
		if r.Cut != nil {
			rows = append(rows, *r.Cut)
		}
	}
	return pivots
}

// The two systems of Section 2.7 at the corner (0, 0): with (1, 0) and (1, 2) the vector (1, 1) of the cone is not a
// sum with whole multipliers, and with (1, 1) each integer vector of the cone is one.
func TestConeSystems(t *testing.T) {
	two, three := [][2]int{{1, 0}, {1, 2}}, [][2]int{{1, 0}, {1, 1}, {1, 2}}
	bad, all := 0, 0
	for a := 0; a <= 12; a++ {
		for b := 0; b <= 2*a; b++ {
			all++
			c := [2]int{a, b}
			if !Generated(c, three, 12) {
				t.Error("three", c)
			}
			if Generated(c, two, 12) != (b%2 == 0) {
				t.Error("two", c)
			}
			if b%2 == 1 {
				bad++
			}
		}
	}
	if fmt.Sprint(ConeGenerators([2]int{1, 0}, [2]int{1, 2})) != "[[1 0] [1 1] [1 2] [2 2]]" {
		t.Error(ConeGenerators([2]int{1, 0}, [2]int{1, 2}))
	}
	// the triangle with the corner (1, 0) of Section 2.6, the vector (1, 0)
	if Generated([2]int{1, 0}, [][2]int{{1, 1}, {1, -1}}, 9) || !Generated([2]int{1, 0}, [][2]int{{1, 0}}, 1) {
		t.Error("triangle")
	}
	if all != 169 || bad != 78 {
		t.Error("counts", all, bad)
	}
}

func TestHermite(t *testing.T) {
	a := [][]int64{{4, 6, 10}, {3, 5, 9}}
	h, u := Hermite(a)
	if got := fmt.Sprint(h, u); got != "[[2 0 0] [0 1 0]] [[9 -5 -2] [-9 5 3] [2 -1 -1]]" {
		t.Error(got)
	}
	rng := rand.New(rand.NewPCG(3, 5))
	for k := 0; k < 200; k++ {
		m := 1 + rng.IntN(3)
		n := m + rng.IntN(3)
		a := make([][]int64, m)
		q := make([][]*big.Rat, m)
		for i := range a {
			a[i] = make([]int64, n)
			for j := range a[i] {
				a[i][j] = int64(rng.IntN(19) - 9)
			}
			q[i] = Vec(a[i]...)
		}
		if Rank(q) < m {
			continue
		}
		h, u := Hermite(a)
		for i := range h {
			for j := range h[i] {
				s := new(big.Int)
				for l := range u {
					s.Add(s, new(big.Int).Mul(big.NewInt(a[i][l]), u[l][j]))
				}
				ok := s.Cmp(h[i][j]) == 0 && (j <= i || s.Sign() == 0) && (j != i || s.Sign() > 0) &&
					(j >= i || s.Sign() >= 0 && s.Cmp(h[i][i]) < 0)
				if !ok {
					t.Fatal(a, h)
				}
			}
		}
		ur := make([][]*big.Rat, n)
		for i := range u {
			for _, v := range u[i] {
				ur[i] = append(ur[i], new(big.Rat).SetInt(v))
			}
		}
		if d := Det(ur); d.Cmp(big.NewRat(1, 1)) != 0 && d.Cmp(big.NewRat(-1, 1)) != 0 {
			t.Fatal("det U", d)
		}
	}
}

// Four steps of the ellipsoid method for the triangle x₁ ≥ 2, x₂ ≥ 1, 2x₁ + x₂ ≤ 6 from the disk of radius 5.
func TestEllipsoid(t *testing.T) {
	run := Run([][]float64{{-1, 0}, {0, -1}, {2, 1}}, []float64{-2, -1, 6}, 5, 50)
	want := []struct {
		x, y, area float64
		row        int
	}{{0, 0, 78.54, 1}, {1.667, 0, 60.46, 1}, {2.778, 0, 46.54, 2}, {2.778, 2.222, 35.83, 3}, {2.131, 1.252, 27.58, 0}}
	if len(run) != len(want) {
		t.Fatal(len(run))
	}
	for k, w := range want {
		e := run[k]
		if math.Abs(e.E.Z[0]-w.x) > 6e-4 || math.Abs(e.E.Z[1]-w.y) > 6e-4 || math.Abs(e.E.Area()-w.area) > 6e-3 ||
			e.Row != w.row-1 {
			t.Error(k, e.E.Z, e.E.Area(), e.Row)
		}
	}
	if f := Factor(2); math.Abs(f-4/(3*math.Sqrt(3))) > 1e-12 || math.Abs(run[1].E.Area()/run[0].E.Area()-f) > 1e-12 {
		t.Error("factor", f)
	}
	for n := 1; n <= 200; n++ {
		if Factor(n) > math.Exp(-1/(2*float64(n+1))) {
			t.Error("bound", n)
		}
	}
	r := (0.5 + 1 - math.Sqrt(1.25)) / 2
	if math.Abs(r-0.191) > 5e-4 || StepBound(2, 5, r) != 39 {
		t.Error("radius", r, "steps", StepBound(2, 5, r))
	}
	// the table of Section 2.8
	for n, w := range map[int][2]float64{1: {0.5, 0.7788}, 2: {0.7698, 0.8465}, 3: {0.8438, 0.8825}, 10: {0.9511, 0.9556},
		100: {0.9950, 0.9951}} {
		if math.Abs(Factor(n)-w[0]) > 6e-5 || math.Abs(math.Exp(-1/(2*float64(n+1)))-w[1]) > 6e-5 {
			t.Error("table", n, Factor(n), math.Exp(-1/(2*float64(n+1))))
		}
	}
}
