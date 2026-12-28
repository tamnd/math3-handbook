package onan

import (
	"fmt"
	"slices"
	"strings"

	"github.com/tamnd/math3-handbook/examples/A15/fitting"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// region form

// follow numbers the points of the orbit of x under a and b in the order in
// which a and b reach them, and describes a and b in these numbers. It stops
// when the text differs from the start of want, if want is not empty.
func follow(a, b perm.Perm, x int, want []byte) (orbit []int, text []byte) {
	at := make([]int, len(a)) // the number of a point plus 1
	at[x] = 1
	orbit = append(orbit, x)
	for i := 0; i < len(orbit); i++ {
		for _, y := range [2]int{a[orbit[i]], b[orbit[i]]} {
			if at[y] == 0 {
				orbit = append(orbit, y)
				at[y] = len(orbit)
			}
			text = append(text, byte('A'+at[y]))
			if n := len(text); len(want) > 0 && (n > len(want) || text[n-1] != want[n-1]) {
				return orbit, nil
			}
		}
	}
	return orbit, text
}

// Form returns a text that is the same for the pairs (a, b) and (c, d) of
// permutations if and only if one g has gag^{-1} = c and gbg^{-1} = d. It
// keeps the smallest description of each orbit.
func Form(a, b perm.Perm) string {
	var orbits []string
	done := make([]bool, len(a))
	for x := range a {
		if done[x] {
			continue
		}
		orbit, best := follow(a, b, x, nil)
		for _, y := range orbit {
			done[y] = true
			if _, s := follow(a, b, y, nil); string(s) < string(best) {
				best = s
			}
		}
		orbits = append(orbits, string(best))
	}
	slices.Sort(orbits)
	return strings.Join(orbits, "|")
}

// endregion

// A Finder tells whether a conjugate of a group contains two permutations.
type Finder struct {
	reps map[string][]perm.Perm // one element of each class, by cycle type
	all  map[string][]perm.Perm // all elements, by cycle type
}

func shape(p perm.Perm) string {
	var ls []int
	n := 0
	for _, c := range p.Cycles() {
		ls = append(ls, len(c))
		n += len(c)
	}
	slices.Sort(ls)
	return fmt.Sprint(ls)
}

// NewFinder prepares the group g.
func NewFinder(g *fitting.Group) *Finder {
	f := &Finder{map[string][]perm.Perm{}, map[string][]perm.Perm{}}
	seen := make([]bool, len(g.Elems))
	for i, p := range g.Elems {
		s := shape(p)
		f.all[s] = append(f.all[s], p)
		if !seen[i] {
			for _, j := range g.Class(i) {
				seen[j] = true
			}
			f.reps[s] = append(f.reps[s], p)
		}
	}
	return f
}

// Holds reports whether a conjugate of the group in S_n contains a and b.
func (f *Finder) Holds(a, b perm.Perm) bool {
	bs := f.all[shape(b)]
	if len(bs) == 0 {
		return false
	}
	want := Form(a, b)
	_, start := follow(a, b, 0, nil)
	for _, c := range f.reps[shape(a)] {
		for _, d := range bs {
			for x := range c { // most pairs fail this quick test
				if _, text := follow(c, d, x, start); text != nil && Form(c, d) == want {
					return true
				}
			}
		}
	}
	return false
}
