package girsn

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

// region girsn-neutral
// Neutral tells whether m is neutral: a variable or an application, and not
// an abstraction. Put in front of an argument, a neutral term makes no redex.
func Neutral(m *ulc.Term) bool { return m.Kind != ulc.Lam }

// Universe is a finite set of strongly normalizing terms that is closed under
// one-step reduction: Next[i] lists the reducts of Terms[i], and Nu[i] is ν.
type Universe struct {
	Terms []*ulc.Term
	Next  [][]int
	Nu    []int
}

// Check tests CR2 and CR3 for the subset r of u, where r[i] says whether
// Terms[i] is in it. CR1 holds since every term of u is strongly normalizing.
// It gives "" when r passes, or the first failure.
func (u *Universe) Check(r []bool) string {
	for i, m := range u.Terms {
		all := true
		for _, j := range u.Next[i] {
			if r[i] && !r[j] {
				return fmt.Sprintf("CR2 fails: %s is in, its reduct %s is not", ulc.Show(m), ulc.Show(u.Terms[j]))
			}
			all = all && r[j]
		}
		if !r[i] && Neutral(m) && all {
			return fmt.Sprintf("CR3 fails: %s is neutral, its reducts are in, it is not", ulc.Show(m))
		}
	}
	return ""
}

// Least gives the least subset of u that satisfies CR3: a term is in it when
// it is neutral and all its reducts are in it. The reducts of a term have a
// smaller ν, so the terms are decided in the order of ν.
func (u *Universe) Least() []bool {
	r := make([]bool, len(u.Terms))
	for v := 0; ; v++ {
		more := false
		for i, m := range u.Terms {
			if u.Nu[i] != v {
				more = more || u.Nu[i] > v
				continue
			}
			r[i] = Neutral(m)
			for _, j := range u.Next[i] {
				r[i] = r[i] && r[j]
			}
		}
		if !more {
			return r
		}
	}
}

// endregion

// Close gives the universe of the terms that the seeds reach, with ν of each.
// It fails if a term is not strongly normalizing or the search is too big.
func Close(seeds []*ulc.Term, limit int) (*Universe, error) {
	u := &Universe{}
	index := map[string]int{}
	add := func(m *ulc.Term) int {
		k := ulc.Key(m)
		if i, ok := index[k]; ok {
			return i
		}
		index[k] = len(u.Terms)
		u.Terms = append(u.Terms, m)
		return len(u.Terms) - 1
	}
	for _, m := range seeds {
		add(m)
	}
	l := NewLongest(limit)
	for i := 0; i < len(u.Terms); i++ {
		if len(u.Terms) > limit {
			return nil, fmt.Errorf("more than %d terms", limit)
		}
		v, err := l.Nu(u.Terms[i])
		if err != nil {
			return nil, err
		}
		u.Nu = append(u.Nu, v)
		var next []int
		for _, n := range ulc.Reducts(u.Terms[i], false) {
			next = append(next, add(n))
		}
		u.Next = append(u.Next, next)
	}
	return u, nil
}

// Normal gives the subset of the normal terms of u, and All the whole of u.
func (u *Universe) Normal() []bool {
	r := make([]bool, len(u.Terms))
	for i := range r {
		r[i] = len(u.Next[i]) == 0
	}
	return r
}

func (u *Universe) All() []bool {
	r := make([]bool, len(u.Terms))
	for i := range r {
		r[i] = true
	}
	return r
}
