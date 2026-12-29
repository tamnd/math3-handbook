package hashing

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g within %g", name, got, want, tol)
	}
}

func wantRat(t *testing.T, name string, got *big.Rat, num, den int64) {
	t.Helper()
	if got.Cmp(big.NewRat(num, den)) != 0 {
		t.Errorf("%s = %s, want %d/%d", name, got.RatString(), num, den)
	}
}

func primes(n uint64) []uint64 {
	var ps []uint64
	for p := uint64(2); p <= n; p++ {
		if IsPrime(p) {
			ps = append(ps, p)
		}
	}
	return ps
}

// TestMonths checks the cells of ex:hash-months: the sum of the letters mod 13.
func TestMonths(t *testing.T) {
	want := []int{12, 5, 4, 4, 0, 11, 3, 11, 12, 0, 3, 3}
	for i, w := range Months {
		if got := LetterSum(w) % 13; got != want[i] {
			t.Errorf("%s: cell %d, want %d", w, got, want[i])
		}
	}
}

// TestAffineStrong checks prop:hash-affine: for each prime p <= 31 and all keys x != y, each pair of values
// (r, s) comes from exactly one (a, b).
func TestAffineStrong(t *testing.T) {
	for _, p := range primes(31) {
		for x := uint64(0); x < p; x++ {
			for y := uint64(0); y < p; y++ {
				if x == y {
					continue
				}
				if lo, hi := StrongCounts(p, x, y); lo != 1 || hi != 1 {
					t.Fatalf("p=%d x=%d y=%d: counts %d..%d", p, x, y, lo, hi)
				}
			}
		}
	}
}

// TestUniversalModM checks thm:dst-universal (a != 0) for p <= 31 and all pairs, and the exact count of
// exr:hash-zero-slope when a = 0 is allowed: sum over the residues c of n_c^2.
func TestUniversalModM(t *testing.T) {
	for _, p := range primes(31) {
		for m := uint64(2); m < p; m++ {
			sq := uint64(0)
			for c := uint64(0); c < m; c++ {
				nc := (p - c + m - 1) / m
				sq += nc * nc
			}
			ceil := (p + m - 1) / m
			if sq > p*ceil {
				t.Fatalf("p=%d m=%d: sum of squares %d > p ceil(p/m)", p, m, sq)
			}
			for x := uint64(0); x < p; x++ {
				for y := x + 1; y < p; y++ {
					if c := Collisions(p, m, 1, x, y); uint64(c)*m > p*(p-1) {
						t.Fatalf("p=%d m=%d x=%d y=%d: %d collisions", p, m, x, y, c)
					}
					if c := Collisions(p, m, 0, x, y); uint64(c) != sq {
						t.Fatalf("p=%d m=%d x=%d y=%d: %d collisions with a=0, want %d", p, m, x, y, c, sq)
					}
				}
			}
		}
	}
	if c := Collisions(5, 2, 0, 0, 1); c != 13 {
		t.Errorf("p=5 m=2: %d collisions, want 13 of 25", c)
	}
}

// TestPolyKwise checks prop:hash-polynomial for small cases, and exr:hash-not-three: over Z_3 the affine values at
// 0, 1, 2 add up to 0.
func TestPolyKwise(t *testing.T) {
	cases := []struct {
		p  uint64
		xs []uint64
	}{
		{2, []uint64{0, 1}}, {3, []uint64{0, 1, 2}}, {5, []uint64{0, 2, 4}}, {7, []uint64{1, 3, 5}},
		{5, []uint64{0, 1, 2, 3}}, {7, []uint64{0, 1, 2, 6}}, {11, []uint64{2, 3, 5}},
	}
	for _, c := range cases {
		if lo, hi := PolyCounts(c.p, c.xs); lo != 1 || hi != 1 {
			t.Errorf("p=%d xs=%v: counts %d..%d", c.p, c.xs, lo, hi)
		}
	}
	for a := uint64(0); a < 3; a++ {
		for b := uint64(0); b < 3; b++ {
			if s := Affine(a, b, 0, 3) + Affine(a, b, 1, 3) + Affine(a, b, 2, 3); s%3 != 0 {
				t.Errorf("a=%d b=%d: sum %d", a, b, s)
			}
		}
	}
}

