package ramify

import (
	"math/big"
	"reflect"
	"testing"
)

func orders(t *testing.T, p int64, a []*big.Int) []int {
	t.Helper()
	g, err := Orders(p, a)
	if err != nil {
		t.Fatal(err)
	}
	return g
}

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

// The examples of the text.
func TestExamples(t *testing.T) {
	if c := Points(3, Poly(-3, 0, 0, 1)); !reflect.DeepEqual(c, []int{3, 3, 0}) {
		t.Errorf("x^3 - 3: points %v", c)
	}
	if c := Points(3, Poly(6, 12, 6, 1)); !reflect.DeepEqual(c, []int{1, 2, 0}) {
		t.Errorf("(x + 2)^3 - 2: points %v", c)
	}
	if c := Points(2, Poly(2, 4, 6, 4, 1)); !reflect.DeepEqual(c, []int{5, 2, 7, 0}) {
		t.Errorf("(x + 1)^4 + 1: points %v", c)
	}
	if s := Polygon([]int{5, 2, 7, 0}); !reflect.DeepEqual(s, []Side{{3, 1, 1}, {2, 2, 2}}) {
		t.Errorf("(x + 1)^4 + 1: sides %v", s)
	}
	if _, err := Orders(3, Poly(-3, 0, 0, 1)); err == nil {
		t.Error("x^3 - 3 must not give a Galois extension of Q_3")
	}
	g := orders(t, 2, Poly(2, 4, 6, 4, 1))
	if !reflect.DeepEqual(g, []int{4, 4, 2, 2, 1}) {
		t.Errorf("Q_2(zeta_8): orders %v", g)
	}
	if b := Breaks(g); !reflect.DeepEqual(b, []int{1, 3}) {
		t.Errorf("Q_2(zeta_8): breaks %v", b)
	}
	for i, w := range []*big.Rat{rat(0, 1), rat(1, 1), rat(3, 2), rat(2, 1), rat(9, 4)} {
		if v := Phi(g, rat(int64(i), 1)); v.Cmp(w) != 0 {
			t.Errorf("phi(%d) = %v, want %v", i, v, w)
		}
	}
	// The splitting fields of x^3 - 3 and x^3 - 2 over Q_3, and the quaternion group.
	for _, c := range []struct {
		g []int
		u int64
		w *big.Rat
	}{{[]int{6, 3, 3, 3, 1}, 3, rat(3, 2)}, {[]int{6, 3, 1}, 1, rat(1, 2)}, {[]int{8, 8, 2, 2, 1}, 3, rat(3, 2)}} {
		if v := Phi(c.g, rat(c.u, 1)); v.Cmp(c.w) != 0 {
			t.Errorf("%v: phi(%d) = %v, want %v", c.g, c.u, v, c.w)
		}
	}
}

// For Q_p(zeta_q) with q = p^n <= 128 the formula is i_G(sigma_a) = p^m, where
// p^m is the exact power of p that divides a - 1.
func TestCyclotomic(t *testing.T) {
	for _, p := range []int64{2, 3, 5, 7, 11} {
		q := int64(1)
		for n := int64(1); q*p <= 128; n++ {
			q *= p
			if q == 2 {
				continue
			}
			var want []int
			for u := int64(0); ; u++ {
				order := 0
				for a := int64(1); a < q; a++ {
					if a%p != 0 && (a == 1 || i(a, p) >= u+1) {
						order++
					}
				}
				want = append(want, order)
				if order == 1 {
					break
				}
			}
			g := orders(t, p, Cyclotomic(p, n))
			if !reflect.DeepEqual(g, want) {
				t.Errorf("q = %d: orders %v, want %v", q, g, want)
			}
			pm := int64(1)
			for m := int64(1); m <= n; m++ {
				pm *= p
				if v := Phi(g, rat(pm-1, 1)); v.Cmp(rat(m, 1)) != 0 {
					t.Errorf("q = %d: phi(%d) = %v, want %d", q, pm-1, v, m)
				}
			}
		}
	}
}

// i returns p^m for the largest m such that p^m divides a - 1.
func i(a, p int64) int64 {
	pm := int64(1)
	for b := a - 1; b%p == 0; b /= p {
		pm *= p
	}
	return pm
}

