package lambda

import "testing"

// steps normalizes src under s and returns the result and the steps.
func steps(t *testing.T, src string, s Strategy) (*Term, int) {
	t.Helper()
	u, n, ok := Normalize(MustParse(src), s, 1e6)
	if !ok {
		t.Fatalf("%s has no normal form within 1e6 steps", src)
	}
	return u, n
}

func TestParsePrint(t *testing.T) {
	for _, d := range Defs {
		u := Std[d[0]]
		v, err := Parse(u.String(), nil)
		if err != nil || !Equal(u, v) {
			t.Errorf("%s: %s reads back as %v, %v", d[0], u, v, err)
		}
	}
	if s := Numeral(2).String(); s != "λf x. f (f x)" {
		t.Errorf("c2 = %s", s)
	}
	if !Equal(MustParse(`λx. λy. x`), MustParse(`λa b. a`)) || Equal(Std["true"], Std["false"]) {
		t.Error("α-equivalence")
	}
	for _, bad := range []string{"", "λ. x", "(x", "x)", "λx x"} {
		if _, err := Parse(bad, nil); err == nil {
			t.Errorf("%q parses", bad)
		}
	}
}

// The substitution of the text: (λx y. x) y gives λy'. y, not λy. y.
func TestCapture(t *testing.T) {
	u, n := steps(t, `(λx y. x) y`, Normal)
	if n != 1 || u.String() != "λy'. y" || Equal(u, Std["I"]) {
		t.Errorf("(λx y. x) y -> %s in %d", u, n)
	}
}

// fig:lcalc-opening: c2 c2 reduces to c4 in 6 steps.
func TestOpening(t *testing.T) {
	tr := Trace(App(Numeral(2), Numeral(2)), Normal, 100)
	if len(tr) != 7 || !Equal(tr[6], Numeral(4)) {
		t.Errorf("c2 c2: %d terms, last %s", len(tr), tr[len(tr)-1])
	}
}

// fig:lcalc-reduction-graph: the graph of (λx. x x) ((λy. y) z) has 6
// terms and 7 steps; normal order takes 3 steps and applicative order 2.
func TestGraph(t *testing.T) {
	seen := []*Term{MustParse(`(λx. x x) ((λy. y) z)`)}
	edges := 0
	for i := 0; i < len(seen); i++ {
		for _, u := range Reducts(seen[i]) {
			edges++
			found := false
			for _, v := range seen {
				found = found || Equal(u, v)
			}
			if !found {
				seen = append(seen, u)
			}
		}
	}
	if len(seen) != 6 || edges != 7 {
		t.Errorf("graph: %d terms, %d steps", len(seen), edges)
	}
	_, n := steps(t, `(λx. x x) ((λy. y) z)`, Normal)
	_, a := steps(t, `(λx. x x) ((λy. y) z)`, Applicative)
	if n != 3 || a != 2 {
		t.Errorf("normal %d, applicative %d", n, a)
	}
}

// Ω reduces to itself; (λx. y) Ω has the normal form y under normal order
// and none under applicative order.
func TestOmega(t *testing.T) {
	om := Std["Omega"]
	if u, ok := Step(om, Normal); !ok || !Equal(u, om) {
		t.Error("Ω does not reduce to Ω")
	}
	if u, n := steps(t, `(λx. y) Omega`, Normal); n != 1 || u.String() != "y" {
		t.Errorf("normal order: %s in %d", u, n)
	}
	if _, _, ok := Normalize(MustParse(`(λx. y) Omega`), Applicative, 1000); ok {
		t.Error("applicative order normalizes (λx. y) Ω")
	}
}

// prop:lcalc-arithmetic, prop:lcalc-predecessor and the Booleans, with the
// steps under normal order that the text states.
func TestArithmetic(t *testing.T) {
	pow := func(m, n int) int {
		p := 1
		for range n {
			p *= m
		}
		return p
	}
	for m := 0; m <= 3; m++ {
		for n := 0; n <= 3; n++ {
			for _, c := range []struct {
				f string
				v int
			}{{"add", m + n}, {"mult", m * n}, {"exp", pow(m, n)}} {
				if c.f == "exp" && n == 0 { // c0 m is λx. x, which is c1 only up to η
					continue
				}
				u, _, _ := Normalize(App(Std[c.f], Numeral(m), Numeral(n)), Normal, 1e6)
				if v, ok := Int(u); !ok || v != c.v {
					t.Errorf("%s c%d c%d = %s", c.f, m, n, u)
				}
			}
		}
		u, _, _ := Normalize(App(Std["pred"], Numeral(m)), Normal, 1e6)
		if v, ok := Int(u); !ok || v != max(m-1, 0) {
			t.Errorf("pred c%d = %s", m, u)
		}
	}
	for src, want := range map[string]int{"succ c2": 3, "add c2 c3": 6, "mult c2 c3": 7, "exp c2 c3": 16, "pred c3": 36} {
		if _, n := steps(t, src, Normal); n != want {
			t.Errorf("%s: %d steps, want %d", src, n, want)
		}
	}
	for _, c := range []struct{ src, want string }{
		{"and true true", "true"}, {"and true false", "false"},
		{"and false true", "false"}, {"and false false", "false"},
		{"iszero c0", "true"}, {"iszero c2", "false"},
		{"if true a b", "a"}, {"if false a b", "b"},
		{"fst (pair a b)", "a"}, {"snd (pair a b)", "b"},
		{"K I", "λy x. x"}, {"(λx y. x) a b", "a"},
	} {
		u, _ := steps(t, c.src, Normal)
		if w := MustParse(c.want); !Equal(u, w) {
			t.Errorf("%s = %s, want %s", c.src, u, w)
		}
	}
}

