package flows

// Dinitz finds a largest flow from s to t with the algorithm of D12, Section 9.5. It also returns the numbers of the
// phases and of the augmenting paths.
func Dinitz(d Network, s, t int) (r *Residual, phases, paths int) {
	r = NewResidual(d)
	for {
		level := make([]int, d.N) // 1 + the distance from s, or 0
		level[s] = 1
		for q := []int{s}; len(q) > 0; q = q[1:] {
			for _, e := range r.Out[q[0]] {
				r.Seen++
				if _, w := r.Ends(e); r.Room[e] > 0 && level[w] == 0 {
					level[w] = level[q[0]] + 1
					q = append(q, w)
				}
			}
		}
		if level[t] == 0 {
			return r, phases, paths
		}
		phases++
		next := make([]int, d.N)
		var send func(v, limit int) int
		send = func(v, limit int) int {
			if v == t {
				return limit
			}
			for ; next[v] < len(r.Out[v]); next[v]++ {
				e := r.Out[v][next[v]]
				r.Seen++
				if _, w := r.Ends(e); r.Room[e] > 0 && level[w] == level[v]+1 {
					if x := send(w, min(limit, r.Room[e])); x > 0 {
						r.Push(e, x)
						return x
					}
				}
			}
			return 0
		}
		for send(s, Infinite) > 0 {
			paths++
		}
	}
}
