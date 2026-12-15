// Package tournament holds the program of D11, Chapter 9: a path through all vertices of a tournament, found by
// insertion with a binary search for the place (Rédei), and a king of a tournament (Landau). The text quotes the
// region named insert, in the function Path.
package tournament

import "math/rand"

// Tournament is a tournament on the vertices 0, ..., n-1. Beats[u][v] is true when the edge between u and v
// points from u to v. Exactly one of Beats[u][v] and Beats[v][u] is true for u != v.
type Tournament struct {
	Beats [][]bool
}

// N is the number of vertices.
func (t Tournament) N() int { return len(t.Beats) }

// Random is a tournament on n vertices in which each edge gets its direction by a fair coin.
func Random(n int, r *rand.Rand) Tournament {
	b := make([][]bool, n)
	for i := range b {
		b[i] = make([]bool, n)
	}
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if r.Intn(2) == 0 {
				b[u][v] = true
			} else {
				b[v][u] = true
			}
		}
	}
	return Tournament{Beats: b}
}

// Path is a list of all vertices in which each vertex beats the next one.
//
// The vertices are inserted one at a time. The path so far is p[0], ..., p[k-1]. A new vertex v goes before p[0]
// if it beats p[0], and after p[k-1] if p[k-1] beats it. Otherwise the binary search keeps two places lo < hi with
// p[lo] beating v and v beating p[hi], and halves the gap until hi = lo + 1. Then v goes between p[lo] and p[hi].
// Each insertion asks about O(log k) edges.
func (t Tournament) Path() []int {
	var p []int
	for v := 0; v < t.N(); v++ {
		// region insert
		k := len(p)
		switch {
		case k == 0 || t.Beats[v][p[0]]:
			p = append([]int{v}, p...)
		case t.Beats[p[k-1]][v]:
			p = append(p, v)
		default:
			lo, hi := 0, k-1 // p[lo] beats v, and v beats p[hi]
			for hi-lo > 1 {
				mid := (lo + hi) / 2
				if t.Beats[p[mid]][v] {
					lo = mid
				} else {
					hi = mid
				}
			}
			p = append(p[:hi], append([]int{v}, p[hi:]...)...)
		}
		// endregion
	}
	return p
}

// King is a vertex of largest out-degree. Every other vertex can be reached from it in one or two steps.
func (t Tournament) King() int {
	best, bestDeg := -1, -1
	for u := 0; u < t.N(); u++ {
		d := 0
		for v := 0; v < t.N(); v++ {
			if t.Beats[u][v] {
				d++
			}
		}
		if d > bestDeg {
			best, bestDeg = u, d
		}
	}
	return best
}

// IsKing reports whether every other vertex can be reached from u in one or two steps.
func (t Tournament) IsKing(u int) bool {
	for v := 0; v < t.N(); v++ {
		if v == u || t.Beats[u][v] {
			continue
		}
		ok := false
		for w := 0; w < t.N(); w++ {
			if t.Beats[u][w] && t.Beats[w][v] {
				ok = true
				break
			}
		}
		if !ok {
			return false
		}
	}
	return true
}
