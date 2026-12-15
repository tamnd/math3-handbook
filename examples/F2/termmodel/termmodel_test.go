package termmodel

import (
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

var unary = &fol.Language{Funcs: map[string]int{"c": 0, "f": 1}}

// iter is f(f(...f(c)...)) with n copies of f.
func iter(n int) *fol.Term {
	t := fol.F("c")
	for range n {
		t = fol.F("f", t)
	}
	return t
}

func eq(lang *fol.Language, s, t string) [2]*fol.Term {
	return [2]*fol.Term{lang.MustParseTerm(s), lang.MustParseTerm(t)}
}

// check tests the proof of Proposition prop:henk-closure-correct on m: the structure satisfies the equations, and
// two terms have the same value in it exactly when they lie in one class.
func check(t *testing.T, lang *fol.Language, eqs [][2]*fol.Term, m *Model) {
	t.Helper()
	s := m.Structure(lang)
	for _, e := range eqs {
		if s.Value(e[0], nil) != s.Value(e[1], nil) {
			t.Errorf("the structure does not satisfy %s = %s", e[0], e[1])
		}
	}
	for _, u := range m.Terms {
		for _, v := range m.Terms {
			if (s.Value(u, nil) == s.Value(v, nil)) != m.Same(u, v) {
				t.Errorf("%s and %s: values and classes disagree", u, v)
			}
		}
	}
}

func TestCycle(t *testing.T) {
	for n := 1; n <= 6; n++ {
		eqs := [][2]*fol.Term{{iter(n), iter(0)}}
		d := 3 * n
		m, err := Closure(unary, eqs, d)
		if err != nil {
			t.Fatal(err)
		}
		if got := len(m.Classes()); got != n {
			t.Errorf("f^%d(c) = c: %d classes, want %d", n, got, n)
		}
		for i := 0; i <= d; i++ {
			for j := 0; j <= d; j++ {
				if m.Same(iter(i), iter(j)) != ((i-j)%n == 0) {
					t.Errorf("f^%d(c) = c: f^%d(c) and f^%d(c) in one class is %v", n, i, j, m.Same(iter(i), iter(j)))
				}
			}
		}
		check(t, unary, eqs, m)
	}
}

func TestTail(t *testing.T) {
	// f(f(f(f(c)))) = f(c): the class of c and a cycle of length 3, the example of Section sec:henk-term-model
	eqs := [][2]*fol.Term{{iter(4), iter(1)}}
	m, err := Closure(unary, eqs, 8)
	if err != nil {
		t.Fatal(err)
	}
	want := "{c}\n{f(c), f(f(f(f(c)))), f(f(f(f(f(f(f(c)))))))}\n" +
		"{f(f(c)), f(f(f(f(f(c))))), f(f(f(f(f(f(f(f(c))))))))}\n{f(f(f(c))), f(f(f(f(f(f(c))))))}\n"
	if m.String() != want {
		t.Errorf("got\n%swant\n%s", m, want)
	}
	check(t, unary, eqs, m)
}

func TestGcd(t *testing.T) {
	// f^2(c) = c and f^3(c) = c give f(c) = c, since 1 = 3 - 2
	eqs := [][2]*fol.Term{{iter(2), iter(0)}, {iter(3), iter(0)}}
	m, err := Closure(unary, eqs, 6)
	if err != nil {
		t.Fatal(err)
	}
	if len(m.Classes()) != 1 || !m.Same(iter(1), iter(0)) {
		t.Errorf("got\n%s", m)
	}
	check(t, unary, eqs, m)
}

func TestBinary(t *testing.T) {
	lang := &fol.Language{Funcs: map[string]int{"a": 0, "b": 0, "g": 2}}
	eqs := [][2]*fol.Term{eq(lang, "a", "b")}
	m, err := Closure(lang, eqs, 2)
	if err != nil {
		t.Fatal(err)
	}
	if len(m.Terms) != 38 {
		t.Errorf("%d terms of depth at most 2, want 38", len(m.Terms))
	}
	// one class for depth 0, one for depth 1, and three for depth 2: g(x, y) with the depths (0, 1), (1, 0), (1, 1)
	if got := len(m.Classes()); got != 5 {
		t.Errorf("%d classes, want 5:\n%s", got, m)
	}
	if !m.Same(lang.MustParseTerm("g(a, g(a, b))"), lang.MustParseTerm("g(b, g(b, a))")) {
		t.Error("g(a, g(a, b)) and g(b, g(b, a)) should lie in one class")
	}
	check(t, lang, eqs, m)
}

func TestNoEquations(t *testing.T) {
	lang := &fol.Language{Funcs: map[string]int{"a": 0, "b": 0, "g": 2}}
	m, err := Closure(lang, nil, 2)
	if err != nil {
		t.Fatal(err)
	}
	if len(m.Classes()) != len(m.Terms) {
		t.Errorf("with no equations each term should be its own class:\n%s", m)
	}
	check(t, lang, nil, m)
}

func TestErrors(t *testing.T) {
	cases := [][2]*fol.Term{{iter(4), iter(0)}, {fol.F("f", fol.V("x")), iter(0)}}
	for _, e := range cases {
		_, err := Closure(unary, [][2]*fol.Term{e}, 3)
		if err == nil || !strings.Contains(err.Error(), "not a closed term") {
			t.Errorf("%s = %s: got %v, want an error", e[0], e[1], err)
		}
	}
}

func TestUF(t *testing.T) {
	u := NewUF(6)
	u.Union(4, 5)
	u.Union(5, 2)
	if u.Find(4) != 2 || u.Find(5) != 2 || u.Union(2, 4) {
		t.Error("union-find: 2, 4 and 5 should form one class with the representative 2")
	}
	if u.Find(0) == u.Find(2) {
		t.Error("union-find: 0 should be alone in its class")
	}
}
