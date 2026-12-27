package matroid

import "slices"

// Split is a common independent set that has the largest weight among all common independent sets of its size, with a
// proof: the weights W1 and W2 have the sum w, and I has the largest weight W1 among the independent sets of this size
// in the first matroid, and the largest weight W2 in the second one.
type Split struct {
	I, W1, W2 []int
}

// Heaviest returns such a set for each size from 0 to the largest one. The path in the exchange graph has the smallest
// length, where an element x outside I has the length -w[x] and an element y of I has the length w[y].
func Heaviest(m1, m2 Matroid, w []int) (all []Split) {
	n := m1.Size()
	big := 1
	for _, v := range w {
		big += 2 * max(v, -v)
	}
	big *= n + 1
	var I []int
	for {
		first, second, starts, ends := ExchangeGraph(m1, m2, I)
		arcs := append(first, second...)
		length := make([]int, n)
		for e := range n {
			length[e] = -w[e]
			if slices.Contains(I, e) {
				length[e] = w[e]
			}
		}
		type label struct{ length, arcs, before int } // smaller length first, then fewer arcs
		less := func(a, b label) bool { return a.length < b.length || a.length == b.length && a.arcs < b.arcs }
		dist := make([]label, n)
		for e := range n {
			dist[e] = label{big + length[e], 0, -1} // an element that no path reaches
			if slices.Contains(starts, e) {
				dist[e].length = length[e]
			}
		}
		for changed := true; changed; {
			changed = false
			for _, a := range arcs {
				if d := (label{dist[a.From].length + length[a.To], dist[a.From].arcs + 1, a.From}); less(d, dist[a.To]) {
					dist[a.To], changed = d, true
				}
			}
		}
		s := Split{I, make([]int, n), make([]int, n)}
		for e := range n {
			if slices.Contains(I, e) {
				s.W1[e], s.W2[e] = dist[e].length, w[e]-dist[e].length
			} else {
				s.W1[e], s.W2[e] = dist[e].length+w[e], -dist[e].length
			}
		}
		all = append(all, s)
		end := -1
		for _, e := range ends {
			if dist[e].length < big/2 && (end < 0 || less(dist[e], dist[end])) {
				end = e
			}
		}
		if end < 0 {
			return all
		}
		for v := end; v >= 0; v = dist[v].before {
			if slices.Contains(I, v) {
				I = Exchange(I, v, -1)
			} else {
				I = Exchange(I, -1, v)
			}
		}
	}
}

// Weight returns the weight of S.
func Weight(w, S []int) (sum int) {
	for _, e := range S {
		sum += w[e]
	}
	return sum
}
