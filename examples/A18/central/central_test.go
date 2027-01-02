package central

import (
	"math/rand/v2"
	"testing"
)

func randMat(rng *rand.Rand, r Ring, n int, span int64) Mat {
	m := Zero(n)
	for i := range m.A {
		m.A[i] = rng.Int64N(2*span+1) - span
	}
	return r.Reduce(m)
}

func equal(a, b Mat) bool {
	for i := range a.A {
		if a.A[i] != b.A[i] {
			return false
		}
	}
	return true
}

// TestFormanekP checks that p is homogeneous of degree n(n-1), so that G_n has degree n^2, and that p = 1 for
// n = 1. It checks the value of p at a cycle of eigenvalues against the discriminant.
func TestFormanekP(t *testing.T) {
	for n := 1; n <= 4; n++ {
		p := FormanekP(n)
		for _, k := range p.Keys() {
			d := 0
			for _, v := range p.E[k] {
				d += v
			}
			if d != n*(n-1) {
				t.Fatalf("n=%d: monomial %s has degree %d", n, k, d)
			}
		}
		lam := []int64{2, 3, 5, 7, 11}[:n]
		arg := append(append([]int64(nil), lam...), lam[0])
		z := Ring{}
		if got, want := p.Value(z, arg), Discriminant(z, lam); got != want {
			t.Fatalf("n=%d: p at a cycle is %d, discriminant %d", n, got, want)
		}
	}
	if p := FormanekP(1); len(p.C) != 1 || p.C[Key([]int{0, 0})] != 1 {
		t.Fatalf("p for n=1 is not 1: %v", p.C)
	}
}

// TestNTwo checks G_2 = -([x, y1][x, y2] + [x, y2][x, y1]) on random integer matrices, and that the formula with the
// wrong sign fails on them.
func TestNTwo(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	z := Ring{}
	ts := FormanekP(2).Terms()
	wrong := 0
	for trial := 0; trial < 200; trial++ {
		x, y1, y2 := randMat(rng, z, 2, 4), randMat(rng, z, 2, 4), randMat(rng, z, 2, 4)
		pw := Powers(z, x, 2)
		g := EvalG(z, ts, pw, []Mat{y1, y2}, AllRots(2))
		u, v := z.Comm(x, y1), z.Comm(x, y2)
		s := z.Add(z.Mul(u, v), z.Mul(v, u))
		if !equal(g, z.Scale(-1, s)) {
			t.Fatalf("G_2 is not -(uv + vu) at trial %d", trial)
		}
		if !equal(EvalBasic(z, ts, pw, []Mat{y1, y2}), z.Scale(-1, z.Mul(u, v))) {
			t.Fatalf("g_2 is not -uv at trial %d", trial)
		}
		if !equal(g, s) {
			wrong++
		}
		if ok, _ := z.IsScalar(g); !ok {
			t.Fatalf("G_2 is not scalar at trial %d", trial)
		}
	}
	if wrong == 0 {
		t.Fatal("the wrong sign was never detected")
	}
}

// TestDiagonal checks the computation of Section 9.3 for x = diag(2, 3, 5, ...) over Z: the value of g at
// E_{a_j b_j} is 0 unless b_j = a_{j+1}, the a_j are distinct and b_n = a_1, and then it is disc(x) E_{a_1 a_1}.
// The value of G is then disc(x) I; to keep the test short, G is checked for n <= 3 and g for n <= 4. So exactly
// n! lists give a nonzero value.
func TestDiagonal(t *testing.T) {
	z := Ring{}
	fact := 1
	for n := 1; n <= 4; n++ {
		fact *= n
		lam := []int64{2, 3, 5, 7}[:n]
		x := Zero(n)
		for i, v := range lam {
			x.A[i*n+i] = v
		}
		ts := FormanekP(n).Terms()
		pw := Powers(z, x, n*(n-1))
		disc := Discriminant(z, lam)
		cnt := 0
		UnitTuples(n, n, func(a, b []int) {
			g := Zero(n)
			BasicUnits(z, ts, pw, a, b, g)
			full := Zero(n)
			if n <= 3 {
				full = GUnits(z, ts, pw, a, b, AllRots(n))
			}
			cycle := b[n-1] == a[0]
			seen := map[int]bool{}
			for j := 0; j < n; j++ {
				if seen[a[j]] {
					cycle = false
				}
				seen[a[j]] = true
				if j+1 < n && b[j] != a[j+1] {
					cycle = false
				}
			}
			want, wantG := Zero(n), Zero(n)
			if cycle {
				want.A[a[0]*n+a[0]] = disc
				wantG = z.Scale(disc, Identity(n))
				cnt++
			}
			if !equal(g, want) || (n <= 3 && !equal(full, wantG)) {
				t.Fatalf("n=%d a=%v b=%v: got %v and %v", n, a, b, g.A, full.A)
			}
		})
		if cnt != fact {
			t.Fatalf("n=%d: %d nonzero lists, want %d", n, cnt, fact)
		}
	}
}

