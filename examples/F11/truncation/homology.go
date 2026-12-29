package truncation

import "math/bits"

// SphereJoin returns the faces of the join of the boundaries of a simplex
// with m+2 vertices and a simplex with n+2 vertices. Each face is a bit
// mask of vertices, and the empty face is one of them. The complex is a
// finite model of S^m * S^n.
func SphereJoin(m, n int) []uint {
	var faces []uint
	for s := uint(0); s < 1<<(m+2)-1; s++ {
		for t := uint(0); t < 1<<(n+2)-1; t++ {
			faces = append(faces, s|t<<(m+2))
		}
	}
	return faces
}

// FirstHomology returns the least d for which the reduced homology of the
// complex with coefficients mod 2 is not zero in degree d. It returns
// false if there is no such d. The faces must be closed under subsets and
// contain the empty face.
func FirstHomology(faces []uint) (int, bool) {
	count := map[int]int{}
	top := 0
	for _, s := range faces {
		k := bits.OnesCount(s)
		count[k]++
		top = max(top, k)
	}
	// rank[k] is the rank of the boundary map on the faces with k vertices.
	rank := make([]int, top+2)
	for k := 1; k <= top; k++ {
		pivots := map[uint]map[uint]bool{}
		for _, s := range faces {
			if bits.OnesCount(s) != k {
				continue
			}
			col := map[uint]bool{}
			for r := s; r != 0; r &= r - 1 {
				col[s&^(r&-r)] = true
			}
			for len(col) > 0 {
				var low uint
				for f := range col {
					low = max(low, f)
				}
				p, ok := pivots[low]
				if !ok {
					pivots[low] = col
					rank[k]++
					break
				}
				for f := range p {
					if col[f] {
						delete(col, f)
					} else {
						col[f] = true
					}
				}
			}
		}
	}
	for k := 0; k <= top; k++ {
		if count[k]-rank[k]-rank[k+1] > 0 {
			return k - 1, true
		}
	}
	return 0, false
}
