package npsets

import "slices"

// region pad

// Pad appends the word y to the formula f. The marker is a clause with one new variable, written
// twice. Then comes one clause with a new variable for each letter: v for 1, and -v for 0.
func Pad(f CNF, y []int) CNF {
	g := CNF{f.Vars + 1 + len(y), slices.Clone(f.Clauses)}
	mark := f.Vars + 1
	g.clause(mark)
	g.clause(mark)
	for i, a := range y {
		g.clause((2*a - 1) * (mark + 1 + i))
	}
	return g
}

// Unpad finds the last clause that is written twice, one after the other, and reads y behind it.
func Unpad(g CNF) []int {
	for i := len(g.Clauses) - 1; i > 0; i-- {
		if slices.Equal(g.Clauses[i], g.Clauses[i-1]) {
			var y []int
			for _, c := range g.Clauses[i+1:] {
				if len(c) > 0 && c[0] > 0 {
					y = append(y, 1)
				} else {
					y = append(y, 0)
				}
			}
			return y
		}
	}
	return nil
}

// endregion pad

// Pad3 does the same for formulas in which each clause has three literals on different variables.
func Pad3(f CNF, y []int) CNF {
	g := CNF{f.Vars, slices.Clone(f.Clauses)}
	add := func(sign, times int) {
		a := g.Vars
		g.Vars += 3
		for range times {
			g.clause(sign*(a+1), sign*(a+2), sign*(a+3))
		}
	}
	add(1, 2)
	for _, a := range y {
		add(2*a-1, 1)
	}
	return g
}

// Graph is a graph on the vertices 0, ..., len(G)-1 with its matrix.
type Graph [][]bool

func (g Graph) grow(k int) Graph {
	n := len(g) + k
	h := make(Graph, n)
	for i := range h {
		h[i] = make([]bool, n)
		if i < len(g) {
			copy(h[i], g[i])
		}
	}
	return h
}

func (g Graph) join(a, b int) { g[a][b], g[b][a] = true, true }

// letters writes y from the last letter to the first, each letter twice, and then 1, 0. So the word
// read from its end begins with 0, 1 and goes on with the doubled letters of y.
func letters(y []int) []int {
	var w []int
	for i := len(y) - 1; i >= 0; i-- {
		w = append(w, y[i], y[i])
	}
	return append([]int{1, 0}, w...)
}

// read is the inverse: next gives the letters from the end of the word.
func read(next func() (int, bool)) []int {
	var y []int
	for {
		a, ok := next()
		b, ok2 := next()
		if !ok || !ok2 || a != b {
			return y
		}
		y = append(y, a)
	}
}

// PadClique adds three vertices that are joined to all others and to each other, and then a pair of
// vertices for each letter, joined for 1. The number k grows by 3.
func PadClique(g Graph, k int, y []int) (Graph, int) {
	n, w := len(g), letters(y)
	h := g.grow(3 + 2*len(w))
	for i := range 3 {
		for v := range n + i {
			h.join(n+i, v)
		}
	}
	for i, a := range w {
		if a == 1 {
			h.join(n+3+2*i, n+4+2*i)
		}
	}
	return h, k + 3
}

// UnpadClique reads the pairs from the last vertex.
func UnpadClique(g Graph) []int {
	end := len(g)
	return read(func() (int, bool) {
		end -= 2
		if end < 0 {
			return 0, false
		}
		if g[end][end+1] {
			return 1, true
		}
		return 0, true
	})
}

// PadPath adds a vertex u that is joined to all others, a vertex v that is joined to u, and then a
// chain of triples a, b, c with the edges ab and bc, and the edge ac for the letter 1.
func PadPath(g Graph, y []int) Graph {
	n, w := len(g), letters(y)
	h := g.grow(2 + 3*len(w))
	for v := range n {
		h.join(n, v)
	}
	for v := n + 1; v < len(h); v++ {
		h.join(v-1, v)
	}
	for i, a := range w {
		if a == 1 {
			h.join(n+2+3*i, n+4+3*i)
		}
	}
	return h
}

// UnpadPath reads the triples from the last vertex.
func UnpadPath(g Graph) []int {
	end := len(g)
	return read(func() (int, bool) {
		end -= 3
		if end < 0 {
			return 0, false
		}
		if g[end][end+2] {
			return 1, true
		}
		return 0, true
	})
}

// HasClique reports whether g has k vertices that are joined in pairs.
func (g Graph) HasClique(k int) bool {
	var try func(from int, chosen []int) bool
	try = func(from int, chosen []int) bool {
		if len(chosen) >= k {
			return true
		}
		for v := from; v < len(g); v++ {
			ok := true
			for _, u := range chosen {
				ok = ok && g[u][v]
			}
			if ok && try(v+1, append(chosen[:len(chosen):len(chosen)], v)) {
				return true
			}
		}
		return false
	}
	return try(0, nil)
}

// HasPath reports whether g has a path through all its vertices.
func (g Graph) HasPath() bool {
	n := len(g)
	used := make([]bool, n)
	var try func(v, left int) bool
	try = func(v, left int) bool {
		if left == 0 {
			return true
		}
		for w := range n {
			if !used[w] && g[v][w] {
				used[w] = true
				if try(w, left-1) {
					return true
				}
				used[w] = false
			}
		}
		return false
	}
	for v := range n {
		clear(used)
		used[v] = true
		if try(v, n-1) {
			return true
		}
	}
	return n == 0
}
