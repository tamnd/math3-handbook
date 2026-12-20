package univ

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/dept"
)

// TypeInType is the pure type system λ* with the one sort * and the axiom
// * : *. It is the system of Martin-Löf's first type theory and of a Lean
// with Type : Type.
func TypeInType() *dept.PTS {
	return &dept.PTS{Name: "λ*", Axioms: map[string]string{"*": "*"},
		Rules: map[[2]string]string{{"*", "*"}: "*"}}
}

// HurkensDefs are the definitions of Hurkens's paradox, in order. Each one
// may use the ones before it; Expand writes them out.
var HurkensDefs = [][2]string{
	{"Bot", "Π(q : *). q"},
	{"U", "Π(X : *). ((((X → *) → *) → X) → (X → *) → *)"},
	{"tau", "λ(t : (U → *) → *). λ(X : *). λ(f : ((X → *) → *) → X). λ(p : X → *). t (λ(x : U). p (f (x X f)))"},
	{"sigma", "λ(s : U). s U tau"},
	{"Delta", "λ(y : U). (Π(p : U → *). sigma y p → p (tau (sigma y))) → Bot"},
	{"Omega", "tau (λ(p : U → *). Π(x : U). sigma x p → p x)"},
	{"lemma1", "λ(p : U → *). λ(h1 : Π(x : U). sigma x p → p x). h1 Omega (λ(x : U). h1 (tau (sigma x)))"},
	{"lemma2", "λ(h0 : Π(p : U → *). (Π(x : U). sigma x p → p x) → p Omega). h0 Delta (λ(x : U). λ(h2 : sigma x Delta). λ(h3 : Π(p : U → *). sigma x p → p (tau (sigma x))). h3 Delta h2 (λ(p : U → *). h3 (λ(y : U). p (tau (sigma y))))) (λ(p : U → *). h0 (λ(y : U). p (tau (sigma y))))"},
	{"paradox", "lemma2 lemma1"},
}

// LambdaU is the pure type system λU⁻ of Hurkens, with Type0, Type1, Type2
// for the sorts *, □, △: the axioms * : □ and □ : △, and the rules (*, *),
// (□, *), (□, □) and (△, □). Each sort has a type, but no sort has itself.
func LambdaU() *dept.PTS {
	return &dept.PTS{Name: "λU⁻", Axioms: map[string]string{"Type0": "Type1", "Type1": "Type2"},
		Rules: map[[2]string]string{{"Type0", "Type0"}: "Type0", {"Type1", "Type0"}: "Type0",
			{"Type1", "Type1"}: "Type1", {"Type2", "Type1"}: "Type1"}}
}

// InLambdaU writes a definition for λU⁻: * becomes Type0, and the binder X,
// which ranges over types, gets the sort □, that is Type1.
func InLambdaU(src string) string {
	return strings.ReplaceAll(strings.ReplaceAll(src, "*", "Type0"), "X : Type0", "X : Type1")
}

// Expand replaces each defined name in src by its definition, written out.
// With lu set it uses the definitions for λU⁻.
func Expand(src string, lu bool) dept.Term {
	t := dept.P(src)
	for i := len(HurkensDefs) - 1; i >= 0; i-- {
		d := HurkensDefs[i][1]
		if lu {
			d = InLambdaU(d)
		}
		t = Subst(t, HurkensDefs[i][0], dept.P(d))
	}
	return t
}

// Size counts the nodes of a term.
func Size(t dept.Term) int {
	switch t := t.(type) {
	case *dept.Pi:
		return 1 + Size(t.A) + Size(t.B)
	case *dept.Lam:
		n := 1 + Size(t.Body)
		if t.A != nil {
			n += Size(t.A)
		}
		return n
	case *dept.App:
		return 1 + Size(t.F) + Size(t.Arg)
	}
	return 1
}

