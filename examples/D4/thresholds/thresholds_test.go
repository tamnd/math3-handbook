package thresholds

import (
	"math"
	"math/bits"
	"math/rand/v2"
	"slices"
	"testing"
)

func mustPanic(t *testing.T, name string, f func()) {
	t.Helper()
	defer func() {
		if recover() == nil {
			t.Fatalf("%s: no panic", name)
		}
	}()
	f()
}

// set returns the bitmask of the listed points.
func set(points ...int) uint32 {
	s := uint32(0)
	for _, i := range points {
		s |= 1 << i
	}
	return s
}

// randomFamily returns a family of 2 to 7 nonempty random sets of size at most min(4, n) on n >= 1 points.
func randomFamily(n int, rng *rand.Rand) []uint32 {
	m := 2 + rng.IntN(6)
	fam := make([]uint32, 0, m)
	for len(fam) < m {
		s := uint32(0)
		for k := 1 + rng.IntN(min(4, n)); bits.OnesCount32(s) < k; {
			s |= 1 << rng.IntN(n)
		}
		fam = append(fam, s)
	}
	return fam
}

func binom(m, t int) float64 {
	if t < 0 || t > m {
		return 0
	}
	c := 1.0
	for i := 0; i < t; i++ {
		c = c * float64(m-i) / float64(i+1)
	}
	return c
}

// perfectMatchingsK4 returns the three perfect matchings of K_4, on the 6 edges 01, 02, 03, 12, 13, 23 (points 0 to 5).
func perfectMatchingsK4() []uint32 {
	return []uint32{set(0, 5), set(1, 4), set(2, 3)}
}

// perfectMatchingsK6 returns the 15 perfect matchings of K_6 as sets of edges; edge {a, b} is the point index[a][b].
func perfectMatchingsK6() []uint32 {
	var index [6][6]int
	e := 0
	for a := 0; a < 6; a++ {
		for b := a + 1; b < 6; b++ {
			index[a][b], index[b][a] = e, e
			e++
		}
	}
	var out []uint32
	var rec func(left []int, cur uint32)
	rec = func(left []int, cur uint32) {
		if len(left) == 0 {
			out = append(out, cur)
			return
		}
		a := left[0]
		for k := 1; k < len(left); k++ {
			rest := append(slices.Clone(left[1:k]), left[k+1:]...)
			rec(rest, cur|1<<index[a][left[k]])
		}
	}
	rec([]int{0, 1, 2, 3, 4, 5}, 0)
	return out
}

func TestMuPClosedForms(t *testing.T) {
	cases := []struct {
		name string
		n    int
		sets []uint32
		mu   func(p float64) float64
	}{
		{"contains {0,1}", 3, []uint32{set(0, 1)}, func(p float64) float64 { return p * p }},
		{"meets {0,1,2}", 3, []uint32{set(0), set(1), set(2)}, func(p float64) float64 { return 1 - math.Pow(1-p, 3) }},
		{"contains {0,1} or {2}", 3, []uint32{set(0, 1), set(2)}, func(p float64) float64 { return p*p + p - p*p*p }},
		{"perfect matching of K_4", 6, perfectMatchingsK4(), func(p float64) float64 { return 1 - math.Pow(1-p*p, 3) }},
	}
	for _, c := range cases {
		a := Counts(c.n, c.sets)
		for i := 0; i <= 20; i++ {
			p := float64(i) / 20
			if got, want := MuP(a, p), c.mu(p); math.Abs(got-want) > 1e-12 {
				t.Fatalf("%s at p = %v: mu_p = %v, want %v", c.name, p, got, want)
			}
		}
	}
}

// TestCriticalClosedForms checks p_c against the closed forms of the three families of the figure d4-kkc-mu-p.
func TestCriticalClosedForms(t *testing.T) {
	cases := []struct {
		n    int
		sets []uint32
		pc   float64
	}{
		{3, []uint32{set(0, 1)}, 1 / math.Sqrt2},
		{3, []uint32{set(0), set(1), set(2)}, 1 - math.Pow(2, -1.0/3)},
		{6, perfectMatchingsK4(), math.Sqrt(1 - math.Pow(2, -1.0/3))},
	}
	for _, c := range cases {
		if got := Critical(c.n, c.sets); math.Abs(got-c.pc) > 1e-12 {
			t.Fatalf("p_c = %v, want %v", got, c.pc)
		}
	}
}

