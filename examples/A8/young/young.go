// Package young lists the standard Young tableaux of a shape, counts them by the hook length formula, computes the
// characters of S_n by the Murnaghan-Nakayama rule, and writes the matrices of the Specht modules in the basis of
// the standard polytabloids.
package young

import (
	"math/big"
	"sort"
	"strconv"
	"strings"

	"github.com/tamnd/math3-handbook/examples/A8/symmetric"
)

// This file serves A8, Chapter 9, "Young tableaux and Specht modules".

// Partition is a partition of n, with its parts in decreasing order.
type Partition = symmetric.Partition

// Tableau is a filling of a Young diagram with 1, ..., n, given by its rows.
type Tableau [][]int

func size(lam Partition) int {
	n := 0
	for _, r := range lam {
		n += r
	}
	return n
}

// Hooks returns the hook lengths h(i, j) of the boxes of lam, row by row.
func Hooks(lam Partition) [][]int {
	col := symmetric.Conjugate(lam)
	h := make([][]int, len(lam))
	for i, r := range lam {
		h[i] = make([]int, r)
		for j := range r {
			h[i][j] = (r - j - 1) + (col[j] - i - 1) + 1
		}
	}
	return h
}

// Dim returns f^lambda, the number of standard Young tableaux of shape lam, by the hook length formula.
func Dim(lam Partition) *big.Int {
	// region hook
	f := new(big.Int).MulRange(1, int64(size(lam)))
	p := big.NewInt(1)
	for _, row := range Hooks(lam) {
		for _, h := range row {
			p.Mul(p, big.NewInt(int64(h)))
		}
	}
	f.Quo(f, p)
	// endregion
	return f
}

// Standard returns all standard Young tableaux of shape lam.
func Standard(lam Partition) []Tableau {
	n := size(lam)
	t := make(Tableau, len(lam))
	var out []Tableau
	// region standard
	var place func(k int)
	place = func(k int) {
		if k > n {
			c := make(Tableau, len(t))
			for i := range t {
				c[i] = append([]int(nil), t[i]...)
			}
			out = append(out, c)
			return
		}
		for i := range lam {
			if len(t[i]) < lam[i] && (i == 0 || len(t[i-1]) > len(t[i])) {
				t[i] = append(t[i], k)
				place(k + 1)
				t[i] = t[i][:len(t[i])-1]
			}
		}
	}
	place(1)
	// endregion
	return out
}

// Kostka returns the number of fillings of lam with mu_1 entries 1, mu_2 entries 2, and so on, whose rows increase
// weakly and whose columns increase strictly.
func Kostka(lam, mu Partition) int64 {
	var count func(v int, shape []int) int64
	count = func(v int, shape []int) int64 {
		if v == len(mu) {
			return 1
		}
		// add the entries v+1 as a horizontal strip, row by row
		var strip func(i, left int, next []int) int64
		strip = func(i, left int, next []int) int64 {
			if i == len(lam) {
				if left == 0 {
					return count(v+1, next)
				}
				return 0
			}
			room := lam[i]
			if i > 0 {
				room = min(room, shape[i-1])
			}
			var s int64
			for a := 0; a <= min(room-shape[i], left); a++ {
				nx := append([]int(nil), next...)
				nx[i] += a
				s += strip(i+1, left-a, nx)
			}
			return s
		}
		return strip(0, mu[v], append([]int(nil), shape...))
	}
	return count(0, make([]int, len(lam)))
}

var memo = map[string]int64{}

func key(lam, rho Partition) string {
	var b strings.Builder
	for _, x := range lam {
		b.WriteString(strconv.Itoa(x) + ",")
	}
	b.WriteString("|")
	for _, x := range rho {
		b.WriteString(strconv.Itoa(x) + ",")
	}
	return b.String()
}

