// Package locallemma implements the resampling algorithm of Moser and Tardos for D4, Chapter 5
// (alg:lll-resample), with its two uses in the chapter: 2-colorings of hypergraphs with no monochromatic edge
// (alg:lll-hypergraph-coloring) and assignments that satisfy a formula of k-SAT (alg:lll-ksat). It also builds the
// dependency graph of events that share a variable, evaluates the condition of the general local lemma and the bound
// on the mean number of resamplings, and draws random hypergraphs and formulas in which each vertex or variable lies
// in few edges or clauses.
package locallemma

import (
	"math/rand/v2"
	"slices"
)

// An Event is a bad event that depends on finitely many variables. Vars lists its variables, with no repeats, and
// Holds reports whether the event holds at the assignment x.
type Event struct {
	Vars  []int
	Holds func(x []int) bool
}

// Resample runs the algorithm of Moser and Tardos. The n variables are independent and uniform on {0, ..., q-1}.
// While some event holds, it takes the first such event in the order of the slice and draws its variables again. It
// stops when no event holds, or when it has made maxSteps resamplings; a negative maxSteps acts as 0. It returns
// the assignment, the number of resamplings, and true when no event holds. It panics if q < 1.
func Resample(n, q int, events []Event, maxSteps int, rng *rand.Rand) ([]int, int, bool) {
	if q < 1 {
		panic("locallemma: Resample needs q >= 1")
	}
	// region resample
	x := make([]int, n)
	for v := range x {
		x[v] = rng.IntN(q)
	}
	steps := 0
	for {
		bad := -1
		for i, e := range events {
			if e.Holds(x) {
				bad = i // the first event that holds
				break
			}
		}
		if bad < 0 {
			return x, steps, true
		}
		if steps >= maxSteps {
			return x, steps, false
		}
		for _, v := range events[bad].Vars {
			x[v] = rng.IntN(q) // a new value, independent of the past
		}
		steps++
	}
	// endregion
}

// Monochromatic reports whether all vertices of the edge have the same color under x. An empty edge counts as
// monochromatic, so a hypergraph with an empty edge has no good coloring.
func Monochromatic(edge []int, x []int) bool {
	if len(edge) == 0 {
		return true
	}
	for _, v := range edge[1:] {
		if x[v] != x[edge[0]] {
			return false
		}
	}
	return true
}

// ColorHypergraph looks for a 2-coloring of the hypergraph with the vertices 0, ..., n-1 and the given edges in
// which no edge is monochromatic. The colors are 0 and 1. It returns the coloring, the number of resamplings, and
// true when no edge is monochromatic.
func ColorHypergraph(n int, edges [][]int, maxSteps int, rng *rand.Rand) ([]int, int, bool) {
	// region hypergraph
	events := make([]Event, len(edges))
	for i, f := range edges {
		events[i] = Event{Vars: f, Holds: func(x []int) bool { return Monochromatic(f, x) }}
	}
	return Resample(n, 2, events, maxSteps, rng)
	// endregion
}

// A Literal is the variable Var (Neg false) or its negation (Neg true). The values of a variable are 0 and 1.
type Literal struct {
	Var int
	Neg bool
}

// True reports whether the literal is true under x.
func (l Literal) True(x []int) bool {
	return (x[l.Var] == 1) != l.Neg
}

// Violated reports whether all literals of the clause are false under x. The clause forbids this one assignment
// of its variables.
func Violated(clause []Literal, x []int) bool {
	for _, l := range clause {
		if l.True(x) {
			return false
		}
	}
	return true
}

// SolveKSAT looks for an assignment of the variables 0, ..., n-1 that satisfies every clause. Each clause has
// literals on different variables. It returns the assignment, the number of resamplings, and true when every clause
// is satisfied.
func SolveKSAT(n int, clauses [][]Literal, maxSteps int, rng *rand.Rand) ([]int, int, bool) {
	// region ksat
	events := make([]Event, len(clauses))
	for i, c := range clauses {
		vars := make([]int, len(c))
		for j, l := range c {
			vars[j] = l.Var
		}
		events[i] = Event{Vars: vars, Holds: func(x []int) bool { return Violated(c, x) }}
	}
	return Resample(n, 2, events, maxSteps, rng)
	// endregion
}

