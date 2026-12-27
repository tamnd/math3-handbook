package polyhedra

import (
	"fmt"
	"math/big"
	"sort"
)

// Rank returns the rank of a matrix, by elimination.
func Rank(m [][]*big.Rat) int {
	a := make([][]*big.Rat, len(m))
	for i := range m {
		for _, v := range m[i] {
			a[i] = append(a[i], new(big.Rat).Set(v))
		}
	}
	rank := 0
	for col := 0; len(a) > 0 && col < len(a[0]) && rank < len(a); col++ {
		p := rank
		for p < len(a) && a[p][col].Sign() == 0 {
			p++
		}
		if p == len(a) {
			continue
		}
		a[rank], a[p] = a[p], a[rank]
		for i := rank + 1; i < len(a); i++ {
			f := new(big.Rat).Quo(a[i][col], a[rank][col])
			for j := col; j < len(a[i]); j++ {
				a[i][j].Sub(a[i][j], new(big.Rat).Mul(f, a[rank][j]))
			}
		}
		rank++
	}
	return rank
}

// solveSquare returns the solution of n equations in n unknowns, or false if the rows are dependent.
func solveSquare(rows []Row) ([]*big.Rat, bool) {
	n := len(rows)
	a := make([][]*big.Rat, n)
	for i, r := range rows {
		for _, v := range r.A {
			a[i] = append(a[i], new(big.Rat).Set(v))
		}
		a[i] = append(a[i], new(big.Rat).Set(r.B))
	}
	for c := 0; c < n; c++ {
		p := c
		for p < n && a[p][c].Sign() == 0 {
			p++
		}
		if p == n {
			return nil, false
		}
		a[c], a[p] = a[p], a[c]
		for i := range a {
			if i == c {
				continue
			}
			f := new(big.Rat).Quo(a[i][c], a[c][c])
			for j := c; j <= n; j++ {
				a[i][j].Sub(a[i][j], new(big.Rat).Mul(f, a[c][j]))
			}
		}
	}
	x := make([]*big.Rat, n)
	for i := range x {
		x[i] = new(big.Rat).Quo(a[i][n], a[i][i])
	}
	return x, true
}

// subsets calls f with each set of k of the numbers 0, …, n−1.
func subsets(n, k int, f func([]int)) {
	var rec func(from int, s []int)
	rec = func(from int, s []int) {
		if len(s) == k {
			f(s)
			return
		}
		for i := from; i <= n-(k-len(s)); i++ {
			rec(i+1, append(s, i))
		}
	}
	rec(0, make([]int, 0, k))
}

// Corners returns the corners of {x : Ax ≤ b} in Rⁿ: each choice of n independent rows gives one candidate.
func Corners(n int, rows []Row) [][]*big.Rat {
	var out [][]*big.Rat
	seen := map[string]bool{}
	subsets(len(rows), n, func(s []int) {
		pick := make([]Row, n)
		for k, i := range s {
			pick[k] = rows[i]
		}
		x, ok := solveSquare(pick)
		if !ok || seen[fmt.Sprint(x)] {
			return
		}
		for _, r := range rows {
			if Dot(r.A, x).Cmp(r.B) > 0 {
				return
			}
		}
		seen[fmt.Sprint(x)] = true
		out = append(out, x)
	})
	return out
}

// Face is a nonempty face of a polytope: all rows that hold with equality on it, its corners and its dimension.
type Face struct {
	Tight, Corners []int
	Dim            int
}

// Dim returns the dimension of the convex hull of the points, −1 for no point.
func Dim(points [][]*big.Rat) int {
	if len(points) == 0 {
		return -1
	}
	d := make([][]*big.Rat, 0, len(points))
	for _, p := range points[1:] {
		v := make([]*big.Rat, len(p))
		for j := range p {
			v[j] = new(big.Rat).Sub(p[j], points[0][j])
		}
		d = append(d, v)
	}
	return Rank(d)
}

