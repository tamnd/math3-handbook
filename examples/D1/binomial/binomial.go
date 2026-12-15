// Package binomial computes the binomial coefficients of D1, Chapter 3: Pascal's triangle, its rows modulo a
// prime, Lucas's theorem, and the counts of lattice paths and ballots.
package binomial

import (
	"math/big"
	"strings"
)

// Pascal returns the rows 0 to n of Pascal's triangle, built by Pascal's rule. Row m has the m + 1 entries
// C(m, 0), ..., C(m, m). The entries fit in a uint64 for n <= 67.
func Pascal(n int) [][]uint64 {
	// region pascal
	rows := make([][]uint64, n+1)
	for m := 0; m <= n; m++ {
		row := make([]uint64, m+1)
		row[0], row[m] = 1, 1
		for k := 1; k < m; k++ {
			row[k] = rows[m-1][k-1] + rows[m-1][k] // Pascal's rule
		}
		rows[m] = row
	}
	return rows
	// endregion
}

// PascalMod returns the rows 0 to n of Pascal's triangle with each entry reduced modulo p. It adds modulo p, so
// it never meets a large number.
func PascalMod(n, p int) [][]int {
	rows := make([][]int, n+1)
	for m := 0; m <= n; m++ {
		row := make([]int, m+1)
		row[0], row[m] = 1%p, 1%p
		for k := 1; k < m; k++ {
			row[k] = (rows[m-1][k-1] + rows[m-1][k]) % p
		}
		rows[m] = row
	}
	return rows
}

// Lucas returns C(n, k) modulo the prime p by Lucas's theorem: the product of C(n_i, k_i) over the digits n_i and
// k_i of n and k in base p.
func Lucas(n, k, p int) int {
	// region lucas
	small := PascalMod(p-1, p) // C(a, b) mod p for digits a, b < p
	r := 1
	for n > 0 || k > 0 {
		a, b := n%p, k%p
		if b > a {
			return 0 // a digit of k exceeds the digit of n
		}
		r = r * small[a][b] % p
		n, k = n/p, k/p
	}
	return r
	// endregion
}

// Choose returns C(n, k) as a big integer, by the multiplicative formula.
func Choose(n, k int64) *big.Int {
	return new(big.Int).Binomial(n, k)
}

// Art draws rows 0 to n of Pascal's triangle modulo p as text: a '#' for an entry that is not divisible by p and a
// '.' for an entry that is, with each row centred.
func Art(n, p int) string {
	var b strings.Builder
	for m, row := range PascalMod(n, p) {
		b.WriteString(strings.Repeat(" ", n-m))
		for k, x := range row {
			if k > 0 {
				b.WriteByte(' ')
			}
			if x != 0 {
				b.WriteByte('#')
			} else {
				b.WriteByte('.')
			}
		}
		b.WriteByte('\n')
	}
	return b.String()
}

// Ballots counts by brute force the orders of counting a votes for A and b votes for B in which A is strictly
// ahead after each vote. The ballot theorem says the count is (a - b)/(a + b) C(a + b, a) when a > b.
func Ballots(a, b int) int {
	var walk func(x, y int) int
	walk = func(x, y int) int { // x votes for A and y votes for B counted so far, with x > y
		if x == a && y == b {
			return 1
		}
		total := 0
		if x < a {
			total += walk(x+1, y)
		}
		if y < b && x > y+1 {
			total += walk(x, y+1)
		}
		return total
	}
	if a == 0 {
		return 0
	}
	return walk(1, 0)
}

// PathsTouching counts by brute force the lattice paths from (0, 0) to (m, n), with m >= n, that touch or cross
// the line y = x + 1, that is, that have a point with y > x.
func PathsTouching(m, n int) int {
	var walk func(x, y int, touched bool) int
	walk = func(x, y int, touched bool) int {
		touched = touched || y > x
		if x == m && y == n {
			if touched {
				return 1
			}
			return 0
		}
		total := 0
		if x < m {
			total += walk(x+1, y, touched)
		}
		if y < n {
			total += walk(x, y+1, touched)
		}
		return total
	}
	return walk(0, 0, false)
}
