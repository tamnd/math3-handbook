// Package zorn computes the finite cases of two uses of Zorn's lemma in
// F3, Chapter 7: a linear extension of a finite partial order (the finite
// case of Szpilrajn's theorem) and a maximal chain of a finite poset.
package zorn

import "errors"

// Poset is a partial order on the points 0, 1, ..., N-1. Le[x][y] reports
// whether x <= y.
type Poset struct {
	N  int
	Le [][]bool
}

// ErrCycle reports that the given pairs force x < y and y < x for some
// distinct points, so they generate no partial order.
var ErrCycle = errors.New("zorn: the pairs contain a cycle")

// FromPairs returns the least partial order on n points that contains each
// pair (x, y) as x <= y. It takes the reflexive and transitive closure.
func FromPairs(n int, pairs [][2]int) (Poset, error) {
	le := make([][]bool, n)
	for x := range le {
		le[x] = make([]bool, n)
		le[x][x] = true
	}
	for _, p := range pairs {
		le[p[0]][p[1]] = true
	}
	for k := 0; k < n; k++ {
		for x := 0; x < n; x++ {
			for y := 0; y < n; y++ {
				if le[x][k] && le[k][y] {
					le[x][y] = true
				}
			}
		}
	}
	for x := 0; x < n; x++ {
		for y := x + 1; y < n; y++ {
			if le[x][y] && le[y][x] {
				return Poset{}, ErrCycle
			}
		}
	}
	return Poset{N: n, Le: le}, nil
}

// Less reports whether x < y in p.
func (p Poset) Less(x, y int) bool { return x != y && p.Le[x][y] }

// Comparable reports whether x <= y or y <= x in p.
func (p Poset) Comparable(x, y int) bool { return p.Le[x][y] || p.Le[y][x] }

// LinearExtension lists the points of p in an order that contains p: if
// x < y in p, then x comes before y. At each step it takes the least point
// with no smaller point left, so the result is the same on each run.
func LinearExtension(p Poset) []int {
	// region linext
	left := make([]bool, p.N) // the points not yet listed
	for x := range left {
		left[x] = true
	}
	var out []int
	for len(out) < p.N {
		for x := 0; x < p.N; x++ {
			if left[x] && minimalIn(p, left, x) {
				out = append(out, x) // x is minimal among the points left
				left[x] = false
				break
			}
		}
	}
	return out
	// endregion linext
}

// minimalIn reports whether no point y in the set left has y < x.
func minimalIn(p Poset, left []bool, x int) bool {
	for y := 0; y < p.N; y++ {
		if left[y] && p.Less(y, x) {
			return false
		}
	}
	return true
}

// IsExtension reports whether order lists each point of p once, with x
// before y whenever x < y in p.
func IsExtension(p Poset, order []int) bool {
	if len(order) != p.N {
		return false
	}
	place := make([]int, p.N)
	for i := range place {
		place[i] = -1
	}
	for i, x := range order {
		if x < 0 || x >= p.N || place[x] >= 0 {
			return false
		}
		place[x] = i
	}
	for x := 0; x < p.N; x++ {
		for y := 0; y < p.N; y++ {
			if p.Less(x, y) && place[x] > place[y] {
				return false
			}
		}
	}
	return true
}

// CountExtensions returns the number of linear extensions of p. It counts,
// for each set S of points closed downward, the orders in which S can be
// listed first, over the 2^N subsets. N must be at most 20.
func CountExtensions(p Poset) int {
	// region count
	ways := make([]int, 1<<p.N) // ways[S] lists the down-set S
	ways[0] = 1
	for s := 0; s < 1<<p.N; s++ {
		if ways[s] == 0 {
			continue
		}
		for x := 0; x < p.N; x++ {
			if s&(1<<x) == 0 && below(p, s, x) {
				ways[s|1<<x] += ways[s] // list x next
			}
		}
	}
	return ways[1<<p.N-1]
	// endregion count
}

// below reports whether each y < x is in the set s.
func below(p Poset, s, x int) bool {
	for y := 0; y < p.N; y++ {
		if p.Less(y, x) && s&(1<<y) == 0 {
			return false
		}
	}
	return true
}

// MaximalChain returns a chain of p that no point of p extends. It reads
// the points in a linear extension and keeps each point that is
// comparable to all the points kept so far.
func MaximalChain(p Poset) []int {
	// region chain
	var chain []int
	for _, x := range LinearExtension(p) {
		ok := true
		for _, c := range chain {
			if !p.Comparable(x, c) {
				ok = false // x is not comparable to a point kept
				break
			}
		}
		if ok {
			chain = append(chain, x)
		}
	}
	return chain
	// endregion chain
}

// IsMaximalChain reports whether c is a chain of p that no other point of
// p extends.
func IsMaximalChain(p Poset, c []int) bool {
	in := make([]bool, p.N)
	for _, x := range c {
		in[x] = true
		for _, y := range c {
			if !p.Comparable(x, y) {
				return false
			}
		}
	}
	for x := 0; x < p.N; x++ {
		if in[x] {
			continue
		}
		ok := true
		for _, y := range c {
			if !p.Comparable(x, y) {
				ok = false
				break
			}
		}
		if ok {
			return false
		}
	}
	return true
}
