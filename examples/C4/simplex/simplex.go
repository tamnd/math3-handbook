// Package simplex has the programs of Chapter 5 of C4: the tableau simplex method in exact rational arithmetic with
// Dantzig's rule and Bland's rule, the two-phase method with its certificate of infeasibility, the dual prices of a
// basis, the revised simplex method in floating point with an LU factorization of the basis, the value of a matrix
// game by linear programming, and the problems of Klee and Minty.
//
// Every problem is in standard form: minimize ⟨c, x⟩ subject to Ax = b and x ≥ 0, with A an m × n matrix.
package simplex

import (
	"errors"
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C1/linsys"
)

// Rule chooses the entering column.
type Rule int

const (
	// Dantzig enters the column with the most negative reduced cost, the first one in a tie.
	Dantzig Rule = iota
	// Bland enters the first column with a negative reduced cost.
	Bland
)

// Status is the outcome of a run of the simplex method.
type Status int

const (
	Optimal    Status = iota // no reduced cost is negative
	Unbounded                // a column with a negative reduced cost has no positive entry
	Infeasible               // phase one ends with a positive value
	Limit                    // the limit on the number of pivots was reached
)

// ErrBasis is returned when the columns of a basis are not linearly independent or give a negative x_B.
var ErrBasis = errors.New("simplex: not a feasible basis")

// Rat returns the rational number p/q.
func Rat(p, q int64) *big.Rat { return big.NewRat(p, q) }

// Ints converts a matrix of integers to rationals.
func Ints(A [][]int64) [][]*big.Rat {
	out := make([][]*big.Rat, len(A))
	for i, row := range A {
		out[i] = Vec(row)
	}
	return out
}

// Vec converts a vector of integers to rationals.
func Vec(v []int64) []*big.Rat {
	out := make([]*big.Rat, len(v))
	for i, x := range v {
		out[i] = big.NewRat(x, 1)
	}
	return out
}

// Tableau is the simplex tableau of a basis: T holds the rows of A_B⁻¹[A | b], and R the reduced costs
// c_j − ⟨c_B, A_B⁻¹ A_j⟩, with −⟨c_B, x_B⟩ in its last place. Basis[i] is the column that is basic in row i.
type Tableau struct {
	T      [][]*big.Rat
	R      []*big.Rat
	Basis  []int
	Pivots int
}

// NewTableau builds the tableau of a feasible basis by Gauss-Jordan elimination on the basic columns.
func NewTableau(A [][]*big.Rat, b, c []*big.Rat, basis []int) (*Tableau, error) {
	m, n := len(A), len(c)
	t := &Tableau{T: make([][]*big.Rat, m), R: make([]*big.Rat, n+1), Basis: append([]int(nil), basis...)}
	for i := range A {
		t.T[i] = make([]*big.Rat, n+1)
		for j := 0; j < n; j++ {
			t.T[i][j] = new(big.Rat).Set(A[i][j])
		}
		t.T[i][n] = new(big.Rat).Set(b[i])
	}
	for j := 0; j < n; j++ {
		t.R[j] = new(big.Rat).Set(c[j])
	}
	t.R[n] = new(big.Rat)
	for i, j := range t.Basis {
		if t.T[i][j].Sign() == 0 { // bring a row with a nonzero entry in column j up to row i
			k := i + 1
			for k < m && t.T[k][j].Sign() == 0 {
				k++
			}
			if k == m {
				return nil, ErrBasis
			}
			t.T[i], t.T[k] = t.T[k], t.T[i]
		}
		t.Pivot(i, j)
	}
	t.Pivots = 0
	for i := range t.T {
		if t.T[i][n].Sign() < 0 {
			return nil, ErrBasis
		}
	}
	return t, nil
}

// Pivot makes column s basic in row r: it divides row r by the pivot T[r][s] and clears column s in the other rows
// and in the row of reduced costs.
func (t *Tableau) Pivot(r, s int) {
	// region pivot
	p := new(big.Rat).Inv(t.T[r][s])
	for j := range t.T[r] {
		t.T[r][j].Mul(t.T[r][j], p) // row r divided by the pivot
	}
	clear := func(row []*big.Rat) { // row − row[s] · (row r)
		f := new(big.Rat).Set(row[s])
		if f.Sign() == 0 {
			return
		}
		for j := range row {
			row[j].Sub(row[j], new(big.Rat).Mul(f, t.T[r][j]))
		}
	}
	for i := range t.T {
		if i != r {
			clear(t.T[i])
		}
	}
	clear(t.R)
	t.Basis[r] = s
	t.Pivots++
	// endregion
}

