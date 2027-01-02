package permanent

// This file has the canonical paths of 12.4 and the numbers that the
// tests compare with lem:jsv-split and thm:jsv-congestion.

// inverse returns the array of the rows matched to each column, with -1
// at a column hole.
func inverse(s []int) []int {
	t := make([]int, len(s))
	for v := range t {
		t[v] = -1
	}
	for u, v := range s {
		if v >= 0 {
			t[v] = u
		}
	}
	return t
}

// PathA returns the states of the path from the perfect matching I to the
// perfect matching F. The cycles of I + F are taken in the order of their
// smallest rows. On a cycle with the smallest row v0 the path deletes
// (v0, v1) from I, then adds the edges (v2i, v2i-1) of F one by one, and
// at the end adds (v0, v2k-1).
func PathA(I, F []int) [][]int {
	n := len(I)
	fi := inverse(F)
	m := append([]int(nil), I...)
	out := [][]int{append([]int(nil), m...)}
	done := make([]bool, n)
	push := func() { out = append(out, append([]int(nil), m...)) }
	for v0 := 0; v0 < n; v0++ {
		if done[v0] || I[v0] == F[v0] {
			done[v0] = true
			continue
		}
		var rows []int // v0, v2, v4, ...
		for r := v0; ; {
			rows = append(rows, r)
			done[r] = true
			r = fi[I[r]]
			if r == v0 {
				break
			}
		}
		m[v0] = -1
		push()
		for _, r := range rows[1:] {
			m[r] = F[r]
			push()
		}
		m[v0] = F[v0]
		push()
	}
	return out
}

// PathB returns the states of the path from the near-perfect matching x
// to phi(x, F) = x + O, where O is the path of x + F between the holes of
// x. Each slide adds an edge of F at the row hole and deletes the edge of
// x at the same column; the last move adds the edge of F at the column
// hole.
func PathB(x, F []int) [][]int {
	m := append([]int(nil), x...)
	out := [][]int{append([]int(nil), m...)}
	xi := inverse(x)
	y := -1
	for u, v := range x {
		if v < 0 {
			y = u
		}
	}
	for {
		c := F[y]
		r := xi[c]
		m[y] = c
		if r < 0 { // c is the column hole: the up move
			out = append(out, append([]int(nil), m...))
			return out
		}
		m[r] = -1
		out = append(out, append([]int(nil), m...))
		y = r
	}
}

// Congestion returns the largest loads rho_A and rho_B of the type A
// paths between perfect matchings and the type B paths from the
// near-perfect matchings, and the longest lengths lA and lB. It also
// reports whether every step of every path is a move of the chain.
func (e *Exact) Congestion() (rhoA, rhoB float64, lA, lB int, ok bool) {
	N := len(e.States)
	loadA := map[int]float64{}
	loadB := map[int]float64{}
	ok = true
	var perf []int
	for i := range e.States {
		if e.Class(i) == 0 {
			perf = append(perf, i)
		}
	}
	add := func(load map[int]float64, path [][]int, w float64) int {
		for k := 0; k+1 < len(path); k++ {
			a := e.Index[key(path[k])]
			b := e.Index[key(path[k+1])]
			if a == b || e.P[a][b] <= 0 {
				ok = false
			}
			load[a*N+b] += w
		}
		return len(path) - 1
	}
	for _, i := range perf {
		for _, j := range perf {
			w := e.Pi[i] * e.Pi[j]
			l := add(loadA, PathA(e.States[i], e.States[j]), w)
			lA = max(lA, l)
		}
	}
	for i := range e.States {
		if e.Class(i) == 0 {
			continue
		}
		for _, j := range perf {
			w := e.Pi[i] * e.Pi[j]
			l := add(loadB, PathB(e.States[i], e.States[j]), w)
			lB = max(lB, l)
		}
	}
	q := func(t int) float64 {
		a, b := t/N, t%N
		return min(e.Pi[a], e.Pi[b]) / float64(2*e.N*e.N)
	}
	for t, s := range loadA {
		rhoA = max(rhoA, s/q(t))
	}
	for t, s := range loadB {
		rhoB = max(rhoB, s/q(t))
	}
	return rhoA, rhoB, lA, lB, ok
}

// Split returns the variance of f under pi and the right side
// S_A / p^2 + 2 S_B / p of lem:jsv-split.
func (e *Exact) Split(f []float64) (varf, bound float64) {
	mean := 0.0
	for i, p := range e.Pi {
		mean += p * f[i]
	}
	for i, p := range e.Pi {
		varf += p * (f[i] - mean) * (f[i] - mean)
	}
	p, sa, sb := 0.0, 0.0, 0.0
	var perf []int
	for i := range e.States {
		if e.Class(i) == 0 {
			perf = append(perf, i)
			p += e.Pi[i]
		}
	}
	for _, i := range perf {
		for _, j := range perf {
			d := f[i] - f[j]
			sa += e.Pi[i] * e.Pi[j] * d * d
		}
	}
	for i := range e.States {
		if e.Class(i) == 0 {
			continue
		}
		for _, j := range perf {
			path := PathB(e.States[i], e.States[j])
			k := e.Index[key(path[len(path)-1])]
			d := f[i] - f[k]
			sb += e.Pi[i] * e.Pi[j] * d * d
		}
	}
	return varf, sa/(p*p) + 2*sb/p
}

// Dirichlet returns the Dirichlet form of f.
func (e *Exact) Dirichlet(f []float64) float64 {
	s := 0.0
	for i := range e.P {
		for j, p := range e.P[i] {
			if i != j {
				d := f[i] - f[j]
				s += e.Pi[i] * p * d * d
			}
		}
	}
	return s / 2
}