// TestUpSetBruteForce compares UpSet with the definition on random families.
func TestUpSetBruteForce(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	for range 30 {
		n := 1 + rng.IntN(7)
		fam := randomFamily(n, rng)
		up := UpSet(n, fam)
		for s := uint32(0); s < 1<<n; s++ {
			want := slices.ContainsFunc(fam, func(u uint32) bool { return u&^s == 0 })
			if up[s] != want {
				t.Fatalf("family %v, set %b: in = %v, want %v", fam, s, up[s], want)
			}
		}
	}
}

// TestMuPIncreasing checks on random up-sets that mu_p(F) grows on the grid p = 0, 0.01, ..., 1.
func TestMuPIncreasing(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	for range 50 {
		n := 4 + rng.IntN(5)
		a := Counts(n, randomFamily(n, rng))
		prev := MuP(a, 0)
		for i := 1; i <= 100; i++ {
			cur := MuP(a, float64(i)/100)
			if cur < prev-1e-15 {
				t.Fatalf("mu_p falls from %v to %v at p = %v", prev, cur, float64(i)/100)
			}
			prev = cur
		}
	}
}

// TestMinCoverBruteForce compares the search over covers with all choices of one subset T inside each minimal
// element, on small random families with at most 2^14 such choices.
func TestMinCoverBruteForce(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 4))
	for range 40 {
		h := Minimal(randomFamily(6, rng))
		choices := 1
		for _, s := range h {
			choices <<= bits.OnesCount32(s)
		}
		if choices > 1<<14 { // keep the brute force small
			continue
		}
		p := rng.Float64()
		want := math.Inf(1)
		var rec func(j int, g []uint32)
		rec = func(j int, g []uint32) {
			if j == len(h) {
				c := 0.0
				for _, s := range slices.Compact(slices.Sorted(slices.Values(g))) {
					c += math.Pow(p, float64(bits.OnesCount32(s)))
				}
				want = min(want, c)
				return
			}
			for s := h[j]; ; s = (s - 1) & h[j] {
				rec(j+1, append(g, s))
				if s == 0 {
					break
				}
			}
		}
		rec(0, nil)
		if got := MinCoverCost(h, p); math.Abs(got-want) > 1e-12 {
			t.Fatalf("family %v at p = %v: cost %v, want %v", h, p, got, want)
		}
	}
}

// TestQBelowPc checks q(F) <= p_c(F) on 50 random families, the bound of the Park-Pham theorem
// p_c <= 16 q (floor(log2 l) + 1), and that p_c / (q ln l) stays below 20 when l >= 2.
func TestQBelowPc(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 6))
	worst := 0.0
	for range 50 {
		n := 4 + rng.IntN(5)
		fam := randomFamily(n, rng)
		q, pc, l := ExpectationThreshold(fam), Critical(n, fam), Ell(fam)
		if q > pc+1e-12 {
			t.Fatalf("family %v: q = %v > p_c = %v", fam, q, pc)
		}
		if pc > 16*q*float64(Rounds(l)) {
			t.Fatalf("family %v: p_c = %v above 16 q (floor(log2 l) + 1) = %v", fam, pc, 16*q*float64(Rounds(l)))
		}
		if l >= 2 {
			worst = max(worst, pc/(q*math.Log(float64(l))))
		}
	}
	if worst >= 20 {
		t.Fatalf("p_c / (q ln l) reaches %v", worst)
	}
}

// TestPerfectMatchingsK6 checks the numbers of the figures d4-kkc-gap and d4-kkc-spread: 15 matchings, each edge in
// 3 of them, and q < p_c.
func TestPerfectMatchingsK6(t *testing.T) {
	h := perfectMatchingsK6()
	if len(h) != 15 {
		t.Fatalf("%d perfect matchings of K_6, want 15", len(h))
	}
	for e := 0; e < 15; e++ {
		c := 0
		for _, m := range h {
			if m&(1<<e) != 0 {
				c++
			}
		}
		if c != 3 {
			t.Fatalf("edge %d lies in %d matchings, want 3", e, c)
		}
	}
	q, pc := ExpectationThreshold(h), Critical(15, h)
	if !(q < pc) || q < 1.0/10 || q >= 2*math.E/6 {
		t.Fatalf("q = %v, p_c = %v", q, pc)
	}
}

