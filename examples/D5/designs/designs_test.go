package designs

import (
	"fmt"
	"math/big"
	"math/bits"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
	"github.com/tamnd/math3-handbook/examples/D5/golay"
	"github.com/tamnd/math3-handbook/examples/D5/linear"
	"github.com/tamnd/math3-handbook/examples/D5/weights"
)

func set(positions ...int) (s uint64) {
	for _, i := range positions {
		s |= 1 << (i - 1)
	}
	return s
}

func binom(n, k int) int { return int(new(big.Int).Binomial(int64(n), int64(k)).Int64()) }

// want checks that the blocks form a t-(v, k, lambda) design with b blocks and that no larger t works.
func want(t *testing.T, name string, blocks []uint64, v, s, lambda, b int) {
	t.Helper()
	got, ok := Lambda(blocks, v, s)
	if !ok || got != lambda || len(blocks) != b {
		t.Errorf("%s: %d blocks, lambda = %d %v, want %d and %d", name, len(blocks), got, ok, b, lambda)
	}
	if _, more := Lambda(blocks, v, s+1); more && bits.OnesCount64(blocks[0]) > s && b < binom(v, bits.OnesCount64(blocks[0])) {
		t.Errorf("%s is also a %d-design", name, s+1)
	}
}

var two, three = gf.Of(2), gf.Of(3)

func hamming(r int) [][]int {
	return checkMatrix(golay.HammingCheck(2, r), 2)
}

func checkMatrix(h [][]int, p int) [][]int {
	g, ok := linear.CheckMatrix(h, p)
	if !ok {
		panic("no check matrix")
	}
	return g
}

func TestFano(t *testing.T) {
	seven := Supports(two, hamming(3), 2)
	want(t, "weight 3", seven[3], 7, 2, 1, 7)
	want(t, "weight 4", seven[4], 7, 2, 2, 7)
	t.Logf("lines %v", names(seven[3]))
	for i, a := range seven[3] {
		for _, b := range seven[3][:i] {
			if bits.OnesCount64(a&b) != 1 {
				t.Error("two lines do not meet in one point")
			}
		}
	}
	eight := Supports(two, golay.Extend(hamming(3), 2), 2)
	want(t, "extended, weight 4", eight[4], 8, 3, 1, 14)
	if l, _ := Lambda(eight[4], 8, 2); l != 3 {
		t.Error("lambda_2 of S(3, 4, 8)", l)
	}
	for r := 2; r <= 4; r++ {
		n := 1<<r - 1
		h := hamming(r)
		for w, b := range Supports(two, h, 2) {
			if w > 0 && len(b) > 0 {
				l, ok := Lambda(b, n, 2)
				t.Logf("Ham(%d,2) weight %d: %d blocks, 2-design %d %v", r, w, len(b), l, ok)
				if !ok || w == 3 && l != 1 {
					t.Error("not a design")
				}
			}
		}
		for w, b := range Supports(two, golay.Extend(h, 2), 2) {
			if w > 0 && len(b) > 0 {
				l, ok := Lambda(b, n+1, 3)
				if !ok || w == 4 && l != 1 {
					t.Error("not a 3-design", r, w)
				}
			}
		}
	}
}

func names(blocks []uint64) (out [][]int) {
	for _, b := range blocks {
		var v []int
		for i := range 64 {
			if b>>i&1 == 1 {
				v = append(v, i+1)
			}
		}
		out = append(out, v)
	}
	return out
}

