package dept

import (
	"fmt"
	"strings"
)

// Checker holds a signature of constants and definitions, and the log of
// the last run. Its sorts are Type and Kind, with Type : Kind.
type Checker struct {
	env   *Env            // each name to its value
	types *Env            // each name to its type
	used  map[string]bool // the names that are taken
	depth int
	Log   []string
}

func NewChecker() *Checker { return &Checker{used: map[string]bool{}} }

func (k *Checker) eval(t Term) Value { return Eval(k.env, t) }

func (k *Checker) show(v Value) string { return Show(Quote(k.used, v)) }

func (k *Checker) typeOf(x string) (Value, bool) {
	for e := k.types; e != nil; e = e.next {
		if e.x == x {
			return e.v, true
		}
	}
	return nil, false
}

// bind puts x : a in the context, with a fresh variable as its value, and
// gives the variable and the function that takes x out again.
func (k *Checker) bind(x string, a Value) (Value, func()) {
	y := Fresh(k.used, x)
	k.used[y] = true
	env, types := k.env, k.types
	v := &NVar{y}
	k.env, k.types = env.Extend(x, v), types.Extend(x, a)
	return v, func() { delete(k.used, y); k.env, k.types = env, types }
}

// Infer is the mode ⇒: it finds the type of t. The line for t goes into the
// log first, and the lines of its premises go under it.
func (k *Checker) Infer(t Term) (Value, error) {
	at := len(k.Log)
	k.Log = append(k.Log, "")
	k.depth++
	a, err := k.infer(t)
	k.depth--
	if err == nil {
		k.Log[at] = fmt.Sprintf("%sinfer %s ⇒ %s", strings.Repeat("  ", k.depth), Show(t), k.show(a))
	} else {
		k.Log[at] = fmt.Sprintf("%sinfer %s fails", strings.Repeat("  ", k.depth), Show(t))
	}
	return a, err
}

func (k *Checker) infer(t Term) (Value, error) {
	switch t := t.(type) {
	case *Var:
		if a, ok := k.typeOf(t.Name); ok {
			return a, nil
		}
		return nil, fmt.Errorf("dept: %s is not in the context", t.Name)
	case *Sort:
		if t.Name == "Type" {
			return &VSort{"Kind"}, nil
		}
		return nil, fmt.Errorf("dept: %s has no type", t.Name)
	case *Ann:
		if _, err := k.sortOf(t.A); err != nil {
			return nil, err
		}
		a := k.eval(t.A)
		return a, k.Check(t.T, a)
	case *App:
		f, err := k.Infer(t.F)
		if err != nil {
			return nil, err
		}
		pi, ok := f.(*VPi)
		if !ok {
			return nil, fmt.Errorf("dept: %s has type %s, not a Π-type", Show(t.F), k.show(f))
		}
		if err := k.Check(t.Arg, pi.A); err != nil {
			return nil, err
		}
		return pi.B(k.eval(t.Arg)), nil
	case *Pi:
		if _, err := k.sortOf(t.A); err != nil {
			return nil, err
		}
		_, done := k.bind(t.X, k.eval(t.A))
		defer done()
		s, err := k.sortOf(t.B)
		return &VSort{s}, err
	case *Sigma:
		s1, err := k.sortOf(t.A)
		if err != nil {
			return nil, err
		}
		_, done := k.bind(t.X, k.eval(t.A))
		defer done()
		s2, err := k.sortOf(t.B)
		if err == nil && (s1 != "Type" || s2 != "Type") {
			err = fmt.Errorf("dept: Σ needs both parts in Type")
		}
		return &VSort{"Type"}, err
	case *Fst, *Snd:
		var p Term
		if f, ok := t.(*Fst); ok {
			p = f.P
		} else {
			p = t.(*Snd).P
		}
		a, err := k.Infer(p)
		if err != nil {
			return nil, err
		}
		sg, ok := a.(*VSigma)
		if !ok {
			return nil, fmt.Errorf("dept: %s has type %s, not a Σ-type", Show(p), k.show(a))
		}
		if _, ok := t.(*Fst); ok {
			return sg.A, nil
		}
		return sg.B(First(k.eval(p))), nil
	}
	return nil, fmt.Errorf("dept: cannot infer a type for %s, give it one", Show(t))
}

