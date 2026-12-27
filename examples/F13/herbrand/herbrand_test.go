package herbrand

import (
	"slices"
	"testing"

	c "github.com/tamnd/math3-handbook/examples/F13/cutelim"
)

var (
	x, y = c.V("x"), c.V("y")
	a    = c.F("a")
	fn   = func(t c.Term) c.Term { return c.F("f", t) }
)

func imp(p, q *c.Formula) *c.Formula { return c.Disj(c.Not(p), q) }

// ∃x (P(x) → P(f(x))): one instance is not enough, and a, f(a) are enough. The formula is the Herbrand form of the
// drinker sentence.
func TestDrinker(t *testing.T) {
	g := c.Exists("x", imp(c.P("P", x), c.P("P", fn(x))))
	fs := []Func{{"a", 0}, {"f", 1}}
	got := Search(Problem{[]*c.Formula{g}, fs}, 3)
	want := c.Seq(g.Inst(a), g.Inst(fn(a)))
	if !c.Sequent(got).Same(want) {
		t.Errorf("got %v", got)
	}
	if n, _ := Fewest(g, nil, Terms(fs, 4), 3); n != 2 {
		t.Errorf("fewest: %d", n)
	}
}

// The two pairs of Section sec:focl-opening: s is the square root of 2, p(x, y) is x^y, and Q says "is rational".
func TestTwoPairs(t *testing.T) {
	s := c.F("s")
	p := func(u, v c.Term) c.Term { return c.F("p", u, v) }
	q := func(u c.Term) *c.Formula { return c.P("Q", u) }
	goal := c.Exists("x", c.Exists("y", c.Conj(c.Conj(c.Not(q(x)), c.Not(q(y))), q(p(x, y)))))
	got := Search(Problem{[]*c.Formula{q(s), c.Not(q(p(p(s, s), s))), goal}, []Func{{"s", 0}, {"p", 2}}}, 2)
	want := c.Seq(q(s), c.Not(q(p(p(s, s), s))), goal.Inst(s).Inst(s), goal.Inst(p(s, s)).Inst(s))
	if !c.Sequent(got).Same(want) {
		t.Errorf("got %v", got)
	}
}

func num(n int) c.Term {
	t := c.F("0")
	for range n {
		t = c.F("S", t)
	}
	return t
}

// tower builds the instances of the two axioms and of C_k that Section sec:focl-lower-bound uses, without the first
// ones: the points y of the first axiom come second.
func tower(k int) (rest c.Sequent, first []*c.Formula) {
	inst := func(f *c.Formula, ns ...int) *c.Formula {
		for _, n := range ns {
			f = f.Inst(num(n))
		}
		return f
	}
	var climb func(y, x int)
	climb = func(y, x int) {
		if x == 0 {
			first = append(first, inst(c.NotHyp1, y))
			return
		}
		h := 1 << (x - 1)
		climb(y, x-1)
		climb(y+h, x-1)
		rest = rest.Plus(inst(c.NotHyp2, y, x-1, y+h, y+2*h))
	}
	zs := []int{1}
	for i := 0; i < k; i++ {
		zs = append(zs, 1<<zs[i])
	}
	last := 0
	if k > 0 {
		last = zs[k-1]
	}
	climb(0, last)
	// The numbers z_1, ..., z_k are steps from 0 too.
	for _, z := range append([]int{0}, zs[:max(0, k-1)]...) {
		if k > 0 && z != last {
			climb(0, z)
		}
	}
	return rest.Plus(inst(c.Claim(k), zs...)), c.Seq(first...)
}

// The counts 1, 2, 4, 16: the instances are valid together, and not without any one of the first axiom.
func TestTower(t *testing.T) {
	for k, want := range []int{1, 2, 4, 16} {
		rest, first := tower(k)
		if len(first) != want {
			t.Errorf("k = %d: %d instances", k, len(first))
		}
		if !c.ValidQF(rest.Plus(first...)) {
			t.Errorf("k = %d: not valid", k)
		}
		for i := range first {
			if c.ValidQF(rest.Plus(slices.Delete(slices.Clone(first), i, i+1)...)) {
				t.Errorf("k = %d: valid without %s", k, first[i])
			}
		}
	}
}

// The five sentences of Exercise exr:focl-fewest.
func TestFewest(t *testing.T) {
	b, d := c.F("b"), c.F("d")
	p := func(u c.Term) *c.Formula { return c.P("P", u) }
	unary := []Func{{"a", 0}, {"f", 1}}
	for i, e := range []struct {
		f     *c.Formula
		funcs []Func
		want  int
	}{
		{c.Exists("x", imp(p(x), p(a))), unary, 1},
		{c.Exists("x", imp(p(fn(x)), p(x))), unary, 2},
		{c.Exists("x", imp(p(x), c.Conj(p(a), c.Conj(p(b), p(d))))), []Func{{"a", 0}, {"b", 0}, {"d", 0}}, 3},
		{c.Exists("x", c.Disj(c.Not(p(a)), c.Disj(c.Conj(p(x), c.Not(p(fn(x)))), p(fn(fn(fn(fn(a)))))))), unary, 4},
		{c.Exists("x", c.Disj(c.N("=", fn(fn(fn(x))), x), c.Disj(c.N("=", fn(fn(fn(fn(fn(x))))), x), c.P("=", fn(x), x)))),
			unary, 1},
	} {
		n, inst := Fewest(e.f, nil, Terms(e.funcs, 4), 4)
		t.Logf("%d: %s needs %d: %v", i+1, e.f, n, inst)
		if n != e.want {
			t.Errorf("%s: %d", e.f, n)
		}
	}
}