// TestFKSExample checks ex:hash-fks-small, the example of Fredman, Komlós and Szemerédi.
func TestFKSExample(t *testing.T) {
	keys := []uint64{2, 4, 5, 15, 18, 30}
	top := UHash{A: 2, B: 0, P: 31, S: 6}
	got := make([][]uint64, 6)
	for _, x := range keys {
		got[top.Eval(x)] = append(got[top.Eval(x)], x)
	}
	want := [][]uint64{{15}, nil, {4}, nil, {2, 5}, {18, 30}}
	ss := 0
	for i := range want {
		if len(got[i]) != len(want[i]) {
			t.Fatalf("cell %d: %v, want %v", i, got[i], want[i])
		}
		for j := range want[i] {
			if got[i][j] != want[i][j] {
				t.Fatalf("cell %d: %v, want %v", i, got[i], want[i])
			}
		}
		ss += len(got[i]) * len(got[i])
	}
	if ss != 10 {
		t.Errorf("sum of squares %d, want 10", ss)
	}
	// cell 4 = {2, 5}: a = 1 separates the keys in 4 slots
	if h := (UHash{1, 0, 31, 4}); h.Eval(2) != 2 || h.Eval(5) != 1 {
		t.Errorf("cell 4 with a=1: %d %d", h.Eval(2), h.Eval(5))
	}
	// cell 5 = {18, 30}: a = 1 and a = 2 collide, a = 3 separates
	for a := uint64(1); a <= 3; a++ {
		h := UHash{a, 0, 31, 4}
		if (h.Eval(18) == h.Eval(30)) != (a < 3) {
			t.Errorf("cell 5 with a=%d: %d %d", a, h.Eval(18), h.Eval(30))
		}
	}
	if h := (UHash{3, 0, 31, 4}); h.Eval(18) != 3 || h.Eval(30) != 0 {
		t.Errorf("cell 5 with a=3: %d %d", h.Eval(18), h.Eval(30))
	}
}

// TestFKSBuilds builds 10^4 tables for 1000 keys with p = 2^31 - 1 and seed (2026, 3). Every sum of squares is
// below 4n by construction; the test checks the lookups and logs the numbers quoted in Section 3.3.
func TestFKSBuilds(t *testing.T) {
	const n, builds = 1000, 10000
	const p = uint64(2147483647)
	rng := rand.New(rand.NewPCG(2026, 3))
	seen := map[uint64]bool{}
	keys := make([]uint64, 0, n)
	for len(keys) < n {
		x := rng.Uint64N(p)
		if !seen[x] {
			seen[x] = true
			keys = append(keys, x)
		}
	}
	maxSS, sumSS, t1, t2, cells := 0, 0, 0, 0, 0
	maxT1, sq2 := 0, 0.0
	for b := 0; b < builds; b++ {
		tab := BuildFKS(keys, p, rng)
		if tab.SumSq >= 4*n {
			t.Fatalf("build %d: sum of squares %d", b, tab.SumSq)
		}
		maxSS, sumSS, t1 = max(maxSS, tab.SumSq), sumSS+tab.SumSq, t1+tab.Tries1
		sq2 += float64(tab.SumSq) * float64(tab.SumSq)
		maxT1 = max(maxT1, tab.Tries1)
		for _, c := range tab.Tries2 {
			if c > 0 {
				t2, cells = t2+c, cells+1
			}
		}
		if b%100 == 0 {
			for _, x := range keys {
				if !tab.Lookup(x) {
					t.Fatalf("build %d: key %d lost", b, x)
				}
			}
			for i := 0; i < 1000; i++ {
				if y := rng.Uint64N(p); !seen[y] && tab.Lookup(y) {
					t.Fatalf("build %d: %d found", b, y)
				}
			}
		}
	}
	t.Logf("FKS n=%d builds=%d: max sum of squares %d, mean %.2f, first-level tries mean %.4f max %d, "+
		"second-level tries mean %.4f over %d cells, standard error of the mean %.3f", n, builds, maxSS, float64(sumSS)/builds,
		float64(t1)/builds, maxT1, float64(t2)/float64(cells), cells,
		math.Sqrt((sq2/builds-math.Pow(float64(sumSS)/builds, 2))/builds))
	if float64(sumSS)/builds > 2*n {
		t.Errorf("mean sum of squares above 2n")
	}
}

// exampleCuckoo is the table of ex:hash-cuckoo-insert: keys A..F are 0..5, two tables of 5 cells.
func exampleCuckoo() *Cuckoo {
	c := &Cuckoo{R: 5, H1: []int{0, 0, 1, 1, 0, 1}, H2: []int{1, 2, 1, 3, 1, 2}}
	c.clear()
	return c
}

