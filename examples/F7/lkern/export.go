package lkern

import (
	"bufio"
	"encoding/json"
	"fmt"
	"io"
	"math/big"
	"strings"
)

// Kind is the kind of a declaration of an environment.
type Kind string

// The kinds of declaration that an export holds. An inductive record
// gives one Inductive declaration for each type, one Ctor for each
// constructor and one Rec for each recursor.
const (
	Axiom     Kind = "axiom"
	Def       Kind = "def"
	Thm       Kind = "theorem"
	Opaque    Kind = "opaque"
	Quot      Kind = "quot"
	Inductive Kind = "inductive"
	Ctor      Kind = "constructor"
	Rec       Kind = "recursor"
)

// Decl is a declaration: a name, level parameters and a type, with a value
// for a definition, a theorem or an opaque constant.
type Decl struct {
	Kind   Kind
	Name   Name
	Params []string
	Type   Expr
	Value  Expr
	Hint   string // for a definition: "abbrev", "opaque" or "regular h"
	Ctors  []Name // for an inductive type
	Rules  []Expr // for a recursor: the right side of each rule
	Unsafe bool
}

// Env is the environment that an export describes: its declarations in
// the order of the file, and an index by name.
type Env struct {
	Meta   string
	Decls  []*Decl
	ByName map[string]*Decl
	Lines  int
}

// Find gives the declaration with the name s.
func (e *Env) Find(s string) (*Decl, bool) {
	d, ok := e.ByName[s]
	return d, ok
}

// reader holds the three tables of an export: names, levels and
// expressions, each indexed by the number that the file gives it.
type reader struct {
	names  map[int]Name
	levels map[int]*Level
	exprs  map[int]Expr
	env    *Env
}

type rec = map[string]json.RawMessage

// region lkern-read
// Read reads an export in the format of lean4export 3.1, one JSON object
// a line, in which each line refers only to numbers of earlier lines.
func Read(r io.Reader) (*Env, error) {
	rd := &reader{
		names:  map[int]Name{0: {}},
		levels: map[int]*Level{0: {Op: "zero"}},
		exprs:  map[int]Expr{},
		env:    &Env{ByName: map[string]*Decl{}},
	}
	sc := bufio.NewScanner(r)
	sc.Buffer(make([]byte, 1<<20), 1<<26)
	for sc.Scan() {
		rd.env.Lines++
		line := strings.TrimSpace(sc.Text())
		if line == "" {
			continue
		}
		var o rec
		if err := json.Unmarshal([]byte(line), &o); err != nil {
			return nil, fmt.Errorf("line %d: %v", rd.env.Lines, err)
		}
		if err := rd.line(o); err != nil {
			return nil, fmt.Errorf("line %d: %v", rd.env.Lines, err)
		}
	}
	return rd.env, sc.Err()
}

// endregion

func num(m json.RawMessage) (int, error) {
	var n int
	err := json.Unmarshal(m, &n)
	return n, err
}

func (rd *reader) line(o rec) error {
	if m, ok := o["meta"]; ok {
		rd.env.Meta = string(m)
		return nil
	}
	if i, ok := o["in"]; ok {
		n, err := num(i)
		if err != nil {
			return err
		}
		return rd.name(n, o)
	}
	if i, ok := o["il"]; ok {
		n, err := num(i)
		if err != nil {
			return err
		}
		return rd.level(n, o)
	}
	if i, ok := o["ie"]; ok {
		n, err := num(i)
		if err != nil {
			return err
		}
		e, err := rd.expr(o)
		if err != nil {
			return err
		}
		rd.exprs[n] = e
		return nil
	}
	return rd.decl(o)
}

func (rd *reader) getName(m json.RawMessage) (Name, error) {
	i, err := num(m)
	if err != nil {
		return Name{}, err
	}
	n, ok := rd.names[i]
	if !ok {
		return Name{}, fmt.Errorf("unknown name %d", i)
	}
	return n, nil
}

func (rd *reader) getLevel(i int) (*Level, error) {
	l, ok := rd.levels[i]
	if !ok {
		return nil, fmt.Errorf("unknown level %d", i)
	}
	return l, nil
}

func (rd *reader) getExpr(m json.RawMessage) (Expr, error) {
	i, err := num(m)
	if err != nil {
		return nil, err
	}
	e, ok := rd.exprs[i]
	if !ok {
		return nil, fmt.Errorf("unknown expression %d", i)
	}
	return e, nil
}

