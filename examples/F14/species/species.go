// Package species computes the finite examples of Chapter 8 of F14: species
// and their product, and coends of finite functors.
package species

import (
	"fmt"
	"strings"
)

// region product

// Species lists the structures of one kind on a list of labels.
type Species func(labels []int) []string

// Product is the Day convolution: a structure of f on a part of the labels
// and a structure of g on the rest.
func Product(f, g Species) Species {
	return func(labels []int) (out []string) {
		for mask := range 1 << len(labels) {
			part, rest := split(labels, mask)
			for _, x := range f(part) {
				for _, y := range g(rest) {
					out = append(out, x+" * "+y)
				}
			}
		}
		return out
	}
}

// endregion

// split returns the labels at the bits of mask, and the other labels.
func split(labels []int, mask int) (part, rest []int) {
	for i, l := range labels {
		if mask>>i&1 == 1 {
			part = append(part, l)
		} else {
			rest = append(rest, l)
		}
	}
	return part, rest
}

// Sets is the species E with one structure on each set.
func Sets(labels []int) []string { return []string{fmt.Sprint(labels)} }

// Point is the species X with one structure on the sets with one label.
func Point(labels []int) []string {
	if len(labels) != 1 {
		return nil
	}
	return []string{fmt.Sprint(labels[0])}
}

// Permutations lists the permutations of the labels, as rows of values.
func Permutations(labels []int) []string {
	return permutations(labels, func(int, int) bool { return true })
}

// Derangements lists the permutations with no fixed point.
func Derangements(labels []int) []string {
	return permutations(labels, func(a, b int) bool { return a != b })
}

// permutations lists the permutations p of the labels such that each pair
// (l, p(l)) is allowed.
func permutations(labels []int, allowed func(a, b int) bool) []string {
	var out []string
	used := make([]bool, len(labels))
	row := make([]string, 0, len(labels))
	var next func()
	next = func() {
		if len(row) == len(labels) {
			out = append(out, "("+strings.Join(row, " ")+")")
			return
		}
		for i, l := range labels {
			if used[i] || !allowed(labels[len(row)], l) {
				continue
			}
			used[i] = true
			row = append(row, fmt.Sprint(l))
			next()
			row = row[:len(row)-1]
			used[i] = false
		}
	}
	next()
	return out
}

// Forests is the species E(f): a partition of the labels and a structure of f
// on each block. The first label lies in the first block.
func Forests(f Species) Species {
	var forests Species
	forests = func(labels []int) (out []string) {
		if len(labels) == 0 {
			return []string{""}
		}
		for mask := range 1 << (len(labels) - 1) {
			part, rest := split(labels[1:], mask)
			for _, x := range f(append([]int{labels[0]}, part...)) {
				for _, y := range forests(rest) {
					out = append(out, "{"+x+"}"+y)
				}
			}
		}
		return out
	}
	return forests
}

// RootedTrees is the species T with T = X * E(T).
func RootedTrees(labels []int) []string {
	return Product(Point, Forests(RootedTrees))(labels)
}
