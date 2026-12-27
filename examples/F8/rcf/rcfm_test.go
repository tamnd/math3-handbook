package rcf

import (
	"math/big"
	"slices"
	"testing"
)

func q(a, b int64) *big.Rat { return big.NewRat(a, b) }

func TestDivMod(t *testing.T) {
	p := P(1, -3, 0, 1)
	d := P(-3, 0, 3)
	s, r := p.DivMod(d)
	if got := s.Mul(d).Add(r); got.String() != p.String() {
		t.Fatalf("s d + r = %v, want %v", got, p)
	}
	if r.String() != "-2x + 1" {
		t.Errorf("remainder %v, want -2x + 1", r)
	}
}

// The chain of Section 6.1 and its sign changes at -2, 0, 1, 2.
func TestChain(t *testing.T) {
	c := SturmChain(P(1, -3, 0, 1))
	var got []string
	for _, p := range c {
		got = append(got, p.String())
	}
	want := []string{"x^3 - 3x + 1", "3x^2 - 3", "2x - 1", "9/4"}
	if !slices.Equal(got, want) {
		t.Fatalf("chain %v, want %v", got, want)
	}
	for i, a := range []int64{-2, 0, 1, 2} {
		if v := V(c, q(a, 1)); v != 3-i {
			t.Errorf("V(%d) = %d, want %d", a, v, 3-i)
		}
	}
}

func TestThreeRoots(t *testing.T) {
	p := P(1, -3, 0, 1)
	if n := CountAllRoots(p); n != 3 {
		t.Fatalf("%d roots, want 3", n)
	}
	if n := CountRoots(p, q(-2, 1), q(0, 1)); n != 1 {
		t.Errorf("%d roots in (-2, 0), want 1", n)
	}
	iv := Isolate(p)
	if len(iv) != 3 {
		t.Fatalf("%d intervals, want 3", len(iv))
	}
	for i, I := range iv {
		if p.SignAt(I.Lo)*p.SignAt(I.Hi) >= 0 {
			t.Errorf("no sign change on (%v, %v)", I.Lo, I.Hi)
		}
		if i > 0 && iv[i-1].Hi.Cmp(I.Lo) > 0 {
			t.Errorf("intervals %d and %d overlap", i-1, i)
		}
	}
	n := 0
	for _, c := range SignTable([]Poly{p}) {
		if c.Point {
			n++
		}
	}
	if n != 3 {
		t.Errorf("%d points in the table, want 3", n)
	}
}

// The table of x, x - 1 and x^2 - x in Section 6.9.
func TestTable(t *testing.T) {
	got := SignTable([]Poly{P(0, 1), P(-1, 1), P(0, -1, 1)})
	want := []Cell{
		{false, []int{-1, -1, 1}},
		{true, []int{0, -1, 0}},
		{false, []int{1, -1, -1}},
		{true, []int{1, 0, 0}},
		{false, []int{1, 1, 1}},
	}
	if !slices.EqualFunc(got, want, func(a, b Cell) bool {
		return a.Point == b.Point && slices.Equal(a.Signs, b.Signs)
	}) {
		t.Fatalf("table %v, want %v", got, want)
	}
}

// x^2 + bx + c has 2, 1 or 0 roots as b^2 - 4c is > 0, = 0 or < 0.
func TestDiscriminant(t *testing.T) {
	for b := int64(-6); b <= 6; b++ {
		for c := int64(-6); c <= 6; c++ {
			p := P(c, b, 1)
			want := 0
			switch d := b*b - 4*c; {
			case d > 0:
				want = 2
			case d == 0:
				want = 1
			}
			if n := CountAllRoots(p); n != want {
				t.Errorf("%v: Sturm gives %d roots, want %d", p, n, want)
			}
			if n := len(Isolate(p)); n != want {
				t.Errorf("%v: %d intervals, want %d", p, n, want)
			}
			if !Exists([]Poly{p}, func(s []int) bool { return s[0] == 0 }) != (want == 0) {
				t.Errorf("%v: the table and Sturm disagree", p)
			}
		}
	}
}

// x^4 + ax + b >= 0 for all x if and only if b >= 0 and 256 b^3 >= 27 a^4.
func TestQuartic(t *testing.T) {
	for i := int64(-12); i <= 12; i++ {
		for j := int64(-4); j <= 12; j++ {
			a, b := q(i, 2), q(j, 2)
			p := FromRats(b, a, q(0, 1), q(0, 1), q(1, 1))
			all := ForAll([]Poly{p}, func(s []int) bool { return s[0] >= 0 })
			a4 := new(big.Rat).Mul(a, a)
			a4.Mul(a4, a4)
			a4.Mul(a4, q(27, 1))
			b3 := new(big.Rat).Mul(b, b)
			b3.Mul(b3, b)
			b3.Mul(b3, q(256, 1))
			want := b.Sign() >= 0 && b3.Cmp(a4) >= 0
			if all != want {
				t.Errorf("a = %v, b = %v: table %v, condition %v", a, b, all, want)
			}
		}
	}
}

// x^2 + ux + v has two different roots in (0, 1) if and only if
// u^2 > 4v, v > 0, 1 + u + v > 0 and -2 < u < 0.
func TestTwoRootsInUnitInterval(t *testing.T) {
	for i := int64(-14); i <= 4; i++ {
		for j := int64(-8); j <= 12; j++ {
			u, v := q(i, 4), q(j, 8)
			f := FromRats(v, u, q(1, 1))
			n := 0
			for _, c := range SignTable([]Poly{P(0, 1), P(-1, 1), f}) {
				if c.Point && c.Signs[0] > 0 && c.Signs[1] < 0 && c.Signs[2] == 0 {
					n++
				}
			}
			d := new(big.Rat).Mul(u, u)
			d.Sub(d, new(big.Rat).Mul(v, q(4, 1)))
			s := new(big.Rat).Add(u, v)
			s.Add(s, q(1, 1))
			want := d.Sign() > 0 && v.Sign() > 0 && s.Sign() > 0 &&
				u.Cmp(q(-2, 1)) > 0 && u.Sign() < 0
			if (n == 2) != want {
				t.Errorf("u = %v, v = %v: %d roots in (0, 1), condition %v", u, v, n, want)
			}
		}
	}
}

// x^5 - ax + 1 has three real roots for a = 2, ..., 10 and one root for
// the other integers a with |a| <= 10.
func TestQuintic(t *testing.T) {
	// region quintic
	for a := int64(-10); a <= 10; a++ {
		want := 1
		if a >= 2 {
			want = 3
		}
		if n := CountAllRoots(P(1, -a, 0, 0, 0, 1)); n != want {
			t.Errorf("a = %d: %d roots, want %d", a, n, want)
		}
	}
	// endregion
}
