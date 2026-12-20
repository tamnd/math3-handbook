package indt

import (
	"fmt"
	"strings"
)

// Decl is an inductive declaration: a name, parameters, the indices and the
// sort read off from its type, and the constructors with their types.
type Decl struct {
	Name    string
	Params  []Binder
	Indices []Binder
	Sort    *Ty
	Ctors   []Ctor
}

// Ctor is a constructor and its type, without the parameters.
type Ctor struct {
	Name string
	Ty   *Ty
}

// ParseDecl reads a declaration in the form
//
//	inductive Vec (α : Type) : Nat → Type
//	| nil : Vec α 0
//	| cons : (a : α) → {n : Nat} → (v : Vec α n) → Vec α (n + 1)
//
// on one line or more. Without a type after the parameters the sort is Type.
func ParseDecl(src string) (*Decl, error) {
	p := &parser{toks: lex(src)}
	if err := p.expect("inductive"); err != nil {
		return nil, err
	}
	d := &Decl{Name: p.peek(0)}
	if !ident(d.Name) {
		return nil, fmt.Errorf("want a name, got %q", d.Name)
	}
	p.i++
	for p.binder() {
		bs, err := p.group()
		if err != nil {
			return nil, err
		}
		d.Params = append(d.Params, bs...)
	}
	t := Name("Type")
	if p.peek(0) == ":" {
		p.i++
		var err error
		if t, err = p.ty(); err != nil {
			return nil, err
		}
	}
	d.Indices, d.Sort = Spine(t)
	for i := range d.Indices {
		if d.Indices[i].Name == "" {
			d.Indices[i].Name = fresh("a", i)
		}
	}
	for p.peek(0) == "|" {
		p.i++
		c := Ctor{Name: p.peek(0)}
		p.i++
		if err := p.expect(":"); err != nil {
			return nil, err
		}
		ct, err := p.ty()
		if err != nil {
			return nil, err
		}
		c.Ty = ct
		d.Ctors = append(d.Ctors, c)
	}
	if p.i < len(p.toks) {
		return nil, fmt.Errorf("unexpected %q", p.peek(0))
	}
	return d, nil
}

// fresh gives the names a, a_1, a_2, ... that Lean gives to unnamed binders.
func fresh(x string, i int) string {
	if i == 0 {
		return x
	}
	return fmt.Sprintf("%s_%d", x, i)
}

// MustDecl parses a declaration and panics on an error.
func MustDecl(src string) *Decl {
	d, err := ParseDecl(src)
	if err != nil {
		panic(err)
	}
	return d
}

// Args gives the arguments of the constructor c, with a name for each one,
// and the type that c returns.
func (d *Decl) Args(c Ctor) ([]Binder, *Ty) {
	return named(c.Ty)
}

// Self builds the type T p1 ... pk i1 ... im of the declaration at the
// given indices.
func (d *Decl) Self(indices []*Ty) *Ty {
	var args []*Ty
	for _, p := range d.Params {
		args = append(args, Name(p.Name))
	}
	return App(d.Name, append(args, indices...)...)
}

// String prints the declaration in the syntax of ParseDecl, one constructor
// to a line.
func (d *Decl) String() string {
	var b strings.Builder
	b.WriteString("inductive " + d.Name)
	for _, p := range d.Params {
		fmt.Fprintf(&b, " (%s : %s)", p.Name, p.Ty)
	}
	fmt.Fprintf(&b, " : %s", Close(d.Indices, d.Sort))
	for _, c := range d.Ctors {
		fmt.Fprintf(&b, "\n| %s : %s", c.Name, c.Ty)
	}
	return b.String()
}

// Chapter holds the declarations of the chapter, by name.
var Chapter = map[string]string{
	"Nat":   "inductive Nat | zero : Nat | succ : (n : Nat) → Nat",
	"Bool":  "inductive Bool | false : Bool | true : Bool",
	"Empty": "inductive Empty",
	"List":  "inductive List (α : Type) | nil : List α | cons : (head : α) → (tail : List α) → List α",
	"Tree":  "inductive Tree (α : Type) | leaf : Tree α | node : (l : Tree α) → (a : α) → (r : Tree α) → Tree α",
	"Ord":   "inductive Ord | zero : Ord | succ : (o : Ord) → Ord | lim : (f : Nat → Ord) → Ord",
	"W":     "inductive W (α : Type) (β : α → Type) | mk : (a : α) → (f : β a → W α β) → W α β",
	"Vec":   "inductive Vec (α : Type) : Nat → Type | nil : Vec α 0 | cons : (a : α) → {n : Nat} → (v : Vec α n) → Vec α (n + 1)",
	"Fin":   "inductive Fin : Nat → Type | zero : {n : Nat} → Fin (n + 1) | succ : {n : Nat} → (i : Fin n) → Fin (n + 1)",
	"Ev":    "inductive Ev : Nat → Prop | zero : Ev 0 | add_two : (n : Nat) → (h : Ev n) → Ev (n + 2)",
	"Point": "inductive Point | mk : (x : Nat) → (y : Nat) → Point",
	"D":     "inductive D | lam : (f : D → D) → D",
	"Bad":   "inductive Bad : Prop | mk : (Bad → False) → Bad",
	"P":     "inductive P | mk : ((P → Bool) → Bool) → P",
	"Rose":  "inductive Rose | node : (cs : List Rose) → Rose",
	"Acc":   "inductive Acc (α : Type) (r : α → α → Prop) : α → Prop | intro : (x : α) → (h : (y : α) → r y x → Acc α r y) → Acc α r x",
}

// Names lists the keys of Chapter in the order of the chapter.
var Names = []string{"Nat", "Bool", "Empty", "List", "Tree", "Ord", "W", "Vec", "Fin", "Ev", "Point", "Acc", "D", "Bad", "P", "Rose"}
