package influence

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
	"testing"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func TestVoting(t *testing.T) {
	maj := Values(9, Majority(9))
	com := Values(9, Committees)
	for i, r := range InfluencesByEdges(maj) {
		if r.Cmp(rat(70, 256)) != 0 {
			t.Errorf("Inf_%d[Maj9] = %v, want 70/256", i+1, r)
		}
	}
	for i, r := range InfluencesByEdges(com) {
		if r.Cmp(rat(1, 4)) != 0 {
			t.Errorf("Inf_%d[committees] = %v, want 1/4", i+1, r)
		}
	}
	for _, v := range [][]int64{maj, com} {
		var s int64
		for _, y := range v {
			s += y
		}
		if s != 0 {
			t.Errorf("a vote of Section 2.1 has the sum %d, want 0", s)
		}
	}
}

func TestMajorityFive(t *testing.T) {
	v := Values(5, Majority(5))
	if got := Total(InfluencesByEdges(v)); got.Cmp(rat(15, 8)) != 0 {
		t.Errorf("I[Maj5] by edges = %v, want 15/8", got)
	}
	if got := Total(InfluencesByFourier(v)); got.Cmp(rat(15, 8)) != 0 {
		t.Errorf("I[Maj5] by coefficients = %v, want 15/8", got)
	}
}

func TestSmallFunctions(t *testing.T) {
	sel := func(x int) int64 { // x_1 selects x_2 or x_3
		if x&1 == 0 {
			return Parity(2)(x)
		}
		return Parity(4)(x)
	}
	cases := []struct {
		name string
		v    []int64
		want *big.Rat
	}{
		{"AND3", Values(3, And(3)), rat(1, 4)},
		{"parity of 4", Values(4, Parity(15)), rat(1, 1)},
		{"selector", Values(3, sel), rat(1, 2)},
		{"Maj7", Values(7, Majority(7)), rat(5, 16)},
	}
	for _, c := range cases {
		for i, r := range InfluencesByEdges(c.v) {
			if r.Cmp(c.want) != 0 {
				t.Errorf("Inf_%d[%s] = %v, want %v", i+1, c.name, r, c.want)
			}
		}
	}
}

// The two ways agree, and E[(D_i f)^2] equals the Fourier sum for functions with integer values.
func TestTwoWays(t *testing.T) {
	r := rand.New(rand.NewPCG(2, 7))
	for range 200 {
		n := 1 + r.IntN(6)
		b := make([]int64, 1<<n)
		z := make([]int64, 1<<n)
		for x := range b {
			b[x] = 1 - 2*int64(r.IntN(2))
			z[x] = int64(r.IntN(11)) - 5
		}
		e, f := InfluencesByEdges(b), InfluencesByFourier(b)
		d, g := DerivativeInfluences(z), InfluencesByFourier(z)
		for i := range n {
			if e[i].Cmp(f[i]) != 0 || d[i].Cmp(g[i]) != 0 {
				t.Fatalf("n=%d i=%d: %v %v %v %v", n, i, e[i], f[i], d[i], g[i])
			}
		}
		// Poincare: Var f <= I[f] for both functions.
		if Variance(b).Cmp(Total(e)) > 0 || Variance(z).Cmp(Total(d)) > 0 {
			t.Fatalf("Poincare fails for n=%d", n)
		}
	}
}

// For an increasing Boolean f, Inf_i[f] = hat f({i}).
func TestIncreasing(t *testing.T) {
	// Increasing in the signs: a sign -1 (bit 1) never raises the value. Threshold functions and tribes.
	fs := [][]int64{Values(5, Majority(5)), Values(6, Tribes(2, 3)), Values(4, And(4))}
	for _, v := range fs {
		c := Coefficients(v)
		for i, r := range InfluencesByEdges(v) {
			if r.Cmp(c[1<<i]) != 0 {
				t.Errorf("Inf_%d = %v but hat f({%d}) = %v", i+1, r, i+1, c[1<<i])
			}
		}
	}
}

