// Package shift counts the words and periodic points of subshifts of finite
// type and computes itineraries of the logistic map beyond 4 (N10 Chapter 8).
// A subshift is given by a 0-1 matrix A, with A[i][j] = 1 when the symbol j
// may follow the symbol i. Words and Periodic count from the powers of A,
// Search counts the same numbers by listing all words (alg:symb-count),
// Zeta gives the coefficients of 1/det(I - tA), and Itinerary and Point pass
// between a point of the logistic map with mu > 4 and its sequence of
// symbols (alg:symb-itinerary).
package shift

import (
	"errors"
	"math"
)

// Matrix is a square matrix of nonnegative integers.
type Matrix [][]int64

// Mul returns the product AB.
func Mul(a, b Matrix) Matrix {
	n := len(a)
	c := make(Matrix, n)
	for i := range c {
		c[i] = make([]int64, n)
		for k := 0; k < n; k++ {
			if a[i][k] == 0 {
				continue
			}
			for j := 0; j < n; j++ {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Identity returns the n by n identity matrix.
func Identity(n int) Matrix {
	c := make(Matrix, n)
	for i := range c {
		c[i] = make([]int64, n)
		c[i][i] = 1
	}
	return c
}

// Pow returns A^n for n >= 0, by repeated squaring.
func Pow(a Matrix, n int) Matrix {
	r, p := Identity(len(a)), a
	for ; n > 0; n >>= 1 {
		if n&1 == 1 {
			r = Mul(r, p)
		}
		p = Mul(p, p)
	}
	return r
}

// Words returns the number of allowed words of length n >= 1: the sum of the
// entries of A^(n-1), one for each path of n - 1 edges in the graph of A.
func Words(a Matrix, n int) int64 {
	var w int64
	for _, row := range Pow(a, n-1) {
		for _, v := range row {
			w += v
		}
	}
	return w
}

// Periodic returns the number of points s with sigma^n(s) = s: the trace of
// A^n, one for each closed path of n edges.
func Periodic(a Matrix, n int) int64 {
	// region count
	var t int64
	p := Pow(a, n)
	for i := range p {
		t += p[i][i]
	}
	return t
	// endregion count
}

// Search counts the allowed words of length n and the allowed periodic words
// of length n, those whose last symbol may also be followed by the first, by
// listing all words over the alphabet {0, ..., N-1}. It takes N^n steps.
func Search(a Matrix, n int) (words, periodic int64) {
	k := len(a)
	w := make([]int, n)
	for {
		ok := true
		for i := 0; i+1 < n && ok; i++ {
			ok = a[w[i]][w[i+1]] == 1
		}
		if ok {
			words++
			if a[w[n-1]][w[0]] == 1 {
				periodic++
			}
		}
		// The next word in the lexicographic order.
		i := n - 1
		for i >= 0 && w[i] == k-1 {
			w[i] = 0
			i--
		}
		if i < 0 {
			return words, periodic
		}
		w[i]++
	}
}

// Prime returns the number of points of prime period n, by Moebius
// inversion of the counts Periodic(a, d) over the divisors d of n.
func Prime(a Matrix, n int) int64 {
	var s int64
	for d := 1; d <= n; d++ {
		if n%d == 0 {
			s += int64(mobius(n/d)) * Periodic(a, d)
		}
	}
	return s
}

func mobius(n int) int {
	m := 1
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			n /= p
			if n%p == 0 {
				return 0
			}
			m = -m
		}
	}
	if n > 1 {
		m = -m
	}
	return m
}

// Zeta returns the first n + 1 coefficients of the power series
// 1/det(I - tA). The determinant is a polynomial with constant term 1, found
// from the traces of the powers of A by Newton's identities, and the series
// is its inverse. By the theorem of Bowen and Lanford it is the zeta
// function exp(sum_m N_m t^m / m), with N_m = Periodic(a, m).
func Zeta(a Matrix, n int) []int64 {
	k := len(a)
	// c[j] is the coefficient of t^j in det(I - tA) = sum (-1)^j e_j t^j,
	// where e_j are the elementary symmetric functions of the eigenvalues.
	// Newton: j e_j = sum_{i=1}^{j} (-1)^(i-1) e_{j-i} p_i, p_i = tr A^i.
	e := make([]int64, k+1)
	e[0] = 1
	for j := 1; j <= k; j++ {
		var s int64
		sign := int64(1)
		for i := 1; i <= j; i++ {
			s += sign * e[j-i] * Periodic(a, i)
			sign = -sign
		}
		e[j] = s / int64(j)
	}
	c := make([]int64, k+1)
	for j := range c {
		c[j] = e[j]
		if j%2 == 1 {
			c[j] = -c[j]
		}
	}
	// z = 1/c as a power series: z_0 = 1, z_m = -sum_{j>=1} c_j z_{m-j}.
	z := make([]int64, n+1)
	z[0] = 1
	for m := 1; m <= n; m++ {
		for j := 1; j <= k && j <= m; j++ {
			z[m] -= c[j] * z[m-j]
		}
	}
	return z
}

// ErrEscape reports that an orbit of the logistic map left [0, 1].
var ErrEscape = errors.New("shift: the orbit leaves [0, 1]")

// Itinerary returns the first n symbols of x under f(x) = mu x (1 - x):
// the symbol 0 when f^k(x) < 1/2 and 1 otherwise. It returns ErrEscape if the
// orbit leaves [0, 1] within n - 1 steps.
func Itinerary(mu, x float64, n int) ([]int, error) {
	s := make([]int, n)
	for k := 0; k < n; k++ {
		if x < 0 || x > 1 {
			return s[:k], ErrEscape
		}
		if x >= 0.5 {
			s[k] = 1
		}
		x = mu * x * (1 - x)
	}
	return s, nil
}

// Point returns the interval [lo, hi] of the points of [0, 1] whose
// itinerary under the logistic map with mu > 4 begins with s. It applies the
// inverse branches of f to [0, 1], from the last symbol to the first; each
// branch maps [0, 1] into I_0 = [0, a] or I_1 = [1 - a, 1].
func Point(mu float64, s []int) (lo, hi float64) {
	// region point
	branch := func(sym int, y float64) float64 {
		r := math.Sqrt(1 - 4*y/mu)
		if sym == 0 {
			return (1 - r) / 2
		}
		return (1 + r) / 2
	}
	lo, hi = 0, 1
	for k := len(s) - 1; k >= 0; k-- {
		lo, hi = branch(s[k], lo), branch(s[k], hi)
		if lo > hi {
			lo, hi = hi, lo
		}
	}
	return lo, hi
	// endregion point
}
