// Package girsn has the programs of F7 Type Theory, Chapter 6: the length
// ν(M) of the longest reduction of a term, the test for neutral terms, and
// the conditions CR1 to CR3 checked on a finite set of terms.
package girsn

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

// region girsn-longest
// Longest computes ν(M) = 0 for a normal M, and ν(M) = 1 + max ν(M') over the
// one-step reducts M' of M. The memo table keeps ν of each term met, so a term
// that many reductions reach is searched once. Terms keeps the size of the table.
type Longest struct {
	memo   map[string]int
	active map[string]bool
	Limit  int // the largest number of terms to search
}

func NewLongest(limit int) *Longest {
	return &Longest{memo: map[string]int{}, active: map[string]bool{}, Limit: limit}
}

// Nu gives ν(m), or an error if a reduction of m comes back to a term on
// the current path, so that m is not strongly normalizing, or if the search
// meets more than Limit terms.
func (l *Longest) Nu(m *ulc.Term) (int, error) {
	k := ulc.Key(m)
	if v, ok := l.memo[k]; ok {
		return v, nil
	}
	if l.active[k] {
		return 0, fmt.Errorf("a cycle at %s", ulc.Show(m))
	}
	if len(l.memo)+len(l.active) >= l.Limit {
		return 0, fmt.Errorf("more than %d terms", l.Limit)
	}
	l.active[k] = true
	v := 0
	for _, n := range ulc.Reducts(m, false) {
		w, err := l.Nu(n)
		if err != nil {
			return 0, err
		}
		v = max(v, w+1)
	}
	delete(l.active, k)
	l.memo[k] = v
	return v, nil
}

// endregion

// Terms gives the number of terms in the memo table.
func (l *Longest) Terms() int { return len(l.memo) }