// The group of order 21 on the pairs of residues modulo 7, and the order 168.
func TestTransitive(t *testing.T) {
	g := []uint64{set(1, 2, 4), set(2, 3, 5), set(3, 4, 6), set(4, 5, 7)} // 1 + x + x^3 and its shifts
	code := linear.Codewords(g)
	count, reached := 0, map[uint64]bool{}
	for _, a := range []int{1, 2, 4} {
		for b := range 7 {
			pi := make([]int, 7)
			for i := range pi {
				pi[i] = (a*i + b) % 7
			}
			for _, row := range g {
				if !slices.Contains(code, linear.Permute(row, pi)) {
					t.Error("not an automorphism", a, b)
				}
			}
			count++
			reached[1<<pi[0]|1<<pi[1]] = true
		}
	}
	if count != 21 || len(reached) != 21 {
		t.Error(count, len(reached))
	}
	if k := len(linear.Automorphisms(g, 7)); k != 168 {
		t.Error("automorphisms", k)
	}
	// the shift is not transitive on the pairs, but weight 3 still gives a design with it only by the other map
	s := Supports(two, Letters(g, 7), 2)
	want(t, "cyclic, weight 3", s[3], 7, 2, 1, 7)
	want(t, "cyclic, weight 4", s[4], 7, 2, 2, 7)
}

func TestGolay24(t *testing.T) {
	g := Letters(golay.Golay24(), 24)
	s := Supports(two, g, 2)
	want(t, "octads", s[8], 24, 5, 1, 759)
	want(t, "dodecads", s[12], 24, 5, 48, 2576)
	want(t, "weight 16", s[16], 24, 5, 78, 759)
	var row []int
	for i := range 6 {
		l, _ := Lambda(s[8], 24, i)
		row = append(row, l)
	}
	if fmt.Sprint(row) != "[759 253 77 21 5 1]" {
		t.Error(row)
	}
	row = nil
	for i := range 6 {
		l, _ := Lambda(s[12], 24, i)
		row = append(row, l)
	}
	t.Log("dodecads", row)
	meet := map[int]int{}
	for _, b := range s[8] {
		meet[bits.OnesCount64(b&s[8][0])]++
	}
	t.Log("octads that meet one octad in i positions", meet)
	a, c, d := AssmusMattson(weights.Distribution(two, g, 2), 2)
	if fmt.Sprint(a, c, d) != "5 [8 12 16 24] [8 12 16]" {
		t.Error(a, c, d)
	}
}

func TestGolay23(t *testing.T) {
	g := Letters(golay.Golay23(), 23)
	s := Supports(two, g, 2)
	want(t, "weight 7", s[7], 23, 4, 1, 253)
	want(t, "weight 8", s[8], 23, 4, 4, 506)
	want(t, "weight 11", s[11], 23, 4, 48, 1288)
	want(t, "weight 12", s[12], 23, 4, 72, 1288)
	want(t, "weight 15", s[15], 23, 4, 78, 506)
	want(t, "weight 16", s[16], 23, 4, 52, 253)
	a, c, d := AssmusMattson(weights.Distribution(two, g, 2), 2)
	t.Log("G23", a, c, d)
	// shorten G24 at two positions: 77 blocks of S(3, 6, 22)
	var b []uint64
	for _, o := range Supports(two, Letters(golay.Golay24(), 24), 2)[8] {
		if o>>22 == 3 {
			b = append(b, o&(1<<22-1))
		}
	}
	want(t, "S(3,6,22)", b, 22, 3, 1, 77)
}

func TestTernary(t *testing.T) {
	g := golay.Golay12()
	s := Supports(three, g, 3)
	want(t, "hexads", s[6], 12, 5, 1, 132)
	if len(s[9]) != 220 || len(s[12]) != 1 {
		t.Error("supports of weight 9 and 12", len(s[9]), len(s[12]))
	}
	a, c, d := AssmusMattson(weights.Distribution(three, g, 3), 3)
	if fmt.Sprint(a, c, d) != "5 [6 9] [6]" {
		t.Error(a, c, d)
	}
	eleven := golay.Puncture(g, 11)
	s = Supports(three, eleven, 3)
	want(t, "S(4,5,11)", s[5], 11, 4, 1, 66)
	want(t, "11, weight 6", s[6], 11, 4, 3, 66)
	dist := weights.Distribution(three, eleven, 3)
	a, c, d = AssmusMattson(dist, 3)
	t.Log("G11", a, c, d, dist)
	for w := range s {
		if len(s[w]) > 0 {
			l, ok := Lambda(s[w], 11, 4)
			t.Log("G11 weight", w, len(s[w]), l, ok)
		}
	}
}

