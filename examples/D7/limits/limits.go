// Package limits has the programs of D7 Chapter 11: homomorphism densities of step functions, random graphs from a
// graphon, and a local search for a lower bound of the cut norm.
package limits

import "math"

// Step is a symmetric step function on the unit square: V[i][j] is its value on the product of the intervals i and j,
// and Len[i] is the length of the interval i. The lengths have the sum 1.
type Step struct {
	Len []float64
	V   [][]float64
}

// Equal returns the step function with the values v and with intervals of equal length.
func Equal(v [][]float64) Step {
	l := make([]float64, len(v))
	for i := range l {
		l[i] = 1 / float64(len(v))
	}
	return Step{l, v}
}

// Small is a small graph H: N[v] lists the neighbors of the vertex v that are smaller than v.
type Small struct{ N [][]int }

// NewSmall returns the graph with n vertices 0, ..., n-1 and the given edges.
func NewSmall(n int, edges ...[2]int) Small {
	h := Small{make([][]int, n)}
	for _, e := range edges {
		h.N[max(e[0], e[1])] = append(h.N[max(e[0], e[1])], min(e[0], e[1]))
	}
	return h
}

// Path returns the path with e edges.
func Path(e int) Small {
	h := NewSmall(e + 1)
	for v := 1; v <= e; v++ {
		h.N[v] = []int{v - 1}
	}
	return h
}

// Cycle returns the cycle with n >= 3 vertices.
func Cycle(n int) Small {
	h := Path(n - 1)
	h.N[n-1] = append(h.N[n-1], 0)
	return h
}

// Complete returns the complete graph with n vertices.
func Complete(n int) Small {
	h := NewSmall(n)
	for v := range h.N {
		for u := 0; u < v; u++ {
			h.N[v] = append(h.N[v], u)
		}
	}
	return h
}

// Bipartite returns the complete bipartite graph with sides of r and s vertices.
func Bipartite(r, s int) Small {
	h := NewSmall(r + s)
	for v := r; v < r+s; v++ {
		for u := 0; u < r; u++ {
			h.N[v] = append(h.N[v], u)
		}
	}
	return h
}

// Edges returns the number of edges.
func (h Small) Edges() int {
	e := 0
	for _, n := range h.N {
		e += len(n)
	}
	return e
}

// active returns for each v the vertices below v that have a neighbor in v, v+1, ...
func (h Small) active() [][]int {
	act := make([][]int, len(h.N)+1)
	for v := range h.N {
		used := make([]bool, v)
		for _, n := range h.N[v:] {
			for _, u := range n {
				if u < v {
					used[u] = true
				}
			}
		}
		for u, b := range used {
			if b {
				act[v] = append(act[v], u)
			}
		}
	}
	return act
}

// Density returns t(H, W). The time and the memory for a step function with k blocks are about k^(a+1) and k^a, where a
// is the largest number of vertices u < v that have a neighbor in v, v+1, ..., for some vertex v of H.
func Density(h Small, w Step) float64 {
	k, act := len(w.Len), h.active()
	memo := make([][]float64, len(h.N)) // memo[v][key] is a sum that is known, or NaN
	for v := range memo {
		size := 1
		for range act[v] {
			size *= k
		}
		memo[v] = make([]float64, size)
		for i := range memo[v] {
			memo[v][i] = math.NaN()
		}
	}
	at := make([]int, len(h.N))
	// region density
	var sum func(v int) float64
	sum = func(v int) float64 { // the sum over the blocks of v, v+1, ..., for given blocks of 0, ..., v-1
		if v == len(h.N) {
			return 1
		}
		key := 0
		for _, u := range act[v] {
			key = key*k + at[u]
		}
		if s := memo[v][key]; !math.IsNaN(s) {
			return s
		}
		s := 0.0
		for i := range k {
			p := w.Len[i]
			for _, u := range h.N[v] {
				p *= w.V[at[u]][i]
			}
			if p != 0 {
				at[v] = i
				s += p * sum(v+1)
			}
		}
		memo[v][key] = s
		return s
	}
	// endregion
	return sum(0)
}