// Entering returns the entering column under the rule, or −1 when no reduced cost is negative.
func (t *Tableau) Entering(rule Rule) int {
	// region entering
	s := -1
	for j := 0; j < len(t.R)-1; j++ {
		if t.R[j].Sign() >= 0 {
			continue
		}
		if rule == Bland {
			return j // the first negative reduced cost
		}
		if s < 0 || t.R[j].Cmp(t.R[s]) < 0 {
			s = j // the most negative reduced cost
		}
	}
	return s
	// endregion
}

// Leaving returns the row of the ratio test for column s, or −1 when column s has no positive entry. Ties go to
// the row whose basic variable has the smallest index.
func (t *Tableau) Leaving(s int) int {
	// region ratio-test
	n := len(t.R) - 1
	r := -1
	var best *big.Rat
	for i := range t.T {
		if t.T[i][s].Sign() <= 0 {
			continue
		}
		ratio := new(big.Rat).Quo(t.T[i][n], t.T[i][s]) // how far x_s can rise before x_Basis[i] reaches 0
		if r < 0 || ratio.Cmp(best) < 0 || (ratio.Cmp(best) == 0 && t.Basis[i] < t.Basis[r]) {
			r, best = i, ratio
		}
	}
	return r
	// endregion
}

// Solve pivots until the tableau is optimal or a column shows that the problem is unbounded, or until limit pivots.
func (t *Tableau) Solve(rule Rule, limit int) Status {
	for t.Pivots < limit {
		s := t.Entering(rule)
		if s < 0 {
			return Optimal
		}
		r := t.Leaving(s)
		if r < 0 {
			return Unbounded
		}
		t.Pivot(r, s)
	}
	return Limit
}

// Value returns ⟨c, x⟩ at the basic solution of the tableau.
func (t *Tableau) Value() *big.Rat { return new(big.Rat).Neg(t.R[len(t.R)-1]) }

// Point returns the basic solution of the tableau.
func (t *Tableau) Point() []*big.Rat {
	n := len(t.R) - 1
	x := make([]*big.Rat, n)
	for j := range x {
		x[j] = new(big.Rat)
	}
	for i, j := range t.Basis {
		x[j].Set(t.T[i][n])
	}
	return x
}

// Prices returns the dual prices y of a basis, the solution of A_Bᵀ y = c_B.
func Prices(A [][]*big.Rat, c []*big.Rat, basis []int) ([]*big.Rat, error) {
	m := len(A)
	M := make([][]*big.Rat, m) // the augmented matrix [A_Bᵀ | c_B]
	for k, j := range basis {
		M[k] = make([]*big.Rat, m+1)
		for i := 0; i < m; i++ {
			M[k][i] = new(big.Rat).Set(A[i][j])
		}
		M[k][m] = new(big.Rat).Set(c[j])
	}
	for col := 0; col < m; col++ {
		p := col
		for p < m && M[p][col].Sign() == 0 {
			p++
		}
		if p == m {
			return nil, ErrBasis
		}
		M[col], M[p] = M[p], M[col]
		inv := new(big.Rat).Inv(M[col][col])
		for j := range M[col] {
			M[col][j].Mul(M[col][j], inv)
		}
		for i := 0; i < m; i++ {
			if i != col && M[i][col].Sign() != 0 {
				f := new(big.Rat).Set(M[i][col])
				for j := range M[i] {
					M[i][j].Sub(M[i][j], new(big.Rat).Mul(f, M[col][j]))
				}
			}
		}
	}
	y := make([]*big.Rat, m)
	for i := range y {
		y[i] = M[i][m]
	}
	return y, nil
}

