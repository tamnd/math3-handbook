package torsion

import (
	"math/big"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// The torsion of y^2 = x^3 + 1 is cyclic of order 6.
func TestTorsionX3Plus1(t *testing.T) {
	got := NagellLutz(0, 1)
	want := []Point{{-1, 0, 2}, {0, -1, 3}, {0, 1, 3}, {2, -3, 6}, {2, 3, 6}}
	if !slices.Equal(got, want) {
		t.Fatalf("torsion of y^2 = x^3 + 1: got %v, want %v", got, want)
	}
}

// Examples of the chapter and its exercises.
func TestTorsionExamples(t *testing.T) {
	cases := []struct {
		a, b int64
		n    int
	}{
		{0, -2, 1}, {0, 17, 1}, {0, 4, 3}, {0, 8, 2}, {-4, 0, 4},
		{-1, 0, 4}, {4, 0, 4}, {0, 64, 6}, {-16, 16, 1}, {0, -432, 3},
	}
	for _, c := range cases {
		if got := Torsion(c.a, c.b); got != c.n {
			t.Errorf("y^2 = x^3 + %dx + %d: torsion of order %d, want %d", c.a, c.b, got, c.n)
		}
	}
	// y^2 = x^3 + 4x: the point (2, 4) has order 4 and (0, 0) order 2.
	want := []Point{{0, 0, 2}, {2, -4, 4}, {2, 4, 4}}
	if got := NagellLutz(4, 0); !slices.Equal(got, want) {
		t.Errorf("y^2 = x^3 + 4x: got %v, want %v", got, want)
	}
}

// psi_3 = 3x^4 + 6ax^2 + 12bx - a^2, and psi_4 / y has degree 6 and leading
// coefficient 4.
func TestPsiThree(t *testing.T) {
	for _, ab := range [][2]int64{{0, 1}, {-1, 0}, {-2, 5}, {7, -3}} {
		a, b := ab[0], ab[1]
		q := Psi(a, b, 9)
		if want := P(-a*a, 12*b, 6*a, 0, 3); !q[3].Equal(want) {
			t.Errorf("psi_3 for a=%d, b=%d: got %v", a, b, q[3])
		}
		for n := 1; n <= 9; n++ {
			d := (n*n - 1) / 2
			if n%2 == 0 {
				d = (n*n - 4) / 2
			}
			if q[n].Degree() != d || q[n].Lead().Int64() != int64(n) {
				t.Errorf("a=%d, b=%d: q_%d has degree %d and leading coefficient %v", a, b, n, q[n].Degree(), q[n].Lead())
			}
		}
	}
	// On y^2 = x^3 + 1, psi_3 = 3x(x^3 + 4).
	if q := Psi(0, 1, 3)[3]; !q.Equal(P(0, 12, 0, 0, 3)) {
		t.Errorf("psi_3 of y^2 = x^3 + 1: got %v", q)
	}
}

// x(nP) = phi_n(x)/psi_n(x)^2 for n <= 8, against the group law of ellcurve.
func TestPhiAgainstMultiples(t *testing.T) {
	cases := []struct{ a, b, x, y int64 }{
		{0, -2, 3, 5}, {0, 17, -2, 3}, {-2, 5, 1, 2}, {-7, 10, 1, 2}, {1, 1, 0, 1},
	}
	for _, c := range cases {
		E := ellcurve.NewQ(0, 0, 0, c.a, c.b)
		P0 := E.PointInt(c.x, c.y)
		x := big.NewRat(c.x, 1)
		for n := 1; n <= 8; n++ {
			R, err := E.Mul(int64(n), P0)
			if err != nil || R.Inf {
				t.Fatalf("%dP on y^2 = x^3 + %dx + %d: %v", n, c.a, c.b, err)
			}
			num, den := Phi(c.a, c.b, n).Eval(x), PsiSquare(c.a, c.b, n).Eval(x)
			if got := new(big.Rat).Quo(num, den); got.Cmp(R.X) != 0 {
				t.Errorf("x(%dP) on y^2 = x^3 + %dx + %d: phi/psi^2 = %s, group law %s",
					n, c.a, c.b, got.RatString(), R.X.RatString())
			}
		}
	}
	// On y^2 = x^3 + 1 the point (2, 3) has order 6: psi_6 vanishes there,
	// and psi_2, psi_3 do not.
	q := Psi(0, 1, 6)
	two := big.NewRat(2, 1)
	if q[6].Eval(two).Sign() != 0 || q[3].Eval(two).Sign() == 0 || q[2].Eval(two).Sign() == 0 {
		t.Error("psi_n at x = 2 on y^2 = x^3 + 1")
	}
}

// #E(F_5) = 6 and #E(F_7) = 12 for y^2 = x^3 + 1, and the reduction bounds
// of the chapter.
func TestReduction(t *testing.T) {
	if Count(0, 1, 5) != 6 || Count(0, 1, 7) != 12 {
		t.Fatalf("y^2 = x^3 + 1: %d points mod 5, %d mod 7", Count(0, 1, 5), Count(0, 1, 7))
	}
	cases := []struct {
		a, b int64
		g    int
	}{
		{0, 1, 6}, {0, 4, 3}, {-16, 16, 1}, {0, -2, 1}, {0, 17, 1}, {-4, 0, 4}, {4, 0, 4}, {0, 8, 2},
	}
	for _, c := range cases {
		ps, ns, g := ReductionBound(c.a, c.b, 50)
		if g != c.g {
			t.Errorf("y^2 = x^3 + %dx + %d: gcd %d over %v with counts %v, want %d", c.a, c.b, g, ps, ns, c.g)
		}
	}
	// y^2 + y = x^3 - x has short form y^2 = x^3 - 16x + 16: 7 points mod 3,
	// 8 mod 5 and 9 mod 7.
	for p, n := range map[int64]int{3: 7, 5: 8, 7: 9} {
		if got := Count(-16, 16, p); got != n {
			t.Errorf("y^2 = x^3 - 16x + 16 mod %d: %d points, want %d", p, got, n)
		}
	}
}

// The torsion of y^2 = x^3 + k for 1 <= |k| <= 100: order 6 for k = 1, 64,
// order 3 for the other squares, order 2 for the other cubes, and order 1
// for the 184 remaining k. A point of order 3 exists exactly for the squares.
func TestMordellTable(t *testing.T) {
	byOrder := map[int][]int64{}
	var three []int64
	for k := int64(-100); k <= 100; k++ {
		if k == 0 {
			continue
		}
		pts := NagellLutz(0, k)
		n := len(pts) + 1
		byOrder[n] = append(byOrder[n], k)
		for _, P := range pts {
			if P.Order == 3 {
				three = append(three, k)
				break
			}
		}
	}
	want := map[int][]int64{
		6: {1, 64},
		3: {4, 9, 16, 25, 36, 49, 81, 100},
		2: {-64, -27, -8, -1, 8, 27},
	}
	for n, ks := range want {
		if !slices.Equal(byOrder[n], ks) {
			t.Errorf("order %d: got %v, want %v", n, byOrder[n], ks)
		}
	}
	if len(byOrder[1]) != 184 || len(byOrder) != 4 {
		t.Errorf("%d curves with trivial torsion, orders %v", len(byOrder[1]), byOrder)
	}
	if !slices.Equal(three, []int64{1, 4, 9, 16, 25, 36, 49, 64, 81, 100}) {
		t.Errorf("points of order 3 for k = %v", three)
	}
}

// The curves of the table of Mazur's groups in Tate normal form: the point
// (0, 0) has the stated order, and the gcd of #E(F_p) over the odd primes of
// good reduction below 30, and again over those between 30 and 60, equals the
// order of the torsion subgroup.
func TestTateNormalForms(t *testing.T) {
	cases := []struct {
		a1, a2, a3  int64
		order, tors int
	}{
		{1, -2, -2, 4, 4},
		{-1, -2, -2, 5, 5},
		{-1, -6, -6, 6, 6},
		{-1, -4, -4, 7, 7},
		{-1, -12, -24, 8, 8},
		{-3, -12, -12, 9, 9},
		{-5, -24, -24, 10, 10},
		{43, -210, -210, 12, 12},
		{1, -3, -3, 4, 8},
		{5, -3, -6, 6, 12},
		{-7, -90, -270, 8, 16},
	}
	for _, c := range cases {
		E := ellcurve.NewQ(c.a1, c.a2, c.a3, 0, 0)
		if !E.IsElliptic() {
			t.Fatalf("[%d, %d, %d, 0, 0] is singular", c.a1, c.a2, c.a3)
		}
		n, err := E.Order(E.PointInt(0, 0), 20)
		if err != nil || n != c.order {
			t.Errorf("[%d, %d, %d, 0, 0]: (0, 0) has order %d, want %d", c.a1, c.a2, c.a3, n, c.order)
		}
		D := E.Discriminant().Num()
		var g [2]int
		for p := int64(3); p < 60; p += 2 {
			if !big.NewInt(p).ProbablyPrime(0) || new(big.Int).Rem(D, big.NewInt(p)).Sign() == 0 {
				continue
			}
			pts, _ := ellcurve.NewFp(p, c.a1, c.a2, c.a3, 0, 0).Points()
			h := p / 30
			g[h] = gcd(g[h], len(pts))
		}
		if g[0] != c.tors || g[1] != c.tors {
			t.Errorf("[%d, %d, %d, 0, 0]: gcds %v, want %d", c.a1, c.a2, c.a3, g, c.tors)
		}
	}
}
