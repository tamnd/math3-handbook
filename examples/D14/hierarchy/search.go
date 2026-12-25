package hierarchy

// region search
// Search returns the largest s in 0, ..., n with atLeast(s) true, and the number of questions.
// The oracle atLeast must be true for 0, ..., s and false for s+1, ..., n.
func Search(n int, atLeast func(s int) bool) (value, questions int) {
	lo, hi := 0, n
	for lo < hi {
		s := lo + (hi-lo)/2 + 1
		questions++
		if atLeast(s) {
			lo = s
		} else {
			hi = s - 1
		}
	}
	return lo, questions
}

// endregion search

// Doubling finds the same value as Search. It asks for s = 1, 2, 4, ... until the answer is no
// or s passes n, and then searches between the last yes and the first no.
func Doubling(n int, atLeast func(s int) bool) (value, questions int) {
	lo, s := 0, 1
	for s <= n {
		questions++
		if !atLeast(s) {
			break
		}
		lo, s = s, 2*s
	}
	hi := min(s-1, n)
	v, q := Search(hi-lo, func(t int) bool { return atLeast(lo + t) })
	return lo + v, questions + q
}

// Graph is a graph on the vertices 0, ..., n-1 with at most 64 vertices. Adj[v] has the bit u
// set if u and v are joined.
type Graph struct {
	N   int
	Adj []uint64
}

// Alpha returns the independence number of g, by branching on a vertex of the remaining set:
// either it is left out, or it is taken and its neighbors are removed.
func (g Graph) Alpha() int {
	var best func(rest uint64) int
	best = func(rest uint64) int {
		if rest == 0 {
			return 0
		}
		v := 0
		for rest>>v&1 == 0 {
			v++
		}
		without := best(rest &^ (1 << v))
		with := 1 + best(rest&^(1<<v)&^g.Adj[v])
		return max(without, with)
	}
	all := uint64(1)<<g.N - 1
	if g.N == 64 {
		all = ^uint64(0)
	}
	return best(all)
}