// region dept-check
// Check is the mode ⇐: it tests t against the type a. A λ goes under a Π
// and a pair goes into a Σ; any other term changes mode, and its inferred
// type must be convertible with a.
func (k *Checker) Check(t Term, a Value) error {
	k.Log = append(k.Log, fmt.Sprintf("%scheck %s ⇐ %s", strings.Repeat("  ", k.depth), Show(t), k.show(a)))
	k.depth++
	defer func() { k.depth-- }()
	switch t := t.(type) {
	case *Lam:
		pi, ok := a.(*VPi)
		if ok && t.A == nil {
			x, done := k.bind(t.X, pi.A)
			defer done()
			return k.Check(t.Body, pi.B(x))
		}
	case *Pair:
		if sg, ok := a.(*VSigma); ok {
			if err := k.Check(t.L, sg.A); err != nil {
				return err
			}
			return k.Check(t.R, sg.B(k.eval(t.L)))
		}
	}
	b, err := k.Infer(t)
	if err != nil {
		return err
	}
	return k.conv(b, a)
}

// endregion

// conv decides the conversion A ≡ B: it reads both values back into normal
// forms and compares them up to bound names.
func (k *Checker) conv(a, b Value) error {
	na, nb := Quote(k.used, a), Quote(k.used, b)
	if !Alpha(na, nb) {
		k.Log = append(k.Log, fmt.Sprintf("%sconv %s ≢ %s", strings.Repeat("  ", k.depth), Show(na), Show(nb)))
		return fmt.Errorf("dept: %s and %s are not convertible", Show(na), Show(nb))
	}
	k.Log = append(k.Log, fmt.Sprintf("%sconv %s ≡ %s", strings.Repeat("  ", k.depth), Show(na), Show(nb)))
	return nil
}

// sortOf infers the type of a, which must be a sort.
func (k *Checker) sortOf(a Term) (string, error) {
	s, err := k.Infer(a)
	if err != nil {
		return "", err
	}
	if v, ok := s.(*VSort); ok {
		return v.Name, nil
	}
	return "", fmt.Errorf("dept: %s is not a type", Show(a))
}

// Run checks src against the type ty. It first tests that ty is a type, and
// keeps no log of that; when ty is not in normal form, the first line of the
// log gives its normal form.
func (k *Checker) Run(src, ty string) error {
	t, a := P(src), P(ty)
	if _, err := k.sortOf(a); err != nil {
		return err
	}
	k.Log = nil
	v := k.eval(a)
	if n := Quote(k.used, v); !Alpha(n, a) {
		k.Log = append(k.Log, fmt.Sprintf("nf %s = %s", Show(a), Show(n)))
	}
	return k.Check(t, v)
}

// Declare adds the constant x : ty, and Define adds x : ty := src.
func (k *Checker) Declare(x, ty string) error { return k.add(x, ty, "") }

func (k *Checker) Define(x, ty, src string) error { return k.add(x, ty, src) }

func (k *Checker) add(x, ty, src string) error {
	if k.used[x] {
		return fmt.Errorf("dept: %s is taken", x)
	}
	k.Log = nil
	a := P(ty)
	if _, err := k.sortOf(a); err != nil {
		return err
	}
	var v Value = &NVar{x}
	if src != "" {
		t := P(src)
		if err := k.Check(t, k.eval(a)); err != nil {
			return err
		}
		v = k.eval(t)
	}
	k.used[x] = true
	k.env, k.types = k.env.Extend(x, v), k.types.Extend(x, k.eval(a))
	return nil
}

// Vectors is the signature of the chapter's examples: the numbers and the
// vectors of numbers, indexed by their length.
func Vectors() *Checker {
	k := NewChecker()
	for _, d := range [][2]string{
		{"Nat", "Type"},
		{"zero", "Nat"},
		{"succ", "Nat → Nat"},
		{"Vec", "Nat → Type"},
		{"nil", "Vec zero"},
		{"cons", "Π(n : Nat). Nat → Vec n → Vec (succ n)"},
	} {
		if err := k.Declare(d[0], d[1]); err != nil {
			panic(err)
		}
	}
	if err := k.Define("one", "Nat", "succ zero"); err != nil {
		panic(err)
	}
	k.Log = nil
	return k
}
