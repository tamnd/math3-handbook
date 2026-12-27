package tour

import "math/big"

// OneTree is a cheapest one-tree for costs with prices: its pairs, its degrees, and the bound that it gives.
type OneTree struct {
	Pairs  [][2]int
	Degree []int
	Bound  *big.Rat
}

// FindOneTree returns a cheapest one-tree with the special town s for the costs d[u][v] + p[u] + p[v]. The bound is its
// cost minus twice the sum of the prices. There are n ≥ 3 towns.
func FindOneTree(d [][]int, p []*big.Rat, s int) OneTree {
	n := len(d)
	cost := func(u, v int) *big.Rat {
		c := big.NewRat(int64(d[u][v]), 1)
		return c.Add(c, p[u]).Add(c, p[v])
	}
	t := OneTree{Degree: make([]int, n), Bound: new(big.Rat)}
	take := func(u, v int) {
		t.Pairs = append(t.Pairs, [2]int{min(u, v), max(u, v)})
		t.Degree[u]++
		t.Degree[v]++
		t.Bound.Add(t.Bound, cost(u, v))
	}
	// region one-tree
	near := make([]int, n) // near[v] is a nearest town of the tree for a town v outside
	in := make([]bool, n)
	root := (s + 1) % n
	for v := range near {
		near[v] = root
	}
	in[s], in[root] = true, true // s stays outside of the tree
	for range n - 2 {
		best := -1
		for v := range n {
			if !in[v] && (best < 0 || cost(v, near[v]).Cmp(cost(best, near[best])) < 0) {
				best = v
			}
		}
		take(near[best], best)
		in[best] = true
		for v := range n {
			if !in[v] && cost(v, best).Cmp(cost(v, near[v])) < 0 {
				near[v] = best
			}
		}
	}
	first, second := -1, -1 // the two cheapest pairs at s
	for v := range n {
		switch {
		case v == s:
		case first < 0 || cost(s, v).Cmp(cost(s, first)) < 0:
			first, second = v, first
		case second < 0 || cost(s, v).Cmp(cost(s, second)) < 0:
			second = v
		}
	}
	take(s, first)
	take(s, second)
	// endregion
	for _, x := range p {
		t.Bound.Sub(t.Bound, new(big.Rat).Add(x, x))
	}
	return t
}

// Zero returns n prices 0.
func Zero(n int) []*big.Rat {
	p := make([]*big.Rat, n)
	for v := range p {
		p[v] = new(big.Rat)
	}
	return p
}

// AscentRound is one round of the ascent: the prices and the one-tree for them.
type AscentRound struct {
	Prices []*big.Rat
	Tree   OneTree
}

// Ascent starts with the prices 0. In round k it adds step(k)·(degree − 2) to the price of each town. It stops after the
// given number of rounds, or when all degrees are 2: then the one-tree is a best tour.
func Ascent(d [][]int, s, rounds int, step func(k int, t OneTree) *big.Rat) (log []AscentRound, best *big.Rat) {
	// region ascent
	p := Zero(len(d))
	for k := 1; k <= rounds; k++ {
		t := FindOneTree(d, p, s)
		log = append(log, AscentRound{p, t})
		if best == nil || t.Bound.Cmp(best) > 0 {
			best = t.Bound // each bound is true, so the largest one stays
		}
		a, q, done := step(k, t), make([]*big.Rat, len(p)), true
		for v := range p {
			q[v] = new(big.Rat).Mul(a, big.NewRat(int64(t.Degree[v]-2), 1))
			q[v].Add(q[v], p[v])
			done = done && t.Degree[v] == 2
		}
		if done {
			break
		}
		p = q
	}
	return log, best
	// endregion
}

// Shrinking is a rule for the steps: the first one is a, and after each 10 rounds they are smaller by the factor 4/5,
// rounded down to a multiple of 1/64.
func Shrinking(a int64) func(int, OneTree) *big.Rat {
	return func(k int, _ OneTree) *big.Rat {
		x := 64 * a
		for range (k - 1) / 10 {
			x = x * 4 / 5
		}
		return big.NewRat(x, 64)
	}
}