// Char returns chi^lambda at a permutation of cycle type rho by the Murnaghan-Nakayama rule. A partition with k
// parts is stored as the set of the numbers lambda_i + k - i; removing a border strip of size r lowers one of them
// by r to a free place, and the height is the number of the set that it passes.
func Char(lam, rho Partition) int64 {
	if len(rho) == 0 {
		if len(lam) == 0 {
			return 1
		}
		return 0
	}
	kk := key(lam, rho)
	if v, ok := memo[kk]; ok {
		return v
	}
	k := len(lam)
	beta := make([]int, k)
	used := map[int]bool{}
	for i, x := range lam {
		beta[i] = x + k - 1 - i
		used[beta[i]] = true
	}
	// region mn
	r := rho[0]
	var chi int64
	for i, b := range beta {
		if b-r < 0 || used[b-r] {
			continue
		}
		height := 0
		for _, c := range beta {
			if b-r < c && c < b {
				height++
			}
		}
		nb := append([]int(nil), beta...)
		nb[i] = b - r
		sort.Sort(sort.Reverse(sort.IntSlice(nb)))
		var nu Partition
		for j, c := range nb {
			if p := c - (k - 1 - j); p > 0 {
				nu = append(nu, p)
			}
		}
		term := Char(nu, rho[1:])
		if height%2 == 1 {
			term = -term
		}
		chi += term
	}
	// endregion
	memo[kk] = chi
	return chi
}

// tabloid returns the row of each number 1, ..., n in t, as a string; a smaller string means a higher tabloid.
func tabloid(t Tableau, n int) string {
	w := make([]byte, n)
	for i, row := range t {
		for _, a := range row {
			w[a-1] = byte('0' + i)
		}
	}
	return string(w)
}

// Polytabloid returns e_t as a map from tabloids to coefficients.
func Polytabloid(t Tableau) map[string]int64 {
	n := 0
	for _, row := range t {
		n += len(row)
	}
	var cols [][2]int // the boxes (i, j), column by column
	for j := range t[0] {
		for i := range t {
			if j < len(t[i]) {
				cols = append(cols, [2]int{i, j})
			}
		}
	}
	e := map[string]int64{}
	u := make(Tableau, len(t))
	for i := range t {
		u[i] = append([]int(nil), t[i]...)
	}
	// permute each column in all ways, with the sign of the permutation
	var perm func(c int, sign int64)
	perm = func(c int, sign int64) {
		if c == len(cols) {
			e[tabloid(u, n)] += sign
			return
		}
		i, j := cols[c][0], cols[c][1]
		perm(c+1, sign)
		for i2 := i + 1; i2 < len(u) && j < len(u[i2]); i2++ {
			u[i][j], u[i2][j] = u[i2][j], u[i][j]
			perm(c+1, -sign)
			u[i][j], u[i2][j] = u[i2][j], u[i][j]
		}
	}
	perm(0, 1)
	for k, v := range e {
		if v == 0 {
			delete(e, k)
		}
	}
	return e
}

// Apply returns sigma t, which replaces each entry a of t by sigma[a]; sigma[0] is not used.
func Apply(sigma []int, t Tableau) Tableau {
	u := make(Tableau, len(t))
	for i, row := range t {
		for _, a := range row {
			u[i] = append(u[i], sigma[a])
		}
	}
	return u
}

// Coordinates writes a vector v of the Specht module of shape lam in the basis of the standard polytabloids.
func Coordinates(v map[string]int64, lam Partition) []int64 {
	std := Standard(lam)
	n := size(lam)
	index := map[string]int{}
	for k, s := range std {
		index[tabloid(s, n)] = k
	}
	w := map[string]int64{}
	for k, c := range v {
		w[k] = c
	}
	x := make([]int64, len(std))
	// region specht
	for len(w) > 0 {
		top := ""
		for k := range w {
			if top == "" || k < top {
				top = k
			}
		}
		s, ok := index[top]
		if !ok {
			panic("young: the vector is not in the Specht module")
		}
		c := w[top]
		x[s] = c
		for k, a := range Polytabloid(std[s]) {
			w[k] -= c * a
			if w[k] == 0 {
				delete(w, k)
			}
		}
	}
	// endregion
	return x
}

// Matrix returns the matrix of sigma on the Specht module of shape lam, in the basis of the standard
// polytabloids; column k holds the coordinates of sigma e_t for the k-th standard tableau t.
func Matrix(sigma []int, lam Partition) [][]int64 {
	std := Standard(lam)
	m := make([][]int64, len(std))
	for i := range m {
		m[i] = make([]int64, len(std))
	}
	for k, t := range std {
		x := Coordinates(Polytabloid(Apply(sigma, t)), lam)
		for i := range x {
			m[i][k] = x[i]
		}
	}
	return m
}
