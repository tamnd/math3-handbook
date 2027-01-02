package rsk

// GreeneIncreasing returns a_k(w): the largest total length of k pairwise
// disjoint weakly increasing subsequences of w. Empty subsequences count.
func GreeneIncreasing(w []int, k int) int {
	return maxDisjointChains(len(w), func(p, q int) bool { return w[p] <= w[q] }, k)
}

// GreeneDecreasing returns d_k(w): the largest total length of k pairwise
// disjoint strictly decreasing subsequences of w.
func GreeneDecreasing(w []int, k int) int {
	return maxDisjointChains(len(w), func(p, q int) bool { return w[p] > w[q] }, k)
}

type arc struct{ to, cap, cost, rev int }

// maxDisjointChains returns the largest number of positions covered by k
// disjoint chains p_1 < p_2 < ... with ok(p_i, p_{i+1}) for each step. Each
// position becomes two nodes joined by an arc of capacity 1 and cost -1; k
// units of flow go from the source to the sink along shortest paths, found
// by the Bellman-Ford method. The cost of the flow is minus the answer.
func maxDisjointChains(n int, ok func(p, q int) bool, k int) int {
	src, sink := 2*n, 2*n+1
	g := make([][]arc, 2*n+2)
	add := func(u, v, cost int) {
		g[u] = append(g[u], arc{v, 1, cost, len(g[v])})
		g[v] = append(g[v], arc{u, 0, -cost, len(g[u]) - 1})
	}
	// region greene-flow
	for p := range n {
		add(src, 2*p, 0)    // a chain may start at p
		add(2*p, 2*p+1, -1) // p is covered once, with gain 1
		add(2*p+1, sink, 0) // a chain may end at p
		for q := p + 1; q < n; q++ {
			if ok(p, q) {
				add(2*p+1, 2*q, 0) // q may follow p in a chain
			}
		}
	}
	// endregion
	total := 0
	for range k {
		const inf = 1 << 30
		dist := make([]int, len(g))
		prevNode := make([]int, len(g))
		prevArc := make([]int, len(g))
		for i := range dist {
			dist[i] = inf
		}
		dist[src] = 0
		for changed := true; changed; {
			changed = false
			for u := range g {
				if dist[u] == inf {
					continue
				}
				for i, a := range g[u] {
					if a.cap > 0 && dist[u]+a.cost < dist[a.to] {
						dist[a.to] = dist[u] + a.cost
						prevNode[a.to], prevArc[a.to] = u, i
						changed = true
					}
				}
			}
		}
		if dist[sink] == inf || dist[sink] >= 0 {
			break // another chain adds nothing; empty chains are allowed
		}
		total += dist[sink]
		for v := sink; v != src; v = prevNode[v] {
			a := &g[prevNode[v]][prevArc[v]]
			a.cap--
			g[v][a.rev].cap++
		}
	}
	return -total
}

// greeneBrute returns the same number as maxDisjointChains by trying every
// way to give each position one of the labels 0, 1, ..., k, where 0 means
// that the position is in no chain. It serves the tests on short words.
func greeneBrute(n int, ok func(p, q int) bool, k int) int {
	best := 0
	label := make([]int, n)
	var rec func(p int)
	rec = func(p int) {
		if p == n {
			last := make([]int, k+1)
			for i := range last {
				last[i] = -1
			}
			covered := 0
			for q := range n {
				l := label[q]
				if l == 0 {
					continue
				}
				if last[l] >= 0 && !ok(last[l], q) {
					return
				}
				last[l] = q
				covered++
			}
			best = max(best, covered)
			return
		}
		for l := 0; l <= k; l++ {
			label[p] = l
			rec(p + 1)
		}
	}
	rec(0)
	return best
}

// LongestIncreasing returns the length of a longest weakly increasing
// subsequence of w. It uses the lengths h(t) of the longest such subsequences
// that end at w_t, and no tableau.
func LongestIncreasing(w []int) int {
	h := make([]int, len(w))
	best := 0
	for t := range w {
		h[t] = 1
		for s := range t {
			if w[s] <= w[t] {
				h[t] = max(h[t], h[s]+1)
			}
		}
		best = max(best, h[t])
	}
	return best
}
