// Package functors counts the points of Grassmannians and of general linear groups over finite rings, for Chapter 12 of
// volume G13.
package functors

import (
	"iter"
	"slices"
)

// region subspaces

// Subspaces yields one reduced echelon matrix for each subspace of dimension r of F_p^n.
func Subspaces(p, r, n int) iter.Seq[[][]int] {
	return func(yield func([][]int) bool) {
		for _, pivots := range subsets(r, n) {
			m := make([][]int, r)
			var free []*int
			for i, c := range pivots {
				m[i] = make([]int, n)
				m[i][c] = 1
				for j := c + 1; j < n; j++ {
					if !slices.Contains(pivots, j) {
						free = append(free, &m[i][j])
					}
				}
			}
			for more := true; more; more = next(free, p) {
				if !yield(m) {
					return
				}
			}
		}
	}
}

// next adds 1 to the number with the given digits in base p. It returns false when all digits are 0 again.
func next(digits []*int, p int) bool {
	for _, d := range digits {
		if *d = (*d + 1) % p; *d != 0 {
			return true
		}
	}
	return false
}

// endregion

// subsets returns the increasing lists of r numbers from 0, ..., n-1.
func subsets(r, n int) [][]int {
	if r == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for last := r - 1; last < n; last++ {
		for _, s := range subsets(r-1, last) {
			out = append(out, append(s, last))
		}
	}
	return out
}

// region units

// Units returns the number of n x n matrices over Z/m whose determinant is a unit.
func Units(n, m int) int {
	a := make([][]int, n)
	var entries []*int
	for i := range a {
		a[i] = make([]int, n)
		for j := range a[i] {
			entries = append(entries, &a[i][j])
		}
	}
	count := 0
	for more := true; more; more = next(entries, m) {
		if gcd(det(a), m) == 1 {
			count++
		}
	}
	return count
}

// endregion

// det expands the determinant along the first row.
func det(a [][]int) int {
	if len(a) == 0 {
		return 1
	}
	sum, sign := 0, 1
	for j := range a {
		minor := make([][]int, 0, len(a)-1)
		for _, row := range a[1:] {
			minor = append(minor, append(append([]int{}, row[:j]...), row[j+1:]...))
		}
		sum += sign * a[0][j] * det(minor)
		sign = -sign
	}
	return sum
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return max(a, -a)
}

// UnitsFormula returns the product formula for the order of GL_n(Z/m).
func UnitsFormula(n, m int) int {
	out := pow(m, n*n)
	for _, p := range primes(m) {
		for i := 1; i <= n; i++ {
			out = out / pow(p, i) * (pow(p, i) - 1)
		}
	}
	return out
}

// GrassmannianFormula returns the number of points of Gr(r, n) over Z/m: the product over the prime powers p^e of m of
// p^((e-1)r(n-r)) and the number of subspaces of F_p^n.
func GrassmannianFormula(r, n, m int) int {
	out := 1
	for _, p := range primes(m) {
		up, down := 1, 1
		for i := range r {
			up *= pow(p, n-i) - 1
			down *= pow(p, i+1) - 1
		}
		out *= up / down
		for m /= p; m%p == 0; m /= p {
			out *= pow(p, r*(n-r))
		}
	}
	return out
}

// Summands counts the direct summands of rank r of (Z/m)^n: the r x n matrices whose minors of size r generate the unit
// ideal, divided by the order of GL_r(Z/m).
func Summands(r, n, m int) int {
	a := make([][]int, r)
	var entries []*int
	for i := range a {
		a[i] = make([]int, n)
		for j := range a[i] {
			entries = append(entries, &a[i][j])
		}
	}
	columns, count := subsets(r, n), 0
	for more := true; more; more = next(entries, m) {
		g := m
		for _, c := range columns {
			minor := make([][]int, r)
			for i := range minor {
				for _, j := range c {
					minor[i] = append(minor[i], a[i][j])
				}
			}
			if g = gcd(det(minor), g); g == 1 {
				count++
				break
			}
		}
	}
	return count / Units(r, m)
}

func pow(b, e int) int {
	out := 1
	for range e {
		out *= b
	}
	return out
}

// primes returns the prime divisors of m.
func primes(m int) []int {
	var out []int
	for p := 2; m > 1; p++ {
		if m%p == 0 {
			out = append(out, p)
		}
		for m%p == 0 {
			m /= p
		}
	}
	return out
}
