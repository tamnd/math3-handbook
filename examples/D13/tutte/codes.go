package tutte

import (
	"github.com/tamnd/math3-handbook/examples/D13/flats"
	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// A linear code over the field F_p, p a prime, is given by a generator matrix g: its rows are a basis of the code,
// and the code is the set of all combinations of the rows with coefficients in F_p. All entries are in 0, ..., p - 1.

// Codewords returns all words of the code with the generator matrix g, each of length n.
func Codewords(p, n int, g [][]int) [][]int {
	words := [][]int{make([]int, n)}
	for _, row := range g {
		var next [][]int
		for _, w := range words {
			for a := range p {
				v := make([]int, n)
				for j := range n {
					v[j] = (w[j] + a*row[j]) % p
				}
				next = append(next, v)
			}
		}
		words = next
	}
	return words
}

// Weights returns the list A with A[i] the number of words of the code with exactly i nonzero entries. The weight
// enumerator of the code is the sum of A[i] z^i.
func Weights(p, n int, g [][]int) []int64 {
	a := make([]int64, n+1)
	for _, w := range Codewords(p, n, g) {
		k := 0
		for _, x := range w {
			if x != 0 {
				k++
			}
		}
		a[k]++
	}
	return a
}

// Columns returns the vector matroid of the columns of g over F_p, on the elements 0, ..., n - 1.
func Columns(p, n int, g [][]int) *matroid.Matroid {
	cols := make([][]int, n)
	for j := range n {
		cols[j] = make([]int, len(g))
		for i := range g {
			cols[j][i] = g[i][j]
		}
	}
	if len(g) == 0 { // the zero code: every column is the empty vector, a loop
		m, err := matroid.New(n, func(s Set) bool { return s == 0 })
		if err != nil {
			panic(err)
		}
		return m
	}
	return flats.Vectors(p, cols)
}

// zpoly is a polynomial in z with integer coefficients, the coefficient of z^i at place i.
type zpoly []int64

func (a zpoly) mul(b zpoly) zpoly {
	out := make(zpoly, len(a)+len(b)-1)
	for i := range a {
		for j := range b {
			out[i+j] += a[i] * b[j]
		}
	}
	return out
}

func zpow(a zpoly, k int) zpoly {
	out := zpoly{1}
	for range k {
		out = out.mul(a)
	}
	return out
}

// region greene

// Greene returns the weight enumerator that Greene's theorem gives from the Tutte polynomial t of the matroid of the
// columns of a generator matrix with n columns and rank r over F_p:
// (1 - z)^r z^(n - r) T(M; (1 + (p - 1) z)/(1 - z), 1/z). The term t_ij x^i y^j gives
// t_ij (1 + (p - 1) z)^i (1 - z)^(r - i) z^(n - r - j), a polynomial since i <= r and j <= n - r.
func Greene(t Poly, p, n, r int) []int64 {
	out := make([]int64, n+1)
	for i := range t {
		for j := range t[i] {
			if t[i][j] == 0 {
				continue
			}
			q := zpow(zpoly{1, int64(p - 1)}, i).mul(zpow(zpoly{1, -1}, r-i))
			for k, c := range q {
				out[k+n-r-j] += t[i][j] * c
			}
		}
	}
	return out
}

// endregion

// MacWilliams returns the weights of the dual code from the weights a of a code of dimension r over F_p, by
// p^(-r) times the sum over i of a[i] (1 - z)^i (1 + (p - 1) z)^(n - i).
func MacWilliams(a []int64, p, r int) []int64 {
	n := len(a) - 1
	sum := make(zpoly, n+1)
	for i, c := range a {
		q := zpow(zpoly{1, -1}, i).mul(zpow(zpoly{1, int64(p - 1)}, n-i))
		for k, x := range q {
			sum[k] += c * x
		}
	}
	div := int64(1)
	for range r {
		div *= int64(p)
	}
	out := make([]int64, n+1)
	for k, x := range sum {
		if x%div != 0 {
			panic("tutte: the MacWilliams sum is not divisible by |C|")
		}
		out[k] = x / div
	}
	return out
}

// Dual returns a generator matrix of the dual code, the words v with v . c = 0 for all words c of the code: a basis of
// the null space of g over F_p, found by row reduction.
func Dual(p, n int, g [][]int) [][]int {
	a := make([][]int, len(g))
	for i := range g {
		a[i] = append([]int(nil), g[i]...)
	}
	inv := func(x int) int { // x^(p-2) mod p
		y := 1
		for range p - 2 {
			y = y * x % p
		}
		return y
	}
	var pivots []int
	row := 0
	for col := 0; col < n && row < len(a); col++ {
		k := -1
		for i := row; i < len(a); i++ {
			if a[i][col] != 0 {
				k = i
				break
			}
		}
		if k < 0 {
			continue
		}
		a[row], a[k] = a[k], a[row]
		s := inv(a[row][col])
		for j := range n {
			a[row][j] = a[row][j] * s % p
		}
		for i := range a {
			if i != row && a[i][col] != 0 {
				f := a[i][col]
				for j := range n {
					a[i][j] = ((a[i][j]-f*a[row][j])%p + p) % p
				}
			}
		}
		pivots = append(pivots, col)
		row++
	}
	isPivot := make([]bool, n)
	for _, c := range pivots {
		isPivot[c] = true
	}
	var out [][]int
	for free := range n {
		if isPivot[free] {
			continue
		}
		v := make([]int, n)
		v[free] = 1
		for i, c := range pivots {
			v[c] = (p - a[i][free]) % p
		}
		out = append(out, v)
	}
	return out
}

// Rank returns the rank of g over F_p.
func Rank(p, n int, g [][]int) int { return n - len(Dual(p, n, g)) }

// Hull returns the dimension of C ∩ C⊥ for the code C with the generator matrix g over F_p: the number of words of C
// that are orthogonal to each row of g is p to this power.
func Hull(p, n int, g [][]int) int {
	count := 0
	for _, w := range Codewords(p, n, g) {
		ok := true
		for _, row := range g {
			s := 0
			for j := range n {
				s += w[j] * row[j]
			}
			if s%p != 0 {
				ok = false
				break
			}
		}
		if ok {
			count++
		}
	}
	d := 0
	for count > 1 {
		count /= p
		d++
	}
	return d
}
