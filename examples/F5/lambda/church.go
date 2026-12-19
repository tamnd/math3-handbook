package lambda

import "fmt"

// region church
// Numeral returns the Church numeral c_n = λf x. f (f (... (f x))), with
// n applications of f (def:lcalc-church-numeral).
func Numeral(n int) *Term {
	body := Var(0)
	for range n {
		body = App(Var(1), body)
	}
	return Lam("f", Lam("x", body))
}

// Int returns n when t is the numeral c_n, up to α-equivalence, and false
// when t is not a numeral.
func Int(t *Term) (int, bool) {
	if t.Kind != KLam || t.F.Kind != KLam {
		return 0, false
	}
	n, u := 0, t.F.F
	for ; u.Kind == KApp && u.F.Kind == KVar && u.F.I == 1; u = u.A {
		n++
	}
	return n, u.Kind == KVar && u.I == 0
}

// endregion church

// Defs are the terms of the chapter, in order; each may use the ones
// before it. Std holds them, parsed, together with the numerals c0, ...,
// c9 (prop:lcalc-arithmetic, prop:lcalc-predecessor, prop:lcalc-y-combinator).
var Defs = [][2]string{
	{"I", `λx. x`},
	{"K", `λx y. x`},
	{"S", `λx y z. x z (y z)`},
	{"omega", `λx. x x`},
	{"Omega", `omega omega`},
	{"succ", `λn f x. f (n f x)`},
	{"add", `λm n f x. m f (n f x)`},
	{"mult", `λm n f. m (n f)`},
	{"exp", `λm n. n m`},
	{"true", `λx y. x`},
	{"false", `λx y. y`},
	{"if", `λb x y. b x y`},
	{"and", `λp q. p q p`},
	{"iszero", `λn. n (λz. false) true`},
	{"pair", `λx y p. p x y`},
	{"fst", `λp. p true`},
	{"snd", `λp. p false`},
	{"next", `λp. pair (snd p) (succ (snd p))`},
	{"pred", `λn. fst (n next (pair c0 c0))`},
	{"Y", `λf. (λx. f (x x)) (λx. f (x x))`},
	{"Theta", `(λx f. f (x x f)) (λx f. f (x x f))`},
	{"F", `λf n. if (iszero n) c1 (mult n (f (pred n)))`},
	{"fact", `Y F`},
	{"ack", `λm. m (λf n. n f (f c1)) succ`},
}

// Std maps the names of Defs, and c0, ..., c9, to their terms.
var Std = map[string]*Term{}

func init() {
	for n := range 10 {
		Std[fmt.Sprintf("c%d", n)] = Numeral(n)
	}
	for _, d := range Defs {
		Std[d[0]] = MustParse(d[1])
	}
}

// MustParse parses src with the terms of Std, and panics on an error.
func MustParse(src string) *Term {
	t, err := Parse(src, Std)
	if err != nil {
		panic(fmt.Sprintf("%s: %v", src, err))
	}
	return t
}
