package ordered

import (
	"math/big"
	"testing"
)

// Sign agrees with the real numbers on small cases.
func TestSign(t *testing.T) {
	cases := []struct {
		x    Quad
		want int
	}{
		{Quad{0, 0}, 0}, {Quad{3, 0}, 1}, {Quad{0, -2}, -1}, {Quad{-1, 1}, 1}, {Quad{-2, 1}, -1},
		{Quad{7, -5}, -1}, {Quad{-41, 29}, 1}, {Quad{99, -70}, 1}, {Quad{-99, 70}, -1}, {Quad{-17, 12}, -1},
	}
	for _, c := range cases {
		if got := Sign(c.x); got != c.want {
			t.Errorf("Sign(%d + %d√2) = %d, want %d", c.x.A, c.x.B, got, c.want)
		}
	}
}

// The table of ex:ogh-sqrt2: m_n(√2) for e = 1.
func TestSqrt2Table(t *testing.T) {
	want := map[int64]int64{1: 1, 2: 2, 5: 7, 12: 16, 29: 41, 50: 70}
	for n, m := range want {
		if got := HolderFloor(Quad{0, 1}, n); got != m {
			t.Errorf("m_%d(√2) = %d, want %d", n, got, m)
		}
	}
	if got := HolderFloor(Quad{0, -1}, 5); got != -8 {
		t.Errorf("m_5(-√2) = %d, want -8", got)
	}
}

// The exercise exr:ogh-compute: for n ≤ 50 the bounds are 41/29 and 58/41, and rounded outwards to 4 decimals
// they give 1.4137 ≤ φ_1(√2) ≤ 1.4147.
func TestCompute(t *testing.T) {
	lo, hi := HolderBounds(Quad{0, 1}, 50)
	if lo.Cmp(big.NewRat(41, 29)) != 0 || hi.Cmp(big.NewRat(58, 41)) != 0 {
		t.Errorf("bounds %s and %s, want 41/29 and 58/41", lo, hi)
	}
	if big.NewRat(14137, 10000).Cmp(lo) > 0 || lo.Cmp(big.NewRat(14138, 10000)) >= 0 {
		t.Errorf("lower bound %s does not round down to 1.4137", lo)
	}
	if big.NewRat(14146, 10000).Cmp(hi) >= 0 || hi.Cmp(big.NewRat(14147, 10000)) > 0 {
		t.Errorf("upper bound %s does not round up to 1.4147", hi)
	}
}

// The example ex:ogh-z3: the basis (1, 0, 0) < (1, 1, 0) < (1, 1, 1) of Q^3.
func TestBasisOrderZ3(t *testing.T) {
	v := [][]int64{{1, 0, 0}, {1, 1, 0}, {1, 1, 1}}
	u, w := []int64{1, 0, -1}, []int64{0, 1, -5}
	cu := Coefficients(v, u)
	for i, a := range []int64{1, 1, -1} {
		if cu[i].Cmp(new(big.Rat).SetInt64(a)) != 0 {
			t.Errorf("coefficient %d of u is %s, want %d", i, cu[i], a)
		}
	}
	cw := Coefficients(v, w)
	for i, a := range []int64{-1, 6, -5} {
		if cw[i].Cmp(new(big.Rat).SetInt64(a)) != 0 {
			t.Errorf("coefficient %d of w is %s, want %d", i, cw[i], a)
		}
	}
	if BasisSign(v, u) != 1 || BasisSign(v, w) != -1 || LexSign(w) != 1 {
		t.Errorf("signs: u %d, w %d, lex w %d", BasisSign(v, u), BasisSign(v, w), LexSign(w))
	}
	// The check chk:ogh-orderable, question 1: (1, 0) = v1 - v2 is positive for v1 = (1, 1) < v2 = (0, 1).
	if s := BasisSign([][]int64{{1, 1}, {0, 1}}, []int64{1, 0}); s != 1 {
		t.Errorf("sign of (1, 0) is %d, want 1", s)
	}
	// The standard basis gives the lexicographic order.
	std := [][]int64{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}
	for _, p := range boxPoints(3, 2) {
		if BasisSign(std, p) != LexSign(p) {
			t.Errorf("standard basis and lexicographic order differ at %v", p)
		}
	}
}

// The order given by a basis is a total order kept by addition, on a box: exactly one of u and -u is positive for
// u ≠ 0, and the sum of two positive elements is positive.
func TestBasisOrderIsTotal(t *testing.T) {
	v := [][]int64{{1, 0, 0}, {1, 1, 0}, {1, 1, 1}}
	sign := func(u []int64) int { return BasisSign(v, u) }
	box := boxPoints(3, 2)
	for _, u := range box {
		neg := sub(make([]int64, 3), u)
		if LexSign(u) != 0 && sign(u)+sign(neg) != 0 {
			t.Errorf("u = %v: sign %d, sign of -u %d", u, sign(u), sign(neg))
		}
		for _, w := range box {
			sum := sub(u, sub(make([]int64, 3), w))
			if sign(u) > 0 && sign(w) > 0 && sign(sum) <= 0 {
				t.Errorf("%v and %v are positive, their sum is not", u, w)
			}
		}
	}
}

// The exercise exr:ogh-lex-convex and the figure fig:ogh-convex: in the lexicographic order of Z^n, the subgroups
// {0}^k × Z^(n-k) are convex, and other subgroups such as Z × {0} and {0} × 2Z are not.
func TestLexConvex(t *testing.T) {
	tail := func(k int) func([]int64) bool {
		return func(u []int64) bool {
			for _, a := range u[:k] {
				if a != 0 {
					return false
				}
			}
			return true
		}
	}
	for n := 2; n <= 3; n++ {
		for k := 0; k <= n; k++ {
			if !IsConvexOnBox(n, 2, tail(k), LexSign) {
				t.Errorf("n = %d: {0}^%d × Z^%d is not convex", n, k, n-k)
			}
		}
	}
	firstAxis := func(u []int64) bool { return u[1] == 0 }
	evenSecond := func(u []int64) bool { return u[0] == 0 && u[1]%2 == 0 }
	if IsConvexOnBox(2, 2, firstAxis, LexSign) || IsConvexOnBox(2, 2, evenSecond, LexSign) {
		t.Errorf("Z × {0} or {0} × 2Z is convex")
	}
}
