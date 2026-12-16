package efgame

import "testing"

// TestEliminateSentences checks that the output for a sentence has no variables and the truth value of the sentence
// in (ℚ, <), so that the theory of dense linear orders without endpoints decides it (Proposition prop:dfn-dlo-complete).
func TestEliminateSentences(t *testing.T) {
	cases := map[string]bool{
		"∀x ∃y (x < y)":                         true,
		"∃x ∀y (x = y ∨ x < y)":                 false,
		"∀x ∀y (x < y → ∃z (x < z ∧ z < y))":    true,
		"∃x ∃y (x < y ∧ ¬∃z (x < z ∧ z < y))":   false,
		"∀x ∀y (x < y ∨ (x = y ∨ y < x))":       true,
		"∃x ∃y (¬(x = y) ∧ ∀z (z < x ↔ z < y))": false,
	}
	for s, want := range cases {
		f := orders.MustParse(s)
		g := Eliminate(f)
		if len(g.Vars()) != 0 {
			t.Errorf("%s: output %s has variables", s, g)
		}
		if SatQ(f, map[string]float64{}) != want || SatQ(g, map[string]float64{}) != want {
			t.Errorf("%s: want %v, output %s", s, want, g)
		}
	}
}

// TestEliminateFormulas checks that the output has no quantifiers and is equivalent to the input in (ℚ, <) at each
// assignment of the values 0, 1, 2, 3 to the free variables, which gives each order of the variables.
func TestEliminateFormulas(t *testing.T) {
	inputs := []string{
		"∃z (x < z ∧ z < y)",
		"∀z (z < x → z < y)",
		"∃z (z < x ∧ (z < y ∧ ¬(z = x)))",
		"∃u ∀v (u < v → (v < x ∨ v = y))",
		"∀z (x < z ∨ z < y)",
		"∃z (z = x ∧ y < z)",
		"∃z ∃w ((x < z ∧ z < w) ∧ (w < y ∧ ¬(z = u)))",
		"¬∃z (x < z ∧ (z < y ∧ ∀w (w < z → (w < x ∨ w = x))))",
	}
	for _, s := range inputs {
		f := orders.MustParse(s)
		g := Eliminate(f)
		if g.QuantifierDepth() != 0 {
			t.Errorf("%s: output %s has quantifiers", s, g)
		}
		vars := f.FreeVars()
		vals := make([]int, len(vars))
		for {
			a := map[string]float64{}
			for i, x := range vars {
				a[x] = float64(vals[i])
			}
			if SatQ(f, a) != SatQ(g, a) {
				t.Errorf("%s and %s differ at %v", f, g, a)
			}
			i := 0
			for i < len(vals) && vals[i] == 3 {
				vals[i] = 0
				i++
			}
			if i == len(vals) {
				break
			}
			vals[i]++
		}
	}
}

// TestEliminateExample checks the output on the formula of the worked example in the text.
func TestEliminateExample(t *testing.T) {
	f := orders.MustParse("∃z (x < z ∧ z < y)")
	if got := Eliminate(f).String(); got != "x < y" {
		t.Errorf("output %s, want x < y", got)
	}
}
