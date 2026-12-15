// Package sylow computes with the Sylow theorems of Chapter 5 of A3: the
// numbers of Sylow subgroups that the third theorem allows, the orders
// that these numbers leave open for a simple group, the Sylow subgroups
// of a small group given by its Cayley table, and the order of GL_n(F_p).
package sylow

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/A3/subgroups"
)

// Split writes n = p^k m with p not dividing m, and returns k and m.
func Split(n, p int) (k, m int) {
	m = n
	for m%p == 0 {
		m /= p
		k++
	}
	return k, m
}

// Primes returns the primes that divide n > 1, in increasing order.
func Primes(n int) []int {
	var ps []int
	for d := 2; d*d <= n; d++ {
		if n%d == 0 {
			ps = append(ps, d)
			for n%d == 0 {
				n /= d
			}
		}
	}
	if n > 1 {
		ps = append(ps, n)
	}
	return ps
}

// Admissible returns the numbers of Sylow p-subgroups that the third
// Sylow theorem allows in a group of order n (alg:syl-admissible): the
// divisors d of m, where n = p^k m, with d = 1 mod p.
func Admissible(n, p int) []int {
	// region admissible
	_, m := Split(n, p)
	var ds []int
	for d := 1; d <= m; d++ {
		if m%d == 0 && d%p == 1%p {
			ds = append(ds, d)
		}
	}
	return ds
	// endregion
}

// Open returns the orders n with 2 <= n <= bound that the third Sylow
// theorem leaves open for a simple group (alg:syl-sieve). A prime power
// order is left out, since a p-group has a nontrivial center. Another
// order is left out when some prime p has only n_p = 1 allowed, since then
// the Sylow p-subgroup is normal and is neither {e} nor the whole group.
func Open(bound int) []int {
	var open []int
	// region sieve
	for n := 2; n <= bound; n++ {
		ps := Primes(n)
		if len(ps) == 1 {
			continue // a prime power
		}
		left := true
		for _, p := range ps {
			if len(Admissible(n, p)) == 1 {
				left = false // n_p = 1 is forced
				break
			}
		}
		if left {
			open = append(open, n)
		}
	}
	// endregion
	return open
}

// Subgroups returns the Sylow p-subgroups of the group with Cayley table
// t, as sorted lists of elements in the form of package subgroups: the
// subgroups whose order is the largest power p^k of p that divides the
// order of the group. It searches like subgroups.All, but it keeps only
// the p-subgroups, which it reaches from {e} by adding one element at a
// time whose order is a power of p.
func Subgroups(t [][]int, p int) [][]int {
	k, _ := Split(len(t), p)
	pk := 1
	for range k {
		pk *= p
	}
	isPGroup := func(n int) bool { _, m := Split(n, p); return m == 1 }
	seen := map[string]bool{"0": true}
	found := [][]int{{0}}
	var syl [][]int
	for next := 0; next < len(found); next++ {
		h := found[next]
		if len(h) == pk {
			syl = append(syl, h)
			continue
		}
		for g := range t {
			if !isPGroup(order(t, g)) {
				continue
			}
			bigger := subgroups.Generated(t, append(slices.Clone(h), g))
			key := subgroups.Key(bigger)
			if isPGroup(len(bigger)) && !seen[key] {
				seen[key] = true
				found = append(found, bigger)
			}
		}
	}
	return syl
}

// order returns the order of the element g in the group with table t.
func order(t [][]int, g int) int {
	n, x := 1, g
	for x != 0 {
		x = t[x][g]
		n++
	}
	return n
}

// GLOrder returns the order of GL_n(F_p), the product of p^n - p^i for
// 0 <= i < n (prop:syl-gl-order). The i-th column of an invertible matrix
// is any vector outside the span of the first i columns.
func GLOrder(n, p int) int {
	pn := 1
	for range n {
		pn *= p
	}
	order, pi := 1, 1
	for range n {
		order *= pn - pi
		pi *= p
	}
	return order
}
