// Package schur computes Schur polynomials in a finite number of variables,
// as in D6, Chapter 4. It builds the skew Schur polynomial s_{λ/μ} in three
// ways: as a sum over semistandard tableaux, as the Jacobi-Trudi determinant
// in the complete polynomials h_k, and as the quotient a_{λ+δ}/a_δ of two
// alternants. It also lists the strips of Pieri's rules, evaluates the
// hook-content formula, and counts plane partitions in a box.
//
// All arithmetic is exact, with int64 coefficients. The sizes in the tests
// are small enough that no coefficient comes near the limit of int64.
package schur

import (
	"fmt"
	"sort"
	"strings"
)

// MaxVars is the largest number of variables of a Poly.
const MaxVars = 8

// A Partition is a list of parts in weakly decreasing order. Zero parts at
// the end are allowed and change nothing.
type Partition []int

// Part returns λ_i for i = 1, 2, ..., and 0 beyond the last part.
func (l Partition) Part(i int) int {
	if i >= 1 && i <= len(l) {
		return l[i-1]
	}
	return 0
}

// Len returns ℓ(λ), the number of nonzero parts.
func (l Partition) Len() int {
	n := 0
	for _, p := range l {
		if p > 0 {
			n++
		}
	}
	return n
}

// Size returns |λ|, the sum of the parts.
func (l Partition) Size() int {
	s := 0
	for _, p := range l {
		s += p
	}
	return s
}

// Conjugate returns λ', the partition of the column lengths.
func (l Partition) Conjugate() Partition {
	var c Partition
	for j := 1; j <= l.Part(1); j++ {
		k := 0
		for _, p := range l {
			if p >= j {
				k++
			}
		}
		c = append(c, k)
	}
	return c
}

// Contains reports whether the diagram of μ lies in the diagram of λ.
func (l Partition) Contains(m Partition) bool {
	for i := 1; i <= len(m); i++ {
		if m.Part(i) > l.Part(i) {
			return false
		}
	}
	return true
}

// Partitions returns all partitions of n, largest first in lexicographic
// order.
func Partitions(n int) []Partition {
	var out []Partition
	var rec func(n, max int, pre Partition)
	rec = func(n, max int, pre Partition) {
		if n == 0 {
			out = append(out, append(Partition(nil), pre...))
			return
		}
		for k := min(n, max); k >= 1; k-- {
			rec(n-k, k, append(pre, k))
		}
	}
	rec(n, n, nil)
	return out
}

// A Mono is the exponent vector of a monomial x_1^{e_1} ... x_n^{e_n}.
type Mono [MaxVars]int

// A Poly is a polynomial with integer coefficients in at most MaxVars
// variables. Terms with coefficient 0 are never stored.
type Poly map[Mono]int64

func (p Poly) add(m Mono, c int64) {
	if c == 0 {
		return
	}
	p[m] += c
	if p[m] == 0 {
		delete(p, m)
	}
}

// Add returns p + c·q.
func (p Poly) Add(q Poly, c int64) Poly {
	r := Poly{}
	for m, a := range p {
		r.add(m, a)
	}
	for m, a := range q {
		r.add(m, c*a)
	}
	return r
}

// Mul returns the product p·q.
func (p Poly) Mul(q Poly) Poly {
	r := Poly{}
	for m1, a := range p {
		for m2, b := range q {
			var m Mono
			for i := range m {
				m[i] = m1[i] + m2[i]
			}
			r.add(m, a*b)
		}
	}
	return r
}

// Equal reports whether p and q are the same polynomial.
func (p Poly) Equal(q Poly) bool {
	return len(p.Add(q, -1)) == 0
}

// String prints the terms in a fixed order, for messages of the tests.
func (p Poly) String() string {
	var keys []Mono
	for m := range p {
		keys = append(keys, m)
	}
	sort.Slice(keys, func(i, j int) bool {
		for t := range keys[i] {
			if keys[i][t] != keys[j][t] {
				return keys[i][t] > keys[j][t]
			}
		}
		return false
	})
	var b strings.Builder
	for _, m := range keys {
		fmt.Fprintf(&b, "%+d%v ", p[m], m)
	}
	return b.String()
}

// One returns the constant polynomial 1.
func One() Poly { return Poly{Mono{}: 1} }