// TestTableValues checks the last three rows of the table of the expectation thresholds. The 3 x 3 grid has 27 minimal
// elements, more than MaxCover, so the test checks only its p_c.
func TestTableValues(t *testing.T) {
	near := func(name string, got, want float64) {
		t.Helper()
		if math.Abs(got-want) > 1e-5 {
			t.Fatalf("%s = %v, want %v", name, got, want)
		}
	}
	k6 := perfectMatchingsK6()
	near("q of the perfect matchings of K_6", ExpectationThreshold(k6), 0.32183)
	near("p_c of the perfect matchings of K_6", Critical(15, k6), 0.38570)
	grid := []uint32{set(0, 2), set(0, 3), set(1, 2), set(1, 3)}
	near("q of the 2 x 2 grid", ExpectationThreshold(grid), 0.35355)
	near("p_c of the 2 x 2 grid", Critical(4, grid), 0.45880)
	var rows []uint32
	for a := 0; a < 3; a++ {
		for b := 3; b < 6; b++ {
			for c := 6; c < 9; c++ {
				rows = append(rows, set(a, b, c))
			}
		}
	}
	near("p_c of the 3 x 3 grid", Critical(9, rows), 0.40912)
}

// TestFragmentLemma checks the counting lemma exactly: the mean number of fragments of size t is at most
// C(l, t) ((1 - pw)/pw)^t, on random families and several pw.
func TestFragmentLemma(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 8))
	for range 40 {
		n := 4 + rng.IntN(5)
		h := randomFamily(n, rng)
		l := 0
		for _, s := range h {
			l = max(l, bits.OnesCount32(s))
		}
		for _, pw := range []float64{0.1, 0.3, 0.5, 0.8, 1} {
			for k := 0; k <= l; k++ {
				got := FragmentMean(n, h, k, pw)
				bound := binom(l, k) * math.Pow((1-pw)/pw, float64(k))
				if got > bound+1e-12 {
					t.Fatalf("family %v, pw = %v, t = %d: mean %v above %v", h, pw, k, got, bound)
				}
			}
		}
	}
}

// TestFragmentProperties checks that T(S, W) lies inside S, misses W, and that T together with W holds a member of h.
func TestFragmentProperties(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 10))
	for range 200 {
		n := 4 + rng.IntN(5)
		h := randomFamily(n, rng)
		w := uint32(rng.IntN(1 << n))
		for _, s := range h {
			f, ok := Fragment(h, s, w)
			if !ok || f&^s != 0 || f&w != 0 {
				t.Fatalf("family %v, S = %b, W = %b: fragment %b", h, s, w, f)
			}
			if !slices.ContainsFunc(h, func(u uint32) bool { return u&^(w|f) == 0 }) {
				t.Fatalf("family %v, S = %b, W = %b: no member inside W and T", h, s, w)
			}
		}
	}
}

// TestCoverLemma runs Rounds(l) or Rounds(l) + 1 rounds on random families with random sets W_i (each point with probability 0.3)
// and checks the cover lemma: when the union misses F, the large fragments cover h and nothing is left; when it
// does not, the family left is empty or {empty set}.
func TestCoverLemma(t *testing.T) {
	rng := rand.New(rand.NewPCG(11, 12))
	misses := 0
	for range 500 {
		n := 4 + rng.IntN(5)
		h := randomFamily(n, rng)
		l := 0
		for _, s := range h {
			l = max(l, bits.OnesCount32(s))
		}
		ws := make([]uint32, Rounds(l)+rng.IntN(2))
		for i := range ws {
			for j := 0; j < n; j++ {
				if rng.Float64() < 0.3 {
					ws[i] |= 1 << j
				}
			}
		}
		inF, left, large := RunRounds(h, ws)
		for _, s := range left {
			if s != 0 {
				t.Fatalf("family %v: a nonempty set %b is left", h, s)
			}
		}
		if !inF {
			misses++
			if len(left) != 0 || !Covers(large, h) {
				t.Fatalf("family %v, ws %v: the large fragments %v do not cover", h, ws, large)
			}
		}
	}
	if misses == 0 {
		t.Fatalf("no run missed F, so the cover lemma was not tested")
	}
}

