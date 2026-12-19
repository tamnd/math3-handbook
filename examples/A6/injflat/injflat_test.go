package injflat

import (
	"math/rand"
	"testing"
)

func fracs(ys []Frac, want ...int64) bool {
	if 2*len(ys) != len(want) {
		return false
	}
	for i, y := range ys {
		if y.Num != want[2*i] || y.Den != want[2*i+1] {
			return false
		}
	}
	return true
}

func ints(a []int64, b ...int64) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

// The examples of Section 7.3 and of the exercises.
func TestDivide(t *testing.T) {
	cases := []struct {
		p, a, k, n int64
		want       []int64
	}{
		{2, 1, 1, 4, []int64{1, 8, 3, 8, 5, 8, 7, 8}},
		{2, 1, 2, 6, []int64{3, 8, 7, 8}},
		{3, 1, 1, 10, []int64{1, 3}},
		{3, 1, 1, 3, []int64{1, 9, 4, 9, 7, 9}},
		{2, 1, 3, 12, []int64{3, 32, 11, 32, 19, 32, 27, 32}},
		{3, 1, 2, 12, []int64{7, 27, 16, 27, 25, 27}},
	}
	for _, c := range cases {
		if ys := Divide(c.p, c.a, c.k, c.n); !fracs(ys, c.want...) {
			t.Errorf("Divide(%d, %d, %d, %d) = %v", c.p, c.a, c.k, c.n, ys)
		}
	}
}

// Each answer of Divide solves the equation, and there are p^j of them.
func TestDivideRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for _, p := range []int64{2, 3, 5, 7} {
		for range 200 {
			k := rng.Int63n(4)
			pk := power(p, k)
			a := rng.Int63n(pk)
			n := 1 + rng.Int63n(60)
			ys := Divide(p, a, k, n)
			j := int64(0)
			for m := n; m%p == 0; m /= p {
				j++
			}
			if int64(len(ys)) != power(p, j) {
				t.Fatalf("Divide(%d, %d, %d, %d) has %d answers", p, a, k, n, len(ys))
			}
			x := NewFrac(a, pk)
			for _, y := range ys {
				if NewFrac(n*y.Num, y.Den) != x {
					t.Fatalf("%d * %v is not %v", n, y, x)
				}
				d := y.Den
				for d%p == 0 {
					d /= p
				}
				if d != 1 {
					t.Fatalf("%v is not in Z(%d^inf)", y, p)
				}
			}
		}
	}
}

// The examples of Section 7.5 and of the exercises: the orders of the
// localizations multiply to the order of the group.
func TestLocalize(t *testing.T) {
	d := []int64{6, 60}
	if !ints(Localize(d, 2), 2, 4) || !ints(Localize(d, 3), 3, 3) ||
		!ints(Localize(d, 5), 5) || Localize(d, 7) != nil {
		t.Errorf("Z/6 + Z/60: %v %v %v", Localize(d, 2), Localize(d, 3), Localize(d, 5))
	}
	if !ints(Localize([]int64{12}, 2), 4) || !ints(Localize([]int64{12}, 3), 3) {
		t.Errorf("Z/12")
	}
	if !ints(Localize([]int64{360}, 2), 8) || !ints(Localize([]int64{360}, 3), 9) ||
		!ints(Localize([]int64{360}, 5), 5) {
		t.Errorf("Z/360")
	}
	a := []int64{12, 360, 2520}
	if !ints(Localize(a, 2), 4, 8, 8) || !ints(Localize(a, 3), 3, 9, 9) ||
		!ints(Localize(a, 5), 5, 5) || !ints(Localize(a, 7), 7) {
		t.Errorf("Z/12 + Z/360 + Z/2520")
	}
	for _, g := range [][]int64{{6, 60}, {360}, {12, 360, 2520}, {2, 36}, {18}} {
		n := int64(1)
		for _, p := range Primes(g) {
			n *= Order(Localize(g, p))
		}
		if n != Order(g) {
			t.Errorf("%v: product %d, order %d", g, n, Order(g))
		}
	}
	if Order([]int64{12, 360, 2520}) != 10886400 {
		t.Errorf("order of Z/12 + Z/360 + Z/2520")
	}
}
