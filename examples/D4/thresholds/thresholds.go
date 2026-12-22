// Package thresholds computes the quantities of D4, Chapter 12 on a small ground set {0, ..., n-1}. A set is a
// uint32 bitmask and a family is a []uint32 of sets; the up-set that a family generates is the family of the sets
// that contain one of its members. The package counts the sets of each size in an up-set, which gives the
// polynomial mu_p(F) (alg:kkc-mu-p), finds the critical probability by bisection (alg:kkc-critical), finds the
// expectation threshold by an exact search over covers (alg:kkc-expectation-threshold), and searches a family for
// a sunflower (alg:kkc-sunflower). It also runs the rounds of the proof of the Park-Pham theorem: the minimal
// fragments, the exact mean number of fragments of each size, and the cover made of the large fragments.
package thresholds

import (
	"math"
	"math/bits"
	"slices"
)

// MaxN is the largest ground set that the functions accept: an up-set on 20 points has about a million entries.
const MaxN = 20

// MaxCover is the largest number of minimal elements that the search over covers accepts. The search keeps one
// number for each subfamily of the minimal elements, so it needs 2^MaxCover numbers.
const MaxCover = 20

func checkN(n int) {
	if n < 0 || n > MaxN {
		panic("thresholds: n must be in [0, MaxN]")
	}
}

func checkP(p float64) {
	if !(p >= 0 && p <= 1) { // a NaN fails both tests
		panic("thresholds: a probability must be in [0, 1]")
	}
}

func checkSets(n int, sets []uint32) {
	for _, s := range sets {
		if uint64(s)>>uint(n) != 0 {
			panic("thresholds: a set has a point outside {0, ..., n-1}")
		}
	}
}

// size is the number of points of a set.
func size(s uint32) int { return bits.OnesCount32(s) }

// Minimal returns the minimal elements of the up-set that the family generates, each once, in increasing order of
// the bitmask. The empty family gives the empty family.
func Minimal(sets []uint32) []uint32 {
	var out []uint32
	for i, s := range sets {
		keep := true
		for j, u := range sets {
			if u&^s == 0 && (u != s || j < i) { // u lies inside s, and is smaller or an earlier copy
				keep = false
				break
			}
		}
		if keep {
			out = append(out, s)
		}
	}
	slices.Sort(out)
	return out
}

// Ell returns the largest size of a minimal element of the up-set, and 0 for the empty family.
func Ell(sets []uint32) int {
	l := 0
	for _, s := range Minimal(sets) {
		l = max(l, size(s))
	}
	return l
}

// UpSet returns the indicator of the up-set that the family generates, indexed by the bitmask of the set. It
// panics if n is not in [0, MaxN] or if a set has a point outside {0, ..., n-1}.
func UpSet(n int, sets []uint32) []bool {
	checkN(n)
	checkSets(n, sets)
	// region up-set
	up := make([]bool, 1<<n)
	for _, s := range sets {
		up[s] = true
	}
	for i := 0; i < n; i++ { // now up[s] holds when a member u lies inside s and s - u lies inside {0, ..., i}
		for s := 0; s < 1<<n; s++ {
			if s&(1<<i) != 0 && up[s^(1<<i)] {
				up[s] = true
			}
		}
	}
	// endregion
	return up
}

// Counts returns a[0..n], where a[k] is the number of sets of size k in the up-set that the family generates. Then
// mu_p(F) is the sum of a[k] p^k (1-p)^(n-k). It panics on the same inputs as UpSet.
func Counts(n int, sets []uint32) []int64 {
	up := UpSet(n, sets)
	a := make([]int64, n+1)
	for s, in := range up {
		if in {
			a[size(uint32(s))]++
		}
	}
	return a
}

// MuP returns mu_p(F) = sum of a[k] p^k (1-p)^(n-k) with n = len(a) - 1, for the counts a of Counts. It panics if
// a is empty or if p is not in [0, 1].
func MuP(a []int64, p float64) float64 {
	if len(a) == 0 {
		panic("thresholds: the counts must have n+1 entries")
	}
	checkP(p)
	// region mu-p
	n := len(a) - 1
	mu := 0.0
	for k, c := range a {
		mu += float64(c) * math.Pow(p, float64(k)) * math.Pow(1-p, float64(n-k)) // Pow(0, 0) is 1
	}
	// endregion
	return mu
}

