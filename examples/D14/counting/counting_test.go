package counting

import (
	"math"
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"
)

// ones is the n x n matrix of ones, with zeros on the diagonal if hollow is true.
func ones(n int, hollow bool) [][]int64 {
	m := make([][]int64, n)
	for i := range m {
		m[i] = make([]int64, n)
		for j := range m[i] {
			if i != j || !hollow {
				m[i][j] = 1
			}
		}
	}
	return m
}

func TestPermanent(t *testing.T) {
	for _, c := range []struct {
		n      int
		hollow bool
		want   int64
	}{{0, false, 1}, {1, true, 0}, {5, false, 120}, {5, true, 44}, {8, true, 14833}, {20, true, 895014631192902121}} {
		if got := Permanent(ones(c.n, c.hollow)); got != c.want {
			t.Fatalf("n = %d: %d, want %d", c.n, got, c.want)
		}
	}
	rng := rand.New(rand.NewPCG(7, 1))
	for n := range 8 {
		m := make([][]int64, n)
		for i := range m {
			m[i] = make([]int64, n)
			for j := range m[i] {
				m[i][j] = rng.Int64N(7) - 3
			}
		}
		if a, b := Permanent(m), Expand(m); b.Int64() != a {
			t.Fatalf("Ryser %d, row by row %d", a, b)
		}
	}
}

func TestSmallMatrices(t *testing.T) {
	three := [][]int64{{1, 1, 1}, {1, 0, 1}, {1, 1, 0}} // the example of Section 7.1
	if got := Permanent(three); got != 3 {
		t.Fatalf("matchings and cycle covers: %d", got)
	}
	ladder := make([][]int64, 10) // the board with 2 rows and 10 columns: |i-j| <= 1
	for i := range ladder {
		ladder[i] = make([]int64, 10)
		for j := max(i-1, 0); j < min(i+2, 10); j++ {
			ladder[i][j] = 1
		}
	}
	if got := Permanent(ladder); got != 89 {
		t.Fatalf("board: %d", got)
	}
}

// minor deletes the rows and the columns of the lists.
func minor(m [][]int64, rows, cols []int) [][]int64 {
	out := [][]int64{}
	for i := range m {
		if slices.Contains(rows, i) {
			continue
		}
		r := []int64{}
		for j := range m {
			if !slices.Contains(cols, j) {
				r = append(r, m[i][j])
			}
		}
		out = append(out, r)
	}
	return out
}

func TestJunction(t *testing.T) {
	m := make([][]int64, 4)
	for i := range m {
		m[i] = Junction[i][:]
	}
	for _, c := range []struct {
		rows, cols []int
		want       int64
	}{
		{nil, nil, 0}, {[]int{0}, []int{0}, 0}, {[]int{3}, []int{3}, 0},
		{[]int{0, 3}, []int{0, 3}, 0}, {[]int{3}, []int{0}, 4}, {[]int{0}, []int{3}, 4},
	} {
		if got := Permanent(minor(m, c.rows, c.cols)); got != c.want {
			t.Fatalf("rows %v, columns %v: %d", c.rows, c.cols, got)
		}
	}
}

func TestClauseGadget(t *testing.T) {
	m := ones(4, false)
	for i := range m {
		clear(m[i])
	}
	for _, a := range ClauseArcs {
		m[a[0]][a[1]] = 1
	}
	for s := range 8 { // the outer arcs k with the bit k of s are used
		var rows, cols []int
		for k := range 3 {
			if s>>k&1 == 1 {
				rows, cols = append(rows, k), append(cols, (k+1)%3)
			}
		}
		want := int64(1)
		if s == 7 {
			want = 0
		}
		if got := Permanent(minor(m, rows, cols)); got != want {
			t.Fatalf("outer arcs %03b: %d covers", s, got)
		}
	}
}

// count is the number of satisfying assignments.
func count(n int, formula []Clause) int64 {
	var total int64
	for a := range 1 << n {
		ok := true
		for _, c := range formula {
			one := false
			for _, lit := range c {
				one = one || lit > 0 && a>>(lit-1)&1 == 1 || lit < 0 && a>>(-lit-1)&1 == 0
			}
			ok = ok && one
		}
		if ok {
			total++
		}
	}
	return total
}

