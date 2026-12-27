package tour

import (
	"math/big"
	"slices"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

// Node is a node of a proof that no tour is shorter than some length. A node with children splits the tours into those
// that use the pair Branch and those that do not. A leaf has a dual solution: a price for each town, and sets with
// widths that are not negative.
type Node struct {
	Branch  [2]int
	In, Out int // the numbers of the children, 0 in a leaf
	Prices  []*big.Rat
	Sets    [][]bool
	Widths  []*big.Rat
	Value   *big.Rat // the bound of the program in this node
}

// Run has the best tour, the proof, and the work of a run.
type Run struct {
	Tour          []int
	Nodes         []Node
	Pairs         [][2]int // the pairs that the programs have seen
	Cuts, Restart int
}

// subproblem is a node that is still open.
type subproblem struct {
	node int
	p    Program
	t    *polyhedra.Tableau
	in   int // the number of pairs that a tour of this node must use
}

func copyTableau(t *polyhedra.Tableau) *polyhedra.Tableau {
	s, copied := *t, func(v []*big.Rat) []*big.Rat {
		w := make([]*big.Rat, len(v))
		for i := range v {
			w[i] = new(big.Rat).Set(v[i])
		}
		return w
	}
	s.Basic, s.Free = slices.Clone(t.Basic), slices.Clone(t.Free)
	s.B, s.C, s.Z, s.A = copied(t.B), copied(t.C), new(big.Rat).Set(t.Z), nil
	for _, r := range t.A {
		s.A = append(s.A, copied(r))
	}
	return &s
}

// raise adds m to the coefficient of the unknown e in the objective function of a tableau.
func raise(t *polyhedra.Tableau, e int, m int64) {
	x := big.NewRat(m, 1)
	for j, f := range t.Free {
		if f == e {
			t.C[j].Add(t.C[j], x)
		}
	}
	for i, b := range t.Basic {
		if b == e {
			t.Z.Add(t.Z, new(big.Rat).Mul(x, t.B[i]))
			for j := range t.C {
				t.C[j].Sub(t.C[j], new(big.Rat).Mul(x, t.A[i][j]))
			}
		}
	}
}

// near returns the pairs of each town with its k nearest towns, and the pairs of the tour.
func near(d [][]int, k int, tour []int) [][2]int {
	want := map[[2]int]bool{}
	for u := range d {
		var others []int
		for v := range d {
			if v != u {
				others = append(others, v)
			}
		}
		sort.SliceStable(others, func(i, j int) bool { return d[u][others[i]] < d[u][others[j]] })
		for _, v := range others[:min(k, len(others))] {
			want[[2]int{min(u, v), max(u, v)}] = true
		}
	}
	for i, u := range tour {
		v := tour[(i+1)%len(tour)]
		want[[2]int{min(u, v), max(u, v)}] = true
	}
	var pairs [][2]int
	for _, e := range AllPairs(len(d)) {
		if want[e] {
			pairs = append(pairs, e)
		}
	}
	return pairs
}

// BranchAndCut finds a best tour for n ≥ 3 towns and a proof for CheckProof. The first tour is given. The programs use only
// the pairs of each town with its k nearest towns, and more pairs if the proof needs them.
func BranchAndCut(d [][]int, start []int, k int) (Run, error) {
	r := Run{Tour: start, Pairs: near(d, k, start)}
	for {
		if err := r.search(d); err != nil {
			return r, err
		}
		more := missing(d, r.Pairs, r.Nodes)
		if len(more) == 0 {
			return r, nil
		}
		r.Pairs = append(r.Pairs, more...)
		r.Restart++
	}
}

// search runs branch and cut on the present pairs.
func (r *Run) search(d [][]int) error {
	big1 := int64(Length(d, r.Tour)) // a cost that makes the wrong choice for a pair too expensive
	p := Program{N: len(d), Pairs: r.Pairs}
	c := make([]*big.Rat, len(p.Pairs))
	for i, e := range p.Pairs {
		c[i] = big.NewRat(int64(-d[e[0]][e[1]]), 1)
	}
	root := polyhedra.New(c, p.Degrees())
	if err := root.Dual(); err != nil { // no cost is negative, so x = 0 is a start for the dual method
		return err
	}
	r.Nodes = []Node{{}}
	open := []subproblem{{0, p, root, 0}}
	// region branch-and-cut
	for len(open) > 0 {
		q := open[len(open)-1]
		open = open[:len(open)-1]
		if err := q.t.Primal(); err != nil { // the costs of one pair have changed
			return err
		}
		var bound *big.Rat
		for {
			bound = new(big.Rat).Neg(q.t.Z)
			bound.Add(bound, big.NewRat(int64(q.in)*big1, 1))
			if enough(bound, Length(d, r.Tour)) {
				break
			}
			cut, found := q.p.Violated(q.t.X())
			if !found {
				break
			}
			r.Cuts++
			q.t.Add(cut)
			if err := q.t.Dual(); err != nil {
				return err
			}
		}
		x, node := q.t.X(), &r.Nodes[q.node]
		if tour := asTour(q.p, x); tour != nil && !enough(bound, Length(d, r.Tour)) {
			r.Tour = tour // a shorter tour
		}
		node.Value = bound
		if enough(bound, Length(d, r.Tour)) {
			node.Prices, node.Widths = q.p.dual(q.t)
			node.Sets = q.p.Sets
			continue
		}
		e := middle(x)
		node.Branch, node.In, node.Out = q.p.Pairs[e], len(r.Nodes), len(r.Nodes)+1
		r.Nodes = append(r.Nodes, Node{}, Node{})
		in, out := q, q
		in.node, out.node = len(r.Nodes)-2, len(r.Nodes)-1
		in.p.Sets, in.t, in.in = slices.Clone(q.p.Sets), copyTableau(q.t), q.in+1
		raise(in.t, e, big1) // the program maximizes minus the costs
		raise(out.t, e, -big1)
		open = append(open, out, in)
	}
	// endregion
	return nil
}

// enough says if a tour cannot be shorter than length when its cost is a whole number and at least bound.
func enough(bound *big.Rat, length int) bool {
	return bound.Cmp(big.NewRat(int64(length-1), 1)) > 0
}

// middle returns the entry that is nearest to 1/2, the first one in a tie.
func middle(x []*big.Rat) int {
	at, best := 0, big.NewRat(1, 1)
	for j, v := range x {
		w := new(big.Rat).Sub(v, big.NewRat(1, 2))
		if w.Abs(w).Cmp(best) < 0 {
			at, best = j, w
		}
	}
	return at
}

// asTour returns the tour with the vector x, or nil if some entry is not 0 or 1.
func asTour(p Program, x []*big.Rat) []int {
	var pairs [][2]int
	for i, v := range x {
		if !v.IsInt() {
			return nil
		}
		if v.Sign() > 0 {
			pairs = append(pairs, p.Pairs[i])
		}
	}
	tour := Euler(p.N, pairs, 0)
	if CheckTour(p.N, tour) != nil {
		return nil
	}
	return tour
}

// missing returns the pairs that are not in the list and make the bound of some leaf smaller.
func missing(d [][]int, pairs [][2]int, nodes []Node) (more [][2]int) {
	have := map[[2]int]bool{}
	for _, e := range pairs {
		have[e] = true
	}
	for _, leaf := range nodes {
		if leaf.In > 0 {
			continue
		}
		for _, e := range AllPairs(len(d)) {
			if !have[e] && leaf.rest(d, e).Sign() < 0 {
				have[e], more = true, append(more, e)
			}
		}
	}
	return more
}