// Psi is the inverse of Phi, and it has whole values at whole numbers.
func TestPsi(t *testing.T) {
	for _, g := range [][]int{{4, 4, 2, 2, 1}, {6, 3, 3, 3, 1}, {8, 8, 2, 2, 1}, {5, 1}, {1}, {16, 16, 8, 8, 4, 4, 4, 4, 1}} {
		for a := int64(-4); a <= 80; a++ {
			u := rat(a, 4)
			if w := Psi(g, Phi(g, u)); w.Cmp(u) != 0 {
				t.Errorf("%v: psi(phi(%v)) = %v", g, u, w)
			}
			if a >= 0 && a <= 20 && !Psi(g, rat(a, 1)).IsInt() {
				t.Errorf("%v: psi(%d) is not whole", g, a)
			}
		}
	}
}

// The tower Q_p, M = Q_p(zeta_(p^m)), L = Q_p(zeta_(p^n)): the function of L/K is
// the composite of the functions of L/M and of M/K.
func TestTower(t *testing.T) {
	for _, c := range []struct{ p, m, n int64 }{{2, 2, 3}, {2, 2, 5}, {2, 3, 6}, {3, 1, 2}, {3, 2, 4}, {5, 1, 3}, {7, 1, 2}} {
		pm, pn := int64(1), int64(1)
		for k := int64(0); k < c.n; k++ {
			if k < c.m {
				pm *= c.p
			}
			pn *= c.p
		}
		var h []int // the groups of L/M: a = 1 modulo p^m
		for u := int64(0); ; u++ {
			order := 0
			for a := int64(1); a < pn; a += pm {
				if a == 1 || i(a, c.p) >= u+1 {
					order++
				}
			}
			h = append(h, order)
			if order == 1 {
				break
			}
		}
		gm, gn := orders(t, c.p, Cyclotomic(c.p, c.m)), orders(t, c.p, Cyclotomic(c.p, c.n))
		for a := int64(0); a <= 2*pn; a++ {
			u := rat(a, 2)
			if x, y := Phi(gn, u), Phi(gm, Phi(h, u)); x.Cmp(y) != 0 {
				t.Errorf("%v: phi(%v) = %v and %v", c, u, x, y)
			}
		}
	}
}

// The breaks of the ramified quadratic extensions of Q_2 and Q_3, and of the
// cubic Galois extensions of Q_3.
func TestSmallDegrees(t *testing.T) {
	for _, c := range []struct {
		p    int64
		a    []*big.Int
		want int
	}{
		{2, Poly(-2, 2, 1), 1}, {2, Poly(-6, 2, 1), 1}, // (x + 1)^2 - 3 and - 7
		{2, Poly(-2, 0, 1), 2}, {2, Poly(-6, 0, 1), 2}, {2, Poly(-10, 0, 1), 2}, {2, Poly(-14, 0, 1), 2},
		{3, Poly(-3, 0, 1), 0}, {3, Poly(-6, 0, 1), 0},
	} {
		if b := Breaks(orders(t, c.p, c.a)); len(b) != 1 || b[0] != c.want {
			t.Errorf("p = %d, %v: breaks %v, want %d", c.p, c.a, b, c.want)
		}
	}
	// All Eisenstein cubics modulo 27: Galois means a square discriminant in Q_3.
	seen := 0
	for a := int64(0); a < 27; a += 3 {
		for b := int64(0); b < 27; b += 3 {
			for c := int64(3); c < 27; c += 3 {
				if c%9 == 0 {
					continue
				}
				d := big.NewInt(a*a*b*b - 4*b*b*b - 4*a*a*a*c - 27*c*c + 18*a*b*c)
				v := val(d, 3)
				if v == inf || v%2 == 1 {
					continue
				}
				for k := 0; k < v; k++ {
					d.Quo(d, big.NewInt(3))
				}
				if d.Mod(d, big.NewInt(3)).Int64() != 1 {
					continue
				}
				seen++
				if br := Breaks(orders(t, 3, Poly(c, b, a, 1))); len(br) != 1 || br[0] != 1 {
					t.Errorf("x^3 + %d x^2 + %d x + %d: breaks %v", a, b, c, br)
				}
			}
		}
	}
	if seen == 0 {
		t.Error("no cyclic cubic found")
	}
	t.Logf("%d cyclic cubics", seen)
}

// The norm groups of the seven quadratic extensions of Q_2.
func TestNorms(t *testing.T) {
	want := map[int][]int{
		3: {1, 5, 6, 14}, 5: {1, 3, 5, 7}, 7: {1, 2, 5, 10}, 2: {1, 2, 7, 14},
		6: {1, 3, 10, 14}, 10: {1, 6, 7, 10}, 14: {1, 2, 3, 6},
	}
	for d, w := range want {
		set := map[int]bool{}
		for _, c := range w {
			set[c] = true
		}
		if got := NormClasses(d, 10); !reflect.DeepEqual(got, set) {
			t.Errorf("d = %d: classes %v, want %v", d, got, w)
		}
	}
}
