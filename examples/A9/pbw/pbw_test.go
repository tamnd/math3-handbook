package pbw

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
	"github.com/tamnd/math3-handbook/examples/A9/killing"
)

const f, h, e = 0, 1, 2

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func equal(u, v Element) bool { return len(Sum(u, v, rat(-1, 1))) == 0 }

func power(x byte, k int) Element {
	w := make([]byte, k)
	for i := range w {
		w[i] = x
	}
	return Word(w...)
}

func commutator(u, v Element) Element {
	return Rewrite(Sum(Product(u, v), Product(v, u), rat(-1, 1)), SL2())
}

func TestRules(t *testing.T) {
	c := SL2()
	for _, tc := range []struct {
		word, want Element
	}{
		{Word(h, f), Element{"\x00\x01": rat(1, 1), "\x00": rat(-2, 1)}},
		{Word(e, f), Element{"\x00\x02": rat(1, 1), "\x01": rat(1, 1)}},
		{Word(e, h), Element{"\x01\x02": rat(1, 1), "\x02": rat(-2, 1)}},
		{Word(e, f, f), Element{"\x00\x00\x02": rat(1, 1), "\x00\x01": rat(2, 1), "\x00": rat(-2, 1)}},
		{Word(e, e, f), Element{"\x00\x02\x02": rat(1, 1), "\x01\x02": rat(2, 1), "\x02": rat(-2, 1)}},
	} {
		if got := Rewrite(tc.word, c); !equal(got, tc.want) {
			t.Errorf("got %v, want %v", got, tc.want)
		}
	}
}

// [e, f^k] = k f^(k-1) (h - k + 1).
func TestCommutationRule(t *testing.T) {
	for k := 1; k <= 7; k++ {
		n := int64(k)
		want := Product(power(f, k-1), Element{"\x01": rat(n, 1)})
		want = Sum(want, power(f, k-1), rat(n*(1-n), 1))
		if got := commutator(Word(e), power(f, k)); !equal(got, want) {
			t.Errorf("k = %d: got %v, want %v", k, got, want)
		}
	}
}

// c = ef + fe + h^2/2 commutes with e, h and f.
func TestCenter(t *testing.T) {
	c := Element{"\x02\x00": rat(1, 1), "\x00\x02": rat(1, 1), "\x01\x01": rat(1, 2)}
	for x := byte(0); x < 3; x++ {
		if got := commutator(c, Word(x)); len(got) != 0 {
			t.Errorf("[c, x_%d] = %v", x, got)
		}
	}
	want := Element{"\x00\x02": rat(2, 1), "\x01": rat(1, 1), "\x01\x01": rat(1, 2)}
	if got := Rewrite(Sum(c, nil, rat(1, 1)), SL2()); !equal(got, want) {
		t.Errorf("c = %v", got)
	}
}

// Modulo p the elements e^p, f^p and h^p - h commute with e, h and f.
func TestCharP(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7} {
		for _, z := range []Element{power(e, p), power(f, p), Sum(power(h, p), Word(h), rat(-1, 1))} {
			for x := byte(0); x < 3; x++ {
				for w, a := range commutator(z, Word(x)) {
					if !a.IsInt() || new(big.Int).Mod(a.Num(), big.NewInt(int64(p))).Sign() != 0 {
						t.Errorf("p = %d: the word %q has the coefficient %v", p, w, a)
					}
				}
			}
		}
	}
}

// Rewriting in sl_3 does not depend on the way: first a part of a word, then the rest.
func TestAssociative(t *testing.T) {
	c := killing.StructureConstants(algebras.SL(3))
	for x := byte(0); x < 8; x++ {
		for y := byte(0); y < 8; y++ {
			for z := byte(0); z < 8; z++ {
				left := Rewrite(Product(Rewrite(Word(x, y), c), Word(z)), c)
				right := Rewrite(Product(Word(x), Rewrite(Word(y, z), c)), c)
				if !equal(left, right) {
					t.Fatalf("the word x_%d x_%d x_%d has two normal forms", x, y, z)
				}
			}
		}
	}
}

func check(t *testing.T, name string, got []*big.Int, want ...int64) {
	t.Helper()
	if len(got) != len(want) {
		t.Fatalf("%s: %v", name, got)
	}
	for i, w := range want {
		if got[i].Int64() != w {
			t.Errorf("%s: got %v, want %v", name, got, want)
			return
		}
	}
}

func TestCount(t *testing.T) {
	check(t, "sl_2", Count(3, 5), 1, 4, 10, 20, 35, 56)
	check(t, "sl_3", Count(8, 4), 1, 9, 45, 165, 495)
	for k, n := range Count(8, 20) {
		if n.Cmp(new(big.Int).Binomial(int64(k+8), 8)) != 0 {
			t.Errorf("k = %d: %v", k, n)
		}
	}
}

func TestFreeDims(t *testing.T) {
	check(t, "two letters", FreeDims(2, 6)[1:], 2, 1, 2, 3, 6, 9)
	check(t, "three letters", FreeDims(3, 5)[1:], 3, 3, 8, 18, 48)
	// Expand the product of (1 - t^d)^(-l_d) and compare with 1/(1 - 2t).
	const top = 12
	l := FreeDims(2, top)
	s := make([]*big.Int, top+1)
	for i := range s {
		s[i] = new(big.Int)
	}
	s[0].SetInt64(1)
	for d := 1; d <= top; d++ {
		for range l[d].Int64() {
			for k := d; k <= top; k++ {
				s[k].Add(s[k], s[k-d])
			}
		}
	}
	for k := range s {
		if s[k].Int64() != 1<<k {
			t.Errorf("the coefficient of t^%d is %v", k, s[k])
		}
	}
}
