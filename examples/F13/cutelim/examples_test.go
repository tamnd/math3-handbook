package cutelim

import "testing"

var (
	x, y, a, b = V("x"), V("y"), V("a"), V("b")
	c0, d0     = F("c"), F("d")
)

func p(t Term) *Formula  { return P("P", t) }
func np(t Term) *Formula { return N("P", t) }
func q(t Term) *Formula  { return P("Q", t) }
func nq(t Term) *Formula { return N("Q", t) }

// Example ex:focl-one-cut: each point has P and Q, so each point has P, so c and d have P.
func TestOneCut(t *testing.T) {
	nh := Exists("x", Disj(np(x), nq(x)))
	c := Forall("x", p(x))
	goal := Conj(p(c0), p(d0))
	left := func() *Derivation {
		s := Seq(nh, c)
		f := nh.Inst(a)
		s1 := s.Plus(p(a))
		return AllOf(s, c, "a", ExOf(s1, nh, a, OrOf(s1.Plus(f), f, np(a), AxOf(Seq(p(a), np(a))))))
	}()
	nc := Not(c)
	right := func() *Derivation {
		s := Seq(nc, goal)
		one := func(u Term) *Derivation { return ExOf(s.Plus(p(u)), nc, u, AxOf(Seq(p(u), np(u)))) }
		return AndOf(s, goal, one(c0), one(d0))
	}()
	s := Seq(nh, goal)
	d := CutOf(s, c, left, right)
	check(t, d)
	e := Lower(d, 1)
	check(t, e)
	g := Lower(e, 0)
	check(t, g)
	got := []int{left.Height(), right.Height(), d.Height(), d.CutRank(), e.Height(), e.CutRank(), g.Height(), g.CutRank()}
	want := []int{3, 2, 4, 2, 4, 1, 3, 0}
	for i := range want {
		if got[i] != want[i] {
			t.Errorf("heights and ranks %v, want %v", got, want)
			break
		}
	}
}

// drinker is the derivation without cuts of ∃x ∀y (¬D(x) ∨ D(y)) from Exercise exr:focl-drinker.
func drinker() *Derivation {
	n := func(u Term) *Formula { return N("D", u) }
	m := func(u Term) *Formula { return P("D", u) }
	f := Exists("x", Forall("y", Disj(n(x), m(y))))
	s := Seq(f)
	f1, f2 := f.Inst(c0), f.Inst(a)
	g1, g2 := f1.Inst(a), f2.Inst(b)
	s2 := Seq(f, m(a))
	d := OrOf(s2.Plus(g2), g2, n(a), AxOf(Seq(n(a), m(a))))
	d = ExOf(s2, f, a, AllOf(s2.Plus(f2), f2, "b", d))
	return ExOf(s, f, c0, AllOf(s.Plus(f1), f1, "a", OrOf(s.Plus(g1), g1, m(a), d)))
}

func TestDrinker(t *testing.T) {
	d := drinker()
	check(t, d)
	f := d.Main
	if d.Height() != 6 || len(d.Terms(f)) != 2 {
		t.Errorf("height %d, terms %v", d.Height(), d.Terms(f))
	}
}

// Exercise exr:focl-excluded-middle: A ∨ ¬A for A = ∀x (P(x) ∧ Q(x)).
func TestExcludedMiddle(t *testing.T) {
	f := Forall("x", Conj(p(x), q(x)))
	g := Disj(f, Not(f))
	d := Or2Of(Seq(g), g, Identity(f))
	check(t, d)
	if d.Height() != 6 {
		t.Errorf("height %d", d.Height())
	}
}

// Example ex:focl-order: a least point with P below all points, and each point has Q or a point at or below it. Two orders
// of the same rules give two interpolants.
func TestOrder(t *testing.T) {
	le := func(u, v Term) *Formula { return P("≤", u, v) }
	left := Not(Exists("x", Conj(p(x), Forall("y", le(x, y)))))
	right := Forall("y", Exists("x", Disj(le(x, y), q(y))))
	s := Seq(left, right)
	l1 := left.Inst(a)
	l2 := l1.B
	r1 := right.Inst(b)
	r2 := r1.Inst(a)
	isLeft := func(f *Formula) bool { return f.Eq(left) }
	for i, want := range []*Formula{Forall("y", Exists("x", le(x, y))), Exists("x", Forall("y", le(x, y)))} {
		s1 := s.Plus(r1, l1, l2)
		var d *Derivation
		if i == 0 { // upwards: first ∃y on the left, then ∃x on the right
			z := s1.Plus(l2.Inst(b))
			d = ExOf(s1, l2, b, ExOf(z, r1, a, OrOf(z.Plus(r2), r2, r2.A, AxOf(Seq(l2.Inst(b), r2.A)))))
		} else {
			z := s1.Plus(r2, r2.A)
			d = ExOf(s1, r1, a, OrOf(s1.Plus(r2), r2, r2.A, ExOf(z, l2, b, AxOf(Seq(l2.Inst(b), r2.A)))))
		}
		d = AllOf(s, right, "b", AllOf(s.Plus(r1), left, "a", OrOf(s.Plus(r1, l1), l1, l2, d)))
		check(t, d)
		c := Interpolate(d, isLeft)
		if !c.Eq(want) {
			t.Errorf("interpolant %s, want %s", c, want)
		}
	}
}
