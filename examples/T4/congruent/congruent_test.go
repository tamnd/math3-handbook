package congruent

import (
	"math/big"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T1/qres"
	"github.com/tamnd/math3-handbook/examples/T4/descent"
	"github.com/tamnd/math3-handbook/examples/T4/ecfp"
	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

func q(s string) *big.Rat {
	r, ok := new(big.Rat).SetString(s)
	if !ok {
		panic(s)
	}
	return r
}

func tri(a, b, c string) Triangle { return Triangle{q(a), q(b), q(c)} }

func same(s, t Triangle) bool {
	return s.A.Cmp(t.A) == 0 && s.B.Cmp(t.B) == 0 && s.C.Cmp(t.C) == 0
}

// The triangles of area 5, 6 and 7 of the chapter, and their points.
func TestFiveSixSeven(t *testing.T) {
	cases := []struct {
		n    int64
		t    Triangle
		x, y string
	}{
		{5, tri("3/2", "20/3", "41/6"), "25/4", "75/8"},
		{6, tri("3", "4", "5"), "12", "36"},
		{6, tri("-3", "-4", "5"), "-3", "9"},
		{7, tri("24/5", "35/12", "337/60"), "25", "120"},
	}
	for _, k := range cases {
		x, y, err := Point(k.n, k.t)
		if err != nil {
			t.Fatalf("n = %d: %v", k.n, err)
		}
		if x.Cmp(q(k.x)) != 0 || y.Cmp(q(k.y)) != 0 || !OnCurve(k.n, x, y) {
			t.Errorf("n = %d: point (%s, %s), want (%s, %s)", k.n, x.RatString(), y.RatString(), k.x, k.y)
		}
		back, err := ToTriangle(k.n, x, y)
		if err != nil || !same(back, k.t) {
			t.Errorf("n = %d: the triangle of the point is %v", k.n, back)
		}
	}
	if _, _, err := Point(6, tri("3", "4", "6")); err == nil {
		t.Error("(3, 4, 6) accepted")
	}
	if _, err := ToTriangle(6, q("6"), q("0")); err == nil {
		t.Error("a point of order 2 gave a triangle")
	}
}

// Search finds a point on E_5, E_6 and E_7 and the triangles of the chapter.
func TestSearch(t *testing.T) {
	want := map[int64]Triangle{
		5: tri("3/2", "20/3", "41/6"),
		6: tri("3", "4", "5"),
		7: tri("35/12", "24/5", "337/60"),
	}
	for n, w := range want {
		x, y, ok := Search(n, 10)
		if !ok || !OnCurve(n, x, y) || y.Sign() <= 0 {
			t.Fatalf("n = %d: no point found", n)
		}
		tr, err := ToTriangle(n, x, y)
		if err != nil || !tr.Valid(n) || !same(tr.Positive(), w) {
			t.Errorf("n = %d: triangle %v from (%s, %s)", n, tr, x.RatString(), y.RatString())
		}
	}
	for _, n := range []int64{1, 2, 3, 10, 11} {
		if _, _, ok := Search(n, 40); ok {
			t.Errorf("n = %d: a point was found on a curve of rank 0", n)
		}
	}
}

// The multiples of P = (-3, 9) on E_6 give new triangles of area 6.
func TestMultiples(t *testing.T) {
	E := ellcurve.NewQ(0, 0, 0, -36, 0)
	P := E.Point(q("-3"), q("9"))
	want := []Triangle{
		tri("3", "4", "5"),
		tri("7/10", "120/7", "1201/70"),
		tri("3404/1551", "4653/851", "7776485/1319901"),
	}
	for k, w := range want {
		Q, err := E.Mul(int64(k+1), P)
		if err != nil {
			t.Fatal(err)
		}
		tr, err := ToTriangle(6, Q.X, Q.Y)
		if err != nil || !tr.Valid(6) || !same(tr.Positive(), w) {
			t.Errorf("%dP: triangle %v", k+1, tr)
		}
	}
}

// The triangle of area 157 found by Zagier, and the point it gives.
func TestArea157(t *testing.T) {
	tr := tri("6803298487826435051217540/411340519227716149383203",
		"411340519227716149383203/21666555693714761309610",
		"224403517704336969924557513090674863160948472041/8912332268928859588025535178967163570016480830")
	if !tr.Valid(157) {
		t.Fatal("not a right triangle of area 157")
	}
	signed := Triangle{new(big.Rat).Neg(tr.B), new(big.Rat).Neg(tr.A), tr.C}
	x, y, err := Point(157, signed)
	if err != nil || !OnCurve(157, x, y) {
		t.Fatal(err)
	}
	if x.RatString() != "-166136231668185267540804/2825630694251145858025" {
		t.Errorf("x = %s", x.RatString())
	}
}

// Tunnell's counts at the values of the chapter.
func TestCounts(t *testing.T) {
	want := map[int64][2]int64{1: {2, 2}, 5: {0, 0}, 11: {12, 4}, 17: {16, 4}, 34: {8, 4}, 41: {32, 16}, 42: {8, 0}}
	for n, w := range want {
		if a, b := Counts(n); a != w[0] || b != w[1] {
			t.Errorf("n = %d: counts %d and %d, want %v", n, a, b, w)
		}
	}
}

// The squarefree n <= 50 that pass Tunnell's test are exactly the
// congruent ones, and the test fails for every n = 1, 2, 3 mod 8 except 34
// and 41.
func TestTunnellTable(t *testing.T) {
	var pass []int64
	for n := int64(1); n <= 50; n++ {
		if Squarefree(n) && Criterion(n) {
			pass = append(pass, n)
		}
	}
	want := []int64{5, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 34, 37, 38, 39, 41, 46, 47}
	if !slices.Equal(pass, want) {
		t.Fatalf("pass: %v", pass)
	}
	// A point on E_n for each of them. The point on E_47 is too high for
	// the search and is the one of Chapter 5.
	for _, n := range want {
		if n == 47 {
			if !OnCurve(47, q("16851025/261121"), q("47401321680/133432831")) {
				t.Error("the point of Chapter 5 is not on E_47")
			}
			continue
		}
		if _, _, ok := Search(n, 200); !ok {
			t.Errorf("n = %d: no point found", n)
		}
	}
}

// Tunnell's test against the 2-descent of Chapter 5: the Selmer rank s
// has the parity of the classes 5, 6, 7 mod 8, and s = 0 forces the test
// to fail.
func TestTunnellDescent(t *testing.T) {
	for n := int64(1); n <= 50; n++ {
		if !Squarefree(n) {
			continue
		}
		s := -2
		for k := len(descent.Congruent(n).Selmer()); k > 1; k /= 2 {
			s++
		}
		odd := n%8 == 5 || n%8 == 6 || n%8 == 7
		if (s%2 == 1) != odd {
			t.Errorf("n = %d: Selmer rank %d", n, s)
		}
		if s == 0 && Criterion(n) {
			t.Errorf("n = %d: rank 0 but the test passes", n)
		}
	}
}

// The count of prop:cnum-twist-count: #E_n(F_p) = p + 1 - (n/p) a_p(E_1).
func TestTwistCount(t *testing.T) {
	for _, p := range ecfp.Primes(80)[1:] {
		a := ecfp.Short(-1, 0).Trace(p)
		for n := int64(1); n <= 40; n++ {
			if n%p == 0 {
				continue
			}
			l := int64(qres.Legendre(uint64(n), uint64(p)))
			if got := ecfp.Short(-n*n, 0).Count(p); got != p+1-l*a {
				t.Errorf("n = %d, p = %d: %d points", n, p, got)
			}
		}
	}
	var at13 []int64
	for n := int64(1); n <= 12; n++ {
		at13 = append(at13, ecfp.Short(-n*n, 0).Count(13))
	}
	if !slices.Equal(at13, []int64{8, 20, 8, 8, 20, 20, 20, 20, 8, 8, 20, 8}) {
		t.Errorf("counts at p = 13: %v", at13)
	}
}

// The torsion of E_n by reduction: the gcd of #E_n(F_p) over the primes
// p = 3 mod 4 below 100 with p not dividing n is 4.
func TestTorsionByReduction(t *testing.T) {
	for n := int64(1); n <= 200; n++ {
		var g int64
		for _, p := range ecfp.Primes(100) {
			if p%4 != 3 || n%p == 0 {
				continue
			}
			c := ecfp.Short(-n*n, 0).Count(p)
			if c != p+1 {
				t.Fatalf("n = %d, p = %d: %d points", n, p, c)
			}
			g = gcd(g, c)
		}
		if g != 4 {
			t.Errorf("n = %d: gcd %d", n, g)
		}
	}
}