// Complete returns h_k(x_1, ..., x_n), with h_0 = 1 and h_k = 0 for k < 0.
func Complete(k, n int) Poly {
	r := Poly{}
	if k < 0 {
		return r
	}
	var m Mono
	var rec func(i, left int)
	rec = func(i, left int) {
		if i == n-1 {
			m[i] = left
			r.add(m, 1)
			return
		}
		for e := left; e >= 0; e-- {
			m[i] = e
			rec(i+1, left-e)
		}
		m[i] = 0
	}
	if n == 0 {
		if k == 0 {
			return One()
		}
		return r
	}
	rec(0, k)
	return r
}

// Elementary returns e_k(x_1, ..., x_n), with e_0 = 1 and e_k = 0 for k < 0
// and for k > n.
func Elementary(k, n int) Poly {
	r := Poly{}
	if k < 0 || k > n {
		return r
	}
	var m Mono
	var rec func(i, left int)
	rec = func(i, left int) {
		if left == 0 {
			r.add(m, 1)
			return
		}
		if n-i < left {
			return
		}
		m[i] = 1
		rec(i+1, left-1)
		m[i] = 0
		rec(i+1, left)
	}
	rec(0, k)
	return r
}

// Tableaux calls visit once for each semistandard tableau of shape λ/μ with
// entries in 1, ..., n. The tableau is a map from the cell (i, j), counted
// from 1, to its entry. The map is reused, so visit must not keep it.
func Tableaux(lam, mu Partition, n int, visit func(map[[2]int]int)) {
	if !lam.Contains(mu) {
		return
	}
	var cells [][2]int
	for i := 1; i <= len(lam); i++ {
		for j := mu.Part(i) + 1; j <= lam.Part(i); j++ {
			cells = append(cells, [2]int{i, j})
		}
	}
	t := map[[2]int]int{}
	var rec func(k int)
	rec = func(k int) {
		if k == len(cells) {
			visit(t)
			return
		}
		i, j := cells[k][0], cells[k][1]
		lo := 1
		if v, ok := t[[2]int{i, j - 1}]; ok && v > lo {
			lo = v // rows weakly increase
		}
		if v, ok := t[[2]int{i - 1, j}]; ok && v+1 > lo {
			lo = v + 1 // columns strictly increase
		}
		for v := lo; v <= n; v++ {
			t[cells[k]] = v
			rec(k + 1)
		}
		delete(t, cells[k])
	}
	rec(0)
}

// ByTableaux returns s_{λ/μ}(x_1, ..., x_n) as the sum of x^T over the
// semistandard tableaux T of shape λ/μ with entries at most n.
func ByTableaux(lam, mu Partition, n int) Poly {
	r := Poly{}
	// region tableaux
	Tableaux(lam, mu, n, func(t map[[2]int]int) {
		var m Mono
		for _, v := range t {
			m[v-1]++ // the entry v contributes a factor x_v
		}
		r.add(m, 1)
	})
	// endregion
	return r
}

// det returns the determinant of a square matrix of polynomials, by the
// expansion along the first row with a memo on the set of used columns.
func det(a [][]Poly) Poly {
	r := len(a)
	memo := map[int]Poly{}
	var rec func(row, used int) Poly
	rec = func(row, used int) Poly {
		if row == r {
			return One()
		}
		if p, ok := memo[used]; ok {
			return p
		}
		s := Poly{}
		sign := int64(1)
		for j := 0; j < r; j++ {
			if used&(1<<j) != 0 {
				continue
			}
			if len(a[row][j]) > 0 {
				s = s.Add(a[row][j].Mul(rec(row+1, used|1<<j)), sign)
			}
			sign = -sign
		}
		memo[used] = s
		return s
	}
	return rec(0, 0)
}

// ByJacobiTrudi returns the determinant of size r of the matrix with the
// entries h_{λ_i - μ_j - i + j}(x_1, ..., x_n). For r ≥ ℓ(λ) and μ ⊆ λ it
// equals s_{λ/μ}(x_1, ..., x_n).
func ByJacobiTrudi(lam, mu Partition, n, r int) Poly {
	// region jacobi-trudi
	a := make([][]Poly, r)
	for i := 1; i <= r; i++ {
		a[i-1] = make([]Poly, r)
		for j := 1; j <= r; j++ {
			a[i-1][j-1] = Complete(lam.Part(i)-mu.Part(j)-i+j, n)
		}
	}
	return det(a)
	// endregion
}

