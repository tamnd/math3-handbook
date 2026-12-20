package lkern

import (
	"fmt"
	"strings"
	"unicode"

	"github.com/tamnd/math3-handbook/examples/F7/cic"
	"github.com/tamnd/math3-handbook/examples/F7/dept"
)

// Translate turns a kernel expression of Lean into a term of the kernel of
// Chapter 9, with named variables. It accepts the fragment with closed
// levels and no literals or projections. A bound variable becomes the name
// of its binder, made fresh against the names in scope and the constants
// in used, and let x : A := v; b becomes the β-redex (λ(x : A). b) v.
func Translate(e Expr, used func(string) bool) (cic.Term, error) {
	return tr(e, nil, used)
}

func ident(s string) bool {
	for _, part := range strings.Split(s, ".") {
		rs := []rune(part)
		if len(rs) == 0 || unicode.IsDigit(rs[0]) {
			return false
		}
		for _, r := range rs {
			if !(unicode.IsLetter(r) || unicode.IsDigit(r) || r == '_' || r == '\'') || r == 'λ' || r == 'Π' {
				return false
			}
		}
	}
	return s != "Prop" && s != "Type" && s != "Sort"
}

// base gives a short name for a binder: the first part of a name such as
// a._@._internal._hyg.0, or x if that part is not a plain name.
func base(x string) string {
	b, _, _ := strings.Cut(x, ".")
	if !ident(b) {
		return "x"
	}
	return b
}

func tr(e Expr, scope []string, used func(string) bool) (cic.Term, error) {
	fresh := func(x string) string {
		y := base(x)
		for used(y) || contains(scope, y) {
			y += "'"
		}
		return y
	}
	switch e := e.(type) {
	case *BVar:
		if e.I >= len(scope) {
			return nil, fmt.Errorf("loose bound variable %d", e.I)
		}
		return &dept.Var{Name: scope[len(scope)-1-e.I]}, nil
	case *Sort:
		n, ok := e.L.Concrete()
		if !ok {
			return nil, fmt.Errorf("the level %s has parameters", e.L)
		}
		return cic.Sort(n), nil
	case *Const:
		if len(e.Us) > 0 {
			return nil, fmt.Errorf("%s has universe levels", e.Name)
		}
		if !ident(e.Name.String()) {
			return nil, fmt.Errorf("the name %s cannot be written for Chapter 9", e.Name)
		}
		return &dept.Var{Name: e.Name.String()}, nil
	case *App:
		f, err := tr(e.F, scope, used)
		if err != nil {
			return nil, err
		}
		a, err := tr(e.A, scope, used)
		return &dept.App{F: f, Arg: a}, err
	case *Lam, *Pi:
		x, ty, body := binderParts(e)
		a, err := tr(ty, scope, used)
		if err != nil {
			return nil, err
		}
		y := fresh(x)
		b, err := tr(body, append(scope, y), used)
		if err != nil {
			return nil, err
		}
		if _, ok := e.(*Lam); ok {
			return &dept.Lam{X: y, A: a, Body: b}, nil
		}
		return &dept.Pi{X: y, A: a, B: b}, nil
	case *Let:
		a, err := tr(e.Ty, scope, used)
		if err != nil {
			return nil, err
		}
		v, err := tr(e.Val, scope, used)
		if err != nil {
			return nil, err
		}
		y := fresh(e.X)
		b, err := tr(e.Body, append(scope, y), used)
		if err != nil {
			return nil, err
		}
		return &dept.App{F: &dept.Lam{X: y, A: a, Body: b}, Arg: v}, nil
	case *NatLit, *StrLit:
		return nil, fmt.Errorf("literals are not in the fragment")
	case *Proj:
		return nil, fmt.Errorf("projections are not in the fragment")
	}
	return nil, fmt.Errorf("unknown expression %T", e)
}

func binderParts(e Expr) (string, Expr, Expr) {
	if l, ok := e.(*Lam); ok {
		return l.X, l.Ty, l.Body
	}
	p := e.(*Pi)
	return p.X, p.Ty, p.Body
}

func contains(xs []string, x string) bool {
	for _, y := range xs {
		if y == x {
			return true
		}
	}
	return false
}

// Check replays the declarations of an export, in order, in the kernel of
// Chapter 9. An axiom is added after its type is checked to be a type. A
// definition, a theorem or an opaque constant is added after its value is
// checked against its type; the check is logged. Any other declaration, or
// a term outside the fragment, stops the replay with an error.
func Check(e *Env) ([]string, error) {
	env := cic.NewEnv()
	var log []string
	used := func(s string) bool { _, ok := e.ByName[s]; return ok }
	for _, d := range e.Decls {
		name := d.Name.String()
		if len(d.Params) > 0 {
			return log, fmt.Errorf("%s has universe parameters", name)
		}
		switch d.Kind {
		case Axiom, Def, Thm, Opaque:
		default:
			return log, fmt.Errorf("%s is a declaration of kind %s, not in the fragment", name, d.Kind)
		}
		ty, err := Translate(d.Type, used)
		if err != nil {
			return log, fmt.Errorf("%s: %v", name, err)
		}
		if d.Kind == Axiom {
			if err := env.AddAxiom(name, cic.Show(ty)); err != nil {
				return log, err
			}
			log = append(log, fmt.Sprintf("axiom %s : %s", name, cic.Show(ty)))
			continue
		}
		// region lkern-check
		val, err := Translate(d.Value, used)
		if err != nil {
			return log, fmt.Errorf("%s: %v", name, err)
		}
		k := cic.NewKernel(env)
		if err := k.Run(cic.Show(val), cic.Show(ty)); err != nil {
			return log, fmt.Errorf("%s %s rejected: %v", d.Kind, name, err)
		}
		log = append(log, fmt.Sprintf("%s %s : %s", d.Kind, name, cic.Show(ty)))
		for _, l := range k.Log {
			log = append(log, "  "+l)
		}
		// endregion
		if d.Kind == Opaque {
			err = env.AddAxiom(name, cic.Show(ty))
		} else {
			err = env.AddDef(name, cic.Show(ty), cic.Show(val))
		}
		if err != nil {
			return log, err
		}
	}
	return log, nil
}
