package permanent

import (
	"math"
	"sort"
)

// Exact is the chain with hole weights as a matrix, for small n. States
// lists the perfect and near-perfect matchings as row arrays with -1 at
// the row hole, Pi is the stationary law, and P the transition matrix.
type Exact struct {
	N      int
	Lam, W [][]float64
	States [][]int
	Index  map[int]int
	Pi     []float64
	P      [][]float64
}

// key encodes a row array as an integer in base n + 1.
func key(s []int) int {
	k := 0
	for i := len(s) - 1; i >= 0; i-- {
		k = k*(len(s)+1) + s[i] + 1
	}
	return k
}

// injections lists the maps from the rows other than hu to the columns
// other than hv that are one to one; hu = hv = -1 gives the permutations.
func injections(n, hu, hv int) [][]int {
	var out [][]int
	s := make([]int, n)
	used := make([]bool, n)
	var rec func(u int)
	rec = func(u int) {
		if u == n {
			out = append(out, append([]int(nil), s...))
			return
		}
		if u == hu {
			s[u] = -1
			rec(u + 1)
			return
		}
		for v := 0; v < n; v++ {
			if v != hv && !used[v] {
				used[v], s[u] = true, v
				rec(u + 1)
				used[v] = false
			}
		}
	}
	rec(0)
	return out
}

// NewExact builds the chain with the activities lam and the weights w.
func NewExact(lam, w [][]float64) *Exact {
	n := len(lam)
	e := &Exact{N: n, Lam: lam, W: w, Index: map[int]int{}}
	e.States = injections(n, -1, -1)
	for u := 0; u < n; u++ {
		for v := 0; v < n; v++ {
			e.States = append(e.States, injections(n, u, v)...)
		}
	}
	c := NewChain(lam, w)
	N := len(e.States)
	e.Pi = make([]float64, N)
	z := 0.0
	for i, s := range e.States {
		e.Index[key(s)] = i
		c.set(s)
		e.Pi[i] = c.Weight()
		z += e.Pi[i]
	}
	for i := range e.Pi {
		e.Pi[i] /= z
	}
	e.P = make([][]float64, N)
	for i, s := range e.States {
		e.P[i] = make([]float64, N)
		e.P[i][i] = 1
		for u := 0; u < n; u++ {
			for v := 0; v < n; v++ {
				c.set(s)
				kind, x, r := c.propose(u, v)
				if kind == none {
					continue
				}
				c.apply(kind, u, v, x)
				j := e.Index[key(c.Row)]
				p := math.Min(1, r) / float64(2*n*n)
				e.P[i][j] += p
				e.P[i][i] -= p
			}
		}
	}
	return e
}

// Class returns 0 for a perfect matching and 1 + n u + v for a
// near-perfect matching with the holes u and v.
func (e *Exact) Class(i int) int {
	s := e.States[i]
	hu, used := -1, make([]bool, e.N)
	for u, v := range s {
		if v < 0 {
			hu = u
		} else {
			used[v] = true
		}
	}
	if hu < 0 {
		return 0
	}
	for v := range used {
		if !used[v] {
			return 1 + e.N*hu + v
		}
	}
	return -1
}

// Shares returns the stationary probability of each of the n^2 + 1
// classes.
func (e *Exact) Shares() []float64 {
	sh := make([]float64, e.N*e.N+1)
	for i, p := range e.Pi {
		sh[e.Class(i)] += p
	}
	return sh
}

// Balanced reports whether pi(x)P(x, y) = pi(y)P(y, x) up to tol.
func (e *Exact) Balanced(tol float64) bool {
	for i := range e.P {
		for j := range e.P {
			a, b := e.Pi[i]*e.P[i][j], e.Pi[j]*e.P[j][i]
			if math.Abs(a-b) > tol*(a+b) {
				return false
			}
		}
	}
	return true
}

// Gap returns 1 minus the second largest eigenvalue of P.
func (e *Exact) Gap() float64 {
	N := len(e.P)
	a := make([][]float64, N)
	for i := range a {
		a[i] = make([]float64, N)
		for j := range a[i] {
			a[i][j] = math.Sqrt(e.Pi[i]/e.Pi[j]) * e.P[i][j]
		}
	}
	for i := range a { // make it exactly symmetric
		for j := 0; j < i; j++ {
			m := (a[i][j] + a[j][i]) / 2
			a[i][j], a[j][i] = m, m
		}
	}
	ev := jacobi(a)
	sort.Float64s(ev)
	return 1 - ev[N-2]
}

// jacobi returns the eigenvalues of the symmetric matrix a by the cyclic
// method of Jacobi. It changes a.
func jacobi(a [][]float64) []float64 {
	n := len(a)
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				off += a[i][j] * a[i][j]
			}
		}
		if off < 1e-26 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if math.Abs(a[p][q]) < 1e-300 {
					continue
				}
				th := (a[q][q] - a[p][p]) / (2 * a[p][q])
				t := 1 / (math.Abs(th) + math.Sqrt(th*th+1))
				if th < 0 {
					t = -t
				}
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := 0; k < n; k++ {
					akp, akq := a[k][p], a[k][q]
					a[k][p] = c*akp - s*akq
					a[k][q] = s*akp + c*akq
				}
				for k := 0; k < n; k++ {
					apk, aqk := a[p][k], a[q][k]
					a[p][k] = c*apk - s*aqk
					a[q][k] = s*apk + c*aqk
				}
			}
		}
	}
	ev := make([]float64, n)
	for i := range ev {
		ev[i] = a[i][i]
	}
	return ev
}
