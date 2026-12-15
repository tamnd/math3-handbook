package nd

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F2/formula"
)

var bot = formula.Falsum()

// part is the left part of f when left is true, and its right part otherwise.
func part(f *formula.Formula, left bool) *formula.Formula {
	if left {
		return f.A
	}
	return f.B
}

// Check checks a derivation by Algorithm alg:pnd-check and returns its open assumptions. It walks the tree from the
// root to the leaves and keeps in scope, for each label, the formula that a rule below discharges under that label.
// An assumption whose label is in scope must be that formula, and it is discharged; any other assumption is open.
// Label 0 marks an assumption that no rule discharges. Each node is visited once.
func Check(d *Derivation) ([]*formula.Formula, error) {
	// region check
	var open []*formula.Formula
	scope := map[int]*formula.Formula{}
	var walk func(d *Derivation) error
	// under walks d with the label l in scope for the formula f, and then restores the scope
	under := func(d *Derivation, l int, f *formula.Formula) error {
		if l == 0 {
			return fmt.Errorf("nd: label 0 cannot be discharged")
		}
		old, had := scope[l]
		scope[l] = f
		err := walk(d)
		if had {
			scope[l] = old
		} else {
			delete(scope, l)
		}
		return err
	}
	walk = func(d *Derivation) error {
		c := Norm(d.Concl)
		s := make([]*formula.Formula, len(d.Sub))
		for i, p := range d.Sub {
			s[i] = Norm(p.Concl)
		}
		bad := func() error { return fmt.Errorf("nd: the rule %s does not give %s", d.Rule, d.Concl) }
		switch d.Rule {
		case "hyp":
			if f, ok := scope[d.Labels[0]]; ok {
				if !formula.Equal(f, c) {
					return fmt.Errorf("nd: the assumption %s has label %d, which discharges %s", d.Concl,
						d.Labels[0], f)
				}
				return nil
			}
			open = append(open, d.Concl)
			return nil
		case "andI":
			if !formula.Equal(c, formula.Conj(s[0], s[1])) {
				return bad()
			}
		case "andE1", "andE2":
			if s[0].Kind != formula.And || !formula.Equal(c, part(s[0], d.Rule == "andE1")) {
				return bad()
			}
		case "impI":
			if c.Kind != formula.Imp || !formula.Equal(c.B, s[0]) {
				return bad()
			}
			return under(d.Sub[0], d.Labels[0], c.A)
		case "impE":
			if !formula.Equal(s[0], formula.Impl(s[1], c)) {
				return bad()
			}
		case "orI1", "orI2":
			if c.Kind != formula.Or || !formula.Equal(s[0], part(c, d.Rule == "orI1")) {
				return bad()
			}
		case "orE":
			if s[0].Kind != formula.Or || !formula.Equal(s[1], c) || !formula.Equal(s[2], c) {
				return bad()
			}
			if err := walk(d.Sub[0]); err != nil {
				return err
			}
			if err := under(d.Sub[1], d.Labels[0], s[0].A); err != nil {
				return err
			}
			return under(d.Sub[2], d.Labels[1], s[0].B)
		case "botE":
			if !formula.Equal(s[0], bot) {
				return bad()
			}
		case "raa":
			if !formula.Equal(s[0], bot) {
				return bad()
			}
			return under(d.Sub[0], d.Labels[0], formula.Impl(c, bot))
		}
		for _, p := range d.Sub {
			if err := walk(p); err != nil {
				return err
			}
		}
		return nil
	}
	err := walk(d)
	// endregion
	return open, err
}

// Derives checks that d is a derivation of phi whose open assumptions all lie in gamma, that is, that d shows
// gamma ⊢ phi (Definition def:pnd-derivable).
func Derives(d *Derivation, gamma []*formula.Formula, phi *formula.Formula) error {
	open, err := Check(d)
	if err != nil {
		return err
	}
	if !Same(d.Concl, phi) {
		return fmt.Errorf("nd: the derivation ends with %s, not %s", d.Concl, phi)
	}
	for _, a := range open {
		found := false
		for _, g := range gamma {
			found = found || Same(a, g)
		}
		if !found {
			return fmt.Errorf("nd: the open assumption %s is not in the list", a)
		}
	}
	return nil
}