// prop:lcalc-y-combinator and fig:lcalc-y: Θ g reduces to g (Θ g) in two
// steps, and Y g and g (Y g) both reduce to g W with W = (λx. g (x x))
// (λx. g (x x)).
func TestFixedPoint(t *testing.T) {
	tr := Trace(MustParse(`Theta g`), Normal, 2)
	if !Equal(tr[2], MustParse(`g (Theta g)`)) {
		t.Errorf("Θ g -> %s", tr[2])
	}
	gw := MustParse(`g ((λx. g (x x)) (λx. g (x x)))`)
	if tr := Trace(MustParse(`Y g`), Normal, 2); !Equal(tr[2], gw) {
		t.Errorf("Y g -> %s", tr[2])
	}
	if tr := Trace(MustParse(`g (Y g)`), Normal, 1); !Equal(tr[1], gw) {
		t.Errorf("g (Y g) -> %s", tr[1])
	}
}

// FactSteps are the steps of fact c_n under normal order, for n <= 6
// (fig:lcalc-factorial).
var FactSteps = []int{12, 45, 248, 1525, 10384, 78831, 666652}

func TestFactorial(t *testing.T) {
	f := 1
	for n, want := range FactSteps {
		if n == 6 && testing.Short() {
			break
		}
		if n > 0 {
			f *= n
		}
		u, k, ok := Normalize(App(Std["fact"], Numeral(n)), Normal, 1e7)
		if v, isNum := Int(u); !ok || !isNum || v != f || k != want {
			t.Errorf("fact c%d: %d in %d steps, want %d in %d", n, v, k, f, want)
		}
	}
	if _, n := steps(t, "fact c3", Normal); n != 1525 {
		t.Errorf("fact c3 by Step: %d", n)
	}
}

// The steps of the slow Step loop agree with Normalize.
func TestStepAgrees(t *testing.T) {
	for _, src := range []string{"fact c2", "pred c3", "exp c2 c3", "ack c2 c2", "(λx. x x) ((λy. y) z)"} {
		u, k := MustParse(src), 0
		for v, ok := Step(u, Normal); ok; v, ok = Step(u, Normal) {
			u, k = v, k+1
		}
		w, n := steps(t, src, Normal)
		if n != k || !Equal(u, w) {
			t.Errorf("%s: Step %d, Normalize %d", src, k, n)
		}
	}
}

// The Ackermann-Péter function, with the steps of ack c3 c3.
func TestAckermann(t *testing.T) {
	var a func(m, n int) int
	a = func(m, n int) int {
		switch {
		case m == 0:
			return n + 1
		case n == 0:
			return a(m-1, 1)
		}
		return a(m-1, a(m, n-1))
	}
	for m := 0; m <= 3; m++ {
		for n := 0; n <= 3; n++ {
			u, k, ok := Normalize(App(Std["ack"], Numeral(m), Numeral(n)), Normal, 1e7)
			if v, isNum := Int(u); !ok || !isNum || v != a(m, n) {
				t.Errorf("ack c%d c%d = %s", m, n, u)
			}
			if m == 3 && n == 3 && k != 3795 {
				t.Errorf("ack c3 c3: %d steps", k)
			}
		}
	}
}

// thm:lcalc-bracket: the translation of each closed term of Defs, applied
// to three variables, reduces to a term with the normal form of the term
// applied to them; and the sizes and steps of the text.
func TestSKI(t *testing.T) {
	xs := []string{"a", "b", "c"}
	for _, d := range Defs {
		if d[0] == "Omega" || d[0] == "Y" || d[0] == "Theta" || d[0] == "fact" || d[0] == "F" {
			continue
		}
		u, _, ok := Normalize(App(Std[d[0]], Free("a"), Free("b"), Free("c")), Normal, 1e5)
		cl := ToCL(Std[d[0]])
		r, _, cok := CNormalize(CApp(cl, CV(xs[0]), CV(xs[1]), CV(xs[2])), 1e5)
		v, _, vok := Normalize(r.ToLambda(), Normal, 1e5)
		if !ok || !cok || !vok || !Equal(v, u) {
			t.Errorf("%s: %s, but the translation gives %s", d[0], u, r)
		}
	}
	if r, n, _ := CNormalize(CApp(CS, CK, CK, CV("x")), 10); r.String() != "x" || n != 2 {
		t.Errorf("S K K x -> %s in %d", r, n)
	}
	c2 := ToCL(Numeral(2))
	if s := c2.String(); s != "S (S (K S) (S (K K) (S K K))) (S (S (K S) (S (K K) (S K K))) (K (S K K)))" || c2.Size() != 24 {
		t.Errorf("[f][x] f (f x) = %s", s)
	}
	if r, n, _ := CNormalize(CApp(c2, CV("f"), CV("x")), 100); r.String() != "f (f x)" || n != 21 {
		t.Errorf("c2 f x -> %s in %d", r, n)
	}
	for _, c := range []struct {
		src  string
		size int
	}{{"I", 3}, {"K", 6}, {"S", 39}, {"c0", 4}, {"c1", 14}, {"succ", 45}} {
		if n := ToCL(Std[c.src]).Size(); n != c.size {
			t.Errorf("size of %s: %d", c.src, n)
		}
	}
}