// ByJacobiTrudiE returns the determinant of size r of the matrix with the
// entries e_{λ'_i - μ'_j - i + j}(x_1, ..., x_n), for r ≥ λ_1.
func ByJacobiTrudiE(lam, mu Partition, n, r int) Poly {
	lc, mc := lam.Conjugate(), mu.Conjugate()
	a := make([][]Poly, r)
	for i := 1; i <= r; i++ {
		a[i-1] = make([]Poly, r)
		for j := 1; j <= r; j++ {
			a[i-1][j-1] = Elementary(lc.Part(i)-mc.Part(j)-i+j, n)
		}
	}
	return det(a)
}

// Alternant returns a_α = det(x_i^{α_j}) of size n.
func Alternant(alpha []int, n int) Poly {
	a := make([][]Poly, n)
	for i := 0; i < n; i++ {
		a[i] = make([]Poly, n)
		for j := 0; j < n; j++ {
			var m Mono
			m[i] = alpha[j]
			a[i][j] = Poly{m: 1}
		}
	}
	return det(a)
}

// divDiff divides p by x_i - x_j. It returns false if the division leaves a
// remainder.
func divDiff(p Poly, i, j int) (Poly, bool) {
	// Write p = sum_k c_k x_i^k and q = sum_k d_k x_i^k. From p = (x_i - x_j) q
	// we get d_{k-1} = c_k + x_j d_k, from the top degree down.
	top := 0
	for m := range p {
		top = max(top, m[i])
	}
	c := make([]Poly, top+1)
	for k := range c {
		c[k] = Poly{}
	}
	for m, a := range p {
		k := m[i]
		m[i] = 0
		c[k].add(m, a)
	}
	var xj Mono
	xj[j] = 1
	d := make([]Poly, top+1)
	d[top] = Poly{}
	for k := top; k >= 1; k-- {
		d[k-1] = c[k].Add(d[k].Mul(Poly{xj: 1}), 1)
	}
	if !c[0].Add(d[0].Mul(Poly{xj: 1}), 1).Equal(Poly{}) {
		return nil, false
	}
	q := Poly{}
	for k, dk := range d {
		for m, a := range dk {
			m[i] += k
			q.add(m, a)
		}
	}
	return q, true
}

// ByQuotient returns a_{λ+δ}/a_δ in the variables x_1, ..., x_n, where
// δ = (n-1, ..., 1, 0). It divides by the factors x_i - x_j of a_δ one at a
// time, and it panics if a division is not exact.
func ByQuotient(lam Partition, n int) Poly {
	if lam.Len() > n {
		return Poly{}
	}
	alpha := make([]int, n)
	for i := 1; i <= n; i++ {
		alpha[i-1] = lam.Part(i) + n - i
	}
	p := Alternant(alpha, n)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			var ok bool
			if p, ok = divDiff(p, i, j); !ok {
				panic("schur: a_{λ+δ} is not divisible by x_i - x_j")
			}
		}
	}
	return p
}

// HorizontalStrips returns the partitions λ with at most n parts for which
// λ/μ is a horizontal strip of k cells, as in Pieri's rule for h_k.
func HorizontalStrips(mu Partition, k, n int) []Partition {
	var out []Partition
	lam := make(Partition, n)
	var rec func(i, left int)
	rec = func(i, left int) {
		if i > n {
			if left == 0 {
				out = append(out, trim(lam))
			}
			return
		}
		hi := mu.Part(i) + left // row 1 has no bound from above
		if i > 1 {
			hi = min(hi, mu.Part(i-1))
		}
		for v := hi; v >= mu.Part(i); v-- {
			lam[i-1] = v
			rec(i+1, left-(v-mu.Part(i)))
		}
	}
	rec(1, k)
	return out
}

// VerticalStrips returns the partitions λ with at most n parts for which
// λ/μ is a vertical strip of k cells, as in Pieri's rule for e_k.
func VerticalStrips(mu Partition, k, n int) []Partition {
	var out []Partition
	for set := 0; set < 1<<n; set++ {
		lam := make(Partition, n)
		cnt := 0
		for i := 1; i <= n; i++ {
			lam[i-1] = mu.Part(i)
			if set&(1<<(i-1)) != 0 {
				lam[i-1]++
				cnt++
			}
		}
		ok := cnt == k
		for i := 1; i < n && ok; i++ {
			ok = lam[i-1] >= lam[i]
		}
		if ok {
			out = append(out, trim(lam))
		}
	}
	return out
}

func trim(l Partition) Partition {
	r := append(Partition(nil), l...)
	for len(r) > 0 && r[len(r)-1] == 0 {
		r = r[:len(r)-1]
	}
	return r
}