// TestShifts checks, for x = diag(2, 3, 5), that the n rotations of a cycle of units give disc(x) E_{ii} for the
// n different i, so that G gives disc(x) I; that G with one rotation left out is not scalar; and that a list that
// is no cycle gives 0 for every rotation.
func TestShifts(t *testing.T) {
	z := Ring{}
	n := 3
	lam := []int64{2, 3, 5}
	x := Zero(n)
	for i, v := range lam {
		x.A[i*n+i] = v
	}
	ts := FormanekP(n).Terms()
	pw := Powers(z, x, n*(n-1))
	disc := Discriminant(z, lam)
	// the cycle 1 -> 3 -> 2 -> 1, written with 0-based indices: y = E_13, E_32, E_21
	a, b := []int{0, 2, 1}, []int{2, 1, 0}
	for j := 0; j < n; j++ {
		g := GUnits(z, ts, pw, a, b, []int{j})
		i := Rotate(a, j)[0]
		want := Zero(n)
		want.A[i*n+i] = disc
		if !equal(g, want) {
			t.Fatalf("rotation %d gives %v", j, g.A)
		}
	}
	if ok, c := z.IsScalar(GUnits(z, ts, pw, a, b, AllRots(n))); !ok || c != disc {
		t.Fatal("the sum over the rotations is not disc(x) I")
	}
	if ok, _ := z.IsScalar(GUnits(z, ts, pw, a, b, []int{0, 1})); ok {
		t.Fatal("a sum with a rotation left out is scalar")
	}
	// E_12, E_21, E_12 visits 1 twice, so it is no cycle through all indices
	for j := 0; j < n; j++ {
		if g := GUnits(z, ts, pw, []int{0, 1, 0}, []int{1, 0, 1}, []int{j}); !z.IsZero(g) {
			t.Fatalf("a list that is no cycle gives %v", g.A)
		}
	}
}

// TestCentralExhaustive checks G_n(x; y) scalar for every x and every list of matrix units: n = 2 over Z/2, Z/3,
// Z/4 (not a field) and Z/6, and n = 3 over Z/2. By linearity in the y_j this covers every y.
func TestCentralExhaustive(t *testing.T) {
	for _, c := range []struct {
		n int
		m int64
	}{{2, 2}, {2, 3}, {2, 4}, {2, 6}, {3, 2}} {
		r := Ring{M: c.m}
		p := FormanekP(c.n)
		bad := 0
		AllMatrices(c.m, c.n, func(x Mat) {
			if !CentralOnUnits(r, p, x, c.n, AllRots(c.n)) {
				bad++
			}
		})
		if bad != 0 {
			t.Fatalf("n=%d mod %d: %d matrices x with a value that is not scalar", c.n, c.m, bad)
		}
	}
}

// TestCentralRandom checks scalar values for random x: n = 2 over F_101, and n = 3 over F_5 and over Z.
func TestCentralRandom(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 4))
	for _, c := range []struct {
		n, trials int
		m         int64
	}{{2, 200, 101}, {3, 40, 5}, {3, 20, 0}} {
		r := Ring{M: c.m}
		p := FormanekP(c.n)
		for i := 0; i < c.trials; i++ {
			x := randMat(rng, r, c.n, 3)
			if !CentralOnUnits(r, p, x, c.n, AllRots(c.n)) {
				t.Fatalf("n=%d mod %d: not scalar for x=%v", c.n, c.m, x.A)
			}
		}
	}
}

// TestBrokenP checks that the test of centrality can fail: with the sign of one monomial of p changed, with one
// factor (t_1 - t_2) left out, or with one rotation left out, some value on M_2(F_3) or M_3(F_5) is not scalar.
func TestBrokenP(t *testing.T) {
	for _, n := range []int{2, 3} {
		m := int64(3)
		if n == 3 {
			m = 5
		}
		r := Ring{M: m}
		p := FormanekP(n)
		k := p.Keys()[0]
		q := Poly{V: p.V, C: map[string]int64{}, E: p.E}
		for kk, v := range p.C {
			q.C[kk] = v
		}
		q.C[k] = -q.C[k]
		short := Const(n+1, 1)
		short = short.MulDiff(n, 1)
		for i := 2; i < n; i++ {
			short = short.MulDiff(0, i).MulDiff(n, i)
		}
		for i := 1; i < n; i++ {
			for j := i + 1; j < n; j++ {
				short = short.MulDiff(i, j).MulDiff(i, j)
			}
		}
		x := SeparableCompanion(m, n)
		if !CentralOnUnits(r, p, x, n, AllRots(n)) {
			t.Fatalf("n=%d: G itself is not central", n)
		}
		if CentralOnUnits(r, q, x, n, AllRots(n)) {
			t.Fatalf("n=%d: a changed sign was not detected", n)
		}
		if CentralOnUnits(r, short, x, n, AllRots(n)) {
			t.Fatalf("n=%d: a missing factor was not detected", n)
		}
		if CentralOnUnits(r, p, x, n, AllRots(n)[1:]) {
			t.Fatalf("n=%d: a missing rotation was not detected", n)
		}
	}
}

