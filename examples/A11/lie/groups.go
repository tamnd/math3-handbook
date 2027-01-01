package lie

import "github.com/tamnd/math3-handbook/examples/A11/hopf"

// det returns the determinant of a square matrix over k[ε] by the Leibniz formula. It is meant for n <= 6.
func det[E any](d dualRing[E], g [][]Dual[E]) Dual[E] {
	n := len(g)
	perm := make([]int, n)
	for i := range perm {
		perm[i] = i
	}
	sum := d.zero()
	var rec func(k int, sign int64)
	rec = func(k int, sign int64) {
		if k == n {
			t := d.scalar(sign)
			for i := 0; i < n; i++ {
				t = d.mul(t, g[i][perm[i]])
			}
			sum = d.add(sum, t)
			return
		}
		for i := k; i < n; i++ {
			perm[k], perm[i] = perm[i], perm[k]
			s := sign
			if i != k {
				s = -s
			}
			rec(k+1, s)
			perm[k], perm[i] = perm[i], perm[k]
		}
	}
	rec(0, 1)
	return sum
}

// congruence returns g^T A g over k[ε] for an integer matrix A.
func congruence[E any](d dualRing[E], A [][]int64, g [][]Dual[E]) [][]Dual[E] {
	n := len(g)
	out := make([][]Dual[E], n)
	for i := 0; i < n; i++ {
		out[i] = make([]Dual[E], n)
		for j := 0; j < n; j++ {
			s := d.zero()
			for k := 0; k < n; k++ {
				for l := 0; l < n; l++ {
					if A[k][l] != 0 {
						s = d.add(s, d.mul(d.mul(g[k][i], d.scalar(A[k][l])), g[l][j]))
					}
				}
			}
			out[i][j] = s
		}
	}
	return out
}

// SL returns SL_n with the one equation det g - 1.
func SL[E any](n int) Group[E] {
	return Group[E]{"SL", n, func(d dualRing[E], g [][]Dual[E]) []Dual[E] {
		return []Dual[E]{d.sub(det(d, g), d.one())}
	}}
}

// SymplecticForm returns the matrix J of the alternating form x_1 y_(m+1) + ... + x_m y_(2m) - x_(m+1) y_1 - ... of
// the plan, with the block form (0, 1; -1, 0).
func SymplecticForm(m int) [][]int64 {
	J := make([][]int64, 2*m)
	for i := range J {
		J[i] = make([]int64, 2*m)
	}
	for i := 0; i < m; i++ {
		J[i][m+i] = 1
		J[m+i][i] = -1
	}
	return J
}

// Sp returns Sp_2m with the equations g^T J g = J, entry by entry.
func Sp[E any](m int) Group[E] {
	J := SymplecticForm(m)
	return Group[E]{"Sp", 2 * m, func(d dualRing[E], g [][]Dual[E]) []Dual[E] {
		c := congruence(d, J, g)
		var out []Dual[E]
		for i := range c {
			for j := range c[i] {
				out = append(out, d.sub(c[i][j], d.scalar(J[i][j])))
			}
		}
		return out
	}}
}

// SplitForm returns the upper triangular matrix A of the split quadratic form q_n(x) = x^T A x of the text:
// q_n = x_1 x_(m+1) + ... + x_m x_(2m) for n = 2m, with the term x_(2m+1)^2 added for n = 2m + 1.
func SplitForm(n int) [][]int64 {
	m := n / 2
	A := make([][]int64, n)
	for i := range A {
		A[i] = make([]int64, n)
	}
	for i := 0; i < m; i++ {
		A[i][m+i] = 1
	}
	if n%2 == 1 {
		A[n-1][n-1] = 1
	}
	return A
}

// Orthogonal returns O(q) for the quadratic form q(x) = x^T A x with A upper triangular. Its equations say that
// q(gx) = q(x) as polynomials in x: the coefficient of x_i^2 in q(gx) is (g^T A g)_ii, and the coefficient of
// x_i x_j with i < j is (g^T A g)_ij + (g^T A g)_ji. These equations make sense in every characteristic, also 2.
func Orthogonal[E any](A [][]int64) Group[E] {
	n := len(A)
	return Group[E]{"O(q)", n, func(d dualRing[E], g [][]Dual[E]) []Dual[E] {
		c := congruence(d, A, g)
		var out []Dual[E]
		for i := 0; i < n; i++ {
			out = append(out, d.sub(c[i][i], d.scalar(A[i][i])))
			for j := i + 1; j < n; j++ {
				out = append(out, d.sub(d.add(c[i][j], c[j][i]), d.scalar(A[i][j]+A[j][i])))
			}
		}
		return out
	}}
}

// Radical returns the dimension of the radical of the polar form b(x, y) = q(x + y) - q(x) - q(y) of the form with
// the upper triangular matrix A, over F. The matrix of b is A + A^T.
func Radical[E any](F hopf.Field[E], A [][]int64) int {
	n := len(A)
	m := make([][]E, n)
	for i := range m {
		m[i] = make([]E, n)
		for j := range m[i] {
			m[i][j] = F.Int(A[i][j] + A[j][i])
		}
	}
	return n - Rank(F, m)
}
