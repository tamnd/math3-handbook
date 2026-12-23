// Package setsystems works with finite families of finite sets, as in D7, Chapter 6: the k-sets in colexicographic
// order, places and cascades, shadows, shifts, symmetric chains, shattered sets, edges inside a set of vertices of the
// cube, and the largest intersecting families for small n.
package setsystems

import (
	"math/bits"
	"slices"
)

// Set is a set of integers from 1 to 63. The integer x is in the set when the bit x-1 is 1.
type Set uint64

// Of returns the set of the given integers.
func Of(xs ...int) Set {
	var s Set
	for _, x := range xs {
		s |= 1 << uint(x-1)
	}
	return s
}

// Elems lists the members of s in increasing order.
func (s Set) Elems() []int {
	var out []int
	for ; s != 0; s &= s - 1 {
		out = append(out, bits.TrailingZeros64(uint64(s))+1)
	}
	return out
}

// Size returns the number of members of s.
func (s Set) Size() int { return bits.OnesCount64(uint64(s)) }

// Next returns the set that follows s in colex order among the sets of the same size. The set s must not be empty.
func Next(s Set) Set {
	// region next
	low := s & -s               // the smallest member x
	up := s + low               // the block x, ..., y goes away, and y+1 comes in
	rest := (s ^ up) >> 2 / low // as many ones as the block has, less one, at the bottom
	next := up | rest
	// endregion
	return next
}

// First lists the first m sets of size k in colex order, for k at least 1.
func First(m, k int) []Set {
	out := make([]Set, 0, m)
	for s := Set(1)<<uint(k) - 1; len(out) < m; s = Next(s) {
		out = append(out, s)
	}
	return out
}

// Binom returns the binomial coefficient, and 0 when k is not between 0 and n.
func Binom(n, k int) int {
	if k < 0 || k > n {
		return 0
	}
	b := 1
	for i := 1; i <= k; i++ {
		b = b * (n - k + i) / i
	}
	return b
}

// Place returns the number of sets of the same size that come before s in colex order.
func Place(s Set) int {
	// region place
	place := 0
	for i, b := range s.Elems() {
		place += Binom(b-1, i+1)
	}
	// endregion
	return place
}

// Cascade returns the numbers a_k > ... > a_s with m = binom(a_k, k) + ... + binom(a_s, s), for m and k at least 1.
func Cascade(m, k int) []int {
	var out []int
	for ; m > 0; k-- {
		a := k
		for Binom(a+1, k) <= m {
			a++
		}
		out = append(out, a)
		m -= Binom(a, k)
	}
	return out
}

// Bound returns the size of the shadow of the first m sets of size k, from the cascade of m.
func Bound(m, k int) int {
	total := 0
	for i, a := range Cascade(m, k) {
		total += Binom(a, k-i-1)
	}
	return total
}

// Shadow lists, without repetition and in colex order, the sets that arise from a member by removing one element.
func Shadow(family []Set) []Set {
	// region shadow
	var out []Set
	for _, s := range family {
		for t := s; t != 0; t &= t - 1 {
			out = append(out, s&^(t&-t))
		}
	}
	slices.Sort(out)
	out = slices.Compact(out)
	// endregion
	return out
}

// Shift returns the family S_ij(F) in colex order: in each member j is replaced by i where the result is new.
func Shift(family []Set, i, j int) []Set {
	in := member(family)
	out := make([]Set, 0, len(family))
	for _, s := range family {
		// region shift
		if t := s&^Of(j) | Of(i); s&Of(j) != 0 && s&Of(i) == 0 && !in[t] {
			s = t
		}
		// endregion
		out = append(out, s)
	}
	slices.Sort(out)
	return out
}

// Compress applies the shifts S_ij with i < j <= n until the family does not change.
func Compress(family []Set, n int) []Set {
	for {
		old := family
		for j := 2; j <= n; j++ {
			for i := 1; i < j; i++ {
				family = Shift(family, i, j)
			}
		}
		if slices.Equal(old, family) {
			return family
		}
	}
}

// Down returns the down-shift of the family at x: x is removed from each member where the result is new.
func Down(family []Set, x int) []Set {
	in := member(family)
	out := make([]Set, 0, len(family))
	for _, s := range family {
		if t := s &^ Of(x); !in[t] {
			s = t
		}
		out = append(out, s)
	}
	slices.Sort(out)
	return out
}

func member(family []Set) map[Set]bool {
	in := make(map[Set]bool, len(family))
	for _, s := range family {
		in[s] = true
	}
	return in
}

// Chains splits the subsets of [n] into symmetric chains, by the induction in the text.
func Chains(n int) [][]Set {
	// region chains
	chains := [][]Set{{0}}
	for x := 1; x <= n; x++ {
		var next [][]Set
		for _, c := range chains {
			last := len(c) - 1
			next = append(next, append(slices.Clone(c), c[last]|Of(x)))
			if last > 0 {
				var with []Set
				for _, s := range c[:last] {
					with = append(with, s|Of(x))
				}
				next = append(next, with)
			}
		}
		chains = next
	}
	// endregion
	return chains
}

// Shatters reports whether every subset of t is the intersection of t with a member of the family.
func Shatters(family []Set, t Set) bool {
	traces := map[Set]bool{}
	for _, s := range family {
		traces[s&t] = true
	}
	return len(traces) == 1<<uint(t.Size())
}

// Shattered counts the subsets of [n] that the family shatters, by size.
func Shattered(family []Set, n int) []int {
	count := make([]int, n+1)
	for t := Set(0); t < 1<<uint(n); t++ {
		if Shatters(family, t) {
			count[t.Size()]++
		}
	}
	return count
}

// EdgesInside counts the pairs of members that differ in one element.
func EdgesInside(family []Set) int {
	in, edges := member(family), 0
	for _, s := range family {
		for t := s; t != 0; t &= t - 1 {
			if in[s&^(t&-t)] {
				edges++
			}
		}
	}
	return edges
}

// MaximalIntersecting calls visit for each intersecting family of k-subsets of [n] that no other k-subset extends.
// It leaves out the families with fewer than least members. It needs at most 64 subsets.
func MaximalIntersecting(n, k, least int, visit func([]Set)) {
	sets := First(Binom(n, k), k)
	meet := make([]uint64, len(sets))
	for a, s := range sets {
		for b, t := range sets {
			if a != b && s&t != 0 {
				meet[a] |= 1 << uint(b)
			}
		}
	}
	// region search
	var chosen []Set
	var search func(open, done uint64)
	search = func(open, done uint64) {
		if len(chosen)+bits.OnesCount64(open) < least {
			return
		}
		if open|done == 0 {
			visit(chosen)
			return
		}
		pivot, most := 0, -1
		for s := open | done; s != 0; s &= s - 1 {
			p := bits.TrailingZeros64(s)
			if c := bits.OnesCount64(open & meet[p]); c > most {
				pivot, most = p, c
			}
		}
		for s := open &^ meet[pivot]; s != 0; s &= s - 1 {
			p := bits.TrailingZeros64(s)
			chosen = append(chosen, sets[p])
			search(open&meet[p], done&meet[p])
			chosen = chosen[:len(chosen)-1]
			open &^= 1 << uint(p)
			done |= 1 << uint(p)
		}
	}
	search(1<<uint(len(sets))-1, 0)
	// endregion
}

// Common returns the set of the elements that lie in every member of a nonempty family.
func Common(family []Set) Set {
	c := ^Set(0)
	for _, s := range family {
		c &= s
	}
	return c
}
