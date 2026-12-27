package integer

import (
	"errors"
	"math/big"
	"math/rand/v2"
	"slices"

	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

// Program is: maximize cx subject to Ax ≤ b, where each unknown is 0 or 1. The data are integers.
type Program struct {
	C []int
	A [][]int
	B []int
}

// Cuts says which inequalities a run adds.
type Cuts int

// No cuts, cover inequalities, and cover inequalities with lifted coefficients.
const (
	None Cuts = iota
	Covers
	Lifted
)

// Node is a node of the tree: a program with some unknowns fixed.
type Node struct {
	Parent, Var, Fixed int // the unknown Var has the value Fixed here and not in the parent
	Value              *big.Rat
	X                  []*big.Rat
	Cuts               int
	Fate               string // "branch", "whole", "bound" or "empty"
}

// Result is the answer of a run. X is nil if the program has no solution.
type Result struct {
	X            []int
	Value        int
	Tree         []Node
	Cuts, Pivots int
	Added        []polyhedra.Row
}

func row(b int, a []int) polyhedra.Row {
	r := polyhedra.Row{A: make([]*big.Rat, len(a)), B: big.NewRat(int64(b), 1)}
	for j, v := range a {
		r.A[j] = big.NewRat(int64(v), 1)
	}
	return r
}

// unit returns the vector with v at the position j.
func unit(n, j, v int) []int {
	e := make([]int, n)
	e[j] = v
	return e
}

func vec(c []int) []*big.Rat { return row(0, c).A }

// Rows returns the rows of the linear relaxation: Ax ≤ b and x ≤ 1.
func (p Program) Rows() (rows []polyhedra.Row) {
	for i, a := range p.A {
		rows = append(rows, row(p.B[i], a))
	}
	for j := range p.C {
		rows = append(rows, row(1, unit(len(p.C), j, 1)))
	}
	return rows
}

func clone(t *polyhedra.Tableau) *polyhedra.Tableau {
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

// knapsack says if the row a can be read as a knapsack: no entry is negative, and the right side is not negative.
func knapsack(a []int, b int) bool { return b >= 0 && slices.Min(a) >= 0 }

// cut returns a cover inequality of some row that x violates.
func (p Program) cut(x []*big.Rat, kind Cuts) (polyhedra.Row, bool) {
	for i, a := range p.A {
		if kind == None || !knapsack(a, p.B[i]) {
			continue
		}
		C := ViolatedCover(a, p.B[i], x)
		if C == nil {
			continue
		}
		var order []int
		if kind == Lifted {
			for j := range a {
				if !slices.Contains(C, j) {
					order = append(order, j)
				}
			}
		}
		return row(len(C)-1, Lift(a, p.B[i], C, order)), true
	}
	return polyhedra.Row{}, false
}

type open struct {
	t                   *polyhedra.Tableau
	parent, variable, v int
}

// Solve runs branch and cut. It counts all pivots of the dual simplex method and of the first program.
func (p Program) Solve(kind Cuts) (res Result, err error) {
	n := len(p.C)
	root, err := polyhedra.Solve(vec(p.C), p.Rows())
	if errors.Is(err, polyhedra.ErrInfeasible) {
		res.Tree = []Node{{Parent: -1, Var: -1, Fate: "empty"}}
		return res, nil
	} else if err != nil {
		return res, err
	}
	res.Pivots = root.Pivots
	stack := []open{{root, -1, -1, 0}}
	// region branch-and-cut
	for len(stack) > 0 {
		q := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		t, start := q.t, q.t.Pivots
		node := Node{Parent: q.parent, Var: q.variable, Fixed: q.v}
		if q.variable >= 0 { // the row x_j ≤ 0 or −x_j ≤ −1 of the branch
			t.Add(row(-q.v, unit(n, q.variable, 1-2*q.v)))
			err = t.Dual()
		}
		for err == nil { // add violated cover inequalities
			r, found := p.cut(t.X(), kind)
			if !found {
				break
			}
			node.Cuts++
			res.Added = append(res.Added, r)
			t.Add(r)
			err = t.Dual()
		}
		res.Pivots += t.Pivots - start
		switch {
		case err != nil: // the dual simplex method found a proof that no point is left
			node.Fate, err = "empty", nil
		case res.X != nil && floor(t.Z).Cmp(big.NewInt(int64(res.Value))) <= 0:
			node.Fate, node.Value, node.X = "bound", new(big.Rat).Set(t.Z), t.X()
		default:
			node.Fate, node.Value, node.X = "whole", new(big.Rat).Set(t.Z), t.X()
			if j := middle(node.X); j >= 0 {
				node.Fate = "branch"
				stack = append(stack, open{clone(t), len(res.Tree), j, 0}, open{t, len(res.Tree), j, 1})
			} else {
				res.X, res.Value = whole(node.X), int(t.Z.Num().Int64())
			}
		}
		res.Cuts += node.Cuts
		res.Tree = append(res.Tree, node)
	}
	// endregion
	return res, nil
}

// middle returns the position of the entry that is nearest to 1/2, the first one in a tie, or −1 if x is whole.
func middle(x []*big.Rat) int {
	at, best := -1, new(big.Rat)
	for j, v := range x {
		if v.IsInt() {
			continue
		}
		d := new(big.Rat).Sub(v, big.NewRat(1, 2))
		if d.Abs(d); at < 0 || d.Cmp(best) < 0 {
			at, best = j, d
		}
	}
	return at
}

func whole(x []*big.Rat) []int {
	v := make([]int, len(x))
	for j := range x {
		v[j] = int(x[j].Num().Int64())
	}
	return v
}

// Search tries all 2ⁿ points. It returns nil if none satisfies the rows.
func (p Program) Search() (x []int, value int) {
	for s := uint(0); s < 1<<len(p.C); s++ {
		J, good, v := members(s), true, 0
		for i, a := range p.A {
			sum := 0
			for _, j := range J {
				sum += a[j]
			}
			good = good && sum <= p.B[i]
		}
		for _, j := range J {
			v += p.C[j]
		}
		if good && (x == nil || v > value) {
			x, value = make([]int, len(p.C)), v
			for _, j := range J {
				x[j] = 1
			}
		}
	}
	return x, value
}

// Random returns a program with n unknowns and m rows with entries from 10 to 50. Each right side is half of the sum
// of its row, and the values are close to the average entry of their column.
func Random(n, m int, seed uint64) Program {
	rng := rand.New(rand.NewPCG(seed, uint64(n*10+m)))
	p := Program{C: make([]int, n)}
	for range m {
		a, sum := make([]int, n), 0
		for j := range a {
			a[j] = 10 + rng.IntN(41)
			sum += a[j]
			p.C[j] += a[j]
		}
		p.A, p.B = append(p.A, a), append(p.B, sum/2)
	}
	for j := range p.C {
		p.C[j] = p.C[j]/m + rng.IntN(11)
	}
	return p
}