func TestValiant(t *testing.T) {
	for _, c := range []struct {
		n       int
		formula []Clause
		rows    int
		want    int64
	}{
		{3, []Clause{{1, 2, 3}}, 19, 448},
		{3, []Clause{{1, 2, 3}, {-1, -2, 3}}, 36, 24576},
		{1, []Clause{{1, 1, 1}}, 19, 64},              // a repeated literal
		{2, []Clause{{1, -1, 1}}, 19, 256},            // a clause that always holds, and a variable in no clause
		{1, []Clause{{1, 1, 1}, {-1, -1, -1}}, 37, 0}, // no satisfying assignment
	} {
		m := Valiant(c.n, c.formula)
		want := count(c.n, c.formula) << (6 * len(c.formula))
		if c.want != 0 && want != c.want || len(m) != c.rows {
			t.Fatalf("%v: %d rows, 4^(3m) s = %d", c.formula, len(m), want)
		}
		if got := Expand(m); got.Int64() != want {
			t.Fatalf("%v: permanent %d, want %d", c.formula, got, want)
		}
	}
	if got := Permanent(Valiant(3, []Clause{{1, 2, 3}})); got != 448 {
		t.Fatalf("Ryser gives %d", got)
	}
}

func TestZeroOne(t *testing.T) {
	six := ZeroOne([][]int64{{6}}, 3)
	if len(six) != 6 || Permanent(six) != 6 {
		t.Fatalf("weight 6: %d rows, permanent %d", len(six), Permanent(six))
	}
	small := [][]int64{{1, -1, 2}, {3, 0, -1}, {-1, 2, 5}}
	if got := Expand(ZeroOne(small, 6)).Int64(); (got-Permanent(small))%64 != 0 {
		t.Fatalf("modulo 64: %d and %d", got, Permanent(small))
	}
	m := ZeroOne(Valiant(3, []Clause{{1, 2, 3}}), 10)
	total := Expand(near(m, 19))
	low := new(big.Int).And(total, big.NewInt(1<<10-1)).Int64()
	t.Logf("%d rows, a permanent with %d binary digits, the last ten are %010b", len(m), total.BitLen(), low)
	if len(m) != 208 || low != 448 {
		t.Fatalf("%d rows, last digits %d", len(m), low)
	}
}

// near numbers the vertices again: each vertex u < n is followed by the new vertices of its arcs.
func near(m [][]int64, n int) [][]int64 {
	var order []int
	seen := make([]bool, len(m))
	var visit func(u int)
	visit = func(u int) {
		seen[u] = true
		order = append(order, u)
		for v := n; v < len(m); v++ {
			if m[u][v] == 1 && !seen[v] {
				visit(v)
			}
		}
	}
	for u := range n {
		visit(u)
	}
	out := make([][]int64, len(m))
	for i, u := range order {
		for _, v := range order {
			out[i] = append(out[i], m[u][v])
		}
	}
	return out
}

func TestLine(t *testing.T) {
	a := [][]int64{{1, 1, 0}, {0, 1, 1}, {1, 0, 0}}
	r := [][]int64{{2, 0, 3}, {3, 2, 4}, {2, 2, 1}}
	var got []int64
	for s := range int64(5) {
		m := ones(3, false)
		for i := range m {
			for j := range m {
				m[i][j] = (a[i][j] + s*r[i][j]) % 5
			}
		}
		got = append(got, Permanent(m)%5)
	}
	if !slices.Equal(got, []int64{1, 2, 1, 3, 3}) {
		t.Fatalf("values on the line: %v", got)
	}
	// The value at 0 from the values at 1, 2, 3, 4, with the coefficients 4, -6, 4, -1.
	if v := (4*got[1] - 6*got[2] + 4*got[3] - got[4]) % 5; v != got[0] {
		t.Fatalf("interpolation gives %d", v)
	}
}

