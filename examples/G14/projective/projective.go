// Package projective computes the cohomology of sheaves on projective space: line bundles, sheaves of differentials,
// complete intersections, and the splitting type of a vector bundle on the line.
package projective

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/G14/cech"
)

// This file serves G14, Chapter 3, "The cohomology of projective space".

// Binomial returns the number of subsets with b elements of a set with a elements. It is 0 for b < 0 and for b > a.
func Binomial(a, b int) int {
	if b < 0 || a < b {
		return 0
	}
	c := 1
	for i := 1; i <= b; i++ {
		c = c * (a - b + i) / i
	}
	return c
}

// Pattern returns the cohomology over F_p of the part of the Čech complex of P^n that belongs to one exponent. The set
// of the places with a negative exponent is given as a bit mask.
func Pattern(p, n, negative int) []int {
	return cech.Cohomology(p, n+1, func(set int) bool { return set&negative == negative })
}

// LineBundle returns h^0, ..., h^n of O(m) on P^n, for n at least 1. It counts exponents of degree m.
func LineBundle(n, m int) []int {
	h := make([]int, n+1)
	h[0] = count(n+1, m)        // all n+1 exponents are at least 0
	h[n] = count(n+1, -m-(n+1)) // all n+1 exponents are at most -1
	return h
}

// count returns the number of vectors with the given number of entries, all at least 0, and the given sum.
func count(entries, sum int) int {
	if sum < 0 {
		return 0
	}
	if entries == 1 {
		return 1
	}
	c := 0
	for first := 0; first <= sum; first++ {
		c += count(entries-1, sum-first)
	}
	return c
}

// Characteristic returns the alternating sum of h.
func Characteristic(h []int) int {
	c, sign := 0, 1
	for _, d := range h {
		c += sign * d
		sign = -sign
	}
	return c
}

// region intersection

// Intersection returns h^0, h^1, ... of O(m) on a complete intersection of dimension at least 1 in P^n whose equations
// have the given degrees.
func Intersection(n int, degrees []int, m int) []int {
	if len(degrees) == 0 {
		return LineBundle(n, m)
	}
	last := len(degrees) - 1
	d := degrees[last]
	big, twisted := Intersection(n, degrees[:last], m), Intersection(n, degrees[:last], m-d)
	top := len(big) - 1                 // the dimension before the last equation
	h := make([]int, top)               // the last equation makes the dimension smaller by 1
	h[0] = big[0] - twisted[0]          // the forms modulo the multiples of the last equation
	h[top-1] += twisted[top] - big[top] // the kernel on the top cohomology
	return h
}

// endregion

// region bott

// Bott returns the dimension of H^q(P^n, Omega^p(m)) by Bott's formula, for n at least 1 and p, q from 0 to n.
func Bott(n, p, q, m int) int {
	switch {
	case q == 0 && m > p:
		return Binomial(m+n-p, m) * Binomial(m-1, p)
	case q == p && m == 0:
		return 1
	case q == n && m < p-n:
		return Binomial(p-m, -m) * Binomial(-m-1, n-p)
	}
	return 0
}

// endregion

// KoszulKernel returns the dimension over F_prime of the kernel of the Koszul map from degree p to degree p-1, in total
// degree m, for the n+1 variables of P^n. This is h^0 of Omega^p(m).
func KoszulKernel(prime, n, p, m int) int {
	source, target := koszulBasis(n, p, m), koszulBasis(n, p-1, m)
	if len(source) == 0 {
		return 0
	}
	place := map[string]int{}
	for i, b := range target {
		place[key(b)] = i
	}
	rows := make([][]int, len(source))
	for r, b := range source {
		rows[r] = make([]int, len(target))
		sign := 1
		for i := 0; i <= n && p > 0; i++ {
			if b[n+1+i] == 0 {
				continue
			}
			c := slices.Clone(b)
			c[n+1+i] = 0 // remove dx_i and multiply by x_i
			c[i]++
			rows[r][place[key(c)]] = (sign + prime) % prime
			sign = -sign
		}
	}
	if len(target) == 0 {
		return len(source)
	}
	return len(source) - cech.Rank(prime, rows)
}

