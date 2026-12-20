package cic

import (
	"fmt"
	"strconv"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/dept"
	"github.com/tamnd/math3-handbook/examples/F7/indt"
)

// Kind tells what a constant of the environment is.
type Kind int

const (
	Axiom Kind = iota
	Definition
	TypeFormer
	Constructor
	Recursor
)

// Const is an entry of the environment: an axiom c : A, a definition
// c : A := t, or a constant made by an inductive declaration.
type Const struct {
	Name   string
	Kind   Kind
	Type   Term
	Value  Term // the body of a definition
	Height int  // 1 + the largest height of a definition in the body
	Ind    *Ind // the inductive type of a type former, constructor or recursor
	Index  int  // the place of a constructor in its declaration
}

// Ind is a checked inductive declaration.
type Ind struct {
	Name    string
	Decl    *indt.Decl
	Params  int
	Indices int
	Level   int      // the sort of the type is Sort Level
	Ctors   []string // the full names T.c
	Types   []Term   // the types of the constructors, with the parameters
	Former  Term     // the type of T
}

// Env is a global environment: the constants in the order they were added,
// and a log of the checks.
type Env struct {
	consts map[string]*Const
	Order  []string
	Log    []string
}

// NewEnv gives the empty environment.
func NewEnv() *Env { return &Env{consts: map[string]*Const{}} }

func (e *Env) logf(format string, a ...any) { e.Log = append(e.Log, fmt.Sprintf(format, a...)) }

func (e *Env) has(x string) bool { _, ok := e.Lookup(x); return ok }

// Lookup finds a constant. A recursor is found under T.rec.{u}, with the
// level u of the sort of its motive; T.rec alone means u = 1, or u = 0 for
// a type in Prop. A type in Prop has no recursor with u > 0.
func (e *Env) Lookup(x string) (*Const, bool) {
	if c, ok := e.consts[x]; ok {
		return c, true
	}
	base, u := x, -1
	if i := strings.Index(x, ".{"); i > 0 && strings.HasSuffix(x, "}") {
		n, err := strconv.Atoi(x[i+2 : len(x)-1])
		if err != nil {
			return nil, false
		}
		base, u = x[:i], n
	}
	name, ok := strings.CutSuffix(base, ".rec")
	if !ok {
		return nil, false
	}
	c, ok := e.consts[name]
	if !ok || c.Kind != TypeFormer {
		return nil, false
	}
	ind := c.Ind
	switch {
	case ind.Level == 0 && u > 0:
		return nil, false // a type in Prop eliminates into Prop only
	case ind.Level == 0:
		u = 0
	case u < 0:
		u = 1
	}
	return &Const{Name: x, Kind: Recursor, Type: ind.RecType(u), Ind: ind}, true
}

// height is the height of the definitions in t.
func (e *Env) height(t Term) int {
	h := 0
	var walk func(Term)
	walk = func(t Term) {
		switch t := t.(type) {
		case *dept.Var:
			if c, ok := e.consts[t.Name]; ok && c.Kind == Definition {
				h = max(h, c.Height)
			}
		case *dept.App:
			walk(t.F)
			walk(t.Arg)
		case *dept.Pi:
			walk(t.A)
			walk(t.B)
		case *dept.Lam:
			walk(t.A)
			walk(t.Body)
		}
	}
	walk(t)
	return h
}

func (e *Env) put(c *Const) {
	e.consts[c.Name] = c
	e.Order = append(e.Order, c.Name)
}

// AddAxiom checks that A is a type and adds c : A.
func (e *Env) AddAxiom(c, a string) error {
	if e.has(c) {
		return fmt.Errorf("%s is already declared", c)
	}
	k := e.kernel()
	ta := P(a)
	if _, err := k.sortOf(nil, ta); err != nil {
		return fmt.Errorf("axiom %s: %v", c, err)
	}
	e.put(&Const{Name: c, Kind: Axiom, Type: ta})
	e.logf("axiom %s : %s", c, Show(ta))
	return nil
}

