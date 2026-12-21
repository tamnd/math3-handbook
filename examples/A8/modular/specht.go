package modular

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A8/fingroup"
	"github.com/tamnd/math3-handbook/examples/A8/groups"
)

// This file serves A8, Chapter 11, "A first look at modular representations", for its exercise on Specht modules.

// standard lists the standard tableaux of shape lam with the entries 0, ..., n-1: rows and columns increase.
func standard(lam []int) [][][]int {
	n := 0
	for _, l := range lam {
		n += l
	}
	var out [][][]int
	t := make([][]int, len(lam))
	var rec func(k int)
	rec = func(k int) {
		if k == n {
			c := make([][]int, len(t))
			for i := range t {
				c[i] = append([]int(nil), t[i]...)
			}
			out = append(out, c)
			return
		}
		for i := range lam {
			if len(t[i]) < lam[i] && (i == 0 || len(t[i-1]) > len(t[i])) {
				t[i] = append(t[i], k)
				rec(k + 1)
				t[i] = t[i][:len(t[i])-1]
			}
		}
	}
	rec(0)
	return out
}

// polytabloid is e_t, the signed sum of the tabloids {s t} over the permutations s of the columns of t. A tabloid
// is the string whose entry x is the row of x.
func polytabloid(t [][]int) map[string]int {
	var cols [][]int
	for c := 0; c < len(t[0]); c++ {
		var col []int
		for r := range t {
			if c < len(t[r]) {
				col = append(col, t[r][c])
			}
		}
		cols = append(cols, col)
	}
	n := 0
	for _, r := range t {
		n += len(r)
	}
	out := map[string]int{}
	row := make([]byte, n)
	var rec func(c, sign int)
	rec = func(c, sign int) {
		if c == len(cols) {
			out[string(row)] += sign
			return
		}
		col := cols[c]
		perm := groups.Identity(len(col))
		for {
			s := sign
			if parity(perm) {
				s = -sign
			}
			for r, i := range perm {
				row[col[i]] = byte(r)
			}
			rec(c+1, s)
			if !next(perm) {
				break
			}
		}
	}
	rec(0, 1)
	return out
}

// parity reports whether the permutation p is odd.
func parity(p groups.Perm) bool {
	odd := false
	for i := range p {
		for j := i + 1; j < len(p); j++ {
			if p[i] > p[j] {
				odd = !odd
			}
		}
	}
	return odd
}

// next steps p to the next permutation in lexicographic order, and reports false after the last one.
func next(p groups.Perm) bool {
	i := len(p) - 2
	for i >= 0 && p[i] >= p[i+1] {
		i--
	}
	if i < 0 {
		return false
	}
	j := len(p) - 1
	for p[j] <= p[i] {
		j--
	}
	p[i], p[j] = p[j], p[i]
	for a, b := i+1, len(p)-1; a < b; a, b = a+1, b-1 {
		p[a], p[b] = p[b], p[a]
	}
	return true
}

// Specht is the list of the integer matrices of the permutations gens of {0, ..., n-1} on the Specht module of the
// partition lam of n, in the basis of the standard polytabloids. The permutation g sends e_t to e_(gt), which it
// writes in this basis by elimination over Q; the coefficients are integers.
func Specht(lam []int, gens []groups.Perm) []fingroup.Mat {
	T := standard(lam)
	basis := make([]map[string]int, len(T))
	index := map[string]int{}
	for i, t := range T {
		basis[i] = polytabloid(t)
		for k := range basis[i] {
			if _, ok := index[k]; !ok {
				index[k] = len(index)
			}
		}
	}
	var out []fingroup.Mat
	for _, g := range gens {
		m := make(fingroup.Mat, len(T))
		for i := range m {
			m[i] = make([]int, len(T))
		}
		for j, t := range T {
			gt := make([][]int, len(t))
			for r := range t {
				for _, x := range t[r] {
					gt[r] = append(gt[r], g[x])
				}
			}
			x := solve(basis, polytabloid(gt), index)
			for i := range x {
				m[i][j] = x[i]
			}
		}
		out = append(out, m)
	}
	return out
}

// solve writes w as an integer combination of the vectors basis, all supported on the keys of index. It panics if
// the coefficients are not integers or if w is not in the span.
func solve(basis []map[string]int, w map[string]int, index map[string]int) []int {
	d, n := len(basis), len(index)
	a := make([][]*big.Rat, n)
	for r := range a {
		a[r] = make([]*big.Rat, d+1)
		for c := range a[r] {
			a[r][c] = new(big.Rat)
		}
	}
	for c, b := range basis {
		for k, v := range b {
			a[index[k]][c].SetInt64(int64(v))
		}
	}
	for k, v := range w {
		r, ok := index[k]
		if !ok {
			if v != 0 {
				panic("modular: vector outside the span")
			}
			continue
		}
		a[r][d].SetInt64(int64(v))
	}
	var piv []int
	r := 0
	for c := 0; c <= d && r < n; c++ {
		k := r
		for k < n && a[k][c].Sign() == 0 {
			k++
		}
		if k == n {
			continue
		}
		if c == d {
			panic("modular: vector outside the span")
		}
		a[r], a[k] = a[k], a[r]
		f := new(big.Rat).Set(a[r][c])
		for j := range a[r] {
			a[r][j].Quo(a[r][j], f)
		}
		for i := range a {
			if i != r && a[i][c].Sign() != 0 {
				g := new(big.Rat).Set(a[i][c])
				for j := range a[i] {
					a[i][j].Sub(a[i][j], new(big.Rat).Mul(g, a[r][j]))
				}
			}
		}
		piv = append(piv, c)
		r++
	}
	x := make([]int, d)
	for i, c := range piv {
		if !a[i][d].IsInt() {
			panic("modular: a coefficient is not an integer")
		}
		x[c] = int(a[i][d].Num().Int64())
	}
	return x
}
