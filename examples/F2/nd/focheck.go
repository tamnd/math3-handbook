package nd

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

// fpart is the left part of f when left is true, and its right part otherwise.
func fpart(f *fol.Formula, left bool) *fol.Formula {
	if left {
		return f.A
	}
	return f.B
}

// A condition is an eigenvariable condition in force during the walk: the rule allI or exE and its variable.
type condition struct {
	rule, x string
}

// CheckFO checks a first-order derivation by Algorithm alg:fnd-eigenvariable and returns its open assumptions. It
// walks the tree from the root as Check does. Each step of allI and exE puts its eigenvariable condition in force for
// its premise, and each label in scope records how many conditions were in force when its rule took it. An
// assumption is open in the premise of each condition that came into force after its label, or after the root when
// the assumption is open in the whole derivation, and the eigenvariable of each such condition must not be free in it.
func CheckFO(d *FODerivation) ([]*fol.Formula, error) {
	type entry struct {
		f *fol.Formula
		k int // the number of conditions in force when the rule took the label
	}
	var open []*fol.Formula
	scope := map[int]entry{}
	// region fcheck
	var conds []condition
	// test checks the open assumption f against the conditions that came into force after the first k
	test := func(f *fol.Formula, k int) error {
		for _, c := range conds[k:] {
			if f.IsFree(c.x) {
				return fmt.Errorf("nd: %s on %s breaks the eigenvariable condition: %s is free in the open "+
					"assumption %s", c.rule, c.x, c.x, f)
			}
		}
		return nil
	}
	// endregion
	var walk func(d *FODerivation) error
	under := func(d *FODerivation, l int, f *fol.Formula) error {
		if l == 0 {
			return fmt.Errorf("nd: label 0 cannot be discharged")
		}
		old, had := scope[l]
		scope[l] = entry{f, len(conds)}
		err := walk(d)
		if had {
			scope[l] = old
		} else {
			delete(scope, l)
		}
		return err
	}
	// with walks d with one more condition in force
	with := func(d *FODerivation, rule, x string, l int, f *fol.Formula) error {
		conds = append(conds, condition{rule, x})
		var err error
		if f == nil {
			err = walk(d)
		} else {
			err = under(d, l, f)
		}
		conds = conds[:len(conds)-1]
		return err
	}
	walk = func(d *FODerivation) error {
		c := NormFO(d.Concl)
		s := make([]*fol.Formula, len(d.Sub))
		for i, p := range d.Sub {
			s[i] = NormFO(p.Concl)
		}
		bad := func() error { return fmt.Errorf("nd: the rule %s does not give %s", d.Rule, d.Concl) }
		switch d.Rule {
		case "hyp":
			if e, ok := scope[d.Labels[0]]; ok {
				if !fol.Equal(e.f, c) {
					return fmt.Errorf("nd: the assumption %s has label %d, which discharges %s", d.Concl,
						d.Labels[0], e.f)
				}
				return test(c, e.k)
			}
			open = append(open, d.Concl)
			return test(c, 0)
		case "andI":
			if !fol.Equal(c, fol.Conj(s[0], s[1])) {
				return bad()
			}
		case "andE1", "andE2":
			if s[0].Kind != fol.And || !fol.Equal(c, fpart(s[0], d.Rule == "andE1")) {
				return bad()
			}
		case "impI":
			if c.Kind != fol.Imp || !fol.Equal(c.B, s[0]) {
				return bad()
			}
			return under(d.Sub[0], d.Labels[0], c.A)
		case "impE":
			if !fol.Equal(s[0], fol.Impl(s[1], c)) {
				return bad()
			}
		case "orI1", "orI2":
			if c.Kind != fol.Or || !fol.Equal(s[0], fpart(c, d.Rule == "orI1")) {
				return bad()
			}
		case "orE":
			if s[0].Kind != fol.Or || !fol.Equal(s[1], c) || !fol.Equal(s[2], c) {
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
			if s[0].Kind != fol.Bot {
				return bad()
			}
		case "raa":
			if s[0].Kind != fol.Bot {
				return bad()
			}
			return under(d.Sub[0], d.Labels[0], fol.Impl(c, fol.Falsum()))
		// region quantifiers
		case "allI": // ∀x φ from φ; x is not free in an open assumption of the premise
			if c.Kind != fol.All || !fol.Equal(c.A, s[0]) {
				return bad()
			}
			return with(d.Sub[0], "allI", c.Var, 0, nil)
		case "allE": // φ[t/x] from ∀x φ, for a term t substitutable for x in φ
			if s[0].Kind != fol.All {
				return bad()
			}
			if _, ok := Instance(s[0].A, s[0].Var, c); !ok {
				return bad()
			}
		case "exI": // ∃x φ from φ[t/x], for a term t substitutable for x in φ
			if c.Kind != fol.Ex {
				return bad()
			}
			if _, ok := Instance(c.A, c.Var, s[0]); !ok {
				return bad()
			}
		case "exE": // ψ from ∃x φ and a derivation of ψ from [φ]; x is not free in ψ nor in another open assumption
			if s[0].Kind != fol.Ex || !fol.Equal(s[1], c) {
				return bad()
			}
			x := s[0].Var
			if c.IsFree(x) {
				return fmt.Errorf("nd: exE on %s breaks the eigenvariable condition: %s is free in the "+
					"conclusion %s", x, x, d.Concl)
			}
			if err := walk(d.Sub[0]); err != nil {
				return err
			}
			return with(d.Sub[1], "exE", x, d.Labels[0], s[0].A)
		case "eqI": // t = t
			if c.Kind != fol.Eq || !fol.EqualTerms(c.Args[0], c.Args[1]) {
				return bad()
			}
		case "eqE": // φ[u/x] from t = u and φ[t/x]
			if s[0].Kind != fol.Eq || !Rewrites(s[1], c, s[0].Args[0], s[0].Args[1]) {
				return bad()
			}
			// endregion
		}
		for _, p := range d.Sub {
			if err := walk(p); err != nil {
				return err
			}
		}
		return nil
	}
	err := walk(d)
	return open, err
}