// TestCompanionCounts checks the numbers of lists of matrix units with a nonzero value for the companion matrix of
// Section 9.2: 6 and 8 of 16 for n = 2 over F_2 and F_3; 162, 99 and 243 of 729 for n = 3 over F_2, F_3, F_5. The
// case p = n uses t^n - t. For n = 1 the value is y_1, so 1 of 1 list.
func TestCompanionCounts(t *testing.T) {
	for _, c := range []struct {
		n        int
		p        int64
		cnt, all int
	}{{1, 2, 1, 1}, {2, 2, 6, 16}, {2, 3, 8, 16}, {3, 2, 162, 729}, {3, 3, 99, 729}, {3, 5, 243, 729}} {
		cnt, all := NonzeroUnitCount(Ring{M: c.p}, SeparableCompanion(c.p, c.n), c.n)
		if cnt != c.cnt || all != c.all {
			t.Fatalf("n=%d p=%d: %d of %d, want %d of %d", c.n, c.p, cnt, all, c.cnt, c.all)
		}
	}
}

// TestSmaller checks that G_n vanishes on M_m for m < n: n = 3 with m = 1, 2 and n = 4 with m = 2, 3, for random
// integer x and all matrix units.
func TestSmaller(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 6))
	z := Ring{}
	for _, c := range [][2]int{{3, 1}, {3, 2}, {4, 2}, {4, 3}} {
		n, m := c[0], c[1]
		ts := FormanekP(n).Terms()
		trials := 3
		if n == 4 {
			trials = 1
		}
		for i := 0; i < trials; i++ {
			x := randMat(rng, z, m, 3)
			pw := Powers(z, x, n*(n-1))
			UnitTuples(m, n, func(a, b []int) {
				if g := GUnits(z, ts, pw, a, b, AllRots(n)); !z.IsZero(g) {
					t.Fatalf("G_%d on M_%d is %v", n, m, g.A)
				}
			})
		}
	}
}

// TestZeroRing checks the ring C = 0, that is Z/1: every value is 0 and scalar, and no list has a nonzero value.
func TestZeroRing(t *testing.T) {
	r := Ring{M: 1}
	x := r.Reduce(Companion(Ring{}, []int64{-1, 0}))
	if cnt, all := NonzeroUnitCount(r, x, 2); cnt != 0 || all != 16 {
		t.Fatalf("over the zero ring: %d of %d", cnt, all)
	}
}

// TestNOne checks that G_1(x; y_1) = y_1 over Z.
func TestNOne(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 8))
	z := Ring{}
	ts := FormanekP(1).Terms()
	for i := 0; i < 20; i++ {
		x, y := randMat(rng, z, 1, 9), randMat(rng, z, 1, 9)
		if g := EvalG(z, ts, Powers(z, x, 0), []Mat{y}, AllRots(1)); !equal(g, y) {
			t.Fatalf("G_1 = %v, y = %v", g.A, y.A)
		}
	}
}

// TestDividingP checks the case where p divides n: t^n - 1 = (t - 1)^n over F_p has a repeated root, and its
// companion matrix gives the value 0 on every list of units; t^n - t gives a nonzero value.
func TestDividingP(t *testing.T) {
	for _, c := range []struct {
		n int
		p int64
	}{{2, 2}, {3, 3}} {
		r := Ring{M: c.p}
		coef := make([]int64, c.n)
		coef[0] = -1
		bad := Companion(r, coef)
		if cnt, _ := NonzeroUnitCount(r, bad, c.n); cnt != 0 {
			t.Fatalf("n=%d p=%d: t^n - 1 gives %d nonzero lists", c.n, c.p, cnt)
		}
		if cnt, _ := NonzeroUnitCount(r, SeparableCompanion(c.p, c.n), c.n); cnt == 0 {
			t.Fatalf("n=%d p=%d: t^n - t gives no nonzero list", c.n, c.p)
		}
	}
}
