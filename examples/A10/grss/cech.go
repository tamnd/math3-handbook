// Package grss computes the examples of Chapter 10 of A10 Homological
// Algebra: the Čech complex of a cover, and the second page of the
// Lyndon-Hochschild-Serre spectral sequence for coprime orders.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package grss

import (
	"math/bits"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
)

// Nerve returns the Čech complex with values in the constant sheaf Z of a
// cover by the sets U_0, ..., U_{n-1}, where n is at most 30. Each entry of
// facets is a set of indices with a nonempty intersection, as a bit mask,
// and every nonempty intersection comes from a subset of a facet. All
// nonempty intersections must be connected.
//
// region nerve
func Nerve(n int, facets []uint) chcx.Complex {
	basis := make([][]uint, n) // basis[p]: the sets of p+1 indices
	number := map[uint]int{}
	for s := uint(1); s < 1<<n; s++ {
		for _, f := range facets {
			if s&^f == 0 {
				p := bits.OnesCount(s) - 1
				number[s] = len(basis[p])
				basis[p] = append(basis[p], s)
				break
			}
		}
	}
	c := chcx.Complex{Dims: []int{len(basis[0])}}
	for p := 1; p < n && len(basis[p]) > 0; p++ {
		d := chcx.Zero(len(basis[p]), len(basis[p-1]))
		for row, s := range basis[p] {
			sign := int64(1)
			for rest := s; rest != 0; rest &= rest - 1 {
				i := rest & -rest // the next index of s
				d[row][number[s&^i]] = sign
				sign = -sign
			}
		}
		c.Dims = append(c.Dims, len(basis[p]))
		c.Diff = append(c.Diff, d)
	}
	return c
}

// endregion
