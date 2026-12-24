package containers

import "math/bits"

// A Hypergraph is k-uniform on the vertices 0, 1, ..., N-1. Each edge is a word with k bits. Edges can occur more than once.
type Hypergraph struct {
	N, K  int
	Edges []uint32
}

// Degree returns the number of edges that contain the set t.
func Degree(edges []uint32, t uint32) int {
	d := 0
	for _, e := range edges {
		if e&t == t {
			d++
		}
	}
	return d
}

// MaxDegree returns the largest number of edges that contain a common set with l vertices.
func (h Hypergraph) MaxDegree(l int) int {
	most := 0
	for t := uint32(0); t < 1<<h.N; t++ {
		if bits.OnesCount32(t) == l {
			most = max(most, Degree(h.Edges, t))
		}
	}
	return most
}

// Independent tells whether the set contains no edge.
func (h Hypergraph) Independent(set uint32) bool {
	for _, e := range h.Edges {
		if e&set == e {
			return false
		}
	}
	return true
}

func pow(x, n int) int {
	p := 1
	for range n {
		p *= x
	}
	return p
}

// Fits tells whether b and r satisfy the condition of the container lemma: the largest degree of sets with l vertices is
// at most (b/N)^(l-1) e/r for l = 1, ..., k.
func (h Hypergraph) Fits(b, r int) bool {
	for l := 1; l <= h.K; l++ {
		if h.MaxDegree(l)*r*pow(h.N, l-1) > pow(b, l-1)*len(h.Edges) {
			return false
		}
	}
	return true
}

// A Round is the record of one round of the algorithm of the container lemma.
type Round struct {
	Before, After Hypergraph // the hypergraph of the round and the next one
	In, Out       uint32     // the vertices with the answer yes and with the answer no
}

// Rounds runs all rounds of the algorithm for the set in, without the test that ends a run early. The last round, for
// k = 1, excludes each vertex that is an edge. The number b must be at most N.
func (h Hypergraph) Rounds(in uint32, b, r int) []Round {
	total := len(h.Edges)
	var all []Round
	g := h
	for ; g.K >= 1; g = all[len(all)-1].After {
		// The bound for the sets with l vertices in the next hypergraph is 2^j (b/N)^(j+l-1) e/r with j = k - i + 1.
		j := h.K - g.K + 1
		heavy := func(l, d int) bool { // more than one half of the bound
			return 2*d*r*pow(h.N, j+l-1) > pow(2, j)*pow(b, j+l-1)*total
		}
		round := Round{Before: g}
		var next []uint32
		open := append([]uint32(nil), g.Edges...)
		for len(open) > 0 && (g.K == 1 || bits.OnesCount32(round.In) < b) {
			best, most := 0, -1
			for v := range h.N {
				if d := Degree(open, 1<<v); d > most {
					best, most = v, d
				}
			}
			v := uint32(1) << best
			if in&v != 0 {
				round.In |= v
				for _, e := range open {
					if e&v != 0 {
						next = append(next, e&^v)
					}
				}
			} else {
				round.Out |= v
			}
			var stay []uint32
			for _, e := range open {
				if e&v == 0 && !hasHeavy(e, next, heavy) {
					stay = append(stay, e)
				}
			}
			open = stay
		}
		round.After = Hypergraph{h.N, g.K - 1, next}
		all = append(all, round)
	}
	return all
}

// hasHeavy tells whether a nonempty proper subset of e is in too many of the edges.
func hasHeavy(e uint32, edges []uint32, heavy func(l, d int) bool) bool {
	k := bits.OnesCount32(e)
	for t := (e - 1) & e; t != 0; t = (t - 1) & e {
		if l := bits.OnesCount32(t); l < k && heavy(l, Degree(edges, t)) {
			return true
		}
	}
	return false
}

// Container runs the algorithm of the container lemma with the set in. A round ends the run if it excludes at least
// r/2^(k(k+1)) vertices. The results are the fingerprint, the container and the number of rounds.
func (h Hypergraph) Container(in uint32, b, r int) (s, f uint32, rounds int) {
	b = min(b, h.N)
	f = 1<<h.N - 1
	for i, round := range h.Rounds(in, b, r) {
		s |= round.In
		f &^= round.Out
		if bits.OnesCount32(round.Out)*pow(2, h.K*(h.K+1)) >= r {
			return s, f, i + 1
		}
	}
	return s, f, h.K + 1 // the lemma says that this does not happen for an independent set
}
