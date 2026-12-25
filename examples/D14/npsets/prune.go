package npsets

import "math/rand/v2"

// Level is what the pruned search did on one level of the tree: the prefixes before the pruning
// and the prefixes that it kept, both in increasing order.
type Level struct{ Before, Kept []uint }

// region prune

// Pruned looks for the least word a of m letters with ok(a). The words are numbers with m binary
// digits. The label of a word is label(a), and the search knows only this: if a0 is the least word
// with ok(a0), then the words from a0 on have at most bound different labels, and no word below a0
// has one of these.
func Pruned(m, bound int, label func(uint) string, ok func(uint) bool) (a uint, found bool, levels []Level) {
	list := []uint{0} // the prefixes of the present level, in increasing order
	for l := 1; l <= m; l++ {
		var next, kept []uint
		for _, u := range list {
			next = append(next, 2*u, 2*u+1)
		}
		seen := map[string]bool{}
		for _, u := range next {
			end := (u+1)<<(m-l) - 1 // the last word with the prefix u
			if s := label(end); !seen[s] {
				seen[s] = true
				kept = append(kept, u)
			}
		}
		list = kept[max(0, len(kept)-bound):]
		levels = append(levels, Level{next, list})
	}
	for _, a := range list {
		if ok(a) {
			return a, true, levels
		}
	}
	return 0, false, levels
}

// endregion prune

// Labels returns a label function for Pruned as if it came from a reduction to a sparse set. It
// knows the answer: the words from the least good word on get one of bound labels "s0", "s1", ...,
// and the others get one of spread labels "n0", "n1", ...
func Labels(m, bound, spread int, ok func(uint) bool, r *rand.Rand) func(uint) string {
	first := uint(1) << m
	for a := range uint(1) << m {
		if ok(a) {
			first = a
			break
		}
	}
	name := make([]string, 1<<m)
	for a := range name {
		if uint(a) >= first {
			name[a] = "s" + string(rune('0'+r.IntN(bound)))
		} else {
			name[a] = "n" + string(rune('0'+r.IntN(spread)))
		}
	}
	return func(a uint) string { return name[a] }
}

// Random3 returns a random formula with m variables and k clauses, each with three literals on
// different variables.
func Random3(m, k int, r *rand.Rand) CNF {
	f := CNF{Vars: m}
	for range k {
		p := r.Perm(m)
		var c []int
		for _, v := range p[:3] {
			c = append(c, (2*r.IntN(2)-1)*(v+1))
		}
		f.clause(c...)
	}
	return f
}

// Holds reports whether the word a of f.Vars binary digits satisfies f. The first digit is the
// value of the variable 1.
func (f CNF) Holds(a uint) bool {
	for _, c := range f.Clauses {
		ok := false
		for _, l := range c {
			v := max(l, -l)
			if (a>>(f.Vars-v)&1 == 1) == (l > 0) {
				ok = true
				break
			}
		}
		if !ok {
			return false
		}
	}
	return true
}
