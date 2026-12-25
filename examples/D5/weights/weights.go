// Package weights holds the programs of D5 Coding Theory, Chapter 10 (Weight enumerators and the MacWilliams
// identity): the weight distribution of a linear code by enumeration, the Krawtchouk polynomials, the MacWilliams
// transform, the linear programming bound with a certificate, and the weight enumerators of doubly even self-dual codes
// in terms of the two polynomials of Gleason's theorem.
//
// A letter of the field with q elements is an int in {0, ..., q-1}, as in the package gf of Chapter 5. A weight
// distribution is a slice a with a[i] words of weight i. All numbers that leave this package are exact, with the
// exception of Undetected. The text prints the parts of this file between a line "// region <name>" and the next line
// "// endregion".
package weights

import (
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
)

// Distribution returns the weight distribution of the linear code over f with the generator matrix g. It visits one
// word of each line through 0, so it needs about q^(k-1) additions of a row.
func Distribution(f *gf.Field, g [][]int, q int) []*big.Int {
	n := len(g[0])
	// region distribution
	count := make([]int64, n+1)
	var visit func(r int, word []int)
	visit = func(r int, word []int) {
		if r == len(g) {
			count[weight(word)]++
			return
		}
		next := make([]int, n)
		for c := range q {
			for j := range next {
				next[j] = f.Add(word[j], f.Mul(c, g[r][j]))
			}
			visit(r+1, next)
		}
	}
	for r := range g { // the words with first nonzero message letter 1, in position r
		visit(r+1, g[r])
	}
	a := make([]*big.Int, n+1)
	for i := range a {
		a[i] = big.NewInt(int64(q-1) * count[i])
	}
	a[0].Add(a[0], big.NewInt(1))
	// endregion
	return a
}

func weight(word []int) int {
	w := 0
	for _, x := range word {
		if x != 0 {
			w++
		}
	}
	return w
}

// Undetected returns the probability that a binary symmetric channel with crossover probability p turns a word of the
// code into a different word of the code, for a binary linear code with weight distribution a.
func Undetected(a []*big.Int, p float64) float64 {
	n, s := len(a)-1, 0.0
	for i := 1; i <= n; i++ {
		x, _ := new(big.Float).SetInt(a[i]).Float64()
		s += x * math.Pow(p, float64(i)) * math.Pow(1-p, float64(n-i))
	}
	return s
}

// Krawtchouk returns the table t with t[k][i] = K_k(i) for 0 <= k, i <= n, by the three term recurrence.
func Krawtchouk(n, q int) [][]*big.Int {
	t := make([][]*big.Int, n+1)
	for k := range t {
		t[k] = make([]*big.Int, n+1)
	}
	// region krawtchouk
	for i := range n + 1 {
		t[0][i] = big.NewInt(1)
		if n > 0 {
			t[1][i] = big.NewInt(int64((q-1)*n - q*i))
		}
		for k := 1; k < n; k++ {
			x := big.NewInt(int64(k + (q-1)*(n-k) - q*i))
			y := big.NewInt(int64((q - 1) * (n - k + 1)))
			x.Mul(x, t[k][i])
			y.Mul(y, t[k-1][i])
			t[k+1][i] = x.Sub(x, y).Quo(x, big.NewInt(int64(k+1))) // the division is exact
		}
	}
	// endregion
	return t
}

// Transform returns the numbers b[k], the sums of a[i] K_k(i) over i. For the weight distribution a of a linear code C
// over a field with q elements, b[k] is |C| times the number of words of weight k in the dual code.
func Transform(a []*big.Int, q int) []*big.Int {
	n := len(a) - 1
	// region transform
	t := Krawtchouk(n, q)
	b := make([]*big.Int, n+1)
	for k := range b {
		b[k] = new(big.Int)
		for i := range a {
			b[k].Add(b[k], new(big.Int).Mul(a[i], t[k][i]))
		}
	}
	// endregion
	return b
}

// Dual returns the weight distribution of the dual code from the weight distribution a. The value ok is false when a
// division by the sum of a leaves a remainder or gives a negative number: then no linear code has the distribution a.
func Dual(a []*big.Int, q int) (b []*big.Int, ok bool) {
	size := new(big.Int)
	for _, x := range a {
		size.Add(size, x)
	}
	ok = true
	b = Transform(a, q)
	for _, x := range b {
		_, r := x.QuoRem(x, size, new(big.Int))
		ok = ok && r.Sign() == 0 && x.Sign() >= 0
	}
	return b, ok
}

