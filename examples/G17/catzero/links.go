// Package catzero computes the links of a complex made of regular polygons, and centres of finite sets in spaces of
// nonpositive curvature (Chapter 9 of G17).
package catzero

import (
	"math"
	"strings"
)

// Complexes that the chapter uses. Each word is a polygon; a small letter is an edge, and a capital letter is the same
// edge in the other direction.
var (
	Torus  = strings.Fields("abAB")
	Cube   = strings.Fields("abCD aeIF bfJE CgKF DhLG ijKL")
	Seven  = strings.Fields("abd bce cdf deg efa fgb gac")
	Genus2 = strings.Fields("abAP pBqD cdCQ")
)

// region links

// Edge is an edge of a link. Its length is an angle, in multiples of pi.
type Edge struct {
	U, V   int
	Length float64
}

// Links returns the edges of all links of the complex. The start of the edge a is the vertex 0, its end is the vertex
// 1, the start of b is 2, and so on. The corner between two sides s and t of a regular polygon joins the end of s to
// the start of t.
func Links(polygons []string) []Edge {
	var link []Edge
	for _, w := range polygons {
		n := len(w)
		for i := range w {
			s, t := w[i], w[(i+1)%n]
			end, start := 2*int(s|0x20-'a')+1, 2*int(t|0x20-'a')
			if s < 'a' {
				end--
			}
			if t < 'a' {
				start++
			}
			link = append(link, Edge{end, start, 1 - 2/float64(n)})
		}
	}
	return link
}

// ShortestLoop returns the length of a shortest injective loop in the graph. It removes one edge after the other and
// looks for a shortest way between its two ends.
func ShortestLoop(link []Edge) float64 {
	best := math.Inf(1)
	for i, e := range link {
		d := map[int]float64{e.U: 0}
		for changed := true; changed; {
			changed = false
			for j, f := range link {
				for _, g := range []Edge{f, {f.V, f.U, f.Length}} {
					du, ok := d[g.U]
					dv, seen := d[g.V]
					if j != i && ok && (!seen || du+g.Length < dv-1e-9) {
						d[g.V], changed = du+g.Length, true
					}
				}
			}
		}
		if dv, ok := d[e.V]; ok {
			best = min(best, dv+e.Length)
		}
	}
	return best
}

// endregion
