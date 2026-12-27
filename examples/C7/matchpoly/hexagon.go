package matchpoly

// Hexagon returns the slack matrix S of a regular hexagon and nonnegative matrices T and W with S = TW. The rows of S are
// the sides, the columns are the corners, and the distance of a side to its next corners is 1.
func Hexagon() (s, t, w [][]int) {
	for i := range 6 {
		row := make([]int, 6)
		for k, d := range []int{0, 0, 1, 2, 2, 1} {
			row[(i+k)%6] = d
		}
		s = append(s, row)
	}
	// region hexagon
	w = [][]int{ // the five sides of the roof, at the corners 0, …, 5
		{0, 1, 0, 0, 1, 0}, // the bottom
		{0, 0, 1, 1, 0, 0}, // the two slopes
		{1, 0, 0, 0, 0, 1},
		{0, 0, 0, 1, 2, 1}, // the two triangles
		{1, 2, 1, 0, 0, 0},
	}
	t = [][]int{ // each side of the hexagon as a sum of sides of the roof
		{0, 1, 0, 1, 0},
		{0, 0, 1, 1, 0},
		{1, 0, 2, 0, 0},
		{0, 0, 1, 0, 1},
		{0, 1, 0, 0, 1},
		{1, 2, 0, 0, 0},
	}
	// endregion
	return s, t, w
}

// Mul returns the product of two integer matrices.
func Mul(a, b [][]int) [][]int {
	p := make([][]int, len(a))
	for i := range a {
		p[i] = make([]int, len(b[0]))
		for j := range p[i] {
			for k := range b {
				p[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return p
}

// Isolated returns the number of the weights w: E → {1, …, top} of a graph for which only one perfect matching has the
// smallest weight, and the number of all weights.
func Isolated(g Graph, top int) (good, all int) {
	var sets [][]int
	for _, p := range g.PerfectMatchings() {
		var s []int
		for i, a := range p {
			if a.Sign() > 0 {
				s = append(s, i)
			}
		}
		sets = append(sets, s)
	}
	w := make([]int, len(g.Edges))
	var run func(i int)
	run = func(i int) {
		if i < len(w) {
			for w[i] = 1; w[i] <= top; w[i]++ {
				run(i + 1)
			}
			return
		}
		best, times := 0, 0
		for _, s := range sets {
			sum := 0
			for _, e := range s {
				sum += w[e]
			}
			if times == 0 || sum < best {
				best, times = sum, 1
			} else if sum == best {
				times++
			}
		}
		all++
		if times == 1 {
			good++
		}
	}
	run(0)
	return good, all
}
