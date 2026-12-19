// Package algebras computes in the algebras of Chapter 8 of A6 Modules. It
// multiplies the basis blades of a Clifford algebra with a diagonal form, and
// it finds the Fitting ideals of a module over Z from a presentation matrix.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package algebras

import "math/bits"

// BladeMul multiplies two basis blades of the Clifford algebra of the form
// q(x) = q[0] x_1^2 + ... + q[n-1] x_n^2. A set S of indices is a bit mask,
// bit i for the index i+1, and e_S is the product of the e_i, i in S, in
// increasing order. BladeMul returns c and S xor T with e_S e_T = c e_(S xor T).
// It follows the algorithm alg:talg-clifford.
func BladeMul(q []int64, s, t uint) (int64, uint) {
	// region blade
	c := int64(1)
	for i := range q {
		if t>>uint(i)&1 == 0 {
			continue
		}
		if bits.OnesCount(s>>uint(i+1))%2 == 1 {
			c = -c // e_i moves left past an odd number of e_a with a > i
		}
		if s>>uint(i)&1 == 1 {
			c *= q[i] // e_i meets e_i, and e_i e_i = q_i
		}
	}
	return c, s ^ t
	// endregion
}

// Mul multiplies two elements of the Clifford algebra of q, each given by its
// 2^n coefficients on the blades e_S, indexed by the mask S.
func Mul(q []int64, x, y []int64) []int64 {
	z := make([]int64, len(x))
	for s, a := range x {
		if a == 0 {
			continue
		}
		for t, b := range y {
			if b == 0 {
				continue
			}
			c, u := BladeMul(q, uint(s), uint(t))
			z[u] += c * a * b
		}
	}
	return z
}

// Blade returns the element c e_S of the Clifford algebra of q.
func Blade(q []int64, c int64, s uint) []int64 {
	x := make([]int64, 1<<uint(len(q)))
	x[s] = c
	return x
}

// Det returns the determinant of a square integer matrix, by expansion
// along the first row.
func Det(a [][]int64) int64 {
	n := len(a)
	if n == 0 {
		return 1
	}
	var d int64
	for j := 0; j < n; j++ {
		if a[0][j] == 0 {
			continue
		}
		var minor [][]int64
		for _, row := range a[1:] {
			r := append(append([]int64{}, row[:j]...), row[j+1:]...)
			minor = append(minor, r)
		}
		term := a[0][j] * Det(minor)
		if j%2 == 1 {
			term = -term
		}
		d += term
	}
	return d
}

// subsets returns the r-element subsets of {0, ..., n-1}, each in
// increasing order.
func subsets(n, r int) [][]int {
	if r == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for last := r - 1; last < n; last++ {
		for _, s := range subsets(last, r-1) {
			out = append(out, append(s, last))
		}
	}
	return out
}

// Fitting returns g_0, ..., g_n for the Z-module M with the n by k
// presentation matrix a: M = Z^n / (the span of the columns of a). The
// Fitting ideal Fitt_j(M) is g_j Z. It follows the algorithm alg:talg-fitting.
func Fitting(a [][]int64) []int64 {
	n := len(a)
	k := 0
	if n > 0 {
		k = len(a[0])
	}
	g := make([]int64, n+1)
	for j := 0; j <= n; j++ {
		// region fitting
		r := n - j
		if r == 0 {
			g[j] = 1 // the empty minor is 1
			continue
		}
		for _, rows := range subsets(n, r) {
			for _, cols := range subsets(k, r) {
				m := make([][]int64, r)
				for p, i := range rows {
					for _, l := range cols {
						m[p] = append(m[p], a[i][l])
					}
				}
				g[j] = gcd(g[j], Det(m))
			}
		}
		// endregion
	}
	return g
}

func gcd(a, b int64) int64 {
	if a < 0 {
		a = -a
	}
	if b < 0 {
		b = -b
	}
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
