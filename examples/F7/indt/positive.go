package indt

import "fmt"

// region indt-positivity
// Positive checks that d is strictly positive. The error names the first
// bad occurrence.
func Positive(d *Decl) error {
	for _, c := range d.Ctors {
		args, res := d.Args(c)
		if err := d.self(res); err != nil {
			return fmt.Errorf("%s.%s returns %s: %v", d.Name, c.Name, res, err)
		}
		for i, a := range args {
			if err := d.strict(a.Ty); err != nil {
				return fmt.Errorf("%s.%s, argument %d of type %s: %v", d.Name, c.Name, i+1, a.Ty, err)
			}
		}
	}
	return nil
}

// strict accepts a type in which T does not occur, and a type
// (y1 : B1) → ... → (yk : Bk) → T ... in which T occurs in no Bj.
func (d *Decl) strict(a *Ty) error {
	if !Occurs(d.Name, a) {
		return nil
	}
	bs, res := Spine(a)
	for _, b := range bs {
		if Occurs(d.Name, b.Ty) {
			return fmt.Errorf("%s occurs to the left of an arrow, in %s", d.Name, b.Ty)
		}
	}
	return d.self(res)
}

// endregion

// self accepts T p1 ... pk i1 ... im with the parameters in their places and
// no T in the indices.
func (d *Decl) self(t *Ty) error {
	if t.Head != d.Name {
		return fmt.Errorf("%s occurs inside an argument of %s, in %s", d.Name, t.Head, t)
	}
	if len(t.Args) != len(d.Params)+len(d.Indices) {
		return fmt.Errorf("%s has %d arguments, not %d", d.Name, len(t.Args), len(d.Params)+len(d.Indices))
	}
	for i, p := range d.Params {
		if a := t.Args[i]; a.IsPi() || a.Head != p.Name || len(a.Args) > 0 {
			return fmt.Errorf("the parameter %s is replaced by %s", p.Name, a)
		}
	}
	for _, a := range t.Args[len(d.Params):] {
		if Occurs(d.Name, a) {
			return fmt.Errorf("%s occurs in the index %s", d.Name, a)
		}
	}
	return nil
}