// Rand is a small random number generator (splitmix64). The programs for the figures use the same one.
type Rand uint64

// Float returns the next random number in [0, 1).
func (r *Rand) Float() float64 {
	*r += 0x9e3779b97f4a7c15
	z := uint64(*r)
	z = (z ^ z>>30) * 0xbf58476d1ce4e5b9
	z = (z ^ z>>27) * 0x94d049bb133111eb
	z ^= z >> 31
	return float64(z>>11) / (1 << 53)
}

// Product is the graphon W(x, y) = xy.
func Product(x, y float64) float64 { return x * y }

// Sample returns the step function of a W-random graph with n vertices, and the points of its vertices. The vertices
// are in the order in which the points are chosen.
func Sample(w func(x, y float64) float64, n int, r *Rand) (Step, []float64) {
	x := make([]float64, n)
	for i := range x {
		x[i] = r.Float()
	}
	v := matrix(n)
	for j := range n {
		for i := range j {
			if r.Float() < w(x[i], x[j]) {
				v[i][j], v[j][i] = 1, 1
			}
		}
	}
	return Equal(v), x
}

// Growing returns the step function of the growing graph with n vertices: vertex j is joined to each older vertex i
// with probability i/j, where the vertices are 1, ..., n.
func Growing(n int, r *Rand) Step {
	v := matrix(n)
	for j := range n {
		for i := range j {
			if r.Float()*float64(j+1) < float64(i+1) {
				v[i][j], v[j][i] = 1, 1
			}
		}
	}
	return Equal(v)
}

func matrix(n int) [][]float64 {
	v := make([][]float64, n)
	for i := range v {
		v[i] = make([]float64, n)
	}
	return v
}

// Minus returns the step function of the values W(x[i], x[j]), with 0 on the diagonal, taken from u.
func Minus(u Step, w func(x, y float64) float64, x []float64) Step {
	v := matrix(len(x))
	for i := range v {
		for j := range v {
			if i != j {
				v[i][j] = u.V[i][j] - w(x[i], x[j])
			}
		}
	}
	return Step{u.Len, v}
}

// best returns the set of all rows i with a positive sum of sign * u over the columns in y, and the sum over this set.
func best(u Step, y []bool, sign float64) (x []bool, total float64) {
	x = make([]bool, len(u.Len))
	for i, row := range u.V {
		s := 0.0
		for j, in := range y {
			if in {
				s += u.Len[j] * row[j]
			}
		}
		if s *= sign * u.Len[i]; s > 0 {
			x[i] = true
			total += s
		}
	}
	return x, total
}

// CutSearch returns a lower bound for the cut norm of u: the best of several local searches from random sets.
func CutSearch(u Step, tries int, r *Rand) float64 {
	most := 0.0
	for t := range 2 * tries {
		sign := float64(1 - 2*(t%2))
		y := make([]bool, len(u.Len))
		for j := range y {
			y[j] = r.Float() < 0.5
		}
		for old := -1.0; ; {
			x, _ := best(u, y, sign)
			z, now := best(u, x, sign)
			if now <= old+1e-12 {
				break
			}
			y, old = z, now
			most = math.Max(most, now)
		}
	}
	return most
}

// CutNorm returns the cut norm of u. It tries all sets of rows, so it is for at most about 20 blocks.
func CutNorm(u Step) float64 {
	most := 0.0
	for s := range 1 << len(u.Len) {
		x := make([]bool, len(u.Len))
		for i := range x {
			x[i] = s>>i&1 == 1
		}
		for _, sign := range []float64{1, -1} {
			_, now := best(u, x, sign)
			most = math.Max(most, now)
		}
	}
	return most
}
