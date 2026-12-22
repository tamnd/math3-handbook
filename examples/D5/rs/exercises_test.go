package rs

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D5/cyclic"
	"github.com/tamnd/math3-handbook/examples/D5/gf"
)

// minDistance returns the least weight of a nonzero word of the cyclic code of length n with the generator polynomial g.
func minDistance(g gf.Poly, n int) int {
	odd, even := cyclic.MinWeights(cyclic.Rows(g, n))
	if odd == 0 || even > 0 && even < odd {
		return even
	}
	return odd
}

// TestOpening checks the values of the opening picture and the list of the 25 codewords.
func TestOpening(t *testing.T) {
	f := gf.Prime(13)
	points := make([]int, 12)
	for i := range points {
		points[i] = i + 1
	}
	c := Encode(f, points, Ones(12), []int{1, 0, 3, 1})
	if !slices.Equal(c, []int{5, 8, 3, 9, 6, 0, 10, 3, 11, 1, 5, 3}) {
		t.Error("opening values", c)
	}
	count := make([]int, 5)
	messages(5, 2, func(m []int) {
		count[weight(Encode(gf.Prime(5), []int{1, 2, 3, 4}, Ones(4), m))]++
	})
	if !slices.Equal(count, []int{1, 0, 0, 16, 8}) {
		t.Error("weights", count)
	}
}

// TestShortRun lists the binary cyclic codes of length 15 for which the longest run does not give the distance.
func TestShortRun(t *testing.T) {
	var found [][]int
	for _, c := range cyclic.Codes(2, 15) {
		if len(c.Zeros) == 15 || len(c.Zeros) == 0 {
			continue
		}
		if d := minDistance(c.G, 15); Run(c.Zeros, 15)+1 < d {
			found = append(found, c.Zeros)
			t.Log(c.Zeros, "bound", Run(c.Zeros, 15)+1, "distance", d)
			if d != 4 {
				t.Error("distance", d)
			}
		}
	}
	if len(found) != 2 {
		t.Error(found)
	}
}

// TestEvenSubcode checks the even weight subcode of the [15, 7, 5] code and the code of length 17.
func TestEvenSubcode(t *testing.T) {
	f := gf.Of(16)
	_, g := BCH(f, f.Generator(), 2, 1, 5)
	h, r := f.PolyDivMod(append(append(gf.Poly{1}, make([]int, 14)...), 1), g)
	if r.Deg() >= 0 || !slices.Equal(h, gf.Poly{1, 0, 0, 0, 1, 0, 1, 1}) {
		t.Error("check polynomial", h, r)
	}
	if d := minDistance(f.PolyMul(g, gf.Poly{1, 1}), 15); d != 6 {
		t.Error("even subcode", d)
	}
	f = gf.Of(256)
	zeros, g := BCH(f, f.Root(17), 2, 1, 2)
	if !slices.Equal(zeros, []int{1, 2, 4, 8, 9, 13, 15, 16}) || Run(zeros, 17) != 2 || minDistance(g, 17) != 5 {
		t.Error("length 17", zeros)
	}
	if d := minDistance(f.PolyMul(g, gf.Poly{1, 1}), 17); d != 6 {
		t.Error("length 17, even words", d)
	}
}

// TestTernary checks the dimension of the BCH code of length 26 over the field with 3 elements.
func TestTernary(t *testing.T) {
	f := gf.Of(27)
	zeros, _ := BCH(f, f.Generator(), 3, 1, 5)
	if !slices.Equal(zeros, []int{1, 2, 3, 4, 6, 9, 10, 12, 18}) {
		t.Error(zeros)
	}
}

// TestSelfDual finds the multipliers of self-dual codes over fields of characteristic 2.
func TestSelfDual(t *testing.T) {
	for _, q := range []int{2, 4, 8, 16} {
		f := gf.Of(q)
		for n := 2; n <= q; n += 2 {
			points := make([]int, n)
			for i := range points {
				points[i] = q - 1 - i
			}
			v := DualMultipliers(f, points, Ones(n))
			for i, x := range v {
				v[i] = f.Pow(x, q/2) // the square root
			}
			g := Matrix(f, points, v, n/2)
			for _, a := range g {
				for _, b := range g {
					if dot(f, a, b) != 0 {
						t.Errorf("q = %d, n = %d: not self-dual", q, n)
					}
				}
			}
			if n == q && !slices.Equal(v, Ones(n)) {
				t.Errorf("q = %d: multipliers %v", q, v)
			}
		}
	}
}

// TestInterleavedCyclic checks that interleaved codewords of a cyclic code are multiples of g(x^I).
func TestInterleavedCyclic(t *testing.T) {
	f := gf.Of(16)
	g := Generator(f, f.Generator(), 1, 10)
	const depth = 3
	spread := make(gf.Poly, depth*g.Deg()+1)
	for i, x := range g {
		spread[depth*i] = x
	}
	word := Interleave([][]int{
		EncodeCyclic(f, f.Generator(), []int{1, 2, 3, 4, 5}),
		EncodeCyclic(f, f.Generator(), []int{0, 7, 0, 0, 15}),
		EncodeCyclic(f, f.Generator(), []int{9, 9, 0, 1, 1}),
	})
	if r := f.PolyMod(word, spread); r.Deg() >= 0 {
		t.Error("remainder", r)
	}
}

// TestTraceDual checks that the words Tr(f(alpha^i)) for odd f are orthogonal to the BCH codes, and counts them.
func TestTraceDual(t *testing.T) {
	for _, c := range []struct{ m, t, words, kernel int }{{4, 1, 16, 1}, {4, 2, 256, 1}, {4, 3, 1024, 4}, {5, 2, 1024, 1}} {
		f := gf.Of(1 << c.m)
		n := 1<<c.m - 1
		_, g := BCH(f, f.Generator(), 2, 1, 2*c.t+1)
		rows := cyclic.Rows(g, n)
		seen := map[int]int{}
		messages(1<<c.m, c.t, func(a []int) {
			odd := make([]int, 2*c.t)
			for i, x := range a {
				odd[2*i+1] = x
			}
			w := Encode(f, powers(f, f.Generator(), n), Ones(n), odd)
			key := 0
			for i := range w {
				w[i] = f.Trace(w[i], 2)
				key |= w[i] << i
			}
			seen[key]++
			if c.t == 1 && key != 0 && weight(w) != 1<<(c.m-1) {
				t.Error("weight", weight(w))
			}
			for i := 0; i+g.Deg() < n; i++ { // the word x^i g
				s := 0
				for j, x := range g {
					s ^= x & w[i+j]
				}
				if s != 0 {
					t.Fatal("not orthogonal")
				}
			}
		})
		if len(seen) != c.words || seen[0] != c.kernel || len(rows) != n-g.Deg() {
			t.Errorf("m = %d, t = %d: %d words, kernel %d", c.m, c.t, len(seen), seen[0])
		}
	}
}