// MDS returns the weight distribution of a linear MDS code of length n and dimension k over a field with q elements.
func MDS(n, k, q int) []*big.Int {
	d := n - k + 1
	a := make([]*big.Int, n+1)
	for w := range a {
		a[w] = new(big.Int)
		for j := 0; j <= w-d; j++ {
			x := new(big.Int).Exp(big.NewInt(int64(q)), big.NewInt(int64(w-d+1-j)), nil)
			x.Sub(x, big.NewInt(1)).Mul(x, binomial(w, j))
			if j%2 == 1 {
				x.Neg(x)
			}
			a[w].Add(a[w], x)
		}
		a[w].Mul(a[w], binomial(n, w))
	}
	a[0].SetInt64(1)
	return a
}

func binomial(n, k int) *big.Int { return new(big.Int).Binomial(int64(n), int64(k)) }

// Lloyd returns K_0(x) + ... + K_t(x) for the length n and the field size q, at an integer 0 <= x <= n.
func Lloyd(n, q, t, x int) *big.Int {
	table, s := Krawtchouk(n, q), new(big.Int)
	for k := range t + 1 {
		s.Add(s, table[k][x])
	}
	return s
}

// LinearProgram solves the linear program of Delsarte for codes of length n over q letters whose nonzero distances are
// in the list dist: the largest value of 1 + sum of A_i over the numbers A_i >= 0 with
// K_k(0) + sum of A_i K_k(i) >= 0 for 1 <= k <= n. It returns this value and the numbers y[1], ..., y[n] of the last
// row, which certify that no larger value exists.
func LinearProgram(n, q int, dist []int) (value *big.Rat, y []*big.Rat) {
	table, m := Krawtchouk(n, q), len(dist)
	// Row k-1 has the coefficients of the A_i, then those of the n slack numbers, then the right side.
	rows := make([][]*big.Rat, n+1)
	for r := range rows {
		rows[r] = make([]*big.Rat, m+n+1)
		for c := range rows[r] {
			rows[r][c] = new(big.Rat)
		}
	}
	basis := make([]int, n)
	for k := 1; k <= n; k++ {
		for c, i := range dist {
			rows[k-1][c].SetInt(new(big.Int).Neg(table[k][i]))
		}
		rows[k-1][m+k-1].SetInt64(1)
		rows[k-1][m+n].SetInt(table[k][0])
		basis[k-1] = m + k - 1
	}
	for c := range dist {
		rows[n][c].SetInt64(-1)
	}
	// region simplex
	for {
		c := 0
		for c < m+n && rows[n][c].Sign() >= 0 {
			c++
		}
		if c == m+n {
			break // no number can grow any more: the solution is optimal
		}
		r := -1
		var least *big.Rat
		for j := range n {
			if rows[j][c].Sign() <= 0 {
				continue
			}
			ratio := new(big.Rat).Quo(rows[j][m+n], rows[j][c])
			if r < 0 || ratio.Cmp(least) < 0 || ratio.Cmp(least) == 0 && basis[j] < basis[r] {
				r, least = j, ratio
			}
		}
		pivot(rows, r, c)
		basis[r] = c
	}
	// endregion
	y = make([]*big.Rat, n+1)
	y[0] = big.NewRat(1, 1)
	for k := 1; k <= n; k++ {
		y[k] = rows[n][m+k-1]
	}
	return new(big.Rat).Add(rows[n][m+n], y[0]), y
}

// pivot divides row r by its entry in column c and clears column c in all other rows.
func pivot(rows [][]*big.Rat, r, c int) {
	inv := new(big.Rat).Inv(rows[r][c])
	for j := range rows[r] {
		rows[r][j].Mul(rows[r][j], inv)
	}
	for s := range rows {
		if s == r || rows[s][c].Sign() == 0 {
			continue
		}
		x := new(big.Rat).Set(rows[s][c])
		for j := range rows[s] {
			if rows[r][j].Sign() != 0 {
				rows[s][j].Sub(rows[s][j], new(big.Rat).Mul(x, rows[r][j]))
			}
		}
	}
}

