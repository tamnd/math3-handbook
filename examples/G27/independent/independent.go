// Package independent has the programs of G27 Chapter 3. It computes with the pairs (F, Fam) of Section 3.5, where F
// is a finite set of numbers and Fam is a family of subsets of F, and with the sets X_A of the pairs with A ∩ F in Fam.
// It finds the witness pair of the proof of the theorem of Section 3.5 and counts the membership patterns that a
// list of sets X_A realizes on a list of pairs.
package independent

import "math/bits"

// region pairs

// A Pair is a pair (F, Fam). The set F is a subset of {0, ..., 5}, as a bit mask: bit i is set when i is in F. The
// family Fam is a set of subsets of F, again as a bit mask over the masks 0, ..., 63: bit m of Fam is set when the
// set with mask m is in the family.
type Pair struct {
	F   uint64
	Fam uint64
}

// Max is the size of the ground set {0, ..., Max-1} of the sets F: the family Fam fits in 64 bits.
const Max = 6

// In reports whether the pair p is in X_A, that is, whether A ∩ F is in Fam. The set A is a mask; only its bits below
// Max matter.
func In(a uint64, p Pair) bool {
	return p.Fam>>(a&p.F)&1 == 1
}

// subsets returns the masks of the subsets of the mask f, in increasing order.
func subsets(f uint64) []uint64 {
	var out []uint64
	for s := uint64(0); s <= f; s++ {
		if s&^f == 0 {
			out = append(out, s)
		}
	}
	return out
}

// Pairs returns all pairs (F, Fam) with F a subset of {0, ..., n-1}, for 0 <= n <= 3; for n >= 4 the list would be
// too long (F = {0, 1, 2, 3} alone has 2^16 families). The order is by F, then by Fam.
func Pairs(n int) []Pair {
	if n < 0 || n > 3 {
		panic("independent: Pairs needs 0 <= n <= 3")
	}
	var out []Pair
	for _, f := range subsets(1<<uint(n) - 1) {
		sub := subsets(f)
		for code := uint64(0); code < 1<<uint(len(sub)); code++ {
			var fam uint64
			for i, s := range sub {
				if code>>uint(i)&1 == 1 {
					fam |= 1 << s
				}
			}
			out = append(out, Pair{f, fam})
		}
	}
	return out
}

// endregion

// region witness

// Separator returns the set F0 of the proof in Section 3.5: for each two distinct sets of the list, the least number
// in their symmetric difference. Equal sets in the list add nothing.
func Separator(sets []uint64) uint64 {
	var f uint64
	for i := range sets {
		for j := i + 1; j < len(sets); j++ {
			if d := sets[i] ^ sets[j]; d != 0 {
				f |= 1 << uint(bits.TrailingZeros64(d))
			}
		}
	}
	return f
}

// Witness returns the pair (F0, Fam) of the proof in Section 3.5 for the sets in (which the pair must lie in) and out
// (which it must not lie in): F0 = Separator(in ∪ out) and Fam the family of the traces A ∩ F0 with A in the list in.
// The sets are subsets of {0, ..., Max-1}. The result ok is false when a set is in both lists, so that no pair works.
func Witness(in, out []uint64) (p Pair, ok bool) {
	all := append(append([]uint64{}, in...), out...)
	f := Separator(all)
	for _, a := range in {
		p.Fam |= 1 << (a & f)
	}
	p.F = f
	for _, a := range in {
		if !In(a, p) {
			return p, false
		}
	}
	for _, b := range out {
		if In(b, p) {
			return p, false
		}
	}
	return p, true
}

// endregion

// region patterns

// Patterns returns the number of distinct membership patterns of the pairs in the sets X_A, A in sets: the pattern of
// a pair p is the list of the answers of In(A, p). The family of the X_A, restricted to the pairs, is independent
// (in the sense of finite sets: each Boolean combination of the sets is nonempty) exactly when the sets are distinct
// and the number is 2^len(sets). The list sets has at most 64 entries.
func Patterns(sets []uint64, pairs []Pair) int {
	seen := map[uint64]bool{}
	for _, p := range pairs {
		var pat uint64
		for i, a := range sets {
			if In(a, p) {
				pat |= 1 << uint(i)
			}
		}
		seen[pat] = true
	}
	return len(seen)
}

// endregion
