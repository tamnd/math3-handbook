// Package propertyb computes with the uniform hypergraphs of D4 Chapter 1: random 2-colorings
// (alg:fmm-random-coloring), the exhaustive test of property B (alg:fmm-property-b-search), the Fano plane, the check
// that every family of six triples has property B, random families of edges, and random splits of colors for the
// list coloring of complete bipartite graphs.
package propertyb

import (
	"math/bits"
	"math/rand/v2"
)

// Hypergraph is a hypergraph on the points 0, ..., N-1, with N <= 64. Each edge is a bit mask of its points.
type Hypergraph struct {
	N     int
	Edges []uint64
}

// Mask returns the bit mask of the given points.
func Mask(points ...int) uint64 {
	var m uint64
	for _, p := range points {
		m |= 1 << uint(p)
	}
	return m
}

// Fano returns the Fano plane: the seven lines {i, i+1, i+3} modulo 7.
func Fano() Hypergraph {
	h := Hypergraph{N: 7}
	for i := 0; i < 7; i++ {
		h.Edges = append(h.Edges, Mask(i, (i+1)%7, (i+3)%7))
	}
	return h
}

// Complete returns the hypergraph of all k-subsets of 2k-1 points, which has no property B.
func Complete(k int) Hypergraph {
	h := Hypergraph{N: 2*k - 1}
	for s := uint64(0); s < 1<<uint(2*k-1); s++ {
		if bits.OnesCount64(s) == k {
			h.Edges = append(h.Edges, s)
		}
	}
	return h
}

// Monochromatic returns the number of edges that lie inside the set red or inside its complement.
func (h Hypergraph) Monochromatic(red uint64) int {
	all := ^uint64(0) >> uint(64-h.N)
	count := 0
	for _, e := range h.Edges {
		if e&red == e || e&(all&^red) == e {
			count++
		}
	}
	return count
}

// region randomcoloring
// RandomColoring colors each point red or blue by a fair coin, and tries
// again while some edge is monochromatic, at most tries times. It returns the
// set of red points and the number of colorings drawn; ok is false when all
// tries failed.
func RandomColoring(rng *rand.Rand, h Hypergraph, tries int) (red uint64, used int, ok bool) {
	for used = 1; used <= tries; used++ {
		red = rng.Uint64() >> uint(64-h.N)
		if h.Monochromatic(red) == 0 {
			return red, used, true
		}
	}
	return 0, tries, false
}

// endregion

// region search
// PropertyB goes through all 2^N colorings, N <= 30, and returns the set of
// red points of a coloring with no monochromatic edge; ok is false when there
// is none. The point N-1 stays blue, since swapping the colors keeps a good
// coloring good.
func PropertyB(h Hypergraph) (red uint64, ok bool) {
	for red = 0; red < 1<<uint(h.N-1); red++ {
		if h.Monochromatic(red) == 0 {
			return red, true
		}
	}
	return 0, false
}

// endregion

// SixTriples goes through the families of six distinct 3-subsets of {0, ..., 8} that contain {0, 1, 2} and returns
// how many there are and how many of them have no property B. For each triple it keeps the set of the 512 colorings
// of the nine points in which the triple is monochromatic; a family has no property B when these sets cover all 512.
func SixTriples() (families, bad int) {
	type cover [8]uint64
	var triples []cover
	for s := uint64(0); s < 1<<9; s++ {
		if bits.OnesCount64(s) != 3 || s == 7 {
			continue
		}
		var c cover
		for red := uint64(0); red < 1<<9; red++ {
			if s&red == s || s&^red == s {
				c[red/64] |= 1 << (red % 64)
			}
		}
		triples = append(triples, c)
	}
	var first cover // the colorings in which {0, 1, 2} is monochromatic
	for red := uint64(0); red < 1<<9; red++ {
		if red&7 == 7 || red&7 == 0 {
			first[red/64] |= 1 << (red % 64)
		}
	}
	or := func(a, b cover) cover {
		for i := range a {
			a[i] |= b[i]
		}
		return a
	}
	full := func(a cover) bool {
		for _, w := range a {
			if w != ^uint64(0) {
				return false
			}
		}
		return true
	}
	m := len(triples)
	for a := 0; a < m; a++ {
		ca := or(first, triples[a])
		for b := a + 1; b < m; b++ {
			cb := or(ca, triples[b])
			for c := b + 1; c < m; c++ {
				cc := or(cb, triples[c])
				for d := c + 1; d < m; d++ {
					cd := or(cc, triples[d])
					for e := d + 1; e < m; e++ {
						families++
						if full(or(cd, triples[e])) {
							bad++
						}
					}
				}
			}
		}
	}
	return families, bad
}

// RandomFamily returns m edges on v points, each a k-subset drawn uniformly and independently, so that edges may
// repeat.
func RandomFamily(rng *rand.Rand, v, k, m int) Hypergraph {
	h := Hypergraph{N: v}
	for i := 0; i < m; i++ {
		perm := rng.Perm(v)
		h.Edges = append(h.Edges, Mask(perm[:k]...))
	}
	return h
}

// region split
// Split tries random splits of the colors 0, ..., 63 for the complete
// bipartite graph with the lists left and right, each a bit mask. Each color
// goes to the left side or the right side by a fair coin. The split works when
// every left list meets the left colors and every right list meets the right
// colors; then each vertex takes a color of its list on its own side. Split
// returns the left colors and the number of splits drawn.
func Split(rng *rand.Rand, left, right []uint64, tries int) (side uint64, used int, ok bool) {
	for used = 1; used <= tries; used++ {
		side = rng.Uint64()
		ok = true
		for _, l := range left {
			ok = ok && l&side != 0
		}
		for _, r := range right {
			ok = ok && r&^side != 0
		}
		if ok {
			return side, used, true
		}
	}
	return 0, tries, false
}

// endregion