// DependencyGraph returns, for each event, the other events that share a variable with it, in increasing order.
func DependencyGraph(n int, events []Event) [][]int {
	on := make([][]int, n) // on[v] lists the events that depend on the variable v
	for i, e := range events {
		for _, v := range e.Vars {
			on[v] = append(on[v], i)
		}
	}
	nbrs := make([][]int, len(events))
	mark := make([]int, len(events))
	for i := range mark {
		mark[i] = -1
	}
	for i, e := range events {
		mark[i] = i
		for _, v := range e.Vars {
			for _, j := range on[v] {
				if mark[j] != i {
					mark[j] = i
					nbrs[i] = append(nbrs[i], j)
				}
			}
		}
	}
	for i := range nbrs {
		slices.Sort(nbrs[i])
	}
	return nbrs
}

// MaxDegree returns the largest number of neighbors of an event in the dependency graph nbrs.
func MaxDegree(nbrs [][]int) int {
	d := 0
	for _, s := range nbrs {
		d = max(d, len(s))
	}
	return d
}

// GeneralCondition reports whether p[i] <= x[i] * prod over the neighbors j of i of (1 - x[j]) for every event i,
// the condition of the general local lemma, with each x[i] in [0, 1).
func GeneralCondition(p, x []float64, nbrs [][]int) bool {
	for i := range p {
		if x[i] < 0 || x[i] >= 1 {
			return false
		}
		r := x[i]
		for _, j := range nbrs[i] {
			r *= 1 - x[j]
		}
		if p[i] > r {
			return false
		}
	}
	return true
}

// MeanBound returns the sum of x[i] / (1 - x[i]), the bound of Moser and Tardos on the mean number of resamplings.
func MeanBound(x []float64) float64 {
	s := 0.0
	for _, xi := range x {
		s += xi / (1 - xi)
	}
	return s
}

// pick returns k different elements of avail, chosen uniformly, by a partial shuffle of a copy.
func pick(avail []int, k int, rng *rand.Rand) []int {
	a := append([]int(nil), avail...)
	for i := 0; i < k; i++ {
		j := i + rng.IntN(len(a)-i)
		a[i], a[j] = a[j], a[i]
	}
	return a[:k]
}

// RandomHypergraph draws m edges of k vertices among 0, ..., n-1, one at a time. Each edge is uniform among the
// k-sets of the vertices that still lie in fewer than maxDeg edges, so each vertex lies in at most maxDeg edges. It
// returns false if at some step fewer than k vertices are left.
func RandomHypergraph(n, m, k, maxDeg int, rng *rand.Rand) ([][]int, bool) {
	deg := make([]int, n)
	edges := make([][]int, 0, m)
	for len(edges) < m {
		var avail []int
		for v := range deg {
			if deg[v] < maxDeg {
				avail = append(avail, v)
			}
		}
		if len(avail) < k {
			return edges, false
		}
		f := pick(avail, k, rng)
		for _, v := range f {
			deg[v]++
		}
		edges = append(edges, f)
	}
	return edges, true
}

// RandomKSAT draws m clauses of k literals on the variables 0, ..., n-1 in the same way as RandomHypergraph, so
// each variable lies in at most maxOcc clauses, and gives each literal a random sign.
func RandomKSAT(n, m, k, maxOcc int, rng *rand.Rand) ([][]Literal, bool) {
	edges, ok := RandomHypergraph(n, m, k, maxOcc, rng)
	clauses := make([][]Literal, len(edges))
	for i, f := range edges {
		clauses[i] = make([]Literal, k)
		for j, v := range f {
			clauses[i][j] = Literal{Var: v, Neg: rng.IntN(2) == 1}
		}
	}
	return clauses, ok
}