// Every code with the hypothesis gives the designs of the theorem, and the bound v0 is needed.
func TestRandomCodes(t *testing.T) {
	rng := rand.New(rand.NewPCG(11, 1969))
	found := map[string]int{}
	outside, small := 0, 0
	for range 6000 {
		q := []int{2, 2, 3, 4, 5}[rng.IntN(5)]
		f := gf.Of(q)
		k := 1 + rng.IntN(4)
		n := k + 1 + rng.IntN(5)
		g := make([][]int, k)
		for i := range g {
			g[i] = make([]int, n)
			g[i][i] = 1
			for j := k; j < n; j++ {
				g[i][j] = rng.IntN(q)
			}
		}
		h := make([][]int, n-k) // H = [-A^T | I]
		for i := range h {
			h[i] = make([]int, n)
			for j := range k {
				h[i][j] = f.Neg(g[j][k+i])
			}
			h[i][k+i] = 1
		}
		if float64(n-k)*float64(bits.Len(uint(q))) > 12 {
			continue
		}
		a := weights.Distribution(f, g, q)
		s, code, dual := AssmusMattson(a, q)
		if s == 0 {
			continue
		}
		c, d := Supports(f, g, q), Supports(f, h, q)
		for _, w := range code {
			if _, ok := Lambda(c[w], n, s); !ok {
				t.Fatal("code", q, g, s, w)
			}
			if a[w].Int64() != int64((q-1)*len(c[w])) {
				t.Fatal("two words with one support", q, g, w)
			}
		}
		for _, w := range dual {
			if _, ok := Lambda(d[w], n, s); !ok {
				t.Fatal("dual", q, g, s, w)
			}
		}
		for w := range c {
			if w > 0 && len(c[w]) > 0 && !slices.Contains(code, w) {
				if _, ok := Lambda(c[w], n, s); !ok {
					outside++
				}
			}
		}
		for w := 1; w < s; w++ {
			if len(d[w]) > 0 {
				small++
			}
		}
		found[fmt.Sprint("t=", s, " q=", q)]++
	}
	t.Log(found, "no design above v0:", outside, "dual weights below t:", small)
}

// The five octads that contain a set of four positions give, with it, a partition of the 24 positions into six sets of
// four: any two of them form an octad. The text draws them as the columns of a grid.
func TestSextet(t *testing.T) {
	octads := Supports(two, Letters(golay.Golay24(), 24), 2)[8]
	first := set(1, 2, 3, 4)
	columns := []uint64{first}
	for _, o := range octads {
		if o&first == first {
			columns = append(columns, o&^first)
		}
	}
	if len(columns) != 6 {
		t.Fatal(len(columns))
	}
	t.Log(names(columns))
	pattern := map[string]int{}
	for _, o := range octads {
		var c []int
		for _, col := range columns {
			c = append(c, bits.OnesCount64(o&col))
		}
		slices.Sort(c)
		pattern[fmt.Sprint(c)]++
	}
	t.Log(pattern)
	if pattern["[0 0 0 0 4 4]"] != 15 || pattern["[0 0 2 2 2 2]"] != 360 || pattern["[1 1 1 1 1 3]"] != 384 {
		t.Error(pattern)
	}
}