// Faces returns the nonempty faces of the polytope {x : Ax ≤ b} in Rⁿ, sorted by dimension. It tries all sets of
// rows, so it is for at most about 20 rows.
func Faces(n int, rows []Row) []Face {
	corners := Corners(n, rows)
	seen := map[string]bool{}
	var out []Face
	// region faces
	for set := 0; set < 1<<len(rows); set++ {
		var f Face
		var points [][]*big.Rat
		for k, v := range corners { // the corners on which all rows of the set are tight
			on := true
			for i, r := range rows {
				on = on && (set>>i&1 == 0 || Dot(r.A, v).Cmp(r.B) == 0)
			}
			if on {
				f.Corners, points = append(f.Corners, k), append(points, v)
			}
		}
		if len(points) == 0 || seen[fmt.Sprint(f.Corners)] {
			continue // the empty face, or a face that another set of rows gave
		}
		seen[fmt.Sprint(f.Corners)] = true
		f.Dim = Dim(points)
		out = append(out, f)
	}
	// endregion
	for i := range out {
		for j, r := range rows {
			tight := true
			for _, k := range out[i].Corners {
				tight = tight && Dot(r.A, corners[k]).Cmp(r.B) == 0
			}
			if tight {
				out[i].Tight = append(out[i].Tight, j)
			}
		}
	}
	sort.SliceStable(out, func(i, j int) bool { return out[i].Dim < out[j].Dim })
	return out
}

// Counts returns the number of nonempty faces of the dimensions 0, 1, …, n.
func Counts(n int, faces []Face) []int {
	out := make([]int, n+1)
	for _, f := range faces {
		out[f.Dim]++
	}
	return out
}

// Facets returns the facets of the convex hull of points in Rⁿ whose hull has the dimension n, as inequalities with
// coprime integer coefficients. It tries all sets of n points.
func Facets(points [][]*big.Rat) []Row {
	n := len(points[0])
	var out []Row
	seen := map[string]bool{}
	subsets(len(points), n, func(s []int) {
		m := make([][]*big.Rat, n) // the rows (p, −1): a hyperplane ax = b is a vector (a, b) in their kernel
		for k, i := range s {
			m[k] = append(append([]*big.Rat{}, points[i]...), big.NewRat(-1, 1))
		}
		if Rank(m) < n {
			return
		}
		h := kernelVector(m)
		sign := 0
		for _, p := range points {
			d := new(big.Rat).Sub(Dot(h[:n], p), h[n]).Sign()
			if d*sign < 0 {
				return // points on both sides
			}
			if d != 0 {
				sign = d
			}
		}
		if sign > 0 {
			for i := range h {
				h[i].Neg(h[i])
			}
		}
		if !seen[fmt.Sprint(h)] {
			seen[fmt.Sprint(h)] = true
			out = append(out, Row{A: h[:n], B: h[n]})
		}
	})
	return out
}

// kernelVector returns the coprime integer vector, unique up to its sign, in the kernel of a matrix with n rows,
// n+1 columns and the rank n: its entries are the minors with alternating signs.
func kernelVector(m [][]*big.Rat) []*big.Rat {
	n := len(m)
	h := make([]*big.Rat, n+1)
	for skip := range h {
		rows := make([][]*big.Rat, n)
		for i := range m {
			rows[i] = append(append([]*big.Rat{}, m[i][:skip]...), m[i][skip+1:]...)
		}
		h[skip] = Det(rows)
		if skip%2 == 1 {
			h[skip].Neg(h[skip])
		}
	}
	l, g := big.NewInt(1), new(big.Int)
	for _, v := range h {
		d := v.Denom()
		l.Mul(l, new(big.Int).Quo(d, new(big.Int).GCD(nil, nil, l, d)))
	}
	for _, v := range h {
		v.Mul(v, new(big.Rat).SetInt(l))
		g.GCD(nil, nil, g, new(big.Int).Abs(v.Num()))
	}
	for _, v := range h {
		v.Quo(v, new(big.Rat).SetInt(g))
	}
	return h
}

// Det returns the determinant of a square matrix, by elimination.
func Det(m [][]*big.Rat) *big.Rat {
	n := len(m)
	a := make([][]*big.Rat, n)
	for i := range m {
		for _, v := range m[i] {
			a[i] = append(a[i], new(big.Rat).Set(v))
		}
	}
	d := big.NewRat(1, 1)
	for c := 0; c < n; c++ {
		p := c
		for p < n && a[p][c].Sign() == 0 {
			p++
		}
		if p == n {
			return new(big.Rat)
		}
		if p != c {
			a[c], a[p] = a[p], a[c]
			d.Neg(d)
		}
		d.Mul(d, a[c][c])
		for i := c + 1; i < n; i++ {
			f := new(big.Rat).Quo(a[i][c], a[c][c])
			for j := c; j < n; j++ {
				a[i][j].Sub(a[i][j], new(big.Rat).Mul(f, a[c][j]))
			}
		}
	}
	return d
}
