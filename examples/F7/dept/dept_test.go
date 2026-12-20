package dept

import (
	"testing"
)

// subst is t[x := u], renaming bound variables that would capture.
func subst(t Term, x string, u Term) Term {
	under := func(y string, body Term) (string, Term) {
		if y == x {
			return y, body
		}
		if Free(y, u) && Free(x, body) {
			used := map[string]bool{x: true}
			names(u, used)
			names(body, used)
			z := Fresh(used, y)
			return z, subst(subst(body, y, &Var{z}), x, u)
		}
		return y, subst(body, x, u)
	}
	switch t := t.(type) {
	case *Var:
		if t.Name == x {
			return u
		}
		return t
	case *Sort:
		return t
	case *Lam:
		var a Term
		if t.A != nil {
			a = subst(t.A, x, u)
		}
		y, b := under(t.X, t.Body)
		return &Lam{y, a, b}
	case *Pi:
		y, b := under(t.X, t.B)
		return &Pi{y, subst(t.A, x, u), b}
	case *Sigma:
		y, b := under(t.X, t.B)
		return &Sigma{y, subst(t.A, x, u), b}
	case *App:
		return &App{subst(t.F, x, u), subst(t.Arg, x, u)}
	case *Pair:
		return &Pair{subst(t.L, x, u), subst(t.R, x, u)}
	case *Fst:
		return &Fst{subst(t.P, x, u)}
	case *Snd:
		return &Snd{subst(t.P, x, u)}
	case *Ann:
		return subst(t.T, x, u)
	}
	panic("subst")
}

// step does one leftmost outermost step, and tells whether there was one.
func step(t Term) (Term, bool) {
	switch t := t.(type) {
	case *App:
		if l, ok := t.F.(*Lam); ok {
			return subst(l.Body, l.X, t.Arg), true
		}
		if f, ok := step(t.F); ok {
			return &App{f, t.Arg}, true
		}
		if a, ok := step(t.Arg); ok {
			return &App{t.F, a}, true
		}
	case *Fst:
		if p, ok := t.P.(*Pair); ok {
			return p.L, true
		}
		if p, ok := step(t.P); ok {
			return &Fst{p}, true
		}
	case *Snd:
		if p, ok := t.P.(*Pair); ok {
			return p.R, true
		}
		if p, ok := step(t.P); ok {
			return &Snd{p}, true
		}
	case *Ann:
		return t.T, true
	case *Lam:
		if t.A != nil {
			if a, ok := step(t.A); ok {
				return &Lam{t.X, a, t.Body}, true
			}
		}
		if b, ok := step(t.Body); ok {
			return &Lam{t.X, t.A, b}, true
		}
	case *Pi:
		if a, ok := step(t.A); ok {
			return &Pi{t.X, a, t.B}, true
		}
		if b, ok := step(t.B); ok {
			return &Pi{t.X, t.A, b}, true
		}
	case *Sigma:
		if a, ok := step(t.A); ok {
			return &Sigma{t.X, a, t.B}, true
		}
		if b, ok := step(t.B); ok {
			return &Sigma{t.X, t.A, b}, true
		}
	case *Pair:
		if a, ok := step(t.L); ok {
			return &Pair{a, t.R}, true
		}
		if b, ok := step(t.R); ok {
			return &Pair{t.L, b}, true
		}
	}
	return t, false
}

// NbE gives the same normal form as leftmost reduction, up to bound names.
func TestNormalizeAgainstReduction(t *testing.T) {
	c := func(n int) string {
		s := "x"
		for i := 0; i < n; i++ {
			s = "f (" + s + ")"
		}
		return "(λf x. " + s + ")"
	}
	plus := "(λm n f x. m f (n f x))"
	times := "(λm n f. m (n f))"
	for _, src := range []string{
		"(λf x. f (f x)) (λy. succ y)",
		plus + " " + c(2) + " " + c(3),
		times + " " + c(2) + " " + c(3),
		"(λx y. x) y",
		"(λx y z. x z (y z)) (λa b. a) (λa b. a)",
		"λp. (snd p, fst p)",
		"fst (snd ((λq. (q, (q, q))) w))",
		"Π(A : Type). (λB. B → B) A",
		"λ(x : (λT. T) A). (λy. y) x",
	} {
		m := P(src)
		for i := 0; i < 10000; i++ {
			n, ok := step(m)
			if !ok {
				break
			}
			m = n
		}
		if got := Normalize(P(src)); !Alpha(got, m) {
			t.Errorf("%s: NbE gives %s, reduction gives %s", src, Show(got), Show(m))
		}
	}
}

// Show and Parse are inverse on the printed forms.
func TestShowParse(t *testing.T) {
	for _, src := range []string{
		"Π(n : Nat). Vec n → Vec (succ n)",
		"Σ(n : Nat). Vec n × Nat",
		"λp. (snd p, fst p)",
		"(λm. succ m : Nat → Nat) zero",
		"λ(B : *). B → B",
		"(A → B) → A × B → C",
	} {
		if got := Show(P(src)); got != src {
			t.Errorf("Show(Parse(%q)) = %q", src, got)
		}
	}
}

// A cube test passes in a corner exactly when the corner has its rule.
func TestCube(t *testing.T) {
	need := [][2]string{{"*", "*"}, {"□", "*"}, {"*", "□"}, {"□", "□"}}
	names := map[string]bool{}
	for _, s := range Cube() {
		names[s.Name] = true
		for i, src := range CubeTests {
			_, err := s.Infer([][2]string{{"A", "*"}}, src)
			_, has := s.Rules[need[i]]
			if (err == nil) != has {
				t.Errorf("%s on %s: err %v, rule %v", src, s.Name, err, has)
			}
		}
	}
	if len(names) != 8 {
		t.Errorf("%d distinct corners, want 8", len(names))
	}
}

// Subject reduction on the examples: the normal form of a well-typed term
// checks against the same type.
func TestSubjectReduction(t *testing.T) {
	for _, c := range [][2]string{
		{"λn v. cons n zero v", "Π(n : Nat). Vec n → Vec (succ n)"},
		{"(one, cons zero zero nil)", "Σ(n : Nat). Vec n"},
		{"(λv. cons zero zero v : Vec zero → Vec one) nil", "Vec ((λm. succ m : Nat → Nat) zero)"},
		{"(λA x. x : Π(A : Type). A → A) Nat zero", "Nat"},
		{"snd ((zero, nil) : Σ(n : Nat). Vec n)", "Vec zero"},
	} {
		k := Vectors()
		if err := k.Run(c[0], c[1]); err != nil {
			t.Errorf("%s: %v", c[0], err)
			continue
		}
		n := Show(Quote(map[string]bool{"one": true}, Eval(k.env, P(c[0]))))
		if err := k.Run(n, c[1]); err != nil {
			t.Errorf("%s, normal form %s: %v", c[0], n, err)
		}
	}
}

// Terms that the checker must refuse.
func TestRefuse(t *testing.T) {
	for _, c := range [][2]string{
		{"(zero, nil)", "Σ(n : Nat). Vec (succ n)"},
		{"λx. x", "Nat"},
		{"cons zero nil", "Vec one"},
		{"Kind", "Kind"},
		{"zero", "Σ(A : Type). A"},
	} {
		if err := Vectors().Run(c[0], c[1]); err == nil {
			t.Errorf("%s ⇐ %s passes", c[0], c[1])
		}
	}
}