func (rd *reader) name(i int, o rec) error {
	var s struct {
		Pre int     `json:"pre"`
		Str *string `json:"str"`
		I   *int    `json:"i"`
	}
	body, ok := o["str"]
	if !ok {
		body, ok = o["num"]
	}
	if !ok {
		return fmt.Errorf("name %d: no str or num", i)
	}
	if err := json.Unmarshal(body, &s); err != nil {
		return err
	}
	pre, ok := rd.names[s.Pre]
	if !ok {
		return fmt.Errorf("unknown name %d", s.Pre)
	}
	parts := append(append([]Part{}, pre.Parts...), Part{})
	switch {
	case s.Str != nil:
		parts[len(parts)-1].S = *s.Str
	case s.I != nil:
		parts[len(parts)-1] = Part{N: *s.I, IsNum: true}
	}
	rd.names[i] = Name{Parts: parts}
	return nil
}

func (rd *reader) level(i int, o rec) error {
	var l *Level
	switch {
	case o["succ"] != nil:
		j, err := num(o["succ"])
		if err != nil {
			return err
		}
		a, err := rd.getLevel(j)
		if err != nil {
			return err
		}
		l = &Level{Op: "succ", L: a}
	case o["max"] != nil || o["imax"] != nil:
		op, raw := "max", o["max"]
		if raw == nil {
			op, raw = "imax", o["imax"]
		}
		var ab [2]int
		if err := json.Unmarshal(raw, &ab); err != nil {
			return err
		}
		a, err := rd.getLevel(ab[0])
		if err != nil {
			return err
		}
		b, err := rd.getLevel(ab[1])
		if err != nil {
			return err
		}
		l = &Level{Op: op, L: a, M: b}
	case o["param"] != nil:
		n, err := rd.getName(o["param"])
		if err != nil {
			return err
		}
		l = &Level{Op: "param", U: n.String()}
	default:
		return fmt.Errorf("level %d: unknown form", i)
	}
	rd.levels[i] = l
	return nil
}

type binder struct {
	Name  json.RawMessage `json:"name"`
	Type  json.RawMessage `json:"type"`
	Body  json.RawMessage `json:"body"`
	Value json.RawMessage `json:"value"`
	Info  string          `json:"binderInfo"`
}

func (rd *reader) expr(o rec) (Expr, error) {
	switch {
	case o["bvar"] != nil:
		n, err := num(o["bvar"])
		return &BVar{I: n}, err
	case o["sort"] != nil:
		n, err := num(o["sort"])
		if err != nil {
			return nil, err
		}
		l, err := rd.getLevel(n)
		return &Sort{L: l}, err
	case o["const"] != nil:
		var c struct {
			Name json.RawMessage `json:"name"`
			Us   []int           `json:"us"`
		}
		if err := json.Unmarshal(o["const"], &c); err != nil {
			return nil, err
		}
		n, err := rd.getName(c.Name)
		if err != nil {
			return nil, err
		}
		k := &Const{Name: n}
		for _, u := range c.Us {
			l, err := rd.getLevel(u)
			if err != nil {
				return nil, err
			}
			k.Us = append(k.Us, l)
		}
		return k, nil
	case o["app"] != nil:
		var a struct{ Fn, Arg json.RawMessage }
		if err := json.Unmarshal(o["app"], &a); err != nil {
			return nil, err
		}
		f, err := rd.getExpr(a.Fn)
		if err != nil {
			return nil, err
		}
		x, err := rd.getExpr(a.Arg)
		return &App{F: f, A: x}, err
	case o["lam"] != nil || o["forallE"] != nil || o["letE"] != nil:
		raw, kind := o["lam"], "lam"
		if raw == nil {
			raw, kind = o["forallE"], "forallE"
		}
		if raw == nil {
			raw, kind = o["letE"], "letE"
		}
		var b binder
		if err := json.Unmarshal(raw, &b); err != nil {
			return nil, err
		}
		n, err := rd.getName(b.Name)
		if err != nil {
			return nil, err
		}
		ty, err := rd.getExpr(b.Type)
		if err != nil {
			return nil, err
		}
		body, err := rd.getExpr(b.Body)
		if err != nil {
			return nil, err
		}
		switch kind {
		case "lam":
			return &Lam{X: n.String(), Ty: ty, Body: body, Info: b.Info}, nil
		case "forallE":
			return &Pi{X: n.String(), Ty: ty, Body: body, Info: b.Info}, nil
		}
		val, err := rd.getExpr(b.Value)
		return &Let{X: n.String(), Ty: ty, Val: val, Body: body}, err
	case o["natVal"] != nil:
		var s string
		if err := json.Unmarshal(o["natVal"], &s); err != nil {
			return nil, err
		}
		n, ok := new(big.Int).SetString(s, 10)
		if !ok {
			return nil, fmt.Errorf("bad natVal %q", s)
		}
		return &NatLit{N: n}, nil
	case o["strVal"] != nil:
		var s string
		err := json.Unmarshal(o["strVal"], &s)
		return &StrLit{S: s}, err
	case o["proj"] != nil:
		var p struct {
			TypeName json.RawMessage `json:"typeName"`
			Idx      int             `json:"idx"`
			Struct   json.RawMessage `json:"struct"`
		}
		if err := json.Unmarshal(o["proj"], &p); err != nil {
			return nil, err
		}
		n, err := rd.getName(p.TypeName)
		if err != nil {
			return nil, err
		}
		e, err := rd.getExpr(p.Struct)
		return &Proj{Struct: n, Idx: p.Idx, E: e}, err
	case o["mdata"] != nil:
		var m struct {
			Expr json.RawMessage `json:"expr"`
		}
		if err := json.Unmarshal(o["mdata"], &m); err != nil {
			return nil, err
		}
		return rd.getExpr(m.Expr) // metadata does not matter to the kernel
	}
	return nil, fmt.Errorf("unknown expression")
}

