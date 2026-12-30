package arrangement

// diff is the hyperplane x_i - x_j = c in Q^n, with coordinates numbered from 0.
func diff(n, i, j int, c int64) Hyperplane {
	a := make([]int64, n)
	a[i], a[j] = 1, -1
	h, _ := NewHyperplane(a, c)
	return h
}

// sum is the hyperplane x_i + x_j = 0.
func sum(n, i, j int) Hyperplane {
	a := make([]int64, n)
	a[i], a[j] = 1, 1
	h, _ := NewHyperplane(a, 0)
	return h
}

// coord is the hyperplane x_i = c.
func coord(n, i int, c int64) Hyperplane {
	a := make([]int64, n)
	a[i] = 1
	h, _ := NewHyperplane(a, c)
	return h
}

// Deformation is the arrangement of the hyperplanes x_i - x_j = c for i < j and c in cs.
func Deformation(n int, cs ...int64) Arr {
	var hs []Hyperplane
	for i := range n {
		for j := i + 1; j < n; j++ {
			for _, c := range cs {
				hs = append(hs, diff(n, i, j, c))
			}
		}
	}
	return New(n, hs)
}

// Braid is the braid arrangement x_i = x_j in Q^n.
func Braid(n int) Arr { return Deformation(n, 0) }

// Shi is the Shi arrangement x_i - x_j = 0, 1 for i < j.
func Shi(n int) Arr { return Deformation(n, 0, 1) }

// Catalan is the Catalan arrangement x_i - x_j = -1, 0, 1 for i < j.
func Catalan(n int) Arr { return Deformation(n, -1, 0, 1) }

// Linial is the arrangement x_i - x_j = 1 for i < j.
func Linial(n int) Arr { return Deformation(n, 1) }

// Semiorder is the arrangement x_i - x_j = -1, 1 for i < j.
func Semiorder(n int) Arr { return Deformation(n, -1, 1) }

// Coordinate is the arrangement of the n coordinate hyperplanes x_i = 0.
func Coordinate(n int) Arr {
	var hs []Hyperplane
	for i := range n {
		hs = append(hs, coord(n, i, 0))
	}
	return New(n, hs)
}

// BraidZero is the braid arrangement together with the hyperplanes x_i = 0.
func BraidZero(n int) Arr {
	a := Braid(n)
	return New(n, append(a.H, Coordinate(n).H...))
}

// TypeB is the arrangement x_i = 0 and x_i = ±x_j.
func TypeB(n int) Arr {
	hs := slicesClone(BraidZero(n).H)
	for i := range n {
		for j := i + 1; j < n; j++ {
			hs = append(hs, sum(n, i, j))
		}
	}
	return New(n, hs)
}

// Graphical is the arrangement x_i = x_j for the edges ij of a graph on the vertices 0, ..., n - 1.
func Graphical(n int, edges [][2]int) Arr {
	var hs []Hyperplane
	for _, e := range edges {
		hs = append(hs, diff(n, e[0], e[1], 0))
	}
	return New(n, hs)
}

// Parallel is the arrangement of the m hyperplanes x_1 = 0, 1, ..., m - 1 in Q^n.
func Parallel(n, m int) Arr {
	var hs []Hyperplane
	for c := range m {
		hs = append(hs, coord(n, 0, int64(c)))
	}
	return New(n, hs)
}

func slicesClone(h []Hyperplane) []Hyperplane { return append([]Hyperplane(nil), h...) }

// Chromatic returns the number of proper colorings of the graph with t colors, by search.
func Chromatic(n int, edges [][2]int, t int) int64 {
	adj := make([][]int, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	col := make([]int, n)
	var count func(v int) int64
	count = func(v int) int64 {
		if v == n {
			return 1
		}
		var s int64
		for c := range t {
			ok := true
			for _, u := range adj[v] {
				if u < v && col[u] == c {
					ok = false
					break
				}
			}
			if ok {
				col[v] = c
				s += count(v + 1)
			}
		}
		return s
	}
	return count(0)
}
