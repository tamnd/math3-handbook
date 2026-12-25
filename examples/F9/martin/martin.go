// Package martin belongs to Chapter 9 of F9. It has a bookkeeping function on pairs of natural
// numbers, and an almost disjoint family from the branches of the binary tree.
package martin

import "math"

// region task

// Task returns the task (beta, gamma) that is treated at turn t. The number t is at least 0.
func Task(t int) (beta, gamma int) {
	m := root(t)
	j := t - m*m
	if j <= m {
		return j, m
	}
	return m, 2*m - j
}

// Turn returns the turn at which the task (beta, gamma) is treated.
func Turn(beta, gamma int) int {
	if m := gamma; beta <= m {
		return m*m + beta
	}
	m := beta
	return m*m + 2*m - gamma
}

// endregion task

// root returns the largest m with m*m <= t.
func root(t int) int {
	m := int(math.Sqrt(float64(t)))
	for m*m > t {
		m--
	}
	for (m+1)*(m+1) <= t {
		m++
	}
	return m
}

// LongestWait returns the longest time between the step beta at which a task (beta, gamma) appears
// and its turn, for all tasks with both numbers less than n. It also returns a task that waits so
// long. The number n is at least 1.
func LongestWait(n int) (wait, beta, gamma int) {
	wait = -1
	for b := 0; b < n; b++ {
		for c := 0; c < n; c++ {
			if w := Turn(b, c) - b; w > wait {
				wait, beta, gamma = w, b, c
			}
		}
	}
	return wait, beta, gamma
}

// region branch

// Branch returns the numbers of the nodes on the branch of the binary tree that the sequence x of
// zeros and ones makes. The root has the number 0, and the node a has the successors 2a+1 and 2a+2.
func Branch(x []int) []int {
	nodes := []int{0}
	a := 0
	for _, bit := range x {
		a = 2*a + 1 + bit
		nodes = append(nodes, a)
	}
	return nodes
}

// endregion branch

// Common returns the number of the elements that two increasing lists have in common.
func Common(a, b []int) int {
	n := 0
	for i, j := 0, 0; i < len(a) && j < len(b); {
		switch {
		case a[i] < b[j]:
			i++
		case a[i] > b[j]:
			j++
		default:
			n, i, j = n+1, i+1, j+1
		}
	}
	return n
}

// Meetings goes through all pairs of different branches that sequences of length d make. The entry
// k of the answer is the number of pairs that have exactly k nodes in common.
func Meetings(d int) []int {
	var all [][]int
	for s := 0; s < 1<<d; s++ {
		x := make([]int, d)
		for i := range x {
			x[i] = s >> (d - 1 - i) & 1
		}
		all = append(all, Branch(x))
	}
	count := make([]int, d+1)
	for i, a := range all {
		for _, b := range all[i+1:] {
			count[Common(a, b)]++
		}
	}
	return count
}
