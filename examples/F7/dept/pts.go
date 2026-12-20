package dept

import (
	"fmt"
	"strings"
)

// PTS is a pure type system: its sorts are the names in Axioms and Rules,
// an axiom s1 : s2 types a sort, and a rule (s1, s2, s3) lets Π(x : A). B
// live in s3 when A lives in s1 and B in s2.
type PTS struct {
	Name   string
	Axioms map[string]string
	Rules  map[[2]string]string
}

type ptsRun struct {
	spec  *PTS
	types map[string]Value // the type of each variable, by its own name
	used  map[string]bool
}

// Infer gives the type of t in the context decls, a list of x : A. Each λ
// must carry its domain, as in λ(x : A). b.
func (s *PTS) Infer(decls [][2]string, t string) (string, error) {
	r := &ptsRun{s, map[string]Value{}, map[string]bool{}}
	for _, d := range decls {
		if _, err := r.sortOf(nil, P(d[1])); err != nil {
			return "", err
		}
		r.types[d[0]], r.used[d[0]] = Eval(nil, P(d[1])), true
	}
	a, err := r.infer(nil, P(t))
	if err != nil {
		return "", err
	}
	return Show(Quote(r.used, a)), nil
}

func (r *ptsRun) infer(env *Env, t Term) (Value, error) {
	switch t := t.(type) {
	case *Sort:
		if s, ok := r.spec.Axioms[t.Name]; ok {
			return &VSort{s}, nil
		}
		return nil, fmt.Errorf("no axiom for %s", t.Name)
	case *Var:
		if v, ok := env.lookup(t.Name).(*NVar); ok {
			if a, ok := r.types[v.Name]; ok {
				return a, nil
			}
		}
		return nil, fmt.Errorf("%s is not in the context", t.Name)
	// region dept-pts
	case *Pi:
		s1, err := r.sortOf(env, t.A)
		if err != nil {
			return nil, err
		}
		env2, done := r.bind(env, t.X, Eval(env, t.A))
		defer done()
		s2, err := r.sortOf(env2, t.B)
		if err != nil {
			return nil, err
		}
		if s3, ok := r.spec.Rules[[2]string{s1, s2}]; ok {
			return &VSort{s3}, nil
		}
		return nil, fmt.Errorf("no rule (%s, %s)", s1, s2)
	// endregion
	case *Lam:
		if t.A == nil {
			return nil, fmt.Errorf("λ%s has no domain", t.X)
		}
		a := Eval(env, t.A)
		env2, done := r.bind(env, t.X, a)
		defer done()
		b, err := r.infer(env2, t.Body)
		if err != nil {
			return nil, err
		}
		y := env2.v.(*NVar).Name
		pi := &Pi{y, Quote(r.used, a), Quote(r.used, b)}
		if _, err := r.sortOf(nil, pi); err != nil {
			return nil, err
		}
		return Eval(nil, pi), nil
	case *App:
		f, err := r.infer(env, t.F)
		if err != nil {
			return nil, err
		}
		pi, ok := f.(*VPi)
		if !ok {
			return nil, fmt.Errorf("%s is not a function", Show(t.F))
		}
		a, err := r.infer(env, t.Arg)
		if err != nil {
			return nil, err
		}
		if !Alpha(Quote(r.used, a), Quote(r.used, pi.A)) {
			return nil, fmt.Errorf("%s does not fit %s", Show(t.Arg), Show(Quote(r.used, pi.A)))
		}
		return pi.B(Eval(env, t.Arg)), nil
	}
	return nil, fmt.Errorf("%s is not a PTS term", Show(t))
}

func (r *ptsRun) sortOf(env *Env, a Term) (string, error) {
	s, err := r.infer(env, a)
	if err != nil {
		return "", err
	}
	if v, ok := s.(*VSort); ok {
		return v.Name, nil
	}
	return "", fmt.Errorf("%s is not a type", Show(a))
}

// bind gives x a fresh variable y of type a, keyed by y so that read-back
// terms, which name y, can be checked again.
func (r *ptsRun) bind(env *Env, x string, a Value) (*Env, func()) {
	y := Fresh(r.used, x)
	r.used[y], r.types[y] = true, a
	return env.Extend(x, &NVar{y}), func() { delete(r.used, y); delete(r.types, y) }
}

// Corner gives the system of the λ-cube with the rules (*, *) and the rules
// named by its flags: (□, *) for terms that depend on types, (*, □) for
// types that depend on terms, (□, □) for types that depend on types.
func Corner(poly, dep, oper bool) *PTS {
	rules := map[[2]string]string{{"*", "*"}: "*"}
	name := "λ"
	if dep {
		rules[[2]string{"*", "□"}] = "□"
		name += "P"
	}
	if poly {
		rules[[2]string{"□", "*"}] = "*"
		name += "2"
	}
	if oper {
		rules[[2]string{"□", "□"}] = "□"
		name += "ω"
		if !poly {
			name += "_"
		}
	}
	switch name {
	case "λ":
		name = "λ→"
	case "λP2ω":
		name = "λC"
	case "λ2ω":
		name = "λω"
	}
	return &PTS{name, map[string]string{"*": "□"}, rules}
}

// Cube lists the eight corners, from λ→ up to λC.
func Cube() []*PTS {
	var c []*PTS
	for _, f := range [][3]bool{{false, false, false}, {true, false, false}, {false, false, true}, {true, false, true},
		{false, true, false}, {true, true, false}, {false, true, true}, {true, true, true}} {
		c = append(c, Corner(f[0], f[1], f[2]))
	}
	return c
}

// CubeTests are four terms in the context A : *. The i-th one needs the
// i-th rule of (*, *), (□, *), (*, □), (□, □), and the first one only.
var CubeTests = []string{"λ(x : A). x", "λ(B : *). λ(x : B). x", "λ(x : A). A", "λ(B : *). B → B"}

// LeanSorts is a finite part of the sorts of Lean as a PTS: Prop is
// impredicative, and the levels Type0, Type1, Type2 take the larger level.
func LeanSorts() *PTS {
	s := &PTS{"Lean", map[string]string{"Prop": "Type0", "Type0": "Type1", "Type1": "Type2"}, map[[2]string]string{}}
	all := []string{"Prop", "Type0", "Type1", "Type2"}
	for i, a := range all {
		for j, b := range all {
			switch {
			case b == "Prop":
				s.Rules[[2]string{a, b}] = "Prop"
			default:
				s.Rules[[2]string{a, b}] = all[max(i, j)]
			}
		}
	}
	return s
}

// Table runs the cube tests on each corner, one row per corner.
func Table() []string {
	var rows []string
	for _, s := range Cube() {
		var cells []string
		for _, t := range CubeTests {
			if _, err := s.Infer([][2]string{{"A", "*"}}, t); err == nil {
				cells = append(cells, fmt.Sprintf("%-6s", "yes"))
			} else {
				cells = append(cells, fmt.Sprintf("%-6s", "no"))
			}
		}
		rows = append(rows, strings.TrimRight(fmt.Sprintf("%-6s%s", s.Name, strings.Join(cells, "")), " "))
	}
	return rows
}