// The octads span the extended Golay code, and six points with different counts show that the dodecads are no 6-design.
func TestSpan(t *testing.T) {
	octads := Supports(two, Letters(golay.Golay24(), 24), 2)[8]
	if k := len(linear.Reduce(octads)); k != 12 {
		t.Error("rank of the octads", k)
	}
	dodecads := Supports(two, Letters(golay.Golay24(), 24), 2)[12]
	split := map[int]int{}
	hexads := []uint64{}
	for _, o := range octads {
		m := bits.OnesCount64(o & dodecads[0])
		split[m]++
		if m == 6 {
			hexads = append(hexads, o&dodecads[0])
		}
	}
	if len(split) != 3 || split[2] != 132 || split[4] != 495 || split[6] != 132 {
		t.Error("octads against a dodecad", split)
	}
	// the hexads as sets of 12 points
	var points []int
	for i := range 24 {
		if dodecads[0]>>i&1 == 1 {
			points = append(points, i)
		}
	}
	for i, h := range hexads {
		var s uint64
		for j, p := range points {
			s |= h >> p & 1 << j
		}
		hexads[i] = s
	}
	want(t, "hexads in a dodecad", hexads, 12, 5, 1, 132)
}

// The extended quadratic residue code of length 48, from its weights.
func TestLength48(t *testing.T) {
	a := weights.Extremal(48)
	d, c, dual := AssmusMattson(a, 2)
	if d != 5 || a[12].Int64() != 17296 || c[0] != 12 || dual[0] != 12 {
		t.Error(d, a, c, dual)
	}
	row := []int{}
	for s := range 6 {
		row = append(row, 8*binom(48-s, 5-s)/binom(12-s, 5-s))
	}
	if fmt.Sprint(row) != "[17296 4324 1012 220 44 8]" {
		t.Error(row)
	}
}

// A self-dual ternary [24, 12, 9] code: the weights that the MacWilliams identity leaves, and the 5-designs.
func TestLength24Ternary(t *testing.T) {
	a := make([]*big.Int, 25)
	for i := range a {
		a[i] = new(big.Int)
	}
	for w, x := range map[int]int64{0: 1, 9: 4048, 12: 61824, 15: 242880, 18: 198352, 21: 24288, 24: 48} {
		a[w].SetInt64(x)
	}
	b, ok := weights.Dual(a, 3)
	for i := range a {
		if !ok || a[i].Cmp(b[i]) != 0 {
			t.Fatal("not self-dual", i, b[i])
		}
	}
	d, c, _ := AssmusMattson(a, 3)
	if fmt.Sprint(d, c, Bound(24, 3, 9)) != "5 [9 12 15] 17" {
		t.Error(d, c)
	}
	for w, lambda := range map[int]int{9: 6, 12: 576, 15: 8580} {
		if int(a[w].Int64())/2*binom(w, 5) != lambda*binom(24, 5) {
			t.Error("lambda", w)
		}
	}
}

// The weights that the binary code of a projective plane of order 10 would have. The dual code is the set of the words
// of even weight, and the identity must give the same list for the even weights and 0 for the odd ones.
func TestPlaneOfOrderTen(t *testing.T) {
	list := map[int]int64{0: 1, 11: 111, 19: 24675, 20: 386010, 23: 18864495, 24: 78227415, 27: 2698398790,
		28: 8148873195, 31: 166383964620, 32: 415533405150, 35: 5023148053500, 36: 10604483511375, 39: 78347862432300,
		40: 141031595676060, 43: 653162390747370, 44: 1009413831402540, 47: 2982186455878665, 48: 3976279652851020,
		51: 7582305834092682, 52: 8748789607170360, 55: 10841059295003634}
	a := make([]*big.Int, 112)
	for i := range a {
		a[i] = new(big.Int)
	}
	sum := new(big.Int)
	for w, x := range list {
		a[w].SetInt64(x)
		a[111-w].SetInt64(x)
		sum.Add(sum, big.NewInt(2*x))
	}
	if sum.Cmp(new(big.Int).Lsh(big.NewInt(1), 56)) != 0 {
		t.Error("the sum is not 2^56")
	}
	b, ok := weights.Dual(a, 2)
	for i := range b {
		if !ok || i%2 == 1 && b[i].Sign() != 0 || i%2 == 0 && b[i].Cmp(a[i]) != 0 {
			t.Fatal("dual", i, b[i], a[i])
		}
	}
}
