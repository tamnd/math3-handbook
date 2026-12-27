// Package submodular has the algorithms of Chapter 9 of C7: functions on the subsets of a finite set that answer one
// question, corners of the base polytope, the Lovász extension, a smallest set with a certificate, and a greedy choice.
// The elements are 0, ..., N-1.
package submodular

import "github.com/tamnd/math3-handbook/examples/C7/flows"

// region function

// Function gives an integer for each set of the elements 0, ..., N-1. The set has the elements e with in[e] = true.
type Function struct {
	N     int
	Value func(in []bool) int
}

// endregion function

// Edge is an edge of a graph with a capacity.
type Edge = flows.Edge

// Counted returns the same function, and a counter for the questions that it answers.
func Counted(f Function) (Function, *int) {
	asked := new(int)
	return Function{f.N, func(in []bool) int {
		*asked++
		return f.Value(in)
	}}, asked
}

// Set returns the set of the given elements.
func Set(n int, elements ...int) []bool {
	in := make([]bool, n)
	for _, e := range elements {
		in[e] = true
	}
	return in
}

// Table returns all values of f. The set with the number k has the elements whose binary digit in k is 1.
func Table(f Function) []int {
	values := make([]int, 1<<f.N)
	for k := range values {
		values[k] = f.Value(subset(f.N, k))
	}
	return values
}

func subset(n, k int) []bool {
	in := make([]bool, n)
	for e := range in {
		in[e] = k>>e&1 == 1
	}
	return in
}

// FromTable is the function with the given values, in the order of Table.
func FromTable(values ...int) Function {
	n := 0
	for 1<<n < len(values) {
		n++
	}
	return Function{n, func(in []bool) int {
		k := 0
		for e, yes := range in {
			if yes {
				k |= 1 << e
			}
		}
		return values[k]
	}}
}

// IsSubmodular tests the inequality of the definition for all pairs of sets.
func IsSubmodular(f Function) bool {
	v := Table(f)
	for a := range v {
		for b := range v {
			if v[a]+v[b] < v[a&b]+v[a|b] {
				return false
			}
		}
	}
	return true
}

// ExtraFalls tests the local form: the extra value of a does not grow when one element b joins the set.
func ExtraFalls(f Function) bool {
	v := Table(f)
	for s := range v {
		for a := range f.N {
			for b := range a {
				A, B := s|1<<a, s|1<<b
				if A != s && B != s && v[A]-v[s] < v[A|B]-v[B] {
					return false
				}
			}
		}
	}
	return true
}

// Smallest finds by a complete search the smallest value of f, and all sets that have it.
func Smallest(f Function) (value int, sets [][]int) {
	v := Table(f)
	value = v[0]
	for _, x := range v {
		value = min(value, x)
	}
	for k, x := range v {
		if x == value {
			sets = append(sets, flows.Members(subset(f.N, k)))
		}
	}
	return value, sets
}