func TestMajorityTotal(t *testing.T) {
	for n := 1; n <= 13; n += 2 {
		got := Total(InfluencesByEdges(Values(n, Majority(n))))
		b := new(big.Int).Binomial(int64(n-1), int64((n-1)/2))
		want := new(big.Rat).SetFrac(b.Mul(b, big.NewInt(int64(n))), new(big.Int).Lsh(big.NewInt(1), uint(n-1)))
		if got.Cmp(want) != 0 {
			t.Errorf("I[Maj%d] = %v, want %v", n, got, want)
		}
		x, _ := got.Float64()
		if x < math.Sqrt(float64(n)/2)-1e-12 || x > math.Sqrt(float64(n))+1e-12 {
			t.Errorf("I[Maj%d] = %g is outside [sqrt(n/2), sqrt(n)]", n, x)
		}
	}
}

// Edge isoperimetry: every set a of the cube of dimension n <= 4 has at least |a| (n - log2 |a|) boundary edges.
func TestIsoperimetry(t *testing.T) {
	for n := 1; n <= 4; n++ {
		for a := uint64(1); a < 1<<(1<<n); a++ {
			k := bits.OnesCount64(a)
			lower := float64(k) * (float64(n) - math.Log2(float64(k)))
			if float64(BoundaryEdges(a, n)) < lower-1e-9 {
				t.Fatalf("n=%d set %b: %d boundary edges, bound %g", n, a, BoundaryEdges(a, n), lower)
			}
		}
	}
	// A subcube of codimension 2 in dimension 5 has 2 * 2^3 boundary edges.
	var sub uint64
	for x := range 32 {
		if x&3 == 3 {
			sub |= 1 << x
		}
	}
	if b := BoundaryEdges(sub, 5); b != 16 {
		t.Errorf("subcube: %d boundary edges, want 16", b)
	}
	// The set of measure 3/8 of Section 2.6: a path of three points has 5 boundary edges.
	if b := BoundaryEdges(1<<0|1<<1|1<<3, 3); b != 5 {
		t.Errorf("path of three points: %d boundary edges, want 5", b)
	}
}

// The table of Section 2.7.
func TestTribesTable(t *testing.T) {
	want := []int{1, 2, 5, 10, 21, 44, 88, 177, 354, 709, 1419, 2838}
	for w := 1; w <= 12; w++ {
		s := TribesS(w)
		if s != want[w-1] {
			t.Errorf("s(%d) = %d, want %d", w, s, want[w-1])
		}
		p := TribesFalse(w, s)
		if p.Cmp(rat(1, 2)) < 0 || TribesFalse(w, s+1).Cmp(rat(1, 2)) >= 0 {
			t.Errorf("w=%d: s is not the largest with (1 - 2^-w)^s >= 1/2", w)
		}
	}
	if TribesS(12)*12 != 34056 {
		t.Errorf("the last n is %d, want 34056", TribesS(12)*12)
	}
	// w = 3, s = 5: Pr[true] = 15961/32768 and each influence is 2401/16384.
	pt := new(big.Rat).Sub(rat(1, 1), TribesFalse(3, 5))
	if pt.Cmp(rat(15961, 32768)) != 0 || TribesInfluence(3, 5).Cmp(rat(2401, 16384)) != 0 {
		t.Errorf("w=3, s=5: %v and %v", pt, TribesInfluence(3, 5))
	}
	// The formula agrees with a count on the cube for small w and s.
	for _, ws := range [][2]int{{1, 1}, {2, 2}, {2, 3}, {3, 2}, {3, 5}} {
		w, s := ws[0], ws[1]
		v := Values(w*s, Tribes(w, s))
		for i, r := range InfluencesByEdges(v) {
			if r.Cmp(TribesInfluence(w, s)) != 0 {
				t.Errorf("Tribes(%d,%d): Inf_%d = %v, formula %v", w, s, i+1, r, TribesInfluence(w, s))
			}
		}
		var neg int64
		for _, y := range v {
			if y == -1 {
				neg++
			}
		}
		if new(big.Rat).Sub(rat(1, 1), TribesFalse(w, s)).Cmp(rat(neg, int64(len(v)))) != 0 {
			t.Errorf("Tribes(%d,%d): Pr[true] is wrong", w, s)
		}
	}
	// n Inf / ln n at n = 34056 is near 0.797, and it rises with w from w = 5 on.
	prev := 0.0
	for w := 5; w <= 12; w++ {
		s := TribesS(w)
		x, _ := TribesInfluence(w, s).Float64()
		n := float64(w * s)
		r := n * x / math.Log(n)
		if r < prev {
			t.Errorf("w=%d: ratio %g falls", w, r)
		}
		prev = r
	}
	if math.Abs(prev-0.7971) > 5e-4 {
		t.Errorf("ratio at n = 34056 is %g", prev)
	}
	// With dummy coordinates the worst length for w is n = n_(w+1) - 1, and n_(w+1) / n_w falls.
	last := 4.0
	for w := 2; w <= 12; w++ {
		x, _ := TribesInfluence(w, TribesS(w)).Float64()
		next := (w + 1) * TribesS(w+1)
		n := float64(next - 1)
		if r := n * x / math.Log(n); r < 1.52 || r > 1.99 {
			t.Errorf("w=%d: worst ratio %g is outside [1.52, 1.99]", w, r)
		}
		q := float64(next) / float64(w*TribesS(w))
		if q >= last {
			t.Errorf("w=%d: the quotient of the lengths is %g and does not fall", w, q)
		}
		last = q
	}
	if n := 13 * TribesS(13); n-1 != 73800 {
		t.Errorf("the last length is %d, want 73800", n-1)
	}
}

