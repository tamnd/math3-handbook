package integer

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

// floor returns the largest integer that is at most x.
func floor(x *big.Rat) *big.Int {
	return new(big.Int).Div(x.Num(), x.Denom()) // the denominator is positive, and Div rounds down
}

// Combine returns the sum of the rows with the weights y.
func Combine(rows []polyhedra.Row, y []*big.Rat) polyhedra.Row {
	s := polyhedra.Row{A: polyhedra.Vec(make([]int64, len(rows[0].A))...), B: new(big.Rat)}
	for i, r := range rows {
		for j, a := range r.A {
			s.A[j].Add(s.A[j], new(big.Rat).Mul(y[i], a))
		}
		s.B.Add(s.B, new(big.Rat).Mul(y[i], r.B))
	}
	return s
}

// Round adds the rows with the weights y ≥ 0 and rounds down both sides. For integer x ≥ 0 that satisfy the rows the
// result holds too.
func Round(rows []polyhedra.Row, y []*big.Rat) polyhedra.Row {
	// region round
	s := Combine(rows, y)
	for _, a := range s.A {
		a.SetInt(floor(a)) // allowed since x ≥ 0
	}
	s.B.SetInt(floor(s.B)) // allowed since the left side is an integer now
	return s
	// endregion
}

// Weights returns weights for a rounded inequality that the solution of the final tableau t violates, taken from the
// basic unknown x_v. The weights are the fractional parts of the entries of its row at the slacks.
func Weights(t *polyhedra.Tableau, v int) []*big.Rat {
	y := polyhedra.Vec(make([]int64, t.M)...)
	// region gomory
	for i, u := range t.Basic {
		if u != v {
			continue
		}
		for j, f := range t.Free {
			if f >= t.N { // the slack of row f − N
				a := t.A[i][j]
				y[f-t.N].Sub(a, new(big.Rat).SetInt(floor(a)))
			}
		}
	}
	// endregion
	return y
}

// CuttingPlanes maximizes cx over the integer points x ≥ 0 of the rows, with integer data. As long as the solution is
// not integer it adds the rounded inequality of the first basic unknown that is not integer. It gives up after limit
// new rows.
func CuttingPlanes(c []*big.Rat, rows []polyhedra.Row, limit int) (values []*big.Rat, added []polyhedra.Row, t *polyhedra.Tableau, done bool, err error) {
	t, err = polyhedra.Solve(c, rows)
	for err == nil {
		x := t.X()
		values = append(values, polyhedra.Dot(c, x))
		v := fractional(x)
		if v < 0 {
			return values, added, t, true, nil
		}
		if len(added) == limit {
			return values, added, t, false, nil
		}
		cut := Round(rows, Weights(t, v))
		rows, added = append(rows, cut), append(added, cut)
		t.Add(cut)
		err = t.Dual()
	}
	return values, added, t, false, err
}

// fractional returns the first position with an entry that is not an integer, or −1.
func fractional(x []*big.Rat) int {
	for j, v := range x {
		if !v.IsInt() {
			return j
		}
	}
	return -1
}