// TestCuckooExample checks the placements of ex:hash-cuckoo-insert.
func TestCuckooExample(t *testing.T) {
	c := exampleCuckoo()
	wantMoves := []int{1, 2, 1, 4, 4}
	for x, w := range wantMoves {
		if got, ok := c.Insert(x, 20); !ok || got != w {
			t.Fatalf("key %d: %d placements ok=%v, want %d", x, got, ok, w)
		}
		if !c.Placeable(x + 1) {
			t.Fatalf("keys 0..%d not placeable", x)
		}
	}
	wantT := [2][]int{{4, 2, -1, -1, -1}, {-1, 0, 1, 3, -1}}
	for s := 0; s < 2; s++ {
		for i := range wantT[s] {
			if c.T[s][i] != wantT[s][i] {
				t.Fatalf("table %d: %v, want %v", s+1, c.T[s], wantT[s])
			}
		}
	}
	for x := 0; x < 5; x++ {
		if !c.Lookup(x) {
			t.Errorf("key %d lost", x)
		}
	}
	if got, ok := c.Insert(5, 20); ok {
		t.Errorf("key F placed after %d placements", got)
	}
	if c.Placeable(6) {
		t.Errorf("keys A..F placeable")
	}
}

// TestCuckooRuns checks exr:hash-cuckoo-compute: n = 10^4 keys, tables of size 11000 and 9000, 100 runs each,
// seed (2026, r), with the bound L of thm:hash-cuckoo for eps = 0.1 and r = 11000.
func TestCuckooRuns(t *testing.T) {
	const n, runs = 10000, 100
	L := MaxLoop(11000, 0.1)
	if L != 591 {
		t.Errorf("L = %d, want 591", L)
	}
	want := map[int][2]int{11000: {0, 0}, 9000: {97, 97}}
	for _, r := range []int{11000, 9000} {
		rng := rand.New(rand.NewPCG(2026, uint64(r)))
		fails, notPl, moves := 0, 0, 0
		for i := 0; i < runs; i++ {
			ok, pl, mv := CuckooRun(n, r, L, rng)
			if ok && !pl {
				t.Fatalf("r=%d run %d: placed keys that are not placeable", r, i)
			}
			if !ok {
				fails++
			}
			if !pl {
				notPl++
			}
			moves += mv
		}
		t.Logf("cuckoo n=%d r=%d L=%d runs=%d: failures %d, not placeable %d, placements per run %.1f",
			n, r, L, runs, fails, notPl, float64(moves)/runs)
		if fails != want[r][0] || notPl != want[r][1] {
			t.Errorf("r=%d: failures %d, not placeable %d, want %v", r, fails, notPl, want[r])
		}
	}
}

// TestBloomRates checks the numbers of ex:hash-bloom-numbers.
func TestBloomRates(t *testing.T) {
	near(t, "2^-ln2", math.Pow(2, -math.Ln2), 0.6185, 5e-5)
	near(t, "c=8 k=5", RateApprox(8, 1, 5), 0.02168, 5e-6)
	near(t, "c=8 k=6", RateApprox(8, 1, 6), 0.02158, 5e-6)
	near(t, "c=8 best", math.Pow(2, -8*math.Ln2), 0.02142, 5e-6)
	near(t, "c=10 k=6", RateApprox(10, 1, 6), 0.00844, 5e-6)
	near(t, "c=10 k=7", RateApprox(10, 1, 7), 0.00819, 5e-6)
	near(t, "c=10 best", math.Pow(2, -10*math.Ln2), 0.00819, 5e-6)
	near(t, "k* c=8", 8*math.Ln2, 5.545, 5e-4)
	near(t, "k* c=10", 10*math.Ln2, 6.931, 5e-4)
	near(t, "1/ln2", 1/math.Ln2, 1.4427, 5e-5)
	for _, c := range []float64{8, 10} {
		best := 1
		for k := 1; k <= 20; k++ {
			if RateApprox(c, 1, float64(k)) < RateApprox(c, 1, float64(best)) {
				best = k
			}
		}
		if want := map[float64]int{8: 6, 10: 7}[c]; best != want {
			t.Errorf("c=%g: best integer k %d, want %d", c, best, want)
		}
	}
	// prop:hash-bloom-rate (3) with m = 8n, k = 6 and delta = sqrt(kn ln m)/m
	for _, n := range []float64{1e4, 1e6} {
		m, k := 8*n, 6.0
		d := math.Sqrt(k*n*math.Log(m)) / m
		up := math.Pow(1-math.Exp(-k*n/(m-1))+d, k) + 1/(m*m)
		t.Logf("upper bound n=%g m=8n k=6: delta=%.6f bound=%.6f", n, d, up)
	}
	near(t, "upper n=1e4", math.Pow(1-math.Exp(-6e4/(8e4-1))+math.Sqrt(6e4*math.Log(8e4))/8e4, 6)+1/6.4e9,
		0.02423, 5e-6)
	near(t, "upper n=1e6", math.Pow(1-math.Exp(-6e6/(8e6-1))+math.Sqrt(6e6*math.Log(8e6))/8e6, 6)+1/6.4e13,
		0.02188, 5e-6)
}