type declRec struct {
	Name     json.RawMessage   `json:"name"`
	Params   []json.RawMessage `json:"levelParams"`
	Type     json.RawMessage   `json:"type"`
	Value    json.RawMessage   `json:"value"`
	Hints    json.RawMessage   `json:"hints"`
	Kind     string            `json:"kind"`
	Ctors    []json.RawMessage `json:"ctors"`
	IsUnsafe bool              `json:"isUnsafe"`
	Safety   string            `json:"safety"`
	Rules    []struct {
		Rhs json.RawMessage `json:"rhs"`
	} `json:"rules"`
}

func (rd *reader) mkDecl(k Kind, r declRec) (*Decl, error) {
	n, err := rd.getName(r.Name)
	if err != nil {
		return nil, err
	}
	d := &Decl{Kind: k, Name: n, Unsafe: r.IsUnsafe || r.Safety == "unsafe"}
	for _, p := range r.Params {
		u, err := rd.getName(p)
		if err != nil {
			return nil, err
		}
		d.Params = append(d.Params, u.String())
	}
	if d.Type, err = rd.getExpr(r.Type); err != nil {
		return nil, err
	}
	if r.Value != nil {
		if d.Value, err = rd.getExpr(r.Value); err != nil {
			return nil, err
		}
	}
	if r.Hints != nil {
		var s string
		var h struct{ Regular int }
		switch {
		case json.Unmarshal(r.Hints, &s) == nil:
			d.Hint = s
		case json.Unmarshal(r.Hints, &h) == nil:
			d.Hint = fmt.Sprintf("regular %d", h.Regular)
		}
	}
	for _, c := range r.Ctors {
		if cn, err := rd.getName(c); err == nil {
			d.Ctors = append(d.Ctors, cn)
		}
	}
	for _, ru := range r.Rules {
		e, err := rd.getExpr(ru.Rhs)
		if err != nil {
			return nil, err
		}
		d.Rules = append(d.Rules, e)
	}
	return d, nil
}

func (rd *reader) add(d *Decl) error {
	s := d.Name.String()
	if _, ok := rd.env.ByName[s]; ok {
		return fmt.Errorf("%s is declared twice", s)
	}
	rd.env.ByName[s] = d
	rd.env.Decls = append(rd.env.Decls, d)
	return nil
}

func (rd *reader) decl(o rec) error {
	for _, k := range []struct {
		key  string
		kind Kind
	}{{"axiom", Axiom}, {"def", Def}, {"thm", Thm}, {"opaque", Opaque}, {"quot", Quot}} {
		raw, ok := o[k.key]
		if !ok {
			continue
		}
		var r declRec
		if err := json.Unmarshal(raw, &r); err != nil {
			return err
		}
		d, err := rd.mkDecl(k.kind, r)
		if err != nil {
			return err
		}
		return rd.add(d)
	}
	raw, ok := o["inductive"]
	if !ok {
		return fmt.Errorf("unknown record")
	}
	var ind struct {
		Types []declRec `json:"types"`
		Ctors []declRec `json:"ctors"`
		Recs  []declRec `json:"recs"`
	}
	if err := json.Unmarshal(raw, &ind); err != nil {
		return err
	}
	for _, g := range []struct {
		rs   []declRec
		kind Kind
	}{{ind.Types, Inductive}, {ind.Ctors, Ctor}, {ind.Recs, Rec}} {
		for _, r := range g.rs {
			d, err := rd.mkDecl(g.kind, r)
			if err != nil {
				return err
			}
			if err := rd.add(d); err != nil {
				return err
			}
		}
	}
	return nil
}
