package paths

// entering returns the number of the arcs, among those with left[i] true, that enter the set of vertices.
func entering(d Digraph, left []bool, set int) int {
	k := 0
	for i, a := range d.Arcs {
		if left[i] && set>>a.From&1 == 0 && set>>a.To&1 == 1 {
			k++
		}
	}
	return k
}

// Weakest returns the smallest number of arcs that enter a nonempty set without r, and the first such set, as a number
// whose bits are the vertices. It tries all sets.
func Weakest(d Digraph, r int) (int, int) {
	left := make([]bool, len(d.Arcs))
	for i := range left {
		left[i] = true
	}
	return weakest(d, r, left)
}

func weakest(d Digraph, r int, left []bool) (int, int) {
	best, at := None, 0
	for set := 1; set < 1<<d.N; set++ {
		if set>>r&1 == 0 {
			if k := entering(d, left, set); k < best {
				best, at = k, set
			}
		}
	}
	return best, at
}

// Disjoint returns k arborescences with the root r and without a common arc, or false if a set is entered by fewer than
// k arcs. It follows the proof of Section 3.8 and tries all sets, so it is for small digraphs.
func Disjoint(d Digraph, r, k int) ([][]int, bool) {
	if low, _ := Weakest(d, r); low < k {
		return nil, false
	}
	left := make([]bool, len(d.Arcs))
	for i := range left {
		left[i] = true
	}
	var out [][]int
	for ; k > 0; k-- {
		var tree []int
		// region grow
		for reached := 1 << r; reached != 1<<d.N-1; {
			for i, a := range d.Arcs {
				if !left[i] || reached>>a.From&1 == 0 || reached>>a.To&1 == 1 {
					continue
				}
				left[i] = false
				if low, _ := weakest(d, r, left); low >= k-1 { // the rest is still good for k−1 arborescences
					tree = append(tree, i)
					reached |= 1 << a.To
					break
				}
				left[i] = true
			}
		}
		// endregion
		out = append(out, tree)
	}
	return out, true
}
