// Package cayley computes balls and word lengths in the Cayley graphs of G17, Chapter 1: Z^2, the free group F_2, the
// integer Heisenberg group, the lamplighter group and the group BS(1, 2) (Section 1.9).
package cayley

// region ball

// Ball returns the length of each element of length at most n. The elements
// are normal forms, so equal elements are equal values. The list gens holds
// the generators and their inverses.
func Ball[E comparable](one E, gens []E, mul func(g, s E) E, n int) map[E]int {
	length := map[E]int{one: 0}
	sphere := []E{one}
	for k := 1; k <= n; k++ {
		var next []E
		for _, g := range sphere {
			for _, s := range gens {
				h := mul(g, s)
				if _, seen := length[h]; !seen {
					length[h] = k
					next = append(next, h)
				}
			}
		}
		sphere = next
	}
	return length
}

// endregion

// Counts returns the numbers of elements of length 0, 1, ..., n and the numbers b(0), ..., b(n).
func Counts[E comparable](length map[E]int, n int) (spheres, balls []int) {
	spheres, balls = make([]int, n+1), make([]int, n+1)
	for _, k := range length {
		spheres[k]++
	}
	sum := 0
	for k, s := range spheres {
		sum += s
		balls[k] = sum
	}
	return spheres, balls
}
