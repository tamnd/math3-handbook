package tstr

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/F7/stlc"
)

// TestPredicted checks the rule for equal numerals against the model.
func TestPredicted(t *testing.T) {
	for k := 1; k <= 3; k++ {
		s := Model{K: k}
		for m := 0; m <= 14; m++ {
			for n := m + 1; n <= 16; n++ {
				if got, want := s.SameNumeral(m, n), Predicted(k, m, n); got != want {
					t.Errorf("k=%d: numerals %d and %d: model %v, rule %v", k, m, n, got, want)
				}
			}
		}
	}
}

// TestCard checks Card against the length of Elems.
func TestCard(t *testing.T) {
	for _, src := range []string{"o", "o→o", "(o→o)→o", "o×o→o+o", "(o→o)→o→o"} {
		s := Model{K: 2}
		a := stlc.MustType(src)
		if c := s.Card(a); c.Int64() != int64(len(s.Elems(a))) {
			t.Errorf("%s: Card %v, %d elements", src, c, len(s.Elems(a)))
		}
	}
}

// TestSound runs every term of Chapter 2 through the models with 1, 2 and
// 3 elements.
func TestSound(t *testing.T) {
	for k := 1; k <= 3; k++ {
		for _, x := range Terms {
			if _, _, _, err := (Model{K: k}).Sound(x.G, x.M); err != nil {
				t.Error(err)
			}
		}
	}
}
