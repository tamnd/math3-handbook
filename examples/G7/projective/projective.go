// Package projective computes with points of projective space. It finds the conic through five points with integer
// coordinates, lists the points of projective space over F_p, and counts the points of a projective variety there.
package projective

// This file serves G7, Chapter 2, "Projective varieties".

// Conic holds the coefficients of x^2, xy, y^2, xz, yz, z^2, in this order.
type Conic [6]int

// monomials returns the six products of degree 2 at p, in the order of Conic.
func monomials(p [3]int) []int {
	x, y, z := p[0], p[1], p[2]
	return []int{x * x, x * y, y * y, x * z, y * z, z * z}
}

// At returns the value of the form at the vector p.
func (q Conic) At(p [3]int) int {
	v := 0
	for i, m := range monomials(p) {
		v += q[i] * m
	}
	return v
}

// det returns the determinant by expansion along the first row.
func det(a [][]int) int {
	if len(a) == 0 {
		return 1
	}
	d, sign := 0, 1
	for j, c := range a[0] {
		if c != 0 {
			var rows [][]int
			for _, r := range a[1:] {
				rows = append(rows, without(r, j))
			}
			d += sign * c * det(rows)
		}
		sign = -sign
	}
	return d
}

// without returns a copy of the row without the entry j.
func without(r []int, j int) []int {
	return append(append([]int{}, r[:j]...), r[j+1:]...)
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return max(a, -a)
}

// ThroughFive returns the form of degree 2 that vanishes at the five points, with integer coefficients that have no
// common factor. It is false when four of the points are on a line or two of them agree.
func ThroughFive(pts [5][3]int) (Conic, bool) {
	var q Conic
	// region conic
	g := 0
	for j := range q { // the minor without the column j, with its sign
		var rows [][]int
		for _, p := range pts {
			rows = append(rows, without(monomials(p), j))
		}
		q[j] = det(rows)
		if j%2 == 1 {
			q[j] = -q[j]
		}
		g = gcd(g, q[j])
	}
	if g == 0 {
		return q, false // the five conditions are dependent
	}
	for j := range q {
		q[j] /= g
	}
	// endregion
	return q, true
}

// Count returns the number of points of P^n(F_p) at which f is 0 modulo p. The function f must be a form in n+1
// variables with integer coefficients.
func Count(n, p int, f func(a []int) int) int {
	// region count
	count := 0
	for lead := 0; lead <= n; lead++ { // the points [0 : ... : 0 : 1 : *], with the 1 at the place lead
		a := make([]int, n+1)
		a[lead] = 1
		for {
			if f(a)%p == 0 {
				count++
			}
			i := n // add 1 to the entries after lead, read as the digits of a number in base p
			for i > lead && a[i] == p-1 {
				a[i] = 0
				i--
			}
			if i == lead {
				break
			}
			a[i]++
		}
	}
	// endregion
	return count
}

// Rank returns the rank of the symmetric matrix of q over F_p, for an odd prime p.
func (q Conic) Rank(p int) int {
	// Twice the matrix has integer entries and the same rank.
	m := [][]int{{2 * q[0], q[1], q[3]}, {q[1], 2 * q[2], q[4]}, {q[3], q[4], 2 * q[5]}}
	if det(m)%p != 0 {
		return 3
	}
	for i := range 3 {
		for j := range 3 {
			var minor [][]int
			for r := range 3 {
				if r != i {
					minor = append(minor, without(m[r], j))
				}
			}
			if det(minor)%p != 0 {
				return 2
			}
		}
	}
	for _, c := range q {
		if c%p != 0 {
			return 1
		}
	}
	return 0
}

// Class is a rank together with a number of points.
type Class struct{ Rank, Points int }

// ByRank sorts the conics over F_p, that is, the points of P^5(F_p), by rank and number of points, for an odd prime p.
func ByRank(p int) map[Class]int {
	classes := map[Class]int{}
	// region by-rank
	Count(5, p, func(a []int) int {
		q := Conic(a)
		points := Count(2, p, func(b []int) int { return q.At([3]int(b)) })
		classes[Class{q.Rank(p), points}]++
		return 0
	})
	// endregion
	return classes
}