// below is the set of the words of n bits that are numbers less than s.
func below(s uint64) []uint64 {
	set := make([]uint64, s)
	for i := range set {
		set[i] = uint64(i)
	}
	return set
}

func TestOneSurvivor(t *testing.T) {
	const n = 6
	for _, s := range []uint64{1, 2, 5, 17, 40} {
		mean, best := new(big.Rat), 0.0
		for k := 2; k <= n+1; k++ {
			p := OneSurvivor(n, k, below(s))
			mean.Add(mean, p)
			q, _ := p.Float64()
			best = max(best, q)
			if s <= 2 { // pairwise independence fixes the chance
				one := big.NewRat(int64(s), 1<<k)
				if s == 2 {
					one.Mul(one, big.NewRat(1<<k-1, 1<<k))
				}
				if one.Cmp(p) != 0 {
					t.Fatalf("s = %d, k = %d: %v", s, k, p)
				}
			}
			if a := float64(s) / float64(int(1)<<k); a >= 0.25 && a <= 0.5 && q < 3.0/16 {
				t.Fatalf("s = %d, k = %d: %f", s, k, q)
			}
		}
		q, _ := mean.Quo(mean, big.NewRat(n, 1)).Float64()
		t.Logf("s = %2d: best k gives %.4f, random k gives %.4f", s, best, q)
		if q < 1.0/(8*n) {
			t.Fatalf("s = %d: %f", s, q)
		}
	}
}

func TestSurvivors(t *testing.T) {
	// The exact chance against 20000 random draws.
	rng := rand.New(rand.NewPCG(7, 5))
	hits := 0
	for range 20000 {
		if len(Survivors(below(5), Equations(6, 3, rng))) == 1 {
			hits++
		}
	}
	p, _ := OneSurvivor(6, 3, below(5)).Float64()
	if math.Abs(float64(hits)/20000-p) > 0.02 {
		t.Fatalf("%d hits, chance %f", hits, p)
	}
}

func TestToda(t *testing.T) {
	g := func(x int64) int64 { return 4*x*x*x + 3*x*x*x*x }
	for k := range 5 {
		mod := int64(1) << (1 << k)
		for x := range min(mod, 40) {
			if x%mod == 0 && g(x)%(mod*mod) != 0 {
				t.Fatal("residue 0")
			}
		}
		if k < 4 && (g(mod-1)+1)%(mod*mod) != 0 {
			t.Fatal("residue -1")
		}
	}
	if g(3) != 351 || 351%16 != 15 || g(15)%256 != 255 {
		t.Fatalf("g(3) = %d", g(3))
	}
}

func TestKarpLuby(t *testing.T) {
	three := []Term{{Pos: 0b001111}, {Pos: 0b111100}, {Pos: 0b110010, Neg: 0b000001}} // Section 7.9
	if got := CountDNF(6, three).Int64(); got != 10 {
		t.Fatalf("three terms: %d", got)
	}
	rng := rand.New(rand.NewPCG(7, 9))
	if KarpLuby(5, nil, 10, rng) != 0 || KarpLuby(5, []Term{{1, 1}}, 10, rng) != 0 || KarpLuby(5, []Term{{}}, 10, rng) != 32 {
		t.Fatal("formulas without a satisfying assignment or with an empty term")
	}
	const n, terms = 20, 12
	for f := range 10 {
		list := make([]Term, terms)
		for i := range list {
			for range 5 + i%4 {
				j := rng.IntN(n)
				list[i].Pos &^= 1 << j
				list[i].Neg &^= 1 << j
				if rng.IntN(2) == 0 {
					list[i].Pos |= 1 << j
				} else {
					list[i].Neg |= 1 << j
				}
			}
		}
		exact, _ := new(big.Float).SetInt(CountDNF(n, list)).Float64()
		got := KarpLuby(n, list, 20, rng)
		t.Logf("formula %d: %.0f, estimate %.0f, error %.2f percent", f, exact, got, 100*(got/exact-1))
		if math.Abs(got-exact) > exact/20 {
			t.Fatalf("formula %d: %f, estimate %f", f, exact, got)
		}
	}
}