// The table of Section 2.5: I[Maj_n] = n C(n-1, m) / 2^(n-1) with m = (n-1)/2, and its quotient by sqrt(2n/pi).
func TestMajorityTable(t *testing.T) {
	want := []struct {
		n    int64
		i, q float64
	}{{9, 2.4609, 1.0281}, {11, 2.7070, 1.0230}, {21, 3.7001, 1.0120}, {101, 8.0385, 1.0025}, {1001, 25.2502, 1.00025}}
	for _, c := range want {
		b := new(big.Int).Binomial(c.n-1, (c.n-1)/2)
		x, _ := new(big.Rat).SetFrac(b.Mul(b, big.NewInt(c.n)), new(big.Int).Lsh(big.NewInt(1), uint(c.n-1))).Float64()
		if q := x / math.Sqrt(2*float64(c.n)/math.Pi); math.Abs(x-c.i) > 6e-5 || math.Abs(q-c.q) > 6e-5 {
			t.Errorf("n=%d: I = %g and quotient %g, want %g and %g", c.n, x, q, c.i, c.q)
		}
	}
}

// Exercises exr:infl-mean-zero and exr:infl-subcube-equality: the balanced functions on 3 bits with I = 1, and the
// sets of 2, 4 and 8 points of the cube of dimension 4 with the smallest boundary.
func TestSmallSearches(t *testing.T) {
	c := 0
	for a := uint64(0); a < 256; a++ {
		if bits.OnesCount64(a) == 4 && BoundaryEdges(a, 3) == 4 {
			c++
		}
	}
	if c != 6 {
		t.Errorf("%d balanced functions on 3 bits have I = 1, want 6", c)
	}
	for k, want := range map[int]int{1: 32, 2: 24, 3: 8} {
		got := 0
		for a := uint64(1); a < 1<<16; a++ {
			if bits.OnesCount64(a) == 1<<k && BoundaryEdges(a, 4) == (4-k)<<k {
				got++
			}
		}
		if got != want {
			t.Errorf("%d sets of %d points reach the bound, want %d", got, 1<<k, want)
		}
	}
}

// Exercise exr:infl-balanced-search: the smallest maximal influence of a balanced function on n bits, and the
// number of balanced functions that reach it. The case n = 5 runs through 601080390 functions.
func TestBalancedMinMax(t *testing.T) {
	want := [][4]int64{{1, 1, 1, 2}, {2, 1, 1, 6}, {3, 1, 2, 32}, {4, 1, 2, 2840}, {5, 3, 8, 103296}}
	for _, w := range want {
		if w[0] == 5 && testing.Short() {
			continue
		}
		r, c := BalancedMinMax(int(w[0]))
		if r.Cmp(rat(w[1], w[2])) != 0 || c != w[3] {
			t.Errorf("n=%d: MaxInf %v reached by %d functions, want %d/%d and %d", w[0], r, c, w[1], w[2], w[3])
		}
	}
}
