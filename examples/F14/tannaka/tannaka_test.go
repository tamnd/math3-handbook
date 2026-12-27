package tannaka

import "testing"

// s3 returns S_3 over F_7 with the irreducible representations K, L and V. The
// cube root of 1 is ζ = 2.
func s3() (*Group, []Rep) {
	c, t := Matrix{{2, 0}, {0, 4}}, Matrix{{0, 1}, {1, 0}}
	g := New(7, c, t)
	one, minus := Matrix{{1}}, Matrix{{6}}
	return g, []Rep{g.Rep(one, one), g.Rep(one, minus), g.Rep(c, t)}
}

// q8 returns Q_8 over F_5, where 2 is a square root of -1.
func q8() (*Group, []Rep) {
	i, j := Matrix{{2, 0}, {0, 3}}, Matrix{{0, 1}, {4, 0}}
	g := New(5, i, j)
	one, minus := Matrix{{1}}, Matrix{{4}}
	return g, []Rep{g.Rep(one, one), g.Rep(one, minus), g.Rep(minus, one), g.Rep(minus, minus), g.Rep(i, j)}
}

// z3 returns ℤ/3 over F_3, where the only irreducible representation is trivial.
func z3() (*Group, []Rep) {
	g := New(3, Matrix{{1, 1}, {0, 1}})
	return g, []Rep{g.Rep(Matrix{{1}})}
}

// thm:tnfg-end: the natural families on the regular representation, with or
// without the irreducible ones, have the dimension |G|.
func TestNatural(t *testing.T) {
	for _, c := range []struct {
		name        string
		build       func() (*Group, []Rep)
		order       int
		irreducible int // the dimension for the irreducible representations only
	}{
		{"S_3 over F_7", s3, 6, 6},
		{"Q_8 over F_5", q8, 8, 8},
		{"Z/3 over F_3", z3, 3, 1},
	} {
		g, reps := c.build()
		if len(g.Mul) != c.order {
			t.Fatalf("%s: the order is %d", c.name, len(g.Mul))
		}
		if d := len(g.Natural(g.Regular())); d != c.order {
			t.Errorf("%s: dimension %d for the regular representation", c.name, d)
		}
		if d := len(g.Natural(append(reps, g.Regular())...)); d != c.order {
			t.Errorf("%s: dimension %d for all representations", c.name, d)
		}
		if d := len(g.Natural(reps...)); d != c.irreducible {
			t.Errorf("%s: dimension %d for the irreducible representations", c.name, d)
		}
	}
}

// thm:tnfg-tannaka: the monoidal families are the elements of the group.
func TestMonoidal(t *testing.T) {
	for _, build := range []func() (*Group, []Rep){s3, q8, z3} {
		g, reps := build()
		found := g.Monoidal()
		if len(found) != len(g.Mul) {
			t.Fatalf("%d monoidal families for a group of order %d", len(found), len(g.Mul))
		}
		v := reps[len(reps)-1]
		for _, a := range found {
			if !equal(g.Act(a, g.Tensor(v, v)), tensor(g.Act(a, v), g.Act(a, v), g.P)) {
				t.Errorf("%v does not respect the tensor product", a)
			}
		}
	}
}

// ex:tnfg-s3: for S_3 the plane V and the unit cut out the same 6 elements.
func TestPlane(t *testing.T) {
	g, reps := s3()
	k, v := reps[0], reps[2]
	vv := g.Tensor(v, v)
	count := 0
	for a := range vectors(6, 7) {
		if m := g.Act(a, v); g.Act(a, k)[0][0] == 1 && equal(g.Act(a, vv), tensor(m, m, 7)) {
			count++
		}
	}
	if count != 6 {
		t.Errorf("%d families", count)
	}
}

// exr:tnfg-count: the homomorphisms ℤ/2 → S_3, and the ones ℤ/3 → S_3 of
// ex:tnfg-functors and S_3 → ℤ/2.
func TestHoms(t *testing.T) {
	s, _ := s3()
	z2, z3 := New(7, Matrix{{6}}), New(7, Matrix{{2}})
	for _, c := range []struct {
		h, g *Group
		want int
	}{{z2, s, 4}, {z3, s, 3}, {s, z2, 2}} {
		if n := len(Homs(c.h, c.g)); n != c.want {
			t.Errorf("%d homomorphisms, want %d", n, c.want)
		}
	}
}

// eq:tnfg-s3-equations: the values of b, p, q, r, s, by a search over F_7.
func TestEquations(t *testing.T) {
	count := 0
	for x := range vectors(5, 7) {
		b, p, q, r, s := x[0], x[1], x[2], x[3], x[4]
		if (p*s+q*r)%7 == 1 && (p*s+6*q*r)%7 == b && s*s%7 == p && p*p%7 == s &&
			q*q%7 == r && r*r%7 == q && q*s%7 == 0 && p*r%7 == 0 {
			count++
		}
	}
	if count != 6 {
		t.Errorf("%d solutions", count)
	}
}
