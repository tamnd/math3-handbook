package onan

import (
	"github.com/tamnd/math3-handbook/examples/A15/fitting"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func power(m, k int) int {
	n := 1
	for range k {
		n *= m
	}
	return n
}

// digits writes the point x of Y^k as (y_1, ..., y_k), where Y has m points.
func digits(x, m, k int) []int {
	y := make([]int, k)
	for i := k - 1; i >= 0; i-- {
		y[i] = x % m
		x /= m
	}
	return y
}

func number(y []int, m int) (x int) {
	for _, d := range y {
		x = x*m + d
	}
	return x
}

// region product

// InProduct returns the action of (h_1, ..., h_k)s on Y^k. The new entry in
// the place i is h_i applied to the old entry in the place s^{-1}(i).
func InProduct(h []perm.Perm, s perm.Perm) perm.Perm {
	m, k := len(h[0]), len(h)
	p := make(perm.Perm, power(m, k))
	for x := range p {
		y, z := digits(x, m, k), make([]int, k)
		for j := range y {
			z[s[j]] = h[s[j]][y[j]]
		}
		p[x] = number(z, m)
	}
	return p
}

// endregion

// Wreath returns generators of the wreath product of the groups with the
// generators h, on m points, and top, on k points, in product action.
func Wreath(h, top []perm.Perm) (gens []perm.Perm) {
	m, k := len(h[0]), len(top[0])
	for i := range k {
		for _, a := range h {
			gens = append(gens, InProduct(oneAt(a, i, m, k), perm.Identity(k)))
		}
	}
	for _, s := range top {
		gens = append(gens, InProduct(oneAt(perm.Identity(m), 0, m, k), s))
	}
	return gens
}

// oneAt returns the element of H^k with a in the place i and 1 elsewhere.
func oneAt(a perm.Perm, i, m, k int) []perm.Perm {
	h := make([]perm.Perm, k)
	for j := range h {
		h[j] = perm.Identity(m)
	}
	h[i] = a
	return h
}

// Conjugation returns the automorphism x -> gxg^{-1} of the group t, as a
// permutation of the places of the elements. Here g normalizes t.
func Conjugation(t *fitting.Group, g perm.Perm) perm.Perm {
	p := make(perm.Perm, len(t.Elems))
	for i, x := range t.Elems {
		p[i] = t.Index(perm.Mul(perm.Mul(g, x), g.Inv()))
	}
	return p
}

// region diagonal

// InDiagonal returns the action of (a_1, ..., a_k)s on the cosets of the
// diagonal D of T^k. The automorphisms a_i differ by inner automorphisms.
// The coset of (t_1, ..., t_k) contains just one element with the last entry
// 1, and its number comes from the other k-1 entries.
func InDiagonal(t *fitting.Group, a []perm.Perm, s perm.Perm) perm.Perm {
	m, k := len(t.Elems), len(a)
	p := make(perm.Perm, power(m, k-1))
	for x := range p {
		y, z := append(digits(x, m, k-1), 0), make([]int, k) // 0 is the element 1
		for j := range y {
			z[s[j]] = a[s[j]][y[j]]
		}
		last := t.Inv(z[k-1])
		for i := range z {
			z[i] = t.Mul(z[i], last)
		}
		p[x] = number(z[:k-1], m)
	}
	return p
}

// endregion

// DiagonalSocle returns generators of T^k in its action on the cosets of the
// diagonal. The factor in the place i acts by left translations of t_i.
func DiagonalSocle(t *fitting.Group, k int) (gens []perm.Perm) {
	m := len(t.Elems)
	for i := range k {
		for _, u := range t.Gens {
			p := make(perm.Perm, power(m, k-1))
			for x := range p {
				z := append(digits(x, m, k-1), 0)
				z[i] = t.Mul(u, z[i])
				last := t.Inv(z[k-1])
				for j := range z {
					z[j] = t.Mul(z[j], last)
				}
				p[x] = number(z[:k-1], m)
			}
			gens = append(gens, p)
		}
	}
	return gens
}

// Repeat returns the element (a, ..., a) of a power.
func Repeat(a perm.Perm, k int) []perm.Perm {
	all := make([]perm.Perm, k)
	for i := range all {
		all[i] = a
	}
	return all
}
