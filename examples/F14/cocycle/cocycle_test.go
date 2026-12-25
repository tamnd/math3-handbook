package cocycle

import (
	"math/rand"
	"testing"
)

// sign returns the sign function on (Z/2)^3 whose values are the bits of t.
func sign(t int) Map3 {
	return func(a, b, c int) int { return t >> (4*a + 2*b + c) & 1 }
}

// randomBeta returns a map G × G → Z/m with random values.
func randomBeta(r *rand.Rand, n, m int) [][]int {
	beta := make([][]int, n)
	for i := range beta {
		beta[i] = make([]int, n)
		for j := range beta[i] {
			beta[i][j] = r.Intn(m)
		}
	}
	return beta
}

// TestSixteen checks the sixteen equations of ex:mnct-sixteen: eleven have
// no sign, four have one sign on each side, one has two signs on the left.
func TestSixteen(t *testing.T) {
	g, w := Cyclic(2), Carry(2, 1)
	if w(1, 1, 1) != 1 {
		t.Fatal("the value at (1, 1, 1) is not -1")
	}
	want := map[[4]int][2]int{
		{0, 1, 1, 1}: {1, 1}, {1, 0, 1, 1}: {1, 1}, {1, 1, 0, 1}: {1, 1},
		{1, 1, 1, 0}: {1, 1}, {1, 1, 1, 1}: {2, 0},
	}
	count := 0
	for x := 0; x < 16; x++ {
		a, b, c, d := x>>3&1, x>>2&1, x>>1&1, x&1
		long, short := Routes(g, w, a, b, c, d)
		if got := [2]int{long, short}; got != want[[4]int{a, b, c, d}] {
			t.Errorf("(%d, %d, %d, %d): signs %v", a, b, c, d, got)
		}
		if long+short > 0 {
			count++
		}
	}
	if count != 5 {
		t.Errorf("%d equations contain a sign, want 5", count)
	}
}

// TestSignFunctions counts the cocycles among the 256 sign functions.
func TestSignFunctions(t *testing.T) {
	g := Cyclic(2)
	cocycles, normalized := 0, 0
	for x := 0; x < 256; x++ {
		if _, ok := Pentagon(g, sign(x), 2); ok {
			cocycles++
			if Normalized(g, sign(x), 2) {
				normalized++
			}
		}
	}
	if cocycles != 8 || normalized != 2 {
		t.Errorf("%d cocycles, %d normalized, want 8 and 2", cocycles, normalized)
	}
}

// TestConstant checks that the constant -1 fails.
func TestConstant(t *testing.T) {
	if _, ok := Pentagon(Cyclic(2), sign(255), 2); ok {
		t.Error("the constant -1 passes the pentagon")
	}
}

// TestCarry checks prop:mnct-cyclic for n up to 6. For n = 4 the pentagon
// has 256 equations.
func TestCarry(t *testing.T) {
	for n := 1; n <= 6; n++ {
		for k := 0; k < n; k++ {
			w := Carry(n, k)
			if bad, ok := Pentagon(Cyclic(n), w, n); !ok {
				t.Errorf("n = %d, k = %d: the pentagon fails at %v", n, k, bad)
			}
			if !Normalized(Cyclic(n), w, n) || Invariant(n, w, n) != k {
				t.Errorf("n = %d, k = %d: invariant %d", n, k, Invariant(n, w, n))
			}
		}
	}
	if Carry(3, 1)(2, 2, 1) != 2 {
		t.Error("wrong value at (2, 2, 1) for n = 3")
	}
}

// TestCoboundary checks that random coboundaries are cocycles with the
// invariant 0, on cyclic groups and on S_3.
func TestCoboundary(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for n := 1; n <= 5; n++ {
		for i := 0; i < 20; i++ {
			w := Coboundary(Cyclic(n), randomBeta(r, n, 12))
			if _, ok := Pentagon(Cyclic(n), w, 12); !ok || Invariant(n, w, 12) != 0 {
				t.Errorf("n = %d: a coboundary fails", n)
			}
		}
	}
	s3 := symmetric()
	for i := 0; i < 20; i++ {
		if _, ok := Pentagon(s3, Coboundary(s3, randomBeta(r, 6, 12)), 12); !ok {
			t.Error("S_3: a coboundary fails")
		}
	}
}

// symmetric returns the table of S_3.
func symmetric() Group {
	p := [][3]int{{0, 1, 2}, {1, 2, 0}, {2, 0, 1}, {1, 0, 2}, {0, 2, 1}, {2, 1, 0}}
	g := make(Group, 6)
	for a := range p {
		g[a] = make([]int, 6)
		for b := range p {
			ab := [3]int{p[a][p[b][0]], p[a][p[b][1]], p[a][p[b][2]]}
			for c := range p {
				if p[c] == ab {
					g[a][b] = c
				}
			}
		}
	}
	return g
}

// TestChanged checks the second part of exr:mnct-compute-z4: with one value
// changed by the factor i, it counts the equations that fail.
func TestChanged(t *testing.T) {
	g, w := Cyclic(4), Carry(4, 1)
	changed := func(a, b, c int) int {
		if a == 1 && b == 1 && c == 1 {
			return w(a, b, c) + 1
		}
		return w(a, b, c)
	}
	fail := 0
	for x := 0; x < 256; x++ {
		long, short := Routes(g, changed, x>>6&3, x>>4&3, x>>2&3, x&3)
		if (long-short)%4 != 0 {
			fail++
		}
	}
	if fail != 11 {
		t.Errorf("%d equations fail, want 11", fail)
	}
}
