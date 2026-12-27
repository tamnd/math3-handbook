// Package polyhedra has the programs of Chapter 2 of C7: the simplex method and the dual simplex method in exact
// fractions, the loop that adds violated inequalities, the faces and the facets of a small polytope by complete
// search, integer vectors that generate the integer points of a cone, and the ellipsoid method.
//
// A program is always: maximize cx subject to Ax ≤ b and x ≥ 0. An equation is two rows, and a free unknown is the
// difference of two nonnegative unknowns.
package polyhedra

import (
	"errors"
	"math/big"
)

// Row is the inequality Ax ≤ B, with a row vector A.
type Row struct {
	A []*big.Rat
	B *big.Rat
}

// R returns the inequality a₁x₁ + … + aₙxₙ ≤ b with integer coefficients.
func R(b int64, a ...int64) Row { return Row{A: Vec(a...), B: big.NewRat(b, 1)} }

// Vec returns a vector of fractions with integer entries.
func Vec(a ...int64) []*big.Rat {
	v := make([]*big.Rat, len(a))
	for i, x := range a {
		v[i] = big.NewRat(x, 1)
	}
	return v
}

// Dot returns the product ax.
func Dot(a, x []*big.Rat) *big.Rat {
	s, t := new(big.Rat), new(big.Rat)
	for i := range a {
		s.Add(s, t.Mul(a[i], x[i]))
	}
	return s
}

// ErrInfeasible says that no x satisfies the rows, and ErrUnbounded that the maximum is not finite.
var (
	ErrInfeasible = errors.New("polyhedra: infeasible")
	ErrUnbounded  = errors.New("polyhedra: unbounded")
)

// Tableau is a basic solution of the program. The unknowns 0, …, n−1 are x, and the unknown n+i is the slack
// b_i − a_i x of row i. Each basic unknown is an affine function of the nonbasic ones,
//
//	x[Basic[i]] = B[i] − Σ_j A[i][j]·x[Free[j]],   and   cx = Z + Σ_j C[j]·x[Free[j]].
type Tableau struct {
	N           int // the number of unknowns x
	M           int // the number of rows
	Basic, Free []int
	A           [][]*big.Rat
	B, C        []*big.Rat
	Z           *big.Rat
	Pivots      int
}

// New returns the tableau of x = 0 for the rows and the objective function c. Some B[i] can be negative.
func New(c []*big.Rat, rows []Row) *Tableau {
	t := &Tableau{N: len(c), Z: new(big.Rat)}
	for j, v := range c {
		t.Free = append(t.Free, j)
		t.C = append(t.C, new(big.Rat).Set(v))
	}
	for _, r := range rows {
		t.Add(r)
	}
	return t
}

// Add appends the row r. Its slack is a new basic unknown, written in the present nonbasic unknowns.
func (t *Tableau) Add(r Row) {
	// region add-row
	b, a := new(big.Rat).Set(r.B), make([]*big.Rat, len(t.Free))
	for j, f := range t.Free {
		a[j] = new(big.Rat)
		if f < t.N {
			a[j].Set(r.A[f])
		}
	}
	for i, v := range t.Basic { // a basic x[v] is replaced by its row
		if v < t.N {
			b.Sub(b, new(big.Rat).Mul(r.A[v], t.B[i]))
			for j := range a {
				a[j].Sub(a[j], new(big.Rat).Mul(r.A[v], t.A[i][j]))
			}
		}
	}
	t.Basic, t.A, t.B = append(t.Basic, t.N+t.M), append(t.A, a), append(t.B, b)
	t.M++
	// endregion
}