// AddDef checks ⊢ t : A and adds the definition c : A := t.
func (e *Env) AddDef(c, a, t string) error {
	if e.has(c) {
		return fmt.Errorf("%s is already declared", c)
	}
	k := e.kernel()
	ta, tt := P(a), P(t)
	if _, err := k.sortOf(nil, ta); err != nil {
		return fmt.Errorf("def %s: %v", c, err)
	}
	if err := k.Check(nil, tt, ta); err != nil {
		return fmt.Errorf("def %s: %v", c, err)
	}
	e.put(&Const{Name: c, Kind: Definition, Type: ta, Value: tt, Height: e.height(tt) + 1})
	e.logf("def %s : %s", c, Show(ta))
	return nil
}

// tyTerm turns a type of a declaration into a kernel term: Prop and Type
// are sorts, 0 is Nat.zero, and a + k with a numeral k is Nat.succ applied
// k times.
func tyTerm(t *indt.Ty) Term {
	if t.IsPi() {
		x := t.Name
		if x == "" {
			x = "_"
		}
		return &dept.Pi{X: x, A: tyTerm(t.Dom), B: tyTerm(t.Cod)}
	}
	if t.Head == "+" && len(t.Args) == 2 {
		k, err := strconv.Atoi(t.Args[1].Head)
		if err != nil {
			return app(v("Nat.add"), tyTerm(t.Args[0]), tyTerm(t.Args[1]))
		}
		r := tyTerm(t.Args[0])
		for range k {
			r = app(v("Nat.succ"), r)
		}
		return r
	}
	var h Term
	switch {
	case t.Head == "Prop":
		h = Sort(0)
	case t.Head == "Type":
		h = Sort(1)
	default:
		if n, err := strconv.Atoi(t.Head); err == nil {
			h = v("Nat.zero")
			for range n {
				h = app(v("Nat.succ"), h)
			}
		} else {
			h = v(t.Head)
		}
	}
	for _, a := range t.Args {
		h = app(h, tyTerm(a))
	}
	return h
}

func closeBinders(bs []indt.Binder, r Term) Term {
	for i := len(bs) - 1; i >= 0; i-- {
		r = &dept.Pi{X: bs[i].Name, A: tyTerm(bs[i].Ty), B: r}
	}
	return r
}

// AddInductive checks an inductive declaration and adds its type former,
// its constructors and its recursors. It checks that the type of T and of
// each constructor is well typed, that each constructor returns T with the
// parameters in place, that T is strictly positive, and that no argument of
// a constructor lives in a larger universe than T, unless T is in Prop.
func (e *Env) AddInductive(src string) (*Ind, error) {
	d, err := indt.ParseDecl(src)
	if err != nil {
		return nil, err
	}
	if e.has(d.Name) {
		return nil, fmt.Errorf("%s is already declared", d.Name)
	}
	k := e.kernel()
	former := closeBinders(d.Params, closeBinders(d.Indices, tyTerm(d.Sort)))
	if _, err := k.sortOf(nil, former); err != nil {
		return nil, fmt.Errorf("the type of %s: %v", d.Name, err)
	}
	s, ok := tyTerm(d.Sort).(*dept.Sort)
	if !ok {
		return nil, fmt.Errorf("%s does not end in a sort", d.Name)
	}
	ind := &Ind{Name: d.Name, Decl: d, Params: len(d.Params), Indices: len(d.Indices), Level: Level(s), Former: former}
	e.logf("inductive %s : %s", d.Name, Show(former))
	if err := indt.Positive(d); err != nil {
		return nil, fmt.Errorf("positivity: %v", err)
	}
	e.put(&Const{Name: d.Name, Kind: TypeFormer, Type: former, Ind: ind})
	undo := func() {
		delete(e.consts, d.Name)
		e.Order = e.Order[:len(e.Order)-1]
	}
	for _, c := range d.Ctors {
		ty := closeBinders(d.Params, tyTerm(c.Ty))
		if _, err := k.sortOf(nil, ty); err != nil {
			undo()
			return nil, fmt.Errorf("%s.%s: %v", d.Name, c.Name, err)
		}
		if err := e.universes(ind, ty); err != nil {
			undo()
			return nil, fmt.Errorf("%s.%s: %v", d.Name, c.Name, err)
		}
		ind.Ctors = append(ind.Ctors, d.Name+"."+c.Name)
		ind.Types = append(ind.Types, ty)
	}
	for i, c := range ind.Ctors {
		e.put(&Const{Name: c, Kind: Constructor, Type: ind.Types[i], Ind: ind, Index: i})
		e.logf("  constructor %s : %s", c, Show(ind.Types[i]))
	}
	u := 1
	if ind.Level == 0 {
		u = 0
	}
	e.logf("  recursor %s.rec.{%d} : %s", d.Name, u, Show(ind.RecType(u)))
	return ind, nil
}

