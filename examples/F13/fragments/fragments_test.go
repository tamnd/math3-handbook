package fragments

import (
	"fmt"
	"slices"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

func want(t *testing.T, got any, want string) {
	t.Helper()
	if s := fmt.Sprint(got); s != want {
		t.Errorf("got %s, want %s", s, want)
	}
}

// The classes of twenty formulas, by hand.
func TestClassify(t *testing.T) {
	b := A("x < y")
	ex := func(p *Formula) *Formula { return F(Ex, "y", p) }
	all := func(p *Formula) *Formula { return F(All, "z", p) }
	exTo := func(p *Formula) *Formula { return F(ExTo, "u < t", p) }
	allTo := func(p *Formula) *Formula { return F(AllTo, "u < t", p) }
	not := func(p *Formula) *Formula { return F(Not, "", p) }
	two := func(op Op, p, q *Formula) *Formula { return F(op, "", p, q) }
	for i, c := range []struct {
		f    *Formula
		want string
	}{
		{b, "bounded"},
		{allTo(exTo(not(b))), "bounded"},
		{ex(b), "Sigma_1"},
		{all(allTo(b)), "Pi_1"},
		{ex(ex(exTo(b))), "Sigma_1"},
		{not(ex(b)), "Pi_1"},
		{two(Imp, ex(b), b), "Pi_1"},
		{two(Imp, all(b), ex(b)), "Sigma_1"},
		{two(And, ex(b), all(b)), "Sigma_2 and Pi_2"},
		{all(ex(b)), "Pi_2"},
		{ex(all(b)), "Sigma_2"},
		{two(Imp, all(ex(b)), all(ex(b))), "Sigma_3 and Pi_3"},
		{exTo(ex(b)), "Sigma_1"},
		{allTo(ex(b)), "Sigma_1, with collection for Sigma_1"},
		{exTo(all(b)), "Pi_1, with collection for Sigma_1"},
		{allTo(all(b)), "Pi_1"},
		{allTo(ex(all(b))), "Sigma_2, with collection for Sigma_2"},
		{all(allTo(ex(b))), "Pi_2, with collection for Sigma_1"},
		{not(allTo(two(Or, ex(b), b))), "Pi_1, with collection for Sigma_1"},
		{ex(two(And, all(b), not(all(ex(b))))), "Sigma_2"},
	} {
		if got := Classify(c.f); got.String() != c.want {
			t.Errorf("formula %d: got %v, want %s", i+1, got, c.want)
		}
		if c, n := Classify(c.f), Classify(not(c.f)); n != (Class{c.P, c.S, c.C}) {
			t.Errorf("formula %d: %v and %v for the negation", i+1, c, n)
		}
	}
}

// The levels in the text and in the exercises.
func TestLevels(t *testing.T) {
	w, one := ordinals.Omega, ordinals.One
	pow, add, mul, nat := ordinals.Pow, ordinals.Add, ordinals.Mul, ordinals.Nat
	for _, c := range []struct {
		a ordinals.Code
		n int
	}{
		{nat(3), 1}, {w, 2}, {pow(nat(2)), 2}, {pow(w), 3}, {mul(w, nat(3)), 2}, {pow(add(w, one)), 3},
		{add(pow(nat(5)), nat(7)), 2}, {pow(pow(w)), 4}, {pow(pow(nat(4))), 3},
	} {
		if n := Level(c.a); n != c.n {
			t.Errorf("F_%v: level %d, want %d", c.a, n, c.n)
		}
	}
	// t_0 = w*k and t_(i+1) = 2^(t_i): these are below e_i, and w^e with e below e_(i-1).
	for k := 1; k <= 5; k++ {
		x := mul(w, nat(k))
		for i := range 5 {
			if !ordinals.Less(x, ordinals.Tower(i)) && i > 0 {
				t.Errorf("t_%d is too large for k = %d", i, k)
			}
			if i > 0 && (len(x) != 1 || !ordinals.Less(x[0], ordinals.Tower(i-1))) {
				t.Errorf("t_%d = %v is no power with a small exponent", i, x)
			}
			x = ordinals.Exp2(x)
		}
	}
	x := mul(w, nat(3))
	want(t, ordinals.Equal(ordinals.Exp2(x), pow(nat(3))), "true")
	want(t, ordinals.Equal(ordinals.Exp2(pow(nat(3))), pow(pow(nat(2)))), "true")
	want(t, ordinals.Equal(ordinals.Exp2(pow(pow(nat(2)))), pow(pow(pow(nat(2))))), "true")
	want(t, ordinals.Equal(ordinals.Exp2(pow(nat(5))), pow(pow(nat(4)))), "true")
}

// 4^(l + m) = 2^(l + 2m) for a limit l, and the sum in the elimination.
func TestFourPowers(t *testing.T) {
	four := func(a ordinals.Code) ordinals.Code {
		m := 0
		for len(a) > m && len(a[len(a)-1-m]) == 0 {
			m++
		}
		return ordinals.Exp2(ordinals.Add(a, ordinals.Nat(m)))
	}
	codes := ordinals.CodesUpTo(6)
	for _, g := range codes {
		s := ordinals.Oplus(four(g), four(g))
		if !ordinals.Less(s, four(ordinals.Add(g, ordinals.One))) {
			t.Errorf("the sum is too large at %v", g)
		}
		for _, a := range codes {
			if ordinals.Less(g, a) && !ordinals.Less(s, four(a)) {
				t.Errorf("4^%v + 4^%v is not below 4^%v", g, g, a)
			}
		}
	}
}

func run(t *testing.T, p *Proof, e Env, in Values) Values {
	t.Helper()
	out, err := p.Witness(e, in, 10000)
	if err != nil {
		t.Fatal(err)
	}
	return out
}

func TestPower(t *testing.T) {
	p := Power(V("x"))
	want(t, p.End, "[Ew P(x, w)]")
	for x := range 61 {
		w := run(t, p, Env{"x": x}, nil)["Ew P(x, w)"]
		if w != 1<<x || !Halving(x, w) {
			t.Fatalf("x = %d: witness %d", x, w)
		}
	}
	want(t, run(t, p, Env{"x": 10}, nil)["Ew P(x, w)"], "1024")
	// h(3, 5) = 40, although P(0, 5) is false.
	chain := p.P[1]
	want(t, chain.End, "[Aw not P(0, w) Ew P(x, w)]")
	want(t, run(t, chain, Env{"x": 3}, Values{"Aw not P(0, w)": 5}), "map[Ew P(x, w):40]")
	want(t, []bool{Halving(5, 32), Halving(0, 5), Halving(3, 40), Halving(3, 8)}, "[true false false true]")
	var h []int
	for x := range 6 {
		h = append(h, run(t, Power(N(x)), nil, nil)[fmt.Sprintf("Ew P(%d, w)", x)])
	}
	want(t, h, "[1 2 4 8 16 32]")
	if _, err := p.Witness(Env{"x": 61}, nil, 10000); err == nil || !strings.Contains(err.Error(), "2^60") {
		t.Errorf("no error at 2^61: %v", err)
	}
	if _, err := Power(V("x")).Witness(Env{"x": 50}, nil, 20); err == nil || !strings.Contains(err.Error(), "steps") {
		t.Errorf("no error after 20 steps: %v", err)
	}
}

func TestThird(t *testing.T) {
	p := Third(V("x"))
	want(t, p.End, "[Ew D(x, w)]")
	for x := range 200 {
		if w := run(t, p, Env{"x": x}, nil)["Ew D(x, w)"]; w != x/3 {
			t.Errorf("x = %d: quotient %d", x, w)
		}
	}
	var q []int
	for x := range 8 {
		q = append(q, run(t, p, Env{"x": x}, nil)["Ew D(x, w)"])
	}
	want(t, q, "[0 0 0 1 1 1 2 2]")
}

// A side formula can get its witness in the middle of an induction. The step
// gives a power of two, or a w with 8 < 2w.
func TestSideFormula(t *testing.T) {
	y, v := V("y"), V("v")
	big := exists("w", atom("less", N(8), V("w")))
	some := func(x *Term) Line { return exists("w", atom("P", x, V("w"))) }
	small := atom("less", N(8), v).Not()
	a := Exists(Fact(atom("P", y, v).Not(), small.Not(), atom("P", Fn("S", y), Fn("+", v, v))), some(Fn("S", y)), Fn("+", v, v))
	b := Exists(Fact(small, atom("less", N(8), v)), big, v)
	step := Forall(CutOn(b, a, small), some(y).Not(), "v") // the test 8 < v comes first
	ind := Induct(step, some(y), "y", V("x"))
	want(t, ind.End, "[Ew less(8, w) Aw not P(0, w) Ew P(x, w)]")
	for x := range 10 {
		out := run(t, ind, Env{"x": x}, Values{"Aw not P(0, w)": 1})
		if !found(ind.End, Env{"x": x}, out) {
			t.Errorf("x = %d: no witness in %v", x, out)
		}
		if x >= 5 {
			want(t, out["Ew less(8, w)"], "16")
		}
	}
}

// Two proofs of one formula: the test decides which witness is taken.
func TestTwoCopies(t *testing.T) {
	big := exists("w", atom("less", V("x"), V("w")))
	c := atom("less", V("x"), N(5))
	p := Exists(Fact(c.Not(), atom("less", V("x"), N(5))), big, N(5))
	q := Exists(Fact(c, atom("less", V("x"), Fn("S", V("x")))), big, Fn("S", V("x")))
	r := CutOn(q, p, c)
	want(t, r.End, "[Ew less(x, w)]")
	for x := range 9 {
		if out := run(t, r, Env{"x": x}, nil); !found(r.End, Env{"x": x}, out) {
			t.Errorf("x = %d: %v", x, out)
		}
	}
}

// Each side condition has a derivation that breaks it.
func TestRefusals(t *testing.T) {
	x, y, v, w := V("x"), V("y"), V("v"), V("w")
	some := func(x *Term) Line { return exists("w", atom("P", x, w)) }
	step := func() *Proof {
		p := Fact(atom("P", y, v).Not(), atom("P", Fn("S", y), Fn("+", v, v)))
		return Exists(p, some(Fn("S", y)), Fn("+", v, v))
	}
	less := func(a, b *Term) Line { return atom("less", a, b) }
	for name, c := range map[string]struct {
		msg   string
		build func()
	}{
		"false leaf":             {"is false at", func() { Fact(atom("P", y, v)) }},
		"leaf with a quantifier": {"a leaf with", func() { Fact(some(x)) }},
		"wrong instance": {"the premise has no", func() {
			Exists(Fact(atom("P", N(0), N(1))), some(N(0)), N(2))
		}},
		"exists for a formula with A": {"no E in front", func() {
			Exists(Fact(atom("P", N(0), N(1))), some(N(0)).Not(), N(1))
		}},
		"capture": {"would bind", func() {
			Exists(Fact(less(w, Fn("S", w))), exists("w", less(V("u"), Fn("S", w))).Put("u", w), w)
		}},
		"forall, variable in a side formula": {"is free in", func() {
			f := less(v, V("u")).Not()
			f.Q, f.X = 'A', "u"
			p := Fact(less(v, w).Not(), less(v, w))
			Forall(p, f, "w")
		}},
		"forall, variable in the formula itself": {"is free in", func() {
			f := less(w, Fn("S", V("u"))) // for all u: w < S(u) does not follow from w < S(w)
			f.Q, f.X = 'A', "u"
			Forall(Fact(less(w, Fn("S", w))), f, "w")
		}},
		"forall for a formula with E": {"no A in front", func() { Forall(step(), some(y), "v") }},
		"cut on two different formulas": {"the premise has no", func() {
			start := Exists(Fact(atom("P", N(0), N(1))), some(N(0)), N(1))
			CutOn(start, Forall(step(), some(y).Not(), "v"), some(N(0)))
		}},
		"cut formula with A": {"give the cut formula", func() {
			start := Exists(Fact(atom("P", N(0), N(1))), some(N(0)), N(1))
			CutOn(start, start, some(N(0)).Not())
		}},
		"induction without the next number": {"the premise has no", func() {
			Induct(Forall(step(), some(y).Not(), "v"), some(Fn("S", y)), "y", x)
		}},
		"induction, variable in a side formula": {"is free in", func() {
			p := Fact(less(x, y).Not(), less(x, Fn("S", y)), less(y, y).Not())
			Induct(p, less(x, y), "y", N(2))
		}},
		"induction for a formula with A": {"not Sigma_1", func() { Induct(step(), some(y).Not(), "y", x) }},
		"unknown sign":                   {"no sign", func() { Fn("exp", x) }},
		"forall for the empty name": {"not the name", func() { // for all u: u < 1
			Forall(Fact(less(N(0), N(1))), exists("u", less(V("u"), N(1)).Not()).Not(), "")
		}},
		"forall for a term as a name": {"not the name", func() { // for all u: y < u
			Forall(Fact(less(y, Fn("S", y))), exists("u", less(y, V("u")).Not()).Not(), "S(y)")
		}},
		"variable that prints as a numeral": {"not the name", func() {
			Exists(Fact(atom("P", N(0), N(1))), exists("w", atom("P", V("0"), w)), N(1))
		}},
		"quantifier without a name": {"not the name", func() {
			Exists(Fact(atom("P", N(0), N(1))), Line{Q: 'E', Pred: "P", Args: []*Term{N(0), N(1)}}, N(1))
		}},
		"numeral below 0": {"not a numeral", func() { N(-1) }},
	} {
		func() {
			defer func() {
				r := recover()
				if r == nil || !strings.Contains(fmt.Sprint(r), c.msg) {
					t.Errorf("%s: %v", name, r)
				}
			}()
			c.build()
		}()
	}
}

// The numbers in the examples on coding.
func TestCoding(t *testing.T) {
	powers := []int{1, 2, 4, 8, 16, 32}
	cs := Codes(powers, 6)
	want(t, cs, "[1 15 1562 43058 475308 7175183]")
	want(t, 15+17*91, "1562")
	for i, v := range powers {
		if Beta(cs[5], 6, i) != v {
			t.Errorf("place %d: %d", i, Beta(cs[5], 6, i))
		}
	}
	want(t, []int{Beta(1562, 6, 0), Beta(1562, 6, 1), Beta(1562, 6, 2)}, "[1 2 4]")
	// The code of 1, 3, 9 in the exercises.
	c3 := Codes([]int{1, 3, 9}, 6)
	want(t, c3, "[1 29 484]")
	want(t, []int{Beta(c3[2], 6, 0), Beta(c3[2], 6, 1), Beta(c3[2], 6, 2)}, "[1 3 9]")
	defer func() {
		if recover() == nil {
			t.Error("d = 1 is accepted")
		}
	}()
	Codes([]int{1, 2, 4}, 1)
}

// The values of the function of Ackermann in Section 8.1. Each row is made
// from the row before, and used lists the places that it needs there.
func TestAckermann(t *testing.T) {
	const size = 65540
	rows := [][]int{make([]int, size)}
	for y := range size {
		rows[0][y] = y + 1
	}
	used := func(x, y int) []int {
		var at []int
		for n, z := 0, 1; n <= y; n++ {
			at = append(at, z)
			if z >= len(rows[x-1]) {
				return nil
			}
			z = rows[x-1][z]
		}
		return at
	}
	for x := 1; x <= 4; x++ {
		var row []int
		z := 1
		for z < len(rows[x-1]) {
			z = rows[x-1][z]
			row = append(row, z)
		}
		rows = append(rows, row)
	}
	want(t, rows[2][:5], "[3 5 7 9 11]")
	want(t, used(2, 3), "[1 3 5 7]")
	want(t, used(2, 4), "[1 3 5 7 9]")
	want(t, rows[4][:2], "[13 65533]")
	want(t, used(4, 1), "[1 13]")
}

// Example ex:frag-turn: P holds for 4 and 9, and a = 6.
func TestTurn(t *testing.T) {
	d := func(x int) bool { return !slices.ContainsFunc([]int{4, 9}, func(y int) bool { return y < x }) }
	want(t, []bool{d(0), d(4), d(5), d(6)}, "[true true false false]")
	want(t, []bool{!d(6 - 0), !d(6 - 1), !d(6 - 2)}, "[true true false]")
}

// The numbers of the exercises on two bounds and on one cut.
func TestExercises(t *testing.T) {
	w := 0 // the least bound for a witness y of y + u = x*x with u <= 2, for each x <= 3
	for x := 0; x <= 3; x++ {
		w = max(w, x*x-min(2, x*x))
	}
	want(t, w, "7")
	for x := range 200 {
		u, v := x/2, x/2*(x+1)
		if (2*u+1 == x) == (2*v == x*(x+1)) {
			t.Errorf("x = %d: want one witness", x)
		}
	}
	want(t, []int{6 / 2, 6 / 2 * 7, 5 / 2, 5 / 2 * 6}, "[3 21 2 12]")
}
