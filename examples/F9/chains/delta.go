// Package chains finds Δ-systems in finite families of sets, and lists the cardinals that a collapse removes. It has
// the programs of F9, Chapter 7.
package chains

import (
	"fmt"
	"slices"
)

// A System is a Δ-system in a family: the numbers of its members, and the root.
type System struct {
	Members []int
	Root    []int
}

// Find looks for a Δ-system in a family of finite sets of natural numbers. Each set is an increasing list. It follows
// the proof of the Δ-system lemma: a bound gamma, a root R below gamma, and then sets whose parts from gamma on are
// disjoint. It returns the largest system that it finds.
func Find(family [][]int) System {
	top := 0
	order := make([]int, len(family))
	for i, a := range family {
		order[i] = i
		if len(a) > 0 {
			top = max(top, a[len(a)-1])
		}
	}
	slices.SortStableFunc(order, func(i, j int) int { return last(family[i]) - last(family[j]) })
	var best System
	// region find
	for gamma := 0; gamma <= top+1; gamma++ {
		groups := map[string]*System{} // one system for each root below gamma
		used := map[string]map[int]bool{}
		for _, i := range order { // by the largest element
			lower, upper := split(family[i], gamma)
			key := fmt.Sprint(lower)
			if groups[key] == nil {
				groups[key], used[key] = &System{Root: lower}, map[int]bool{}
			}
			if meets(upper, used[key]) {
				continue
			}
			for _, x := range upper {
				used[key][x] = true
			}
			groups[key].Members = append(groups[key].Members, i)
		}
		best = larger(best, groups)
	}
	// endregion
	return best
}

// last is the largest element of a, or -1.
func last(a []int) int {
	if len(a) == 0 {
		return -1
	}
	return a[len(a)-1]
}

// split gives the parts of a below gamma and from gamma on.
func split(a []int, gamma int) (lower, upper []int) {
	k, _ := slices.BinarySearch(a, gamma)
	return a[:k:k], a[k:]
}

// meets reports whether a has an element in used.
func meets(a []int, used map[int]bool) bool {
	return slices.ContainsFunc(a, func(x int) bool { return used[x] })
}

// larger returns the best system of the groups if it has more members than s. Among systems of the same size it takes
// the one with the first member in the family.
func larger(s System, groups map[string]*System) System {
	n := len(s.Members)
	for _, g := range groups {
		if len(g.Members) > len(s.Members) ||
			len(g.Members) > n && len(g.Members) == len(s.Members) && slices.Compare(g.Members, s.Members) < 0 {
			s = *g
		}
	}
	return s
}

// Meet is the intersection of two increasing lists.
func Meet(a, b []int) []int {
	var m []int
	for _, x := range a {
		if _, ok := slices.BinarySearch(b, x); ok {
			m = append(m, x)
		}
	}
	return m
}

// IsDeltaSystem reports whether any two different members of s meet in the root of s.
func IsDeltaSystem(family [][]int, s System) bool {
	for k, i := range s.Members {
		for _, j := range s.Members[:k] {
			if !slices.Equal(Meet(family[i], family[j]), s.Root) {
				return false
			}
		}
	}
	return true
}

// Largest finds a largest Δ-system by a full search. The root of a system with two members is the intersection of
// these two, so the search tries all intersections as roots.
func Largest(family [][]int) System {
	var best System
	if len(family) > 0 {
		best = System{Members: []int{0}}
	}
	seen := map[string]bool{}
	for i := range family {
		for j := range family[:i] {
			root := Meet(family[i], family[j])
			if key := fmt.Sprint(root); !seen[key] {
				seen[key] = true
				if s := WithRoot(family, root); len(s.Members) > len(best.Members) {
					best = s
				}
			}
		}
	}
	return best
}

// WithRoot finds a largest Δ-system with the given root.
func WithRoot(family [][]int, root []int) System {
	best := System{Root: root}
	var grow func(members, free []int)
	grow = func(members, free []int) { // free has the sets that meet each member in the root
		if len(members) > len(best.Members) {
			best.Members = slices.Clone(members)
		}
		for k, i := range free {
			if len(members)+len(free)-k <= len(best.Members) {
				return
			}
			var rest []int
			for _, j := range free[k+1:] {
				if slices.Equal(Meet(family[i], family[j]), root) {
					rest = append(rest, j)
				}
			}
			grow(append(members, i), rest)
		}
	}
	var free []int
	for i, a := range family {
		if slices.Equal(Meet(a, root), root) {
			free = append(free, i)
		}
	}
	grow(nil, free)
	return best
}

// Subsets lists the subsets of {0, ..., n-1} with k elements, in the order of their elements.
func Subsets(n, k int) [][]int {
	var list [][]int
	var grow func(a []int, from int)
	grow = func(a []int, from int) {
		if len(a) == k {
			list = append(list, slices.Clone(a))
			return
		}
		for x := from; x < n; x++ {
			grow(append(a, x), x+1)
		}
	}
	grow(nil, 0)
	return list
}