// TestSunflower checks the search on a given family and the Erdős-Rado bound w!(r-1)^w for w = 2 and r = 3: every
// family of 9 sets of size 2 holds a sunflower with 3 petals.
func TestSunflower(t *testing.T) {
	fam := []uint32{set(0, 1, 2), set(0, 3, 4), set(1, 3, 5), set(0, 5, 6), set(2, 4, 6)}
	got := Sunflower(fam, 3)
	if len(got) != 3 || !IsSunflower(got) {
		t.Fatalf("sunflower %v", got)
	}
	if Sunflower([]uint32{set(0, 1), set(0, 2), set(1, 2)}, 3) != nil {
		t.Fatalf("a triangle holds no sunflower with 3 petals")
	}
	rng := rand.New(rand.NewPCG(13, 14))
	for range 100 {
		var f []uint32
		for len(f) < 9 {
			a, b := rng.IntN(10), rng.IntN(10)
			if s := set(a, b); a != b && !slices.Contains(f, s) {
				f = append(f, s)
			}
		}
		if s := Sunflower(f, 3); len(s) != 3 || !IsSunflower(s) {
			t.Fatalf("family %v of 9 pairs: sunflower %v", f, s)
		}
	}
}

func TestRounds(t *testing.T) {
	for l, want := range map[int]int{-1: 0, 0: 0, 1: 1, 2: 2, 3: 2, 4: 3, 7: 3, 8: 4} {
		if got := Rounds(l); got != want {
			t.Fatalf("Rounds(%d) = %d, want %d", l, got, want)
		}
	}
}

func TestEdges(t *testing.T) {
	mustPanic(t, "n < 0", func() { UpSet(-1, nil) })
	mustPanic(t, "n > MaxN", func() { UpSet(MaxN+1, nil) })
	mustPanic(t, "point outside", func() { UpSet(2, []uint32{set(2)}) })
	mustPanic(t, "NaN", func() { MuP([]int64{0, 1}, math.NaN()) })
	mustPanic(t, "p > 1", func() { MuP([]int64{0, 1}, 1.5) })
	mustPanic(t, "p < 0", func() { MinCoverCost([]uint32{1}, -0.1) })
	mustPanic(t, "empty counts", func() { MuP(nil, 0.5) })
	mustPanic(t, "empty up-set", func() { Critical(3, nil) })
	mustPanic(t, "whole power set", func() { Critical(3, []uint32{0}) })
	mustPanic(t, "q of empty up-set", func() { ExpectationThreshold(nil) })
	mustPanic(t, "r < 1", func() { Sunflower([]uint32{1}, 0) })
	mustPanic(t, "b < 0", func() { Round([]uint32{1}, 0, -1) })
	mustPanic(t, "pw NaN", func() { FragmentMean(2, []uint32{1}, 1, math.NaN()) })
	if got := MuP([]int64{1}, 0.3); got != 1 {
		t.Fatalf("n = 0: mu_p = %v, want 1", got)
	}
	if got := MinCoverCost(nil, 0.5); got != 0 {
		t.Fatalf("empty family: cost %v, want 0", got)
	}
	if got := MinCoverCost([]uint32{0}, 0.5); got != 1 {
		t.Fatalf("family {empty set}: cost %v, want 1", got)
	}
	if Sunflower(nil, 2) != nil || len(Sunflower([]uint32{5, 5}, 1)) != 1 || Sunflower([]uint32{5, 5}, 2) != nil {
		t.Fatalf("sunflower edge cases")
	}
	if _, ok := Fragment(nil, 1, 0); ok {
		t.Fatalf("empty family: a fragment was found")
	}
	if FragmentMean(3, []uint32{1}, -1, 0.5) != 0 {
		t.Fatalf("t < 0: mean not 0")
	}
	if inF, left, large := RunRounds(nil, nil); inF || left != nil || large != nil {
		t.Fatalf("empty family, no rounds")
	}
}