// Subst gives t[x := s], renaming bound variables that would capture.
func Subst(t dept.Term, x string, s dept.Term) dept.Term {
	switch t := t.(type) {
	case *dept.Var:
		if t.Name == x {
			return s
		}
		return t
	case *dept.App:
		return &dept.App{F: Subst(t.F, x, s), Arg: Subst(t.Arg, x, s)}
	case *dept.Pi:
		y, b := bind(t.X, t.B, x, s)
		return &dept.Pi{X: y, A: Subst(t.A, x, s), B: b}
	case *dept.Lam:
		y, b := bind(t.X, t.Body, x, s)
		var a dept.Term
		if t.A != nil {
			a = Subst(t.A, x, s)
		}
		return &dept.Lam{X: y, A: a, Body: b}
	}
	return t
}

func bind(y string, body dept.Term, x string, s dept.Term) (string, dept.Term) {
	if y == x || !dept.Free(x, body) {
		return y, body
	}
	if !dept.Free(y, s) {
		return y, Subst(body, x, s)
	}
	z := y
	for dept.Free(z, s) || dept.Free(z, body) {
		z += "'"
	}
	return z, Subst(Subst(body, y, &dept.Var{Name: z}), x, s)
}

// Step contracts the leftmost outermost β-redex of t, if there is one.
func Step(t dept.Term) (dept.Term, bool) {
	switch t := t.(type) {
	case *dept.App:
		if l, ok := t.F.(*dept.Lam); ok {
			return Subst(l.Body, l.X, t.Arg), true
		}
		if f, ok := Step(t.F); ok {
			return &dept.App{F: f, Arg: t.Arg}, true
		}
		if a, ok := Step(t.Arg); ok {
			return &dept.App{F: t.F, Arg: a}, true
		}
	case *dept.Lam:
		if t.A != nil {
			if a, ok := Step(t.A); ok {
				return &dept.Lam{X: t.X, A: a, Body: t.Body}, true
			}
		}
		if b, ok := Step(t.Body); ok {
			return &dept.Lam{X: t.X, A: t.A, Body: b}, true
		}
	case *dept.Pi:
		if a, ok := Step(t.A); ok {
			return &dept.Pi{X: t.X, A: a, B: t.B}, true
		}
		if b, ok := Step(t.B); ok {
			return &dept.Pi{X: t.X, A: t.A, B: b}, true
		}
	}
	return t, false
}

// Hurkens types the paradox in λ*, λU⁻ and λC, then runs normal-order
// reduction on it for at most limit steps. The trace gives the types, the
// size of the term every report steps, and how the run ended.
func Hurkens(limit, report int) []string {
	var out []string
	t := Expand("paradox", false)
	ty, err := TypeInType().Infer(nil, dept.Show(t))
	if err != nil {
		return append(out, "λ*: "+err.Error())
	}
	out = append(out, fmt.Sprintf("λ*: paradox : %s (size %d)", ty, Size(t)))
	if ty, err := LambdaU().Infer(nil, dept.Show(Expand("paradox", true))); err != nil {
		out = append(out, "λU⁻: "+err.Error())
	} else {
		out = append(out, "λU⁻: paradox : "+ty)
	}
	if _, err := dept.Cube()[7].Infer(nil, dept.Show(t)); err != nil {
		out = append(out, "λC: "+err.Error())
	}
	// region univ-hurkens
	for n := 1; n <= limit; n++ {
		u, ok := Step(t)
		if !ok {
			return append(out, fmt.Sprintf("normal form after %d steps", n-1))
		}
		t = u
		if n%report == 0 {
			out = append(out, fmt.Sprintf("step %d: size %d", n, Size(t)))
		}
	}
	return append(out, fmt.Sprintf("no normal form within %d steps", limit))
	// endregion
}

// Defs prints the definitions, one to a line.
func Defs() []string {
	var out []string
	for _, d := range HurkensDefs {
		out = append(out, fmt.Sprintf("%-7s := %s", d[0], d[1]))
	}
	return out
}