// nontrivial panics unless the up-set is neither empty nor the whole power set.
func nontrivial(sets []uint32) {
	if len(sets) == 0 {
		panic("thresholds: the up-set is empty")
	}
	if slices.Contains(sets, 0) {
		panic("thresholds: the up-set holds the empty set, so it is the whole power set")
	}
}

// bisect returns the point where the increasing function f crosses 1/2 on [0, 1], to within 2^-60. It needs
// f(0) <= 1/2 < f(1).
func bisect(f func(float64) float64) float64 {
	// region bisect
	lo, hi := 0.0, 1.0 // f(lo) <= 1/2 < f(hi)
	for range 60 {
		mid := (lo + hi) / 2
		if f(mid) <= 0.5 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return lo
	// endregion
}

// Critical returns the critical probability p_c(F), the p in (0, 1) with mu_p(F) = 1/2, for the up-set that the
// family generates. It panics on the inputs of UpSet and if the up-set is empty or holds the empty set.
func Critical(n int, sets []uint32) float64 {
	a := Counts(n, sets)
	nontrivial(sets)
	return bisect(func(p float64) float64 { return MuP(a, p) })
}

// MinCoverCost returns the least cost of a cover of the up-set that the family generates: the least sum of
// p^|T| over the sets T of a family G such that each minimal element contains a member of G. It panics if p is
// not in [0, 1] or if there are more than MaxCover minimal elements. The empty family has the empty cover, of cost 0.
func MinCoverCost(sets []uint32, p float64) float64 {
	checkP(p)
	h := Minimal(sets)
	m := len(h)
	if m > MaxCover {
		panic("thresholds: more than MaxCover minimal elements")
	}
	// region cover-dp
	type piece struct {
		cov  int     // the minimal elements that contain T
		cost float64 // p^|T|
	}
	pieces := make([][]piece, m) // pieces[j]: the sets T inside h[j]; one of them covers h[j]
	for j, s := range h {
		for t := s; ; t = (t - 1) & s {
			cov := 0
			for i, u := range h {
				if t&^u == 0 {
					cov |= 1 << i
				}
			}
			pieces[j] = append(pieces[j], piece{cov, math.Pow(p, float64(size(t)))})
			if t == 0 {
				break
			}
		}
	}
	full := 1<<m - 1
	best := make([]float64, full+1) // best[c]: the least cost of a family that covers the members in c
	for c := 1; c <= full; c++ {
		best[c] = math.Inf(1)
	}
	for c := 0; c < full; c++ {
		j := bits.TrailingZeros(uint(^c)) // the first member that c does not cover
		for _, pc := range pieces[j] {
			d := c | pc.cov
			best[d] = min(best[d], best[c]+pc.cost)
		}
	}
	// endregion
	return best[full]
}

// ExpectationThreshold returns q(F), the largest p at which the up-set F that the family generates is p-small:
// some cover has cost at most 1/2. It panics if the up-set is empty or holds the empty set, or if there are more
// than MaxCover minimal elements.
func ExpectationThreshold(sets []uint32) float64 {
	nontrivial(sets)
	if len(Minimal(sets)) > MaxCover {
		panic("thresholds: more than MaxCover minimal elements")
	}
	// The least cost grows with p, is 0 at p = 0 and at least 1 at p = 1.
	return bisect(func(p float64) float64 { return MinCoverCost(sets, p) })
}

// IsSunflower reports whether the sets are distinct and all their pairwise intersections are equal.
func IsSunflower(sets []uint32) bool {
	if len(sets) < 2 {
		return len(sets) == 1
	}
	kernel := sets[0] & sets[1]
	for i, a := range sets {
		for _, b := range sets[i+1:] {
			if a == b || a&b != kernel {
				return false
			}
		}
	}
	return true
}

// Sunflower returns r distinct sets of the family whose pairwise intersections are all equal, or nil if there are
// none. It tries each pair as the first two sets, and then adds sets whose petals miss the petals so far. It panics
// if r < 1. It takes time exponential in r, so use it on small families.
func Sunflower(sets []uint32, r int) []uint32 {
	if r < 1 {
		panic("thresholds: a sunflower has at least one set")
	}
	fam := slices.Clone(sets)
	slices.Sort(fam)
	fam = slices.Compact(fam)
	if r == 1 {
		return fam[:min(1, len(fam))]
	}
	// region sunflower
	var pick []uint32
	var grow func(start int, kernel, petals uint32) bool
	grow = func(start int, kernel, petals uint32) bool {
		if len(pick) == r {
			return true
		}
		for k := start; k < len(fam); k++ {
			c := fam[k]
			if c&kernel == kernel && c&petals == 0 { // c meets each chosen set in the kernel
				pick = append(pick, c)
				if grow(k+1, kernel, petals|c&^kernel) {
					return true
				}
				pick = pick[:len(pick)-1]
			}
		}
		return false
	}
	for i, a := range fam {
		for j := i + 1; j < len(fam); j++ {
			b := fam[j]
			kernel := a & b
			pick = []uint32{a, b}
			if grow(j+1, kernel, (a|b)&^kernel) {
				return pick
			}
		}
	}
	// endregion
	return nil
}

// Fragment returns the minimal fragment T(S, W) of the set s with respect to the family h. Among the members u of
// h that lie inside w | s, it takes the first one with the fewest points outside w, and returns u &^ w. The second
// result is false when no member of h lies inside w | s; it is true when s is in h.
func Fragment(h []uint32, s, w uint32) (uint32, bool) {
	// region fragment
	best, found := uint32(0), false
	for _, u := range h {
		if u&^(w|s) == 0 { // u lies inside W and S together
			if t := u &^ w; !found || size(t) < size(best) {
				best, found = t, true
			}
		}
	}
	// endregion
	return best, found
}

// Round runs one round of the proof on the family h with the set w and the bound b. For each S in h it takes the
// fragment T(S, w). It returns the fragments of size at most b, each once, in the order in which they first come,
// and the fragments of size more than b, each once. It panics if b < 0.
func Round(h []uint32, w uint32, b int) (small, large []uint32) {
	if b < 0 {
		panic("thresholds: the bound of a round must be at least 0")
	}
	for _, s := range h {
		t, _ := Fragment(h, s, w) // s is in h, so a fragment exists
		if size(t) <= b {
			if !slices.Contains(small, t) {
				small = append(small, t)
			}
		} else if !slices.Contains(large, t) {
			large = append(large, t)
		}
	}
	return small, large
}

// Rounds returns the number of rounds of the proof for minimal elements of size at most l: the bounds l, l/2,
// l/4, ... (rounded down) reach 0 after floor(log2 l) + 1 halvings. It returns 0 for l <= 0.
func Rounds(l int) int {
	if l <= 0 {
		return 0
	}
	return bits.Len(uint(l))
}

// RunRounds runs the rounds of the proof with the sets ws, one set a round, starting from the family h. The bound
// starts at the largest size of a member of h and is halved, rounded down, before each round. It returns whether the
// union of the ws contains a member of h, the family left after the last round, and all the large fragments.
func RunRounds(h []uint32, ws []uint32) (inF bool, left, large []uint32) {
	b := 0
	for _, s := range h {
		b = max(b, size(s))
	}
	left = slices.Clone(h)
	union := uint32(0)
	for _, w := range ws {
		union |= w
		b /= 2
		var lg []uint32
		left, lg = Round(left, w, b)
		for _, t := range lg {
			if !slices.Contains(large, t) {
				large = append(large, t)
			}
		}
	}
	for _, s := range h {
		if s&^union == 0 {
			inF = true
		}
	}
	return inF, left, large
}

// Covers reports whether each set of h contains a member of g.
func Covers(g, h []uint32) bool {
	for _, s := range h {
		if !slices.ContainsFunc(g, func(t uint32) bool { return t&^s == 0 }) {
			return false
		}
	}
	return true
}

// FragmentMean returns the exact mean number of distinct fragments T(S, W) of size t, over the members S of h, when
// W is the random subset of {0, ..., n-1} that holds each point with probability pw, independently. It panics if n is
// not in [0, MaxN], if a set has a point outside {0, ..., n-1}, or if pw is not in [0, 1]. It returns 0 for t < 0.
// It takes 2^n |h|^2 steps.
func FragmentMean(n int, h []uint32, t int, pw float64) float64 {
	checkN(n)
	checkSets(n, h)
	checkP(pw)
	if t < 0 {
		return 0
	}
	mean := 0.0
	for w := uint32(0); w < 1<<n; w++ {
		var seen []uint32
		for _, s := range h {
			if f, _ := Fragment(h, s, w); size(f) == t && !slices.Contains(seen, f) {
				seen = append(seen, f)
			}
		}
		k := size(w)
		mean += float64(len(seen)) * math.Pow(pw, float64(k)) * math.Pow(1-pw, float64(n-k))
	}
	return mean
}
