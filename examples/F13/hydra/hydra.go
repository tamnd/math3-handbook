// Package hydra has the battle of Hercules and the hydra of Chapter 6 of F13: a hydra is a finite rooted tree, a cut
// takes off one head, and the hydra grows copies of what is left below the wound.
package hydra

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

// Code is a code for an ordinal below epsilon_0.
type Code = ordinals.Code

// ErrTooLarge says that a battle takes more steps than the limit of the caller.
var ErrTooLarge = errors.New("too large")

// Hydra is a finite rooted tree, given by the subtrees at the children of the root, from left to right.
type Hydra []Hydra

// region ordinal

// Ordinal returns the ordinal of a hydra: the natural sum of the powers of omega over the branches at the root.
func (h Hydra) Ordinal() Code {
	sum := ordinals.Zero
	for _, branch := range h {
		sum = ordinals.Oplus(sum, ordinals.Pow(branch.Ordinal()))
	}
	return sum
}

// endregion

// FromCode returns the hydra whose branches stand in the order of the code.
func FromCode(a Code) Hydra {
	h := Hydra{}
	for _, e := range a {
		h = append(h, FromCode(e))
	}
	return h
}

// Heads returns the path from the root to each head, from left to right. A path is a list of child numbers.
func (h Hydra) Heads() [][]int {
	var out [][]int
	for i, branch := range h {
		if len(branch) == 0 {
			out = append(out, []int{i})
		}
		for _, p := range branch.Heads() {
			out = append(out, append([]int{i}, p...))
		}
	}
	return out
}

// region cut

// Cut returns the hydra after the head at the given path is cut and n copies grow (def:indp-hydra).
func (h Hydra) Cut(path []int, n int) Hydra {
	i := path[0]
	out := append(Hydra{}, h[:i]...)
	switch {
	case len(path) == 1: // the head goes, and the caller makes the copies
	case len(path) == 2: // h is the grandparent: the damaged branch and n copies of it
		damaged := h[i].Cut(path[1:], n)
		for range n + 1 {
			out = append(out, damaged)
		}
	default:
		out = append(out, h[i].Cut(path[1:], n))
	}
	return append(out, h[i+1:]...)
}

// Right returns the path to the head on the right: always the last branch.
func (h Hydra) Right() []int {
	if len(h) == 0 {
		return nil
	}
	return append([]int{len(h) - 1}, h[len(h)-1].Right()...)
}

// Battle cuts the head on the right in each step, from the given stage on, until only the root is left. It returns the
// stage at that moment. The battle may take at most limit steps.
func Battle(h Hydra, stage, limit int) (end int, err error) {
	for ; len(h) > 0; stage++ {
		if limit == 0 {
			return 0, ErrTooLarge
		}
		h = h.Cut(h.Right(), stage)
		limit--
	}
	return stage, nil
}

// endregion

// First returns the first count hydras of the same battle, or all of them if there are fewer.
func First(h Hydra, stage, count int) []Hydra {
	out := []Hydra{h}
	for ; len(h) > 0 && len(out) < count; stage++ {
		h = h.Cut(h.Right(), stage)
		out = append(out, h)
	}
	return out
}

// Extremes returns the smallest and the largest number of steps over all battles from h at the given stage. No battle
// may take more than limit steps.
func Extremes(h Hydra, stage, limit int) (least, most int, err error) {
	return extremes(h.Ordinal(), stage, limit, map[string][2]int{})
}

// The order of the branches changes nothing in the lengths, so the hydra of the code stands for all of its orders.
func extremes(a Code, stage, limit int, seen map[string][2]int) (least, most int, err error) {
	if len(a) == 0 {
		return 0, 0, nil
	}
	if limit == 0 {
		return 0, 0, ErrTooLarge
	}
	key := a.String() + "@" + string(rune(stage))
	if v, ok := seen[key]; ok {
		return v[0], v[1], nil
	}
	h := FromCode(a)
	for i, p := range h.Heads() {
		x, y, err := extremes(h.Cut(p, stage).Ordinal(), stage+1, limit-1, seen)
		if err != nil {
			return 0, 0, err
		}
		if i == 0 || x+1 < least {
			least = x + 1
		}
		most = max(most, y+1)
	}
	seen[key] = [2]int{least, most}
	return least, most, nil
}
