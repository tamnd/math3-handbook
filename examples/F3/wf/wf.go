// Package wf computes with finite well-founded relations, as in F3, Chapter 4: the rank of each point, found by
// recursion on the relation, and the Mostowski collapse of an extensional relation onto a transitive set, given by
// the Ackermann codes of package hfset.
package wf

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F3/hfset"
)

// A Rel is a relation on the points 0, 1, ..., n-1. Pred[x] lists the points y with y R x, the predecessors of x.
type Rel struct {
	Pred [][]int
}

// N returns the number of points.
func (r Rel) N() int { return len(r.Pred) }

// ErrNotWellFounded reports a relation with a cycle. A finite relation is well-founded exactly when it has no cycle.
var ErrNotWellFounded = errors.New("wf: the relation has a cycle, so it is not well-founded")

// ErrTooLarge reports a collapse whose codes do not fit: the codes grow as towers of powers of 2.
var ErrTooLarge = errors.New("wf: a code of the collapse is too large")

// Rank returns rank(x) for each point x, where rank(x) is the least number above rank(y) for each predecessor y of x.
// So the points with no predecessors have rank 0. It returns ErrNotWellFounded if the relation has a cycle.
func Rank(r Rel) ([]int, error) {
	const (
		todo = iota
		busy
		done
	)
	state := make([]int, r.N())
	rank := make([]int, r.N())
	var visit func(x int) error
	// region rank
	visit = func(x int) error {
		switch state[x] {
		case done:
			return nil
		case busy: // x is below itself: a cycle
			return ErrNotWellFounded
		}
		state[x] = busy
		rank[x] = 0 // the supremum of the empty set
		for _, y := range r.Pred[x] {
			if err := visit(y); err != nil { // first the values below x
				return err
			}
			if rank[y]+1 > rank[x] {
				rank[x] = rank[y] + 1 // rank(x) = sup{rank(y) + 1 : y R x}
			}
		}
		state[x] = done
		return nil
	}
	// endregion
	for x := range r.Pred {
		if err := visit(x); err != nil {
			return nil, err
		}
	}
	return rank, nil
}

// Extensional reports whether distinct points have distinct sets of predecessors.
func Extensional(r Rel) bool {
	seen := map[string]bool{}
	for x := range r.Pred {
		set := make([]bool, r.N())
		for _, y := range r.Pred[x] {
			set[y] = true
		}
		key := ""
		for _, b := range set {
			if b {
				key += "1"
			} else {
				key += "0"
			}
		}
		if seen[key] {
			return false
		}
		seen[key] = true
	}
	return true
}

// Collapse returns the Ackermann code of pi(x) for each point x, where pi(x) = {pi(y) : y R x}. The points are
// taken in order of rank, so the codes of the predecessors are known when x is reached. For an extensional relation
// pi is injective, and its image is a transitive set. The codes must stay below 2^24.
func Collapse(r Rel) ([]*big.Int, error) {
	rank, err := Rank(r)
	if err != nil {
		return nil, err
	}
	order := make([]int, 0, r.N())
	for k := 0; len(order) < r.N(); k++ {
		for x, rx := range rank {
			if rx == k {
				order = append(order, x)
			}
		}
	}
	pi := make([]*big.Int, r.N())
	// region collapse
	for _, x := range order { // increasing rank
		c := new(big.Int) // the code of the empty set
		for _, y := range r.Pred[x] {
			if !pi[y].IsInt64() || pi[y].Int64() >= 1<<24 {
				return nil, ErrTooLarge
			}
			c.SetBit(c, int(pi[y].Int64()), 1) // add the member pi(y)
		}
		pi[x] = c
	}
	// endregion
	return pi, nil
}

// MemberRel returns the relation ∈ on the members of the set with code x, and the list of the members. Point i is
// the member ms[i], and j is a predecessor of i when ms[j] is a member of ms[i] and ms[j] is a member of x.
func MemberRel(x uint64) (Rel, []uint64) {
	ms := hfset.Members(x)
	r := Rel{Pred: make([][]int, len(ms))}
	for i, a := range ms {
		for j, b := range ms {
			if hfset.In(b, a) {
				r.Pred[i] = append(r.Pred[i], j)
			}
		}
	}
	return r, ms
}
