package indt

import (
	"fmt"
	"strings"
)

// Motive gives the type of the motive: (i1 : I1) → ... → T p i → Sort u, or
// → Prop for a declaration in Prop. Chapter 10 says when a proposition may
// eliminate into other sorts.
func (d *Decl) Motive() *Ty {
	var is []*Ty
	for _, b := range d.Indices {
		is = append(is, Name(b.Name))
	}
	s := App("Sort", Name("u"))
	if d.Sort.Head == "Prop" {
		s = Name("Prop")
	}
	return Close(d.Indices, Pi("t", d.Self(is), s))
}

// indices gives the indices of a type T p1 ... pk i1 ... im.
func (d *Decl) indices(t *Ty) []*Ty { return t.Args[len(d.Params):] }

// Recursive tells whether an argument mentions T, so that it gets an
// induction hypothesis. In a strictly positive declaration it then has the
// form (y1 : B1) → ... → T p i.
func (d *Decl) Recursive(a Binder) bool { return Occurs(d.Name, a.Ty) }

// ctorApp builds c x1 ... xn with the explicit arguments of c; Lean leaves
// out the parameters and the implicit arguments when it prints.
func (d *Decl) ctorApp(c Ctor, args []Binder) *Ty {
	var xs []*Ty
	for _, a := range args {
		if !a.Implicit {
			xs = append(xs, Name(a.Name))
		}
	}
	return App(d.Name+"."+c.Name, xs...)
}

// region indt-recursor
// Minor gives the case of the recursor for the constructor c: its arguments,
// a hypothesis for each recursive one, and the motive at c.
func (d *Decl) Minor(c Ctor) *Ty {
	args, res := d.Args(c)
	bs := append([]Binder{}, args...)
	for _, a := range args {
		if !d.Recursive(a) {
			continue
		}
		ys, r := named(a.Ty)
		var yv []*Ty
		for _, y := range ys {
			yv = append(yv, Name(y.Name))
		}
		ih := App("motive", append(d.indices(r), App(a.Name, yv...))...)
		bs = append(bs, Binder{Name: a.Name + "_ih", Ty: Close(ys, ih)})
	}
	goal := App("motive", append(d.indices(res), d.ctorApp(c, args))...)
	return Close(bs, goal)
}

// endregion

// Recursor gives the type of T.rec: the parameters, the motive, one case for
// each constructor, then the indices and the major premise t.
func (d *Decl) Recursor() *Ty {
	var bs []Binder
	for _, p := range d.Params {
		bs = append(bs, Binder{p.Name, p.Ty, true})
	}
	bs = append(bs, Binder{"motive", d.Motive(), true})
	for _, c := range d.Ctors {
		bs = append(bs, Binder{c.Name, d.Minor(c), false})
	}
	var is []*Ty
	for _, b := range d.Indices {
		bs = append(bs, Binder{b.Name, b.Ty, true})
		is = append(is, Name(b.Name))
	}
	bs = append(bs, Binder{"t", d.Self(is), false})
	return Close(bs, App("motive", append(is, Name("t"))...))
}

// named is Spine with the names a, a_1, ... for the unnamed binders.
func named(t *Ty) ([]Binder, *Ty) {
	bs, r := Spine(t)
	k := 0
	for i := range bs {
		if bs[i].Name == "" {
			bs[i].Name = fresh("a", k)
			k++
		}
	}
	return bs, r
}

// Iota gives the ι-rule of each constructor. The cases are named after the
// constructors, and the parameters, the motive and the indices are left out.
func (d *Decl) Iota() []string {
	var cases []string
	for _, c := range d.Ctors {
		cases = append(cases, c.Name)
	}
	rec := d.Name + ".rec " + strings.Join(append(cases, ""), " ")
	var rules []string
	for _, c := range d.Ctors {
		args, _ := d.Args(c)
		lhs := rec + show(d.ctorApp(c, args), 2)
		rhs := []string{c.Name}
		for _, a := range args {
			if !a.Implicit {
				rhs = append(rhs, a.Name)
			}
		}
		for _, a := range args {
			if !d.Recursive(a) {
				continue
			}
			ys, _ := named(a.Ty)
			if len(ys) == 0 {
				rhs = append(rhs, "("+rec+a.Name+")")
				continue
			}
			var yv []string
			for _, b := range ys {
				yv = append(yv, b.Name)
			}
			y := strings.Join(yv, " ")
			rhs = append(rhs, fmt.Sprintf("(fun %s => %s(%s %s))", y, rec, a.Name, y))
		}
		rules = append(rules, lhs+" ⟶ "+strings.Join(rhs, " "))
	}
	return rules
}
