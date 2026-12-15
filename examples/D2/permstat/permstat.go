// Package permstat holds the programs of Chapter 3 of D2: the statistics inv,
// des, maj, exc and the number of cycles of a permutation, their
// distributions as polynomials, the Lehmer code, the bijection of Foata that
// takes maj to inv, the fundamental transformation from cycles to words, the
// Eulerian numbers, patterns and the stack sort.
//
// A permutation of [n] is the slice w = w_1 ... w_n of its values in one-line
// notation, stored as w[0], ..., w[n-1], with the values 1, ..., n.
package permstat

import (
	"github.com/tamnd/math3-handbook/examples/D1/permutations"
	"github.com/tamnd/math3-handbook/examples/D2/poly"
)

// Inv returns the number of inversions of w, the pairs of positions i < j
// with w_i > w_j.
func Inv(w []int) int {
	k := 0
	for i := range w {
		for j := i + 1; j < len(w); j++ {
			if w[i] > w[j] {
				k++
			}
		}
	}
	return k
}

// DesSet returns the descent set of w, the positions i in [n-1] with
// w_i > w_{i+1}, counted from 1.
func DesSet(w []int) []int {
	var d []int
	for i := 0; i+1 < len(w); i++ {
		if w[i] > w[i+1] {
			d = append(d, i+1)
		}
	}
	return d
}

// Des returns the number of descents of w.
func Des(w []int) int { return len(DesSet(w)) }

// Maj returns the major index of w, the sum of its descent positions.
func Maj(w []int) int {
	s := 0
	for _, i := range DesSet(w) {
		s += i
	}
	return s
}

// Exc returns the number of excedances of w, the i with w_i > i.
func Exc(w []int) int {
	k := 0
	for i, x := range w {
		if x > i+1 {
			k++
		}
	}
	return k
}

// Deficiencies returns the number of i with w_i < i.
func Deficiencies(w []int) int {
	k := 0
	for i, x := range w {
		if x < i+1 {
			k++
		}
	}
	return k
}

// Cycles returns the number of cycles of w.
func Cycles(w []int) int {
	seen := make([]bool, len(w)+1)
	k := 0
	for i := 1; i <= len(w); i++ {
		if !seen[i] {
			k++
			for j := i; !seen[j]; j = w[j-1] {
				seen[j] = true
			}
		}
	}
	return k
}

// Records returns the number of left-to-right maxima of w, the entries
// larger than all entries before them.
func Records(w []int) int {
	k, m := 0, 0
	for _, x := range w {
		if x > m {
			k, m = k+1, x
		}
	}
	return k
}

// Inverse returns the inverse permutation of w.
func Inverse(w []int) []int {
	v := make([]int, len(w))
	for i, x := range w {
		v[x-1] = i + 1
	}
	return v
}

// ForEach calls f on each permutation of [n] in lexicographic order. The
// slice passed to f is reused, so f must copy it to keep it.
func ForEach(n int, f func(w []int)) {
	w := make([]int, n)
	for i := range w {
		w[i] = i + 1
	}
	for {
		f(w)
		if !permutations.NextPermutation(w) {
			return
		}
	}
}

// Distribution returns the generating polynomial of the statistic st over
// the permutations of [n], the sum of q^st(w).
func Distribution(n int, st func([]int) int) poly.Poly {
	var count []int64
	ForEach(n, func(w []int) {
		k := st(w)
		for len(count) <= k {
			count = append(count, 0)
		}
		count[k]++
	})
	return poly.New(count...)
}

// QInt returns 1 + q + ... + q^(k-1).
func QInt(k int) poly.Poly {
	c := make([]int64, k)
	for i := range c {
		c[i] = 1
	}
	return poly.New(c...)
}

// InvProduct returns the product (1)(1 + q) ... (1 + q + ... + q^(n-1)) of
// thm:pst-inversion-gf.
func InvProduct(n int) poly.Poly {
	p := poly.New(1)
	for k := 1; k <= n; k++ {
		p = poly.Mul(p, QInt(k))
	}
	return p
}

// LehmerCode returns the Lehmer code c_1 ... c_n of w, where c_i is the
// number of j > i with w_j < w_i. So 0 <= c_i <= n - i.
func LehmerCode(w []int) []int {
	c := make([]int, len(w))
	for i := range w {
		for j := i + 1; j < len(w); j++ {
			if w[j] < w[i] {
				c[i]++
			}
		}
	}
	return c
}

// FromLehmer returns the permutation with the Lehmer code c (alg:pst-lehmer).
func FromLehmer(c []int) []int {
	n := len(c)
	// region lehmer
	free := make([]int, n) // the values not used yet, in increasing order
	for i := range free {
		free[i] = i + 1
	}
	w := make([]int, n)
	for i, ci := range c {
		w[i] = free[ci] // the value with ci smaller free values
		free = append(free[:ci], free[ci+1:]...)
	}
	// endregion
	return w
}

// BubbleSort sorts a copy of w by exchanges of neighbours that are out of
// order and returns the number of exchanges.
func BubbleSort(w []int) int {
	a := append([]int(nil), w...)
	swaps := 0
	// region bubble
	for pass := len(a) - 1; pass > 0; pass-- {
		for i := 0; i < pass; i++ {
			if a[i] > a[i+1] { // an inversion of neighbours
				a[i], a[i+1] = a[i+1], a[i]
				swaps++
			}
		}
	}
	// endregion
	return swaps
}
