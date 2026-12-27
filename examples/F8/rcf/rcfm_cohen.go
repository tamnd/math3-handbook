package rcf

import "slices"

// A Cell is a part of the line in a sign table. It is a point, which is a
// root of a member of the list that is not constant, or an open interval
// between two neighboring such points. Signs[i] is the sign of the member i
// on the cell.
type Cell struct {
	Point bool
	Signs []int
}

// SignTable returns the sign table of the list ps: the cells from left to
// right, where the first and the last cell are the unbounded intervals. It
// is the algorithm of Cohen and Hormander in Section 6.9. It uses only the
// coefficients of ps and the signs of rational numbers, so the table is the
// same in each real closed field.
func SignTable(ps []Poly) []Cell {
	top := -1
	for i, p := range ps {
		if p.Deg() >= 1 && (top < 0 || p.Deg() > ps[top].Deg()) {
			top = i
		}
	}
	if top < 0 {
		s := make([]int, len(ps))
		for i, p := range ps {
			s[i] = p.Lead().Sign()
		}
		return []Cell{{Point: false, Signs: s}}
	}
	p := ps[top]
	// region step
	// The new list: the other members, p', and the remainders of p after
	// division by each of these that is not constant.
	var others []int
	var list []Poly
	for i, q := range ps {
		if i != top {
			others = append(others, i)
			list = append(list, q)
		}
	}
	list = append(list, p.Deriv())
	k := len(list)
	rem := make([]int, k)
	for j := 0; j < k; j++ {
		rem[j] = -1
		if list[j].Deg() >= 1 {
			rem[j] = len(list)
			list = append(list, p.Rem(list[j]))
		}
	}
	sub := SignTable(list)
	// endregion

	// known returns the sign of p at a point of sub where a member j < k
	// that is not constant is 0: there p has the sign of its remainder.
	known := func(c Cell) (int, bool) {
		for j := 0; j < k; j++ {
			if rem[j] >= 0 && c.Signs[j] == 0 {
				return c.Signs[rem[j]], true
			}
		}
		return 0, false
	}
	cell := func(c Cell, sp int, point bool) Cell {
		s := make([]int, len(ps))
		for t, i := range others {
			s[i] = c.Signs[t]
		}
		s[top] = sp
		return Cell{Point: point, Signs: s}
	}

	// region gaps
	// Between two neighboring known points p' has no root, so p is strictly
	// monotone there, and it has a root if and only if its signs at the two
	// ends are opposite and not zero.
	var out []Cell
	left := p.SignInf(-1)
	var inner Cell
	open := false
	gap := func(right int) {
		switch {
		case left != 0 && right != 0 && left != right:
			out = append(out, cell(inner, left, false), cell(inner, 0, true), cell(inner, right, false))
		case left != 0:
			out = append(out, cell(inner, left, false))
		default:
			out = append(out, cell(inner, right, false))
		}
	}
	for _, c := range sub {
		if !c.Point {
			if !open {
				inner, open = c, true
			}
			continue
		}
		sp, ok := known(c)
		if !ok {
			continue
		}
		gap(sp)
		out = append(out, cell(c, sp, true))
		left, open = sp, false
	}
	gap(p.SignInf(1))
	// endregion
	return merge(ps, out)
}

// merge removes the points where no member of ps that is not constant is
// 0, and it joins the intervals on the two sides of such a point.
func merge(ps []Poly, cells []Cell) []Cell {
	var out []Cell
	for _, c := range cells {
		if c.Point && !isRoot(ps, c) {
			continue
		}
		if !c.Point && len(out) > 0 && !out[len(out)-1].Point {
			if !slices.Equal(c.Signs, out[len(out)-1].Signs) {
				panic("rcf: two neighboring intervals with different signs")
			}
			continue
		}
		out = append(out, c)
	}
	return out
}

func isRoot(ps []Poly, c Cell) bool {
	for i, p := range ps {
		if p.Deg() >= 1 && c.Signs[i] == 0 {
			return true
		}
	}
	return false
}

// Exists reports whether some x in a real closed field satisfies ok, where
// ok gets the signs of the members of ps at x.
func Exists(ps []Poly, ok func(s []int) bool) bool {
	for _, c := range SignTable(ps) {
		if ok(c.Signs) {
			return true
		}
	}
	return false
}

// ForAll reports whether all x in a real closed field satisfy ok.
func ForAll(ps []Poly, ok func(s []int) bool) bool {
	return !Exists(ps, func(s []int) bool { return !ok(s) })
}
