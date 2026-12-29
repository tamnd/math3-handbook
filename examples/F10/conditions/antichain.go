package conditions

import "math/bits"

// DenseBelow reports whether the set S is dense below p on a finite part:
// for each q ≤ p with domain in p.Dom | E there is r ≤ q, with domain in
// p.Dom | E | F, such that S(r) holds. The places of F are fresh places
// for the witnesses. A set that is dense below p passes this test when F
// is large enough for its witnesses.
func DenseBelow(p Cond, E, F uint64, S func(Cond) bool) bool {
	return Extensions(p, E, func(q Cond) bool {
		return !Extensions(q, E|F, func(r Cond) bool { return !S(r) })
	})
}

// IsAntichain reports whether the conditions are pairwise incompatible.
func IsAntichain(cs []Cond) bool {
	for i := range cs {
		for j := i + 1; j < len(cs); j++ {
			if Compatible(cs[i], cs[j]) {
				return false
			}
		}
	}
	return true
}

// region counting

// Count returns, for the conditions cs, the number m of places in the
// union E of their domains and the sum over cs of the number of functions
// from E to {0, 1} that extend each condition. A condition with k places
// has 2^(m-k) such extensions. If cs is an antichain, no function extends
// two of them, so the sum is at most 2^m.
func Count(cs []Cond) (m int, sum uint64) {
	var E uint64
	for _, p := range cs {
		E |= p.Dom
	}
	m = bits.OnesCount64(E)
	for _, p := range cs {
		sum += 1 << (m - p.Len())
	}
	return m, sum
}

// endregion counting

// Covered counts the functions from E, the union of the domains of cs, to
// {0, 1} that extend at least one condition of cs, and those that extend
// two or more. It needs at most 24 places in E.
func Covered(cs []Cond) (once, twice int) {
	var E uint64
	for _, p := range cs {
		E |= p.Dom
	}
	if bits.OnesCount64(E) > 24 {
		panic("conditions: too many places to list the functions")
	}
	Extensions(Cond{}, E, func(t Cond) bool {
		if t.Dom != E {
			return true
		}
		k := 0
		for _, p := range cs {
			if t.Extends(p) {
				k++
			}
		}
		if k >= 1 {
			once++
		}
		if k >= 2 {
			twice++
		}
		return true
	})
	return once, twice
}

// WithEntries returns all conditions with exactly n places among the
// places 0, ..., places-1.
func WithEntries(n, places int) []Cond {
	var out []Cond
	all := uint64(1)<<places - 1
	Extensions(Cond{}, all, func(q Cond) bool {
		if q.Len() == n {
			out = append(out, q)
		}
		return true
	})
	return out
}

// Fits returns a condition among cands that is incompatible with each
// condition of cs, and false if there is none.
func Fits(cs, cands []Cond) (Cond, bool) {
	for _, q := range cands {
		ok := true
		for _, p := range cs {
			if Compatible(p, q) {
				ok = false
				break
			}
		}
		if ok {
			return q, true
		}
	}
	return Cond{}, false
}

// MaxAntichain returns the size of a largest antichain of conditions with
// exactly n places among the places 0, ..., places-1. It is a search for
// a largest clique in the graph of incompatibility, with the bound of
// Tomita: if the candidates split into k sets of pairwise compatible
// conditions, at most k of them can join the antichain. Keep places small.
func MaxAntichain(n, places int) int {
	cs := WithEntries(n, places)
	words := (len(cs) + 63) / 64
	adj := make([][]uint64, len(cs))
	for i := range cs {
		adj[i] = make([]uint64, words)
		for j := range cs {
			if i != j && !Compatible(cs[i], cs[j]) {
				adj[i][j/64] |= 1 << (j % 64)
			}
		}
	}
	best := 0
	var grow func(size int, P []uint64)
	grow = func(size int, P []uint64) {
		// Colour the candidates greedily: one colour class holds no
		// incompatible pair.
		var order, colour []int
		rest := append([]uint64(nil), P...)
		for c := 1; count(rest) > 0; c++ {
			free := append([]uint64(nil), rest...)
			for count(free) > 0 {
				v := first(free)
				order = append(order, v)
				colour = append(colour, c)
				rest[v/64] &^= 1 << (v % 64)
				free[v/64] &^= 1 << (v % 64)
				for w := range free {
					free[w] &^= adj[v][w]
				}
			}
		}
		if len(order) == 0 {
			if size > best {
				best = size
			}
			return
		}
		for k := len(order) - 1; k >= 0; k-- {
			if size+colour[k] <= best {
				return
			}
			v := order[k]
			Q := make([]uint64, words)
			for w := range Q {
				Q[w] = P[w] & adj[v][w]
			}
			grow(size+1, Q)
			P[v/64] &^= 1 << (v % 64)
		}
	}
	P := make([]uint64, words)
	for i := range cs {
		P[i/64] |= 1 << (i % 64)
	}
	grow(0, P)
	return best
}

func first(s []uint64) int {
	for i, w := range s {
		if w != 0 {
			return 64*i + bits.TrailingZeros64(w)
		}
	}
	return -1
}

func count(s []uint64) int {
	c := 0
	for _, w := range s {
		c += bits.OnesCount64(w)
	}
	return c
}