// koszulBasis lists the products of a monomial of degree m-p and p different symbols dx_i. The first n+1 numbers are
// the exponents, the other n+1 numbers are 1 for the symbols that occur.
func koszulBasis(n, p, m int) [][]int {
	var out [][]int
	if p < 0 || m < p {
		return out
	}
	var walk func(b []int, sum, symbols int)
	walk = func(b []int, sum, symbols int) {
		switch {
		case len(b) == 2*(n+1):
			if symbols == p {
				out = append(out, slices.Clone(b))
			}
		case len(b) == n:
			walk(append(b, m-p-sum), m-p, 0)
		case len(b) < n:
			for e := 0; e <= m-p-sum; e++ {
				walk(append(slices.Clone(b), e), sum+e, 0)
			}
		default:
			walk(append(slices.Clone(b), 0), sum, symbols)
			walk(append(slices.Clone(b), 1), sum, symbols+1)
		}
	}
	walk(nil, 0, 0)
	return out
}

func key(b []int) string {
	s := make([]byte, len(b))
	for i, e := range b {
		s[i] = byte(e)
	}
	return string(s)
}

// Laurent is a Laurent polynomial over F_p: the coefficients by the exponent of t. No coefficient is 0.
type Laurent map[int]int

// region split

// Split returns the splitting type of the bundle on P^1 over F_p with the given transition matrix over F_p[t, 1/t]. The
// matrix must be invertible. Column j holds the coordinates of the basis vector f_j over U_1 in the basis over U_0.
func Split(p int, matrix [][]Laurent) []int {
	m := slices.Clone(matrix)
	for {
		degrees := make([]int, len(m))
		leading := make([][]int, len(m))
		for i, row := range m {
			degrees[i], leading[i] = top(row)
		}
		c := relation(p, leading)
		if c == nil { // the leading rows are independent
			slices.Sort(degrees)
			slices.Reverse(degrees)
			return degrees
		}
		big := -1
		for i := range m {
			if c[i] != 0 && (big < 0 || degrees[i] > degrees[big]) {
				big = i
			}
		}
		sum := make([]Laurent, len(m))
		for i, row := range m {
			addMultiple(p, sum, row, c[i], degrees[big]-degrees[i])
		}
		m[big] = sum // its degree is less than degrees[big]
	}
}

// endregion

// top returns the largest exponent in a row and the coefficients of that power.
func top(row []Laurent) (int, []int) {
	degree, found := 0, false
	for _, f := range row {
		for e := range f {
			if !found || e > degree {
				degree, found = e, true
			}
		}
	}
	if !found {
		panic("projective: the matrix is not invertible")
	}
	c := make([]int, len(row))
	for j, f := range row {
		c[j] = f[degree]
	}
	return degree, c
}

// addMultiple adds c times t^shift times row to sum.
func addMultiple(p int, sum, row []Laurent, c, shift int) {
	for j, f := range row {
		if sum[j] == nil {
			sum[j] = Laurent{}
		}
		if c == 0 {
			continue
		}
		for e, a := range f {
			v := (sum[j][e+shift] + a*c) % p
			if v < 0 {
				v += p
			}
			if v == 0 {
				delete(sum[j], e+shift)
			} else {
				sum[j][e+shift] = v
			}
		}
	}
}

// relation returns numbers c_i in F_p, not all 0, such that the sum of the c_i times the rows is 0. It returns nil if
// the rows are independent.
func relation(p int, rows [][]int) []int {
	n := len(rows)
	work := make([][]int, n) // each row is followed by a row of the identity matrix
	for i, row := range rows {
		work[i] = append(slices.Clone(row), make([]int, n)...)
		work[i][len(row)+i] = 1
	}
	width := len(rows[0])
	rank := 0
	for col := 0; col < width && rank < n; col++ {
		pivot := rank
		for pivot < n && work[pivot][col]%p == 0 {
			pivot++
		}
		if pivot == n {
			continue
		}
		work[rank], work[pivot] = work[pivot], work[rank]
		for r := rank + 1; r < n; r++ {
			a, b := work[rank][col], work[r][col]
			for j := range work[r] {
				work[r][j] = ((a*work[r][j]-b*work[rank][j])%p + p) % p
			}
		}
		rank++
	}
	if rank == n {
		return nil
	}
	return work[rank][width:]
}
