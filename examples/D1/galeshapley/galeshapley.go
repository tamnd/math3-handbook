// Package galeshapley finds a stable matching by the algorithm of Gale and Shapley (D1 Chapter 12, alg:gale-shapley).
package galeshapley

// Match takes the lists of preferences of n proposers and n receivers, each a permutation of 0, ..., n-1 with the
// best first. It returns the partner of each proposer in the stable matching that the proposers prefer.
func Match(prop, recv [][]int) []int {
	n := len(prop)
	rank := make([][]int, n) // rank[r][p] = the place of p in the list of r
	for r := range recv {
		rank[r] = make([]int, n)
		for i, p := range recv[r] {
			rank[r][p] = i
		}
	}
	next := make([]int, n)    // next[p] = the place in the list of p of the next proposal
	holds := make([]int, n)   // holds[r] = the proposer that r holds, or -1
	partner := make([]int, n) // partner[p] = the receiver that holds p, or -1
	for i := range holds {
		holds[i], partner[i] = -1, -1
	}
	free := make([]int, n)
	for p := range free {
		free[p] = p
	}
	// region propose
	for len(free) > 0 {
		p := free[len(free)-1]
		free = free[:len(free)-1]
		r := prop[p][next[p]]
		next[p]++
		switch q := holds[r]; {
		case q < 0: // r is free and holds p
			holds[r], partner[p] = p, r
		case rank[r][p] < rank[r][q]: // r prefers p, and q is free again
			holds[r], partner[p], partner[q] = p, r, -1
			free = append(free, q)
		default: // r rejects p
			free = append(free, p)
		}
	}
	// endregion
	return partner
}

// Blocking returns a pair (p, r) that blocks the perfect matching partner, or (-1, -1) if it is stable.
func Blocking(prop, recv [][]int, partner []int) (int, int) {
	n := len(prop)
	holder := make([]int, n)
	for p, r := range partner {
		holder[r] = p
	}
	place := func(list []int, x int) int {
		for i, y := range list {
			if y == x {
				return i
			}
		}
		return len(list)
	}
	for p := 0; p < n; p++ {
		for _, r := range prop[p] {
			if r == partner[p] {
				break // the rest of the list is worse for p
			}
			if place(recv[r], p) < place(recv[r], holder[r]) {
				return p, r
			}
		}
	}
	return -1, -1
}