// Pivot exchanges the basic unknown of row r and the nonbasic unknown of column s.
func (t *Tableau) Pivot(r, s int) {
	p := new(big.Rat).Inv(t.A[r][s])
	for j := range t.Free { // solve row r for the entering unknown
		if j != s {
			t.A[r][j].Mul(t.A[r][j], p)
		}
	}
	t.B[r].Mul(t.B[r], p)
	t.A[r][s].Set(p)
	put := func(a []*big.Rat, b *big.Rat, sign int64) { // insert it in another row
		f := new(big.Rat).Set(a[s])
		for j := range a {
			if j != s {
				a[j].Sub(a[j], new(big.Rat).Mul(f, t.A[r][j]))
			}
		}
		a[s].Neg(new(big.Rat).Mul(f, p))
		f.Mul(f, t.B[r])
		b.Sub(b, f.Mul(f, big.NewRat(sign, 1)))
	}
	for i := range t.A {
		if i != r {
			put(t.A[i], t.B[i], 1)
		}
	}
	put(t.C, t.Z, -1)
	t.Basic[r], t.Free[s] = t.Free[s], t.Basic[r]
	t.Pivots++
}

// Primal runs the simplex method from a tableau with B ≥ 0 until C ≤ 0. Ties and choices follow the rule of
// Bland: the unknown with the smallest number.
func (t *Tableau) Primal() error {
	for {
		s := -1
		for j := range t.C {
			if t.C[j].Sign() > 0 && (s < 0 || t.Free[j] < t.Free[s]) {
				s = j
			}
		}
		if s < 0 {
			return nil
		}
		r, best := -1, new(big.Rat)
		for i := range t.B {
			if t.A[i][s].Sign() <= 0 {
				continue
			}
			q := new(big.Rat).Quo(t.B[i], t.A[i][s])
			if d := q.Cmp(best); r < 0 || d < 0 || d == 0 && t.Basic[i] < t.Basic[r] {
				r, best = i, q
			}
		}
		if r < 0 {
			return ErrUnbounded
		}
		t.Pivot(r, s)
	}
}

// Dual runs the dual simplex method from a tableau with C ≤ 0 until B ≥ 0, with the rule of Bland.
func (t *Tableau) Dual() error {
	// region dual-simplex
	for {
		r := -1
		for i := range t.B { // the row that leaves: a negative value
			if t.B[i].Sign() < 0 && (r < 0 || t.Basic[i] < t.Basic[r]) {
				r = i
			}
		}
		if r < 0 {
			return nil
		}
		s, best := -1, new(big.Rat)
		for j := range t.C { // the column that enters: the smallest quotient
			if t.A[r][j].Sign() >= 0 {
				continue
			}
			q := new(big.Rat).Quo(t.C[j], t.A[r][j])
			if d := q.Cmp(best); s < 0 || d < 0 || d == 0 && t.Free[j] < t.Free[s] {
				s, best = j, q
			}
		}
		if s < 0 {
			return ErrInfeasible // this row has a negative value and no negative entry
		}
		t.Pivot(r, s)
	}
	// endregion
}

// X returns the values of the unknowns x.
func (t *Tableau) X() []*big.Rat {
	x := Vec(make([]int64, t.N)...)
	for i, v := range t.Basic {
		if v < t.N {
			x[v].Set(t.B[i])
		}
	}
	return x
}

// Y returns the solution of the dual program: minimize yb subject to yA ≥ c and y ≥ 0. It is −C at the slacks.
func (t *Tableau) Y() []*big.Rat {
	y := Vec(make([]int64, t.M)...)
	for j, v := range t.Free {
		if v >= t.N {
			y[v-t.N].Neg(t.C[j])
		}
	}
	return y
}

// Solve returns the final tableau of: maximize cx subject to the rows and x ≥ 0. The dual method with the objective
// function 0 finds a feasible tableau, and the simplex method goes on with c.
func Solve(c []*big.Rat, rows []Row) (*Tableau, error) {
	t := New(Vec(make([]int64, len(c))...), rows)
	if err := t.Dual(); err != nil {
		return t, err
	}
	for j, f := range t.Free { // write cx in the nonbasic unknowns
		if f < t.N {
			t.C[j].Set(c[f])
		}
	}
	for i, v := range t.Basic {
		if v < t.N {
			t.Z.Add(t.Z, new(big.Rat).Mul(c[v], t.B[i]))
			for j := range t.C {
				t.C[j].Sub(t.C[j], new(big.Rat).Mul(c[v], t.A[i][j]))
			}
		}
	}
	return t, t.Primal()
}