// TwoPhase solves the problem by the two-phase method. Rows with b_i < 0 are first multiplied by −1. Phase one
// minimizes the sum of m artificial variables from the basis of the artificial columns; phase two starts from the
// basis that phase one ends with, after the artificial variables left at the level 0 are pivoted out or their
// redundant rows deleted. It returns the status, the final tableau, the number of pivots of phase one, and, when
// the problem is infeasible, a vector y with Aᵀy ≥ 0 and ⟨b, y⟩ < 0 for the original rows.
func TwoPhase(A [][]*big.Rat, b, c []*big.Rat, rule Rule, limit int) (Status, *Tableau, int, []*big.Rat) {
	m, n := len(A), len(c)
	// region phase-one
	aux := make([][]*big.Rat, m) // [A | I] with every b_i ≥ 0
	rhs := make([]*big.Rat, m)
	sign := make([]int, m)
	for i := range A {
		sign[i] = 1
		if b[i].Sign() < 0 {
			sign[i] = -1
		}
		aux[i] = make([]*big.Rat, n+m)
		for j := 0; j < n; j++ {
			aux[i][j] = new(big.Rat).Mul(A[i][j], big.NewRat(int64(sign[i]), 1))
		}
		for k := 0; k < m; k++ {
			aux[i][n+k] = new(big.Rat)
		}
		aux[i][n+i].SetInt64(1)
		rhs[i] = new(big.Rat).Abs(b[i])
	}
	cost := make([]*big.Rat, n+m) // the sum of the artificial variables
	basis := make([]int, m)
	for j := range cost {
		cost[j] = new(big.Rat)
		if j >= n {
			cost[j].SetInt64(1)
			basis[j-n] = j
		}
	}
	t, _ := NewTableau(aux, rhs, cost, basis) // the artificial basis is feasible
	t.Solve(rule, limit)
	if t.Value().Sign() > 0 { // no x ≥ 0 has Ax = b
		y, _ := Prices(aux, cost, t.Basis)
		for i := range y {
			y[i].Mul(y[i], big.NewRat(int64(-sign[i]), 1))
		}
		return Infeasible, t, t.Pivots, y
	}
	// endregion
	phase1 := t.Pivots
	var rows [][]*big.Rat
	var keep, nb []int
	for i := 0; i < m; i++ {
		if t.Basis[i] >= n { // an artificial variable at the level 0
			j := 0
			for j < n && t.T[i][j].Sign() == 0 {
				j++
			}
			if j == n {
				continue // the row is a combination of the others
			}
			t.Pivot(i, j)
		}
		keep = append(keep, i)
	}
	B := make([]*big.Rat, 0, len(keep))
	for _, i := range keep {
		rows = append(rows, t.T[i][:n])
		B = append(B, t.T[i][n+m])
		nb = append(nb, t.Basis[i])
	}
	t2, err := NewTableau(rows, B, c, nb)
	if err != nil {
		return Limit, t, phase1, nil
	}
	return t2.Solve(rule, limit), t2, phase1, nil
}

// Revised runs the revised simplex method in floating point from a feasible basis: at each step it factors the
// basis matrix A_B by the LU factorization of examples/C1/linsys, solves A_B x_B = b and A_Bᵀ y = c_B, prices
// the columns, and solves A_B d = A_s for the entering column. It returns x, the prices y, the status and the
// number of pivots. The tolerance tol decides the signs of reduced costs and of the entries of d.
func Revised(A [][]float64, b, c []float64, basis []int, rule Rule, tol float64, limit int) (x, y []float64, st Status, pivots int, err error) {
	m, n := len(A), len(c)
	basis = append([]int(nil), basis...)
	for pivots = 0; pivots <= limit; pivots++ {
		// region revised-step
		AB := make([][]float64, m)  // the basis matrix
		ABt := make([][]float64, m) // and its transpose
		cB := make([]float64, m)
		for i := range AB {
			AB[i], ABt[i] = make([]float64, m), make([]float64, m)
		}
		for k, j := range basis {
			for i := 0; i < m; i++ {
				AB[i][k], ABt[k][i] = A[i][j], A[i][j]
			}
			cB[k] = c[j]
		}
		lu, e1 := linsys.Factor(AB, true)
		lut, e2 := linsys.Factor(ABt, true)
		if e1 != nil || e2 != nil {
			return nil, nil, Limit, pivots, ErrBasis
		}
		xB, y := lu.Solve(b), lut.Solve(cB)
		s, best := -1, -tol
		for j := 0; j < n; j++ { // price the columns: c_j − ⟨y, A_j⟩
			d := c[j]
			for i := 0; i < m; i++ {
				d -= y[i] * A[i][j]
			}
			if d < best {
				s, best = j, d
				if rule == Bland {
					break
				}
			}
		}
		// endregion
		if s < 0 {
			x = make([]float64, n)
			for k, j := range basis {
				x[j] = xB[k]
			}
			return x, y, Optimal, pivots, nil
		}
		col := make([]float64, m)
		for i := range col {
			col[i] = A[i][s]
		}
		d := lu.Solve(col) // the change of x_B per unit of x_s is −d
		r := -1
		for k := range d {
			if d[k] > tol && (r < 0 || xB[k]/d[k] < xB[r]/d[r]-tol ||
				(math.Abs(xB[k]/d[k]-xB[r]/d[r]) <= tol && basis[k] < basis[r])) {
				r = k
			}
		}
		if r < 0 {
			return nil, y, Unbounded, pivots, nil
		}
		basis[r] = s
	}
	return nil, nil, Limit, pivots, nil
}

