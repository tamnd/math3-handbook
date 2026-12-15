package stlc

import (
	"strings"
	"testing"
)

var (
	p = Base("p")
	q = Base("q")
	r = Base("r")
)

// The five tautologies of Section 2.5, each with a closed term whose type
// is the tautology.
func TestTautologies(t *testing.T) {
	cases := []struct {
		name string
		term *Term
		want *Type
	}{
		{"p -> p", Fun("x", p, Var("x")), Arrow(p, p)},
		{"p -> q -> p", Fun("x", p, Fun("y", q, Var("x"))), Arrow(p, Arrow(q, p))},
		{"(p -> q) -> (q -> r) -> p -> r",
			Fun("f", Arrow(p, q), Fun("g", Arrow(q, r), Fun("x", p, App(Var("g"), App(Var("f"), Var("x")))))),
			Arrow(Arrow(p, q), Arrow(Arrow(q, r), Arrow(p, r)))},
		{"p × q -> q × p",
			Fun("h", Prod(p, q), Pair(Snd(Var("h")), Fst(Var("h")))),
			Arrow(Prod(p, q), Prod(q, p))},
		{"p + q -> q + p",
			Fun("h", Sum(p, q), Case(Var("h"), "a", Inr(q, Var("a")), "b", Inl(Var("b"), p))),
			Arrow(Sum(p, q), Sum(q, p))},
	}
	for _, c := range cases {
		got, err := Check(Context{}, c.term)
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		if !Equal(got, c.want) {
			t.Fatalf("%s: got %s, want %s", c.name, got, c.want)
		}
	}
}

// Terms that have no type, each with the first error that Check finds.
func TestErrors(t *testing.T) {
	cases := []struct {
		term *Term
		want string
	}{
		{Var("x"), "unknown variable x"},
		{Fun("x", p, App(Var("x"), Var("x"))), "p is not a function type"},
		{Fun("f", Arrow(p, q), Fun("y", q, App(Var("f"), Var("y")))), "argument has type q but p is expected"},
		{Fun("x", p, Fst(Var("x"))), "p is not a product type"},
		{Fun("h", Sum(p, q), Case(Var("h"), "a", Var("a"), "b", Var("b"))), "branches have types p and q"},
	}
	for _, c := range cases {
		_, err := Check(Context{}, c.term)
		if err == nil || !strings.Contains(err.Error(), c.want) {
			t.Fatalf("got %v, want %q", err, c.want)
		}
	}
}

// Modus ponens as a term: from p and p -> q, get q. The context holds the
// two hypotheses, as the context of a goal does.
func TestModusPonens(t *testing.T) {
	g := Context{"hp": p, "hpq": Arrow(p, q)}
	got, err := Check(g, App(Var("hpq"), Var("hp")))
	if err != nil || !Equal(got, q) {
		t.Fatalf("got %v, %v", got, err)
	}
}

// The string form of a type, as the text prints it.
func TestString(t *testing.T) {
	if s := Arrow(Prod(p, q), Sum(q, p)).String(); s != "((p × q) -> (q + p))" {
		t.Fatalf("got %s", s)
	}
}

// The term asked for in the last exercise of Chapter 2: a proof of
// (p -> q) -> (p × r) -> (q × r).
func TestPairMap(t *testing.T) {
	// region pair-map
	term := Fun("f", Arrow(p, q), Fun("h", Prod(p, r),
		Pair(App(Var("f"), Fst(Var("h"))), Snd(Var("h")))))
	want := Arrow(Arrow(p, q), Arrow(Prod(p, r), Prod(q, r)))
	// endregion
	got, err := Check(Context{}, term)
	if err != nil || !Equal(got, want) {
		t.Fatalf("got %v, %v", got, err)
	}
}
