// Package cech computes the cohomology of line bundles and curves with the Čech complex of an affine cover. The rings
// have bases of monomials, so each complex is a sum of small complexes over F_p.
package cech

// This file serves G14, Chapter 2, "Čech cohomology".

// Rank returns the rank over F_p of the matrix with the given rows. It changes the rows.
func Rank(p int, rows [][]int) int {
	rank := 0
	for col := 0; rank < len(rows) && col < len(rows[0]); col++ {
		pivot := rank
		for pivot < len(rows) && rows[pivot][col]%p == 0 {
			pivot++
		}
		if pivot == len(rows) {
			continue
		}
		rows[rank], rows[pivot] = rows[pivot], rows[rank]
		inv := inverse(p, rows[rank][col])
		for r := rank + 1; r < len(rows); r++ {
			c := rows[r][col] * inv % p
			for j := col; c != 0 && j < len(rows[r]); j++ {
				rows[r][j] = ((rows[r][j]-c*rows[rank][j])%p + p) % p
			}
		}
		rank++
	}
	return rank
}

// inverse returns the inverse of a in F_p.
func inverse(p, a int) int {
	a = (a%p + p) % p
	for b := 1; b < p; b++ {
		if a*b%p == 1 {
			return b
		}
	}
	panic("cech: no inverse")
}

// Cohomology returns the dimensions of H^0, ..., H^(n-1) of the ordered Čech complex for a cover by n sets, in which the
// term of i_0 < ... < i_p is F_p if in is true for the set {i_0, ..., i_p}, given as a bit mask, and 0 otherwise. The
// function in must stay true when the set grows.
func Cohomology(p, n int, in func(set int) bool) []int {
	// region cohomology
	terms := make([][]int, n+1) // terms[q] lists the sets with q+1 elements that carry a copy of F_p
	place := map[int]int{}
	for set := 1; set < 1<<n; set++ {
		if q := bits(set) - 1; in(set) {
			place[set] = len(terms[q])
			terms[q] = append(terms[q], set)
		}
	}
	h := make([]int, n)
	before := 0 // the rank of the differential that ends in degree q
	for q := range n {
		rows := make([][]int, len(terms[q+1]))
		for r, set := range terms[q+1] {
			rows[r] = make([]int, len(terms[q]))
			sign := 1
			for i := range n {
				if set&(1<<i) == 0 {
					continue
				}
				if face := set &^ (1 << i); in(face) {
					rows[r][place[face]] = (sign + p) % p
				}
				sign = -sign
			}
		}
		after := 0
		if len(terms[q]) > 0 {
			after = Rank(p, rows)
		}
		h[q] = len(terms[q]) - before - after
		before = after
	}
	return h
	// endregion
}

// bits returns the number of elements of a set.
func bits(set int) int {
	n := 0
	for ; set != 0; set &= set - 1 {
		n++
	}
	return n
}

// Monomial returns the cohomology of the part of the complex of A^n without the origin that belongs to the monomial
// with the given exponents. The cover is D(x_0), ..., D(x_(n-1)).
func Monomial(p int, exponents []int) []int {
	negative := 0
	for i, a := range exponents {
		if a < 0 {
			negative |= 1 << i
		}
	}
	return Cohomology(p, len(exponents), func(set int) bool { return set&negative == negative })
}

// Line returns h^0 and h^1 of O(m) on P^1: the sum over the monomials x^a y^(m-a).
func Line(p, m int) []int {
	h := make([]int, 2)
	bound := max(m, -m) + 1
	for a := -bound; a <= bound; a++ {
		for q, d := range Monomial(p, []int{a, m - a}) {
			h[q] += d
		}
	}
	return h
}

// Quadric returns h^0, ..., h^3 of O(a, b) on P^1 x P^1 with the cover by the four sets D(x_i) x D(y_j), i and j in
// {0, 1}. The set with the number 2i+j is D(x_i) x D(y_j).
func Quadric(p, a, b int) []int {
	h := make([]int, 4)
	bound := max(a, -a, b, -b) + 1
	for i := -bound; i <= bound; i++ {
		for j := -bound; j <= bound; j++ {
			for q, d := range Cohomology(p, 4, func(set int) bool {
				x0, x1 := set&0b0011 != 0, set&0b1100 != 0
				y0, y1 := set&0b0101 != 0, set&0b1010 != 0
				return (i >= 0 || x0) && (a-i >= 0 || x1) && (j >= 0 || y0) && (b-j >= 0 || y1)
			}) {
				h[q] += d
			}
		}
	}
	return h
}

// DoubleCover returns h^0 and h^1 of the pullback of O(m) to the curve w^2 = q(t), where deg q <= 2g+2.
func DoubleCover(p, g, m int) (h0, h1 int) {
	// region double
	bound := max(m, -m) + g + 2 // the monomials t^e and w t^e with |e| <= bound
	size := 2 * (2*bound + 1)
	unit := func(e, w int) []int {
		row := make([]int, size)
		row[2*(e+bound)+w] = 1
		return row
	}
	var rows [][]int
	for e := 0; e <= bound; e++ { // functions on the first piece
		rows = append(rows, unit(e, 0), unit(e, 1))
	}
	for n := 0; m-n >= -bound; n++ { // t^m u^n on the second piece
		rows = append(rows, unit(m-n, 0))
	}
	for n := 0; m-g-1-n >= -bound; n++ { // t^m v u^n on the second piece
		rows = append(rows, unit(m-g-1-n, 1))
	}
	columns := len(rows)
	rank := Rank(p, rows)
	return columns - rank, size - rank
	// endregion
}

// A Curve is a plane curve F = 0 of degree D, where x^D has the coefficient 1. The entry Rest[i][j] is the coefficient
// of x^i y^j in F(x, y, 1), for i < D.
type Curve struct {
	P, D int
	Rest [][]int
}

// Reduce writes x^i y^m in the basis x^j y^n with 0 <= j < D. The integer m can be negative.
func (c *Curve) Reduce(i, m int) map[[2]int]int {
	todo := map[[2]int]int{{i, m}: 1}
	for top := i; top >= c.D; top-- {
		for key, a := range todo {
			if key[0] != top {
				continue
			}
			delete(todo, key)
			for r, row := range c.Rest {
				for s, b := range row {
					next := [2]int{top - c.D + r, key[1] + s}
					todo[next] = ((todo[next]-a*b)%c.P + c.P) % c.P
				}
			}
		}
	}
	for key, a := range todo {
		if a == 0 {
			delete(todo, key)
		}
	}
	return todo
}

// Genus returns h^1 of the structure sheaf: the monomials x^j y^m on the overlap modulo the functions on the pieces
// z != 0 and y != 0. The powers of x go up to 2D, so the test sees the relation F = 0 on both pieces.
func (c *Curve) Genus() int {
	bound := 4 * c.D
	size := c.D * (2*bound + 1)
	var rows [][]int
	add := func(i, m int) {
		row := make([]int, size)
		for key, a := range c.Reduce(i, m) {
			if key[1] < -bound || key[1] > bound {
				return
			}
			row[c.D*(key[1]+bound)+key[0]] = a
		}
		rows = append(rows, row)
	}
	for i := 0; i <= 2*c.D; i++ {
		for n := 0; n <= bound; n++ {
			add(i, n)    // x^i y^n on z != 0
			add(i, -i-n) // (x/y)^i (1/y)^n on y != 0
		}
	}
	return size - Rank(c.P, rows)
}