// Certify tests that y proves a bound: y[0] = 1, no y[k] is negative, and b(i) = sum of y[k] K_k(i) is at most 0 for
// each i in dist. Then each code of length n over q letters whose nonzero distances are in dist has at most b(0) words.
// It uses no result of LinearProgram.
func Certify(n, q int, dist []int, y []*big.Rat) (bound *big.Rat, ok bool) {
	table := Krawtchouk(n, q)
	// region certify
	at := func(i int) *big.Rat {
		s := new(big.Rat)
		for k, c := range y {
			s.Add(s, new(big.Rat).Mul(c, new(big.Rat).SetInt(table[k][i])))
		}
		return s
	}
	ok = y[0].Cmp(big.NewRat(1, 1)) == 0
	for _, c := range y {
		ok = ok && c.Sign() >= 0
	}
	for _, i := range dist {
		ok = ok && at(i).Sign() <= 0
	}
	// endregion
	return at(0), ok
}

// Distances returns the distances that Section 10.6 permits: d, ..., n, and for q = 2 and d even only the even ones.
func Distances(n, q, d int) []int {
	var dist []int
	for i := d; i <= n; i++ {
		if q > 2 || d%2 == 1 || i%2 == 0 {
			dist = append(dist, i)
		}
	}
	return dist
}

// Floor returns the largest integer that is at most x, for x >= 0.
func Floor(x *big.Rat) *big.Int { return new(big.Int).Quo(x.Num(), x.Denom()) }

// product returns the product of two polynomials in z.
func product(a, b []*big.Int) []*big.Int {
	c := make([]*big.Int, len(a)+len(b)-1)
	for i := range c {
		c[i] = new(big.Int)
	}
	for i, x := range a {
		for j, y := range b {
			c[i+j].Add(c[i+j], new(big.Int).Mul(x, y))
		}
	}
	return c
}

func integers(v ...int64) []*big.Int {
	a := make([]*big.Int, len(v))
	for i, x := range v {
		a[i] = big.NewInt(x)
	}
	return a
}

// GleasonTerm returns the coefficients of phi^(n/8-3j) xi^j with x = 1 and y^4 = z, for n divisible by 8 and
// 0 <= j <= n/24. Entry i is the coefficient of x^(n-4i) y^(4i).
func GleasonTerm(n, j int) []*big.Int {
	a := integers(1)
	for range n/8 - 3*j {
		a = product(a, integers(1, 14, 1))
	}
	for range j {
		a = product(a, integers(0, 1, -4, 6, -4, 1, 0))
	}
	return a
}

// Gleason returns the numbers c[j] for which the weight distribution a of length n, with n divisible by 8, is the sum
// of c[j] phi^(n/8-3j) xi^j. The value ok is false if no such numbers exist.
func Gleason(a []*big.Int) (c []*big.Int, ok bool) {
	n := len(a) - 1
	rest := make([]*big.Int, n/4+1)
	for i := range rest {
		rest[i] = new(big.Int).Set(a[4*i])
	}
	for j := range n/24 + 1 {
		c = append(c, new(big.Int).Set(rest[j]))
		for i, x := range GleasonTerm(n, j) {
			rest[i].Sub(rest[i], new(big.Int).Mul(c[j], x))
		}
	}
	ok = true
	for i, x := range a {
		ok = ok && (i%4 == 0 || x.Sign() == 0)
	}
	for _, x := range rest {
		ok = ok && x.Sign() == 0
	}
	return c, ok
}

// Extremal returns the weight distribution of length n, with n divisible by 8, that is a combination of the terms
// phi^(n/8-3j) xi^j and has the zeros A_i = 0 for 0 < i <= 4 floor(n/24).
func Extremal(n int) []*big.Int {
	a := make([]*big.Int, n+1)
	for i := range a {
		a[i] = new(big.Int)
	}
	for j := range n/24 + 1 {
		c := new(big.Int).Neg(a[4*j])
		if j == 0 {
			c.SetInt64(1)
		}
		for i, x := range GleasonTerm(n, j) {
			a[4*i].Add(a[4*i], new(big.Int).Mul(c, x))
		}
	}
	return a
}
