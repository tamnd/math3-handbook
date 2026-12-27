package fusion

import (
	"strings"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// A Named group has generators, written in cycles separated by semicolons.
type Named struct {
	Name   string
	Points int
	Gens   string
}

// Perms returns the generators as permutations.
func (g Named) Perms() []perm.Perm {
	var out []perm.Perm
	for _, s := range strings.Split(g.Gens, ";") {
		out = append(out, perm.MustParse(strings.TrimSpace(s), g.Points))
	}
	return out
}

// Opening lists the five groups of Section 5.1. In each of them the group
// D_4 is a Sylow 2-subgroup.
func Opening() []Named {
	return []Named{
		{"D_4", 4, "(1 2 3 4); (1 3)"},
		{"S_4", 4, "(1 2 3 4); (1 2)"},
		{"S_5", 5, "(1 2 3 4 5); (1 2)"},
		{"GL_3(2)", 7, "(1 2 3 4 5 6 7); (2 3)(4 7)"},
		{"A_6", 6, "(1 2 3 4 5); (4 5 6)"},
	}
}
