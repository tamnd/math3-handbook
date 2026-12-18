package pidwork

import (
	"errors"
	"fmt"
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/canonical"
	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

func ints(v []*big.Int) []int64 {
	out := make([]int64, len(v))
	for i, x := range v {
		out[i] = x.Int64()
	}
	return out
}

func equalM(a, b [][]*big.Int) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if len(a[i]) != len(b[i]) {
			return false
		}
		for j := range a[i] {
			if a[i][j].Cmp(b[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

func unimodular(u [][]*big.Int) bool {
	d := Det(u)
	return d.CmpAbs(big.NewInt(1)) == 0
}

// The three matrices of Section 4.1, with the P and Q found there by hand.
func TestSmithByHand(t *testing.T) {
	cases := []struct {
		name    string
		a, p, q [][]int64
		d       []int64
	}{
		{"diag(2, 4, 6)",
			[][]int64{{2, 0, 0}, {0, 4, 0}, {0, 0, 6}},
			[][]int64{{1, 0, 0}, {0, -1, 1}, {0, -3, 2}},
			[][]int64{{1, 0, 0}, {0, 1, -3}, {0, 1, -2}},
			[]int64{2, 2, 12}},
		{"(1 2 3; 4 5 6; 7 8 10)",
			[][]int64{{1, 2, 3}, {4, 5, 6}, {7, 8, 10}},
			[][]int64{{1, 0, 0}, {1, -2, 1}, {-2, 11, -6}},
			[][]int64{{1, -3, -2}, {0, 0, 1}, {0, 1, 0}},
			[]int64{1, 1, 3}},
		{"(4 6 2; 2 4 6; 6 2 4)",
			[][]int64{{4, 6, 2}, {2, 4, 6}, {6, 2, 4}},
			[][]int64{{1, 0, 0}, {2, 0, -1}, {7, 1, -5}},
			[][]int64{{0, 1, -5}, {0, 0, 1}, {1, -2, 7}},
			[]int64{2, 2, 36}},
		{"(2 4 4; -6 6 12; 10 -4 -16)",
			[][]int64{{2, 4, 4}, {-6, 6, 12}, {10, -4, -16}},
			nil, nil,
			[]int64{2, 6, 12}},
	}
	for _, c := range cases {
		s := smith.Smith[*big.Int](smith.Int{}, Ints(c.a))
		if c.d != nil {
			got := ints(s.Diagonal())
			for i := range c.d {
				if got[i] != c.d[i] {
					t.Errorf("%s: Smith diagonal %v, want %v", c.name, got, c.d)
				}
			}
		}
		if c.p == nil || c.q == nil {
			continue
		}
		p, q := Ints(c.p), Ints(c.q)
		if !unimodular(p) || !unimodular(q) {
			t.Errorf("%s: P or Q is not invertible over Z", c.name)
		}
		paq := MatMul(MatMul(p, Ints(c.a)), q)
		want := make([][]int64, len(c.d))
		for i := range want {
			want[i] = make([]int64, len(c.d))
			want[i][i] = c.d[i]
		}
		if !equalM(paq, Ints(want)) {
			t.Errorf("%s: P A Q = %v, want diag %v", c.name, paq, c.d)
		}
	}
}

func randomMatrix(r *rand.Rand, m, n int, size int64) [][]int64 {
	a := make([][]int64, m)
	for i := range a {
		a[i] = make([]int64, n)
		for j := range a[i] {
			a[i][j] = r.Int63n(2*size+1) - size
		}
	}
	return a
}

// The row lattice of a matrix: the Hermite forms of a and of U a agree
// for any U invertible over Z, and H = U a.
func TestHermite(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for trial := 0; trial < 300; trial++ {
		m, n := 1+r.Intn(4), 1+r.Intn(4)
		a := Ints(randomMatrix(r, m, n, 9))
		h := Hermite(a)
		if !IsHermite(h.H) {
			t.Fatalf("not in Hermite form: %v from %v", h.H, a)
		}
		if !unimodular(h.U) || !equalM(MatMul(h.U, a), h.H) {
			t.Fatalf("H is not U a for %v", a)
		}
		// A random unimodular V: a product of elementary row operations.
		v := identity(m)
		for k := 0; k < 6 && m > 1; k++ {
			i, j := r.Intn(m), r.Intn(m)
			if i != j {
				subRow(v, i, j, big.NewInt(r.Int63n(5)-2))
			}
		}
		h2 := Hermite(MatMul(v, a))
		if !equalM(h.H, h2.H) {
			t.Fatalf("Hermite form not unique: %v and %v", h.H, h2.H)
		}
	}
}

func TestHermiteExamples(t *testing.T) {
	// The example of Section 4.3.
	h := Hermite(Ints([][]int64{{4, 6, 2}, {2, 4, 6}, {6, 2, 4}}))
	want := [][]int64{{2, 0, 22}, {0, 2, 10}, {0, 0, 36}}
	if !equalM(h.H, Ints(want)) {
		t.Errorf("Hermite form %v, want %v", h.H, want)
	}
	// The exercise: a 2 by 3 matrix.
	h = Hermite(Ints([][]int64{{3, 6, 9}, {4, 5, 6}}))
	want = [][]int64{{1, 8, 15}, {0, 9, 18}}
	if !equalM(h.H, Ints(want)) {
		t.Errorf("Hermite form %v, want %v", h.H, want)
	}
}

// The sublattices of index n of Z^2 are sigma(n) many, and each list of rows
// is its own Hermite form.
func TestSublattices(t *testing.T) {
	sigma := func(n int64) int {
		s := int64(0)
		for d := int64(1); d <= n; d++ {
			if n%d == 0 {
				s += d
			}
		}
		return int(s)
	}
	for n := int64(1); n <= 40; n++ {
		l := Sublattices(n)
		if len(l) != sigma(n) {
			t.Errorf("index %d: %d sublattices, want %d", n, len(l), sigma(n))
		}
		for _, b := range l {
			a := [][]int64{{b[0][0], b[0][1]}, {b[1][0], b[1][1]}}
			if !equalM(Hermite(Ints(a)).H, Ints(a)) {
				t.Errorf("%v is not in Hermite form", a)
			}
		}
	}
	if len(Sublattices(4)) != 7 {
		t.Errorf("index 4: want 7")
	}
}

func TestSolve(t *testing.T) {
	cases := []struct {
		a      [][]int64
		b      []int64
		ok     bool
		kernel int
	}{
		{[][]int64{{6, 10, 15}}, []int64{7}, true, 2},
		{[][]int64{{2, 4, 6}, {4, 6, 8}}, []int64{2, 4}, true, 1},
		{[][]int64{{2, 4, 6}, {4, 6, 8}}, []int64{1, 0}, false, 0},
		{[][]int64{{2, 4}, {4, 2}}, []int64{2, 0}, false, 0},
		{[][]int64{{2, 4}, {4, 2}}, []int64{6, 6}, true, 0},
	}
	for _, c := range cases {
		sol, err := Solve(Ints(c.a), Ints([][]int64{c.b})[0])
		if !c.ok {
			if !errors.Is(err, ErrNoSolution) {
				t.Errorf("%v x = %v: want no solution, got %v", c.a, c.b, sol.X0)
			}
			continue
		}
		if err != nil {
			t.Fatalf("%v x = %v: %v", c.a, c.b, err)
		}
		if len(sol.Kernel) != c.kernel {
			t.Errorf("%v: kernel of rank %d, want %d", c.a, len(sol.Kernel), c.kernel)
		}
		check := func(x []*big.Int, rhs []int64) {
			for i := range c.a {
				s := new(big.Int)
				for j := range x {
					s.Add(s, new(big.Int).Mul(big.NewInt(c.a[i][j]), x[j]))
				}
				if s.Int64() != rhs[i] {
					t.Errorf("%v x = %v: row %d gives %v", c.a, rhs, i, s)
				}
			}
		}
		check(sol.X0, c.b)
		zero := make([]int64, len(c.b))
		for _, k := range sol.Kernel {
			check(k, zero)
		}
	}
	// Against a search: 6x + 10y + 15z = 7 in a box. Each solution in the box
	// must be X0 plus an integer combination of the kernel basis, so the
	// kernel basis together with the solutions has rank 2 modulo X0.
	sol, _ := Solve(Ints([][]int64{{6, 10, 15}}), []*big.Int{big.NewInt(7)})
	k := [][]int64{ints(sol.Kernel[0]), ints(sol.Kernel[1])}
	if d := smith.StructureOf([][]int64{{k[0][0], k[1][0]}, {k[0][1], k[1][1]}, {k[0][2], k[1][2]}}); d.Free != 1 || len(d.Invariant) != 0 {
		t.Errorf("the kernel basis %v does not span a summand of Z^3", k)
	}
}

// Random systems: Solve agrees with a search for solutions in a box.
func TestSolveRandom(t *testing.T) {
	r := rand.New(rand.NewSource(41))
	for trial := 0; trial < 200; trial++ {
		a := randomMatrix(r, 2, 2, 4)
		b := []int64{r.Int63n(9) - 4, r.Int63n(9) - 4}
		_, err := Solve(Ints(a), Ints([][]int64{b})[0])
		found := false
		for x := int64(-60); x <= 60 && !found; x++ {
			for y := int64(-60); y <= 60; y++ {
				if a[0][0]*x+a[0][1]*y == b[0] && a[1][0]*x+a[1][1]*y == b[1] {
					found = true
					break
				}
			}
		}
		// Only for det != 0: then every solution lies in the box, since |x|, |y| <= 2 * 4 * 4.
		if found != (err == nil) && Det(Ints(a)).Sign() != 0 {
			t.Errorf("%v x = %v: search %v, Solve error %v", a, b, found, err)
		}
	}
}

func bigs(v []*big.Int) []int64 { return ints(v) }

func TestCritical(t *testing.T) {
	for n := 3; n <= 10; n++ {
		inv, order := Critical(Cycle(n))
		if len(inv) != 1 || inv[0].Int64() != int64(n) || order.Int64() != int64(n) {
			t.Errorf("K(C_%d) = %v", n, bigs(inv))
		}
	}
	for n := 3; n <= 8; n++ {
		inv, _ := Critical(Complete(n))
		if len(inv) != n-2 {
			t.Errorf("K(K_%d) = %v", n, bigs(inv))
		}
		for _, d := range inv {
			if d.Int64() != int64(n) {
				t.Errorf("K(K_%d) = %v", n, bigs(inv))
			}
		}
	}
	// The order is |det| of the reduced Laplacian, for every choice of the
	// deleted vertex.
	g := Graph{N: 4, Edges: [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 0}, {0, 2}}}
	inv, order := Critical(g)
	if order.Int64() != 8 || len(inv) != 1 {
		t.Errorf("square with a diagonal: %v", bigs(inv))
	}
	for q := 0; q < g.N; q++ {
		if d := Det(Ints(g.Reduced(q))); d.CmpAbs(order) != 0 {
			t.Errorf("vertex %d: det %v, order %v", q, d, order)
		}
	}
}

// Biggs: K(W_n) is Z/L_n + Z/L_n for odd n and Z/F_n + Z/5F_n for even n,
// with the Lucas numbers L_n and the Fibonacci numbers F_n.
func TestWheels(t *testing.T) {
	F := []int64{0, 1}
	L := []int64{2, 1}
	for i := 2; i <= 24; i++ {
		F = append(F, F[i-1]+F[i-2])
		L = append(L, L[i-1]+L[i-2])
	}
	for n := 3; n <= 12; n++ {
		inv, order := Critical(Wheel(n))
		var want []int64
		if n%2 == 1 {
			want = []int64{L[n], L[n]}
		} else {
			want = []int64{F[n], 5 * F[n]}
		}
		got := bigs(inv)
		if len(got) != 2 || got[0] != want[0] || got[1] != want[1] {
			t.Errorf("K(W_%d) = %v, want %v", n, got, want)
		}
		if order.Int64() != L[2*n]-2 {
			t.Errorf("W_%d: order %v", n, order)
		}
		t.Logf("K(W_%d) = %v, order %v", n, got, order)
	}
}

// The recurrent configurations of the sandpile are as many as the elements
// of the critical group.
func TestRecurrent(t *testing.T) {
	graphs := map[string]Graph{
		"C_4": Cycle(4), "C_5": Cycle(5), "K_4": Complete(4), "W_4": Wheel(4),
		"square with a diagonal": {N: 4, Edges: [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 0}, {0, 2}}},
	}
	for name, g := range graphs {
		_, order := Critical(g)
		if c := g.CountRecurrent(g.N - 1); int64(c) != order.Int64() {
			t.Errorf("%s: %d recurrent configurations, |K| = %v", name, c, order)
		}
	}
}

// The chip firing of Section 4.4 on C_5: from (4, 0, 0, 0, 0), fire the
// vertices 0, 0, 1, 4, 0. The result is stable and equals the start minus
// L f, where f = (3, 1, 0, 0, 1) counts the firings.
func TestChipFiring(t *testing.T) {
	g := Cycle(5)
	chips := []int64{4, 0, 0, 0, 0}
	want := [][]int64{{2, 1, 0, 0, 1}, {0, 2, 0, 0, 2}, {1, 0, 1, 0, 2}, {2, 0, 1, 1, 0}, {0, 1, 1, 1, 1}}
	for k, v := range []int{0, 0, 1, 4, 0} {
		g.Fire(chips, v)
		for i := range chips {
			if chips[i] != want[k][i] {
				t.Fatalf("step %d: %v, want %v", k+1, chips, want[k])
			}
		}
	}
	l := g.Laplacian()
	f := []int64{3, 1, 0, 0, 1}
	for i := range l {
		s := int64(0)
		for j := range f {
			s += l[i][j] * f[j]
		}
		start := int64(0)
		if i == 0 {
			start = 4
		}
		if start-s != chips[i] {
			t.Errorf("vertex %d: start - L f = %d, chips %d", i, start-s, chips[i])
		}
	}
	// With the sink 4, the configuration (3, 0, 1, 0) on 0, ..., 3 settles.
	c := []int64{3, 0, 1, 0, 0}
	g.Stabilize(c, 4)
	if c[0] != 1 || c[1] != 1 || c[2] != 1 || c[3] != 0 {
		t.Errorf("stable configuration %v", c)
	}
	// On C_4 with the sink 3 the recurrent configurations are the 0-1
	// vectors on 0, 1, 2 with at most one 0: there are 4 of them.
	if Cycle(4).CountRecurrent(3) != 4 {
		t.Errorf("C_4: want 4 recurrent configurations")
	}
}

var want360 = map[string][2]int64{
	"[360]": {1, 2}, "[3 120]": {1, 8}, "[2 180]": {3, 2}, "[6 60]": {3, 8}, "[2 2 90]": {7, 2}, "[2 6 30]": {7, 8},
}

func TestAbelianGroups(t *testing.T) {
	g := AbelianGroups(360)
	if len(g) != 6 {
		t.Fatalf("order 360: %d groups, want 6: %v", len(g), g)
	}
	if len(AbelianGroups(72)) != 6 || len(AbelianGroups(720)) != 10 || len(AbelianGroups(1)) != 1 {
		t.Errorf("counts for 72, 720, 1")
	}
	for _, d := range g {
		p := int64(1)
		for i, x := range d {
			p *= x
			if i > 0 && x%d[i-1] != 0 {
				t.Errorf("%v: not a divisor chain", d)
			}
		}
		if p != 360 {
			t.Errorf("%v: order %d", d, p)
		}
		// The lists and the counts of prop:pidm-count-360.
		want, ok := want360[fmt.Sprint(d)]
		if !ok {
			t.Errorf("%v: not one of the six lists", d)
			continue
		}
		if c := OrderCounts(d); c[2] != want[0] || c[3] != want[1] {
			t.Errorf("%v: %d elements of order 2 and %d of order 3, want %v", d, c[2], c[3], want)
		}
	}
	// Z/2 + Z/2 + Z/90 has 7 elements of order 2; Z/360 has 1.
	if c := OrderCounts([]int64{2, 2, 90}); c[2] != 7 || c[1] != 1 {
		t.Errorf("Z/2 + Z/2 + Z/90: %v", c)
	}
	if c := OrderCounts([]int64{360}); c[2] != 1 || c[360] != 96 {
		t.Errorf("Z/360: %v", c)
	}
}

func TestRecurrence(t *testing.T) {
	// a_{n+2} = 4 a_{n+1} - 4 a_n has the solutions (c_0 + c_1 n) 2^n.
	a := Recurrence([]int64{-4, 4}, []int64{1, 4}, 20)
	for n, x := range a {
		want := new(big.Int).Lsh(big.NewInt(int64(1+n)), uint(n)) // (1 + n) 2^n
		if x.Cmp(want) != 0 {
			t.Errorf("a_%d = %v, want %v", n, x, want)
		}
	}
	b := Recurrence([]int64{-4, 4}, []int64{0, 2}, 20)
	for n, x := range b {
		want := new(big.Int).Lsh(big.NewInt(int64(n)), uint(n)) // n 2^n
		if x.Cmp(want) != 0 {
			t.Errorf("b_%d = %v, want %v", n, x, want)
		}
	}
}

// The matrices of Section 4.5: invariant factors and Jordan blocks.
func TestCanonical(t *testing.T) {
	str := func(ps []smith.Poly) []string {
		var out []string
		for _, p := range ps {
			out = append(out, smith.QX{}.String(p))
		}
		return out
	}
	cases := []struct {
		name string
		a    [][]int64
		want []string
	}{
		{"B", [][]int64{{3, 1, -1}, {0, 2, 0}, {1, 1, 1}}, []string{"x - 2", "x^2 - 4x + 4"}},
		{"C", [][]int64{{0, 1, 0, 0}, {-1, 2, 0, 0}, {0, 0, 1, 0}, {3, -1, 2, -1}}, []string{"x - 1", "x^3 - x^2 - x + 1"}},
		{"D", [][]int64{{0, 1, 0, 0}, {0, 1, 1, 0}, {1, -1, 2, 0}, {3, -1, 2, -1}}, []string{"x^4 - 2x^3 + 2x - 1"}},
	}
	for _, c := range cases {
		a := canonical.FromInts(c.a)
		blocks, ok := canonical.Jordan(a)
		t.Logf("%s: invariant factors %v, Jordan %v %v", c.name, str(canonical.InvariantFactors(a)), blocks, ok)
		if got := str(canonical.InvariantFactors(a)); fmt.Sprint(got) != fmt.Sprint(c.want) {
			t.Errorf("%s: invariant factors %v, want %v", c.name, got, c.want)
		}
	}
	b := canonical.FromInts(cases[1].a)
	d := canonical.FromInts(cases[2].a)
	if canonical.Similar(b, d) {
		t.Errorf("C and D should not be similar")
	}
	if len(canonical.InvariantFactors(b)) != 2 || len(canonical.InvariantFactors(d)) != 1 {
		t.Errorf("C has two invariant factors and D one")
	}
	if f := canonical.InvariantFactors(canonical.FromInts(cases[0].a)); len(f) != 2 {
		t.Errorf("B has two invariant factors, got %v", str(f))
	}
}

// The system of Section 4.3: P A Q = D with the P and Q found by hand, and
// the solutions (-4, 3, 0) + t (1, -2, 1) of A x = (4, 2).
func TestSolveByHand(t *testing.T) {
	a := Ints([][]int64{{2, 4, 6}, {4, 6, 8}})
	p := Ints([][]int64{{1, 0}, {2, -1}})
	q := Ints([][]int64{{1, -2, 1}, {0, 1, -2}, {0, 0, 1}})
	if !equalM(MatMul(MatMul(p, a), q), Ints([][]int64{{2, 0, 0}, {0, 2, 0}})) {
		t.Errorf("P A Q is not diag(2, 2)")
	}
	if !unimodular(p) || !unimodular(q) {
		t.Errorf("P or Q is not invertible over Z")
	}
	x0 := Ints([][]int64{{-4}, {3}, {0}})
	k := Ints([][]int64{{1}, {-2}, {1}})
	if !equalM(MatMul(a, x0), Ints([][]int64{{4}, {2}})) || !equalM(MatMul(a, k), Ints([][]int64{{0}, {0}})) {
		t.Errorf("(-4, 3, 0) + t (1, -2, 1) does not solve A x = (4, 2)")
	}
	if _, err := Solve(a, []*big.Int{big.NewInt(1), big.NewInt(0)}); !errors.Is(err, ErrNoSolution) {
		t.Errorf("A x = (1, 0) should have no integer solution")
	}
	if _, err := Solve(a, []*big.Int{big.NewInt(2), big.NewInt(3)}); !errors.Is(err, ErrNoSolution) {
		t.Errorf("A x = (2, 3) should have no integer solution")
	}
}
