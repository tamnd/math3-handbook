// Package spheres computes the numbers of Chapter 10 of G9 Differential
// Topology: invariants of homotopy spheres of dimension 7 that bound a known
// manifold, and the orders of the groups of boundaries of parallelizable
// manifolds.
package spheres

import "sort"

// region numbers

// Bounding holds the two numbers of a compact oriented 8-manifold W whose
// boundary is a homotopy sphere: the square of the first Pontryagin class
// and the signature.
type Bounding struct {
	P1Square, Signature int64
}

// Bundle returns the numbers of the disc bundle with the boundary M(h, 1-h).
func Bundle(h int64) Bounding {
	k := 2*h - 1
	return Bounding{P1Square: 4 * k * k, Signature: 1}
}

// Mod7 returns Milnor's invariant 2 p - s modulo 7.
func (w Bounding) Mod7() int64 {
	return mod(2*w.P1Square-w.Signature, 7)
}

// Mod28 returns (p - 4 s)/32 modulo 28, which is 28 times the number of Eells
// and Kuiper. It returns false if 32 does not divide p - 4 s.
func (w Bounding) Mod28() (int64, bool) {
	d := w.P1Square - 4*w.Signature
	return mod(d/32, 28), d%32 == 0
}

func mod(a, n int64) int64 { return (a%n + n) % n }

// endregion

// region classes

// Values returns the set of all Mod28 values of the bundles with |h| <= top
// in increasing order, and how often each value occurs.
func Values(top int64) ([]int64, map[int64]int) {
	count := map[int64]int{}
	for h := -top; h <= top; h++ {
		m, _ := Bundle(h).Mod28()
		count[m]++
	}
	var list []int64
	for m := range count {
		list = append(list, m)
	}
	sort.Slice(list, func(i, j int) bool { return list[i] < list[j] })
	return list, count
}

// WithoutOrientation returns one number for each pair m, -m modulo 28 that
// meets the list: the smaller one of the two.
func WithoutOrientation(list []int64) []int64 {
	seen := map[int64]bool{}
	var out []int64
	for _, m := range list {
		if r := min(m, mod(-m, 28)); !seen[r] {
			seen[r] = true
			out = append(out, r)
		}
	}
	sort.Slice(out, func(i, j int) bool { return out[i] < out[j] })
	return out
}

// endregion
