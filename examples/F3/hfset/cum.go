package hfset

// This file holds the algorithms of F3, Chapter 10: the stages V_n of the cumulative hierarchy, the rank of a set,
// and the transitive closure of a set. All of them work on codes that fit in a uint64.

import "sort"

// StageCodes returns the codes of the members of V_n, in increasing order. V_0 is empty and V_(n+1) is the power set
// of V_n, so a member of V_(n+1) is a set of members of V_n. It works for n at most 5: V_5 has 65536 members, and
// the members of V_6 have codes of up to 65536 bits.
func StageCodes(n int) []uint64 {
	if n < 0 || n > 5 {
		panic("hfset: StageCodes needs 0 <= n <= 5")
	}
	// region stage
	v := []uint64{} // V_0 is the empty set
	for k := 0; k < n; k++ {
		next := make([]uint64, 0, 1<<len(v))
		for mask := uint64(0); mask < 1<<len(v); mask++ { // each subset of V_k
			var c uint64
			for i, m := range v {
				if mask>>i&1 == 1 {
					c |= 1 << m // the member with code m is in the subset: add 2^m
				}
			}
			next = append(next, c)
		}
		sort.Slice(next, func(i, j int) bool { return next[i] < next[j] })
		v = next // V_(k+1) = P(V_k)
	}
	// endregion
	return v
}

// Rank returns rank(x) for the set with code x: the least n with x a subset of V_n. By ∈-recursion, rank(x) is the
// least number above rank(y) for each member y of x, and rank of the empty set is 0.
func Rank(x uint64) int {
	// region rank
	r := 0 // the supremum of the empty set
	for _, y := range Members(x) {
		if s := Rank(y) + 1; s > r {
			r = s // rank(x) = sup{rank(y) + 1 : y ∈ x}
		}
	}
	return r
	// endregion
}

// Closure returns the code of the transitive closure of x: the members of x, their members, and so on down. It is
// the least transitive set that includes x.
func Closure(x uint64) uint64 {
	// region closure
	tc := x
	todo := Members(x)
	for len(todo) > 0 {
		y := todo[len(todo)-1]
		todo = todo[:len(todo)-1]
		for _, z := range Members(y) {
			if !In(z, tc) { // z is a member of a member: put it in
				tc |= 1 << z
				todo = append(todo, z)
			}
		}
	}
	return tc
	// endregion
}

// IsTransitive reports whether each member of a member of x is a member of x.
func IsTransitive(x uint64) bool {
	for _, y := range Members(x) {
		if y&^x != 0 { // a member of y is not in x
			return false
		}
	}
	return true
}