// region cic-universes
// universes checks that each argument of the constructor type ty has a type
// in Sort l with l at most the level of T, when T is not in Prop.
func (e *Env) universes(ind *Ind, ty Term) error {
	if ind.Level == 0 {
		return nil
	}
	k := e.kernel()
	var ctx []Binding
	for i := 0; ; i++ {
		pi, ok := ty.(*dept.Pi)
		if !ok {
			return nil
		}
		l, err := k.sortOf(ctx, pi.A)
		if err != nil {
			return err
		}
		if i >= ind.Params && l > ind.Level {
			return fmt.Errorf("the argument %s : %s lives in %s, above %s", pi.X, Show(pi.A), Show(Sort(l)), Show(Sort(ind.Level)))
		}
		ctx = append(ctx, Binding{pi.X, pi.A})
		ty = pi.B
	}
}

// endregion

// binders strips n Π-binders off t.
func binders(t Term, n int) ([]Binding, Term) {
	var bs []Binding
	for len(bs) < n {
		pi := t.(*dept.Pi)
		bs = append(bs, Binding{pi.X, pi.A})
		t = pi.B
	}
	return bs, t
}

func piAll(t Term) ([]Binding, Term) {
	var bs []Binding
	for {
		pi, ok := t.(*dept.Pi)
		if !ok {
			return bs, t
		}
		bs = append(bs, Binding{pi.X, pi.A})
		t = pi.B
	}
}

func closeAll(bs []Binding, r Term) Term {
	for i := len(bs) - 1; i >= 0; i-- {
		r = &dept.Pi{X: bs[i].X, A: bs[i].A, B: r}
	}
	return r
}

func vars(bs []Binding) []Term {
	var ts []Term
	for _, b := range bs {
		ts = append(ts, v(b.X))
	}
	return ts
}

// RecType gives the type of T.rec.{u}: the parameters, the motive, one
// minor premise for each constructor, the indices and the major premise.
// Every argument is explicit, as in the kernel of Lean.
func (ind *Ind) RecType(u int) Term {
	ps, rest := binders(ind.Former, ind.Params)
	is, _ := binders(rest, ind.Indices)
	self := app(v(ind.Name), append(vars(ps), vars(is)...)...)
	motive := closeAll(is, &dept.Pi{X: "t", A: self, B: Sort(u)})
	bs := append(append([]Binding{}, ps...), Binding{"motive", motive})
	for i, c := range ind.Ctors {
		bs = append(bs, Binding{ind.Ctors[i][len(ind.Name)+1:], ind.minor(c, ind.Types[i])})
	}
	bs = append(bs, is...)
	bs = append(bs, Binding{"t", self})
	return closeAll(bs, app(v("motive"), append(vars(is), v("t"))...))
}

// minor gives the minor premise of the constructor c with the type ty: its
// arguments, an induction hypothesis for each recursive one, and the motive
// at c applied to the parameters and the arguments.
func (ind *Ind) minor(c string, ty Term) Term {
	ps, rest := binders(ty, ind.Params)
	args, res := piAll(rest)
	taken := map[string]bool{"motive": true, "t": true}
	for _, b := range append(append([]Binding{}, ps...), args...) {
		taken[b.X] = true
	}
	for i := range args {
		if args[i].X == "_" { // an unnamed argument gets a name, as in Lean
			args[i].X = fresh("a", func(x string) bool { return taken[x] })
			taken[args[i].X] = true
		}
	}
	bs := append([]Binding{}, args...)
	for _, a := range args {
		if !dept.Free(ind.Name, a.A) {
			continue
		}
		ys, r := piAll(a.A)
		_, ri := Spine(r)
		ih := app(v("motive"), append(append([]Term{}, ri[ind.Params:]...), app(v(a.X), vars(ys)...))...)
		bs = append(bs, Binding{a.X + "_ih", closeAll(ys, ih)})
	}
	_, resArgs := Spine(res)
	goal := app(v("motive"), append(append([]Term{}, resArgs[ind.Params:]...), app(v(c), append(vars(ps), vars(args)...)...))...)
	return closeAll(bs, goal)
}