// TestBloomExact checks the exact law of Bose and others against a full listing of the outcomes, and checks for
// m <= 12 that the exact rate exceeds the classical formula when k >= 2.
func TestBloomExact(t *testing.T) {
	wantRat(t, "m=2 n=1 k=2", RateExact(2, 1, 2), 5, 8)
	wantRat(t, "classic m=2 n=1 k=2", RateClassicExact(2, 1, 2), 9, 16)
	for _, c := range [][3]int{{2, 1, 2}, {3, 1, 2}, {2, 2, 2}, {4, 2, 2}, {3, 1, 3}, {5, 1, 2}, {3, 3, 1}, {2, 3, 2}} {
		if e, b := RateExact(c[0], c[1], c[2]), RateBrute(c[0], c[1], c[2]); e.Cmp(b) != 0 {
			t.Errorf("m,n,k=%v: exact %s, listing %s", c, e.RatString(), b.RatString())
		}
	}
	for m := 2; m <= 12; m++ {
		for n := 1; n <= 4; n++ {
			for k := 1; k <= 6; k++ {
				law := OnesLaw(m, n, k)
				sum, mean := new(big.Rat), new(big.Rat)
				for i, p := range law {
					sum.Add(sum, p)
					mean.Add(mean, new(big.Rat).Mul(p, big.NewRat(int64(m-i), 1)))
				}
				ez := new(big.Rat).Mul(big.NewRat(int64(m), 1), new(big.Rat).SetFrac(
					new(big.Int).Exp(big.NewInt(int64(m-1)), big.NewInt(int64(k*n)), nil),
					new(big.Int).Exp(big.NewInt(int64(m)), big.NewInt(int64(k*n)), nil)))
				if sum.Cmp(big.NewRat(1, 1)) != 0 || mean.Cmp(ez) != 0 {
					t.Fatalf("m,n,k=%d,%d,%d: law sums to %s, mean zeros %s", m, n, k, sum.RatString(), mean.RatString())
				}
				cmp := RateExact(m, n, k).Cmp(RateClassicExact(m, n, k))
				if (k == 1 && cmp != 0) || (k >= 2 && cmp <= 0) {
					t.Errorf("m,n,k=%d,%d,%d: exact vs classical %d", m, n, k, cmp)
				}
			}
		}
	}
	for _, c := range [][3]int{{12, 2, 3}, {12, 1, 4}, {8, 1, 6}} {
		t.Logf("m,n,k=%v: exact %.6f classical %.6f approximation %.6f", c, F(RateExact(c[0], c[1], c[2])),
			RateClassic(c[0], c[1], c[2]), RateApprox(float64(c[0]), float64(c[1]), float64(c[2])))
	}
}

// TestBloomSim runs 100 filters with m = 8000, n = 1000, k = 6 and 10^5 queries each, seed (2026, 8).
func TestBloomSim(t *testing.T) {
	const m, n, k, q, runs = 8000, 1000, 6, 100000, 100
	rng := rand.New(rand.NewPCG(2026, 8))
	ez := m * math.Pow(1-1.0/m, k*n)
	lo, hi, fp, zs := m, 0, 0, 0
	for i := 0; i < runs; i++ {
		z, f := BloomRun(m, n, k, q, rng)
		lo, hi, fp, zs = min(lo, z), max(hi, z), fp+f, zs+z
	}
	rate := float64(fp) / (runs * q)
	t.Logf("bloom m=%d n=%d k=%d runs=%d queries=%d: EX=%.2f zeros %d..%d mean %.2f, rate %.6f, classical %.6f",
		m, n, k, runs, q, ez, lo, hi, float64(zs)/runs, rate, RateClassic(m, n, k))
	if math.Abs(float64(lo)-ez) > 150 || math.Abs(float64(hi)-ez) > 150 {
		t.Errorf("zeros %d..%d far from %.1f", lo, hi, ez)
	}
	near(t, "simulated rate", rate, RateClassic(m, n, k), 5e-4)
}
