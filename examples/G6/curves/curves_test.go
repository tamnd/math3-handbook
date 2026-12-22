package curves

import (
	"math/big"
	"reflect"
	"testing"
)

// series returns a series with n + 1 coefficients, those of c by index.
func series(pole, n int, c map[int]*big.Rat) Series {
	s := Series{pole, make([]*big.Rat, n+1)}
	for k := range s.C {
		s.C[k] = new(big.Rat)
		if v, ok := c[k]; ok {
			s.C[k].Set(v)
		}
	}
	return s
}

func mul(k int64, r *big.Rat) *big.Rat { return new(big.Rat).Mul(big.NewRat(k, 1), r) }

// weierstrass returns the series of p and p' up to the constant terms that the
// seven monomials need, from the Eisenstein numbers G4 and G6.
func weierstrass(g4, g6 *big.Rat) (p, q Series) {
	p = series(2, 6, map[int]*big.Rat{0: big.NewRat(1, 1), 4: mul(3, g4), 6: mul(5, g6)})
	q = series(3, 6, map[int]*big.Rat{0: big.NewRat(-2, 1), 4: mul(6, g4), 6: mul(20, g6)})
	return p, q
}

func check(t *testing.T, ms []Monomial, v []*big.Rat, want map[Monomial]*big.Rat) {
	t.Helper()
	for i, m := range ms {
		w, ok := want[m]
		if !ok {
			w = new(big.Rat)
		}
		if v[i].Cmp(w) != 0 {
			t.Errorf("coefficient of f^%d g^%d is %v, want %v", m.I, m.J, v[i], w)
		}
	}
}

func TestWeierstrass(t *testing.T) {
	for _, g := range [][2]*big.Rat{
		{big.NewRat(1, 15), new(big.Rat)},       // g2 = 4, g3 = 0
		{big.NewRat(1, 15), big.NewRat(-1, 35)}, // g2 = 4, g3 = -4
		{big.NewRat(2, 7), big.NewRat(5, 3)},
	} {
		p, q := weierstrass(g[0], g[1])
		ms, rel, err := Relations(p, q, 6)
		if err != nil {
			t.Fatal(err)
		}
		if want := []Monomial{{0, 0}, {1, 0}, {0, 1}, {2, 0}, {1, 1}, {3, 0}, {0, 2}}; !reflect.DeepEqual(ms, want) {
			t.Fatalf("monomials %v", ms)
		}
		if len(rel) != 1 {
			t.Fatalf("%d relations", len(rel))
		}
		check(t, ms, rel[0], map[Monomial]*big.Rat{
			{0, 2}: big.NewRat(1, 1), {3, 0}: big.NewRat(-4, 1),
			{1, 0}: mul(60, g[0]), {0, 0}: mul(140, g[1]),
		})
		if _, rel, _ = Relations(p, q, 5); len(rel) != 0 {
			t.Errorf("a relation of pole order 5: %v", rel)
		}
	}
}

// The second derivative q = z^-4 (6 + 6 G4 z^4 + ...) of p has q = 6 p^2 - 30 G4.
func TestSecondDerivative(t *testing.T) {
	p := series(2, 4, map[int]*big.Rat{0: big.NewRat(1, 1), 4: big.NewRat(3, 15)})
	q := series(4, 4, map[int]*big.Rat{0: big.NewRat(6, 1), 4: big.NewRat(6, 15)})
	ms, rel, err := Relations(p, q, 4)
	if err != nil || len(ms) != 4 || len(rel) != 1 {
		t.Fatalf("monomials %v, relations %v, %v", ms, rel, err)
	}
	check(t, ms, rel[0], map[Monomial]*big.Rat{
		{0, 1}: big.NewRat(1, 1), {2, 0}: big.NewRat(-6, 1), {0, 0}: big.NewRat(2, 1),
	})
}

