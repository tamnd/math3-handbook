// Package qbinom holds the programs of Chapter 4 of D2: the q-integers and
// q-factorials, the Gaussian binomial coefficients by the q-Pascal rule and
// by the quotient of q-factorials, the q-multinomial coefficients, and the
// brute-force counts of subspaces and of invertible matrices over the prime
// field F_p, which check the formulas of the chapter.
//
// A vector of F_p^n is a slice of n entries in 0, ..., p-1. A polynomial in q
// is a poly.Poly, with the coefficient of q^i in place i.
package qbinom

import (
	"math/big"
	"strings"

	"github.com/tamnd/math3-handbook/examples/D2/poly"
)

// QInteger returns the q-integer [n]_q = 1 + q + ... + q^{n-1}, with [0]_q = 0.
func QInteger(n int) poly.Poly {
	c := make([]int64, n)
	for i := range c {
		c[i] = 1
	}
	return poly.New(c...)
}

// QFactorial returns [n]_q! = [1]_q [2]_q ... [n]_q, with [0]_q! = 1.
func QFactorial(n int) poly.Poly {
	f := poly.New(1)
	for j := 1; j <= n; j++ {
		f = poly.Mul(f, QInteger(j))
	}
	return f
}

// Gaussian returns the Gaussian binomial coefficient [n choose k]_q by the
// first q-Pascal rule, one row of the triangle at a time. It is 0 when k < 0
// or k > n.
func Gaussian(n, k int) poly.Poly {
	if k < 0 || k > n {
		return poly.New()
	}
	// region pascal
	row := []poly.Poly{poly.New(1)} // row 0 of the q-Pascal triangle
	for m := 1; m <= n; m++ {
		next := make([]poly.Poly, m+1)
		next[0], next[m] = poly.New(1), poly.New(1)
		for j := 1; j < m; j++ {
			// [m j] = [m-1 j-1] + q^j [m-1 j]
			shifted := poly.Mul(poly.Monomial(1, j), row[j])
			next[j] = poly.Add(row[j-1], shifted)
		}
		row = next
	}
	// endregion
	return row[k]
}

// GaussianQuotient returns [n]_q! / ([k]_q! [n-k]_q!) by division of
// polynomials, and the remainder, which is 0 by prop:qan-polynomial.
func GaussianQuotient(n, k int) (poly.Poly, poly.Poly) {
	return poly.DivMonic(QFactorial(n), poly.Mul(QFactorial(k), QFactorial(n-k)))
}

// QMultinomial returns [n]_q! / ([k_1]_q! ... [k_r]_q!) as the product of
// Gaussian binomial coefficients, where n = k_1 + ... + k_r.
func QMultinomial(ks ...int) poly.Poly {
	m := poly.New(1)
	n := 0
	for _, k := range ks {
		n += k
		m = poly.Mul(m, Gaussian(n, k))
	}
	return m
}

// WordInversions returns the generating polynomial of the number of
// inversions over the words of k ones and n-k zeros, by listing the words.
func WordInversions(n, k int) poly.Poly {
	count := make([]int64, k*(n-k)+1)
	for mask := 0; mask < 1<<n; mask++ {
		ones, inv, seen := 0, 0, 0
		for i := 0; i < n; i++ {
			if mask>>i&1 == 1 {
				ones++
				seen++
			} else {
				inv += seen // a one before this zero is an inversion
			}
		}
		if ones == k {
			count[inv]++
		}
	}
	return poly.New(count...)
}

// RREF reduces the rows of the matrix a over F_p to reduced echelon form in
// place, for a prime p, and returns the rank.
func RREF(a [][]int, p int) int {
	r := 0
	n := len(a[0])
	// region rref
	for c := 0; c < n && r < len(a); c++ {
		piv := -1
		for i := r; i < len(a); i++ {
			if a[i][c] != 0 {
				piv = i
				break
			}
		}
		if piv < 0 {
			continue // no pivot in column c
		}
		a[r], a[piv] = a[piv], a[r]
		inv := inverse(a[r][c], p)
		for j := range a[r] {
			a[r][j] = a[r][j] * inv % p // the pivot becomes 1
		}
		for i := range a {
			if i != r && a[i][c] != 0 {
				f := a[i][c]
				for j := range a[i] {
					a[i][j] = ((a[i][j]-f*a[r][j])%p + p) % p
				}
			}
		}
		r++
	}
	// endregion
	return r
}

// inverse returns the inverse of a modulo the prime p, as a^{p-2}.
func inverse(a, p int) int {
	x := 1
	for i := 0; i < p-2; i++ {
		x = x * a % p
	}
	return x
}

// vectors returns all p^n vectors of F_p^n in a fixed order.
func vectors(p, n int) [][]int {
	all := [][]int{{}}
	for i := 0; i < n; i++ {
		var next [][]int
		for _, v := range all {
			for x := 0; x < p; x++ {
				w := append(append([]int{}, v...), x)
				next = append(next, w)
			}
		}
		all = next
	}
	return all
}

// key writes a matrix as a string, to store it in a map.
func key(a [][]int) string {
	var b strings.Builder
	for _, row := range a {
		for _, x := range row {
			b.WriteByte(byte('0' + x))
		}
		b.WriteByte('/')
	}
	return b.String()
}

// CountSubspaces counts the subspaces of dimension k of F_p^n by brute force,
// as in alg:qan-rref-enumerate: each set of k distinct nonzero vectors with
// rank k spans a k-subspace, and the reduced echelon form of the k vectors
// names the subspace.
func CountSubspaces(p, n, k int) int {
	if k == 0 {
		return 1
	}
	vs := vectors(p, n)[1:] // the nonzero vectors
	seen := map[string]bool{}
	idx := make([]int, k)
	var choose func(i, from int)
	choose = func(i, from int) {
		if i == k {
			a := make([][]int, k)
			for j, t := range idx {
				a[j] = append([]int{}, vs[t]...)
			}
			if RREF(a, p) == k {
				seen[key(a)] = true
			}
			return
		}
		for t := from; t < len(vs); t++ {
			idx[i] = t
			choose(i+1, t+1)
		}
	}
	choose(0, 0)
	return len(seen)
}

// CountGL counts the invertible n x n matrices over F_p by listing all p^{n^2}
// matrices and keeping those of rank n.
func CountGL(p, n int) int {
	vs := vectors(p, n)
	count := 0
	rows := make([]int, n)
	var pick func(i int)
	pick = func(i int) {
		if i == n {
			a := make([][]int, n)
			for j, t := range rows {
				a[j] = append([]int{}, vs[t]...)
			}
			if RREF(a, p) == n {
				count++
			}
			return
		}
		for t := range vs {
			rows[i] = t
			pick(i + 1)
		}
	}
	pick(0)
	return count
}

// GLOrder returns (p^n - 1)(p^n - p) ... (p^n - p^{n-1}), the number of
// ordered bases of F_p^n by thm:qan-gl-order.
func GLOrder(p, n int) *big.Int {
	pn := new(big.Int).Exp(big.NewInt(int64(p)), big.NewInt(int64(n)), nil)
	g := big.NewInt(1)
	pi := big.NewInt(1)
	for i := 0; i < n; i++ {
		g.Mul(g, new(big.Int).Sub(pn, pi))
		pi.Mul(pi, big.NewInt(int64(p)))
	}
	return g
}