// Game returns the value of the matrix game with the payoff matrix P (the row player receives P[i][j] from the
// column player) and optimal mixed strategies y of the row player and x of the column player. It adds a constant
// k to make all payoffs positive and solves "maximize Σu subject to (P + k)u ≤ 1, u ≥ 0" by the tableau method;
// then x = u/Σu, the value is 1/Σu − k, and y comes from the dual prices.
func Game(P [][]int64) (value *big.Rat, y, x []*big.Rat) {
	m, n := len(P), len(P[0])
	// region game
	k := int64(1)
	for _, row := range P {
		for _, p := range row {
			if 1-p > k {
				k = 1 - p // now every payoff p + k is at least 1
			}
		}
	}
	A := make([][]*big.Rat, m) // [P + k | I]
	b := make([]*big.Rat, m)
	for i := range A {
		A[i] = make([]*big.Rat, n+m)
		for j := 0; j < n; j++ {
			A[i][j] = big.NewRat(P[i][j]+k, 1)
		}
		for l := 0; l < m; l++ {
			A[i][n+l] = new(big.Rat)
		}
		A[i][n+i].SetInt64(1)
		b[i] = big.NewRat(1, 1)
	}
	c := make([]*big.Rat, n+m) // minimize −Σu
	basis := make([]int, m)
	for j := range c {
		c[j] = new(big.Rat)
		if j < n {
			c[j].SetInt64(-1)
		}
	}
	for i := range basis {
		basis[i] = n + i
	}
	t, _ := NewTableau(A, b, c, basis)
	t.Solve(Bland, 1<<20)
	total := new(big.Rat).Neg(t.Value()) // Σu, which is positive
	// endregion
	u := t.Point()
	x = make([]*big.Rat, n)
	for j := range x {
		x[j] = new(big.Rat).Quo(u[j], total)
	}
	prices, _ := Prices(A, c, t.Basis)
	y = make([]*big.Rat, m)
	for i := range y {
		y[i] = new(big.Rat).Quo(new(big.Rat).Neg(prices[i]), total)
	}
	value = new(big.Rat).Sub(new(big.Rat).Inv(total), big.NewRat(k, 1))
	return value, y, x
}

// KleeMinty returns the problem of Klee and Minty in the form of Chvátal, in standard form with slack variables:
// minimize −Σ_j 10^(n−j) x_j subject to 2 Σ_{j<i} 10^(i−j) x_j + x_i + s_i = 100^(i−1), with x, s ≥ 0. The slack
// columns n, …, 2n − 1 form a feasible basis.
func KleeMinty(n int) (A [][]*big.Rat, b, c []*big.Rat) {
	pow := func(base, e int) *big.Rat {
		return new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(base)), big.NewInt(int64(e)), nil))
	}
	A = make([][]*big.Rat, n)
	b = make([]*big.Rat, n)
	c = make([]*big.Rat, 2*n)
	for i := 0; i < n; i++ {
		A[i] = make([]*big.Rat, 2*n)
		for j := range A[i] {
			A[i][j] = new(big.Rat)
		}
		for j := 0; j < i; j++ {
			A[i][j].Mul(big.NewRat(2, 1), pow(10, i-j))
		}
		A[i][i].SetInt64(1)
		A[i][n+i].SetInt64(1)
		b[i] = pow(100, i)
	}
	for j := range c {
		c[j] = new(big.Rat)
		if j < n {
			c[j].Neg(pow(10, n-1-j))
		}
	}
	return A, b, c
}