// The bound 12 gives the relation of TestGenusTwo and its product with x.
func TestTwoRelations(t *testing.T) {
	x := series(2, 12, map[int]*big.Rat{0: big.NewRat(1, 1)})
	y := series(5, 12, map[int]*big.Rat{0: big.NewRat(1, 1), 10: big.NewRat(-1, 2)})
	ms, rel, err := Relations(x, y, 12)
	if err != nil || len(ms) != 13 || len(rel) != 2 {
		t.Fatalf("monomials %v, relations %v, %v", ms, rel, err)
	}
	for i := range rel {
		check(t, ms, rel[i], map[Monomial]*big.Rat{
			{i, 2}: big.NewRat(1, 1), {5 + i, 0}: big.NewRat(-1, 1), {i, 0}: big.NewRat(1, 1),
		})
	}
}

// At oo the coordinate s has x = s^-2 and y = s^-5 (1 - s^10)^(1/2).
func TestGenusTwo(t *testing.T) {
	x := series(2, 10, map[int]*big.Rat{0: big.NewRat(1, 1)})
	y := series(5, 10, map[int]*big.Rat{0: big.NewRat(1, 1), 10: big.NewRat(-1, 2)})
	ms, rel, err := Relations(x, y, 10)
	if err != nil {
		t.Fatal(err)
	}
	want := []Monomial{{0, 0}, {1, 0}, {2, 0}, {0, 1}, {3, 0}, {1, 1}, {4, 0}, {2, 1}, {5, 0}, {0, 2}}
	if !reflect.DeepEqual(ms, want) || len(rel) != 1 {
		t.Fatalf("monomials %v, %d relations", ms, len(rel))
	}
	check(t, ms, rel[0], map[Monomial]*big.Rat{
		{0, 2}: big.NewRat(1, 1), {5, 0}: big.NewRat(-1, 1), {0, 0}: big.NewRat(1, 1),
	})
	if _, rel, _ = Relations(x, y, 9); len(rel) != 0 {
		t.Errorf("a relation of pole order 9: %v", rel)
	}
	if _, _, err = Relations(x, y, 11); err == nil {
		t.Error("no error for too few coefficients")
	}
}

func TestGenus(t *testing.T) {
	for d, want := range []int{1: 0, 2: 0, 3: 1, 4: 3, 5: 6, 6: 10} {
		if d == 0 {
			continue
		}
		if g, err := Genus(d); err != nil || g != want {
			t.Errorf("degree %d: genus %d, %v", d, g, err)
		}
	}
	for _, c := range []struct {
		d      int
		deltas []int
		g      int
	}{
		{5, []int{4}, 2},    // y^2 z^3 = x^5 - z^5
		{5, []int{4, 2}, 0}, // y^2 z^3 = x^5
		{3, []int{1}, 0},    // a cubic with a node
		{4, []int{1, 1}, 1},
		{4, []int{1, 1, 1}, 0},
	} {
		if g, err := Genus(c.d, c.deltas...); err != nil || g != c.g {
			t.Errorf("Genus(%d, %v) = %d, %v", c.d, c.deltas, g, err)
		}
	}
	for d := 1; d < 100; d++ {
		if g, _ := Genus(d); g == 2 {
			t.Errorf("genus 2 in degree %d", d)
		}
	}
	if _, err := Genus(3, 2); err == nil {
		t.Error("no error for a cubic with delta 2")
	}
	if _, err := Genus(4, 3, 1); err == nil {
		t.Error("no error for a quartic with delta 3 and 1")
	}
	if _, err := Genus(0); err == nil {
		t.Error("no error for degree 0")
	}
	if _, err := Genus(4, -1); err == nil {
		t.Error("no error for a negative delta")
	}
}

func TestGaps(t *testing.T) {
	if g := Gaps(3, 5); !reflect.DeepEqual(g, []int{1, 2, 4, 7}) {
		t.Errorf("gaps %v", g)
	}
	if g := Gaps(2, 5); !reflect.DeepEqual(g, []int{1, 3}) {
		t.Errorf("gaps %v", g)
	}
	if g := Gaps(1, 7); len(g) != 0 {
		t.Errorf("gaps %v", g)
	}
}
