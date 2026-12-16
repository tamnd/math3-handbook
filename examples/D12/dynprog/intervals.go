package dynprog

import (
	"slices"
	"sort"
)

// Job is an interval [S, F) with a value V > 0.
type Job struct{ S, F, V int }

// WeightedIntervals returns the largest total value of a set of pairwise disjoint jobs,
// and the indices of one such set.
func WeightedIntervals(jobs []Job) (int, []int) {
	n := len(jobs)
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	slices.SortStableFunc(idx, func(a, b int) int { return jobs[a].F - jobs[b].F })
	// p[j] is the number of jobs, in the sorted order, that finish by the start of job j
	p := make([]int, n+1)
	for j := 1; j <= n; j++ {
		s := jobs[idx[j-1]].S
		p[j] = sort.Search(j-1, func(i int) bool { return jobs[idx[i]].F > s })
	}
	// region weighted-intervals
	opt := make([]int, n+1) // opt[j] is the best value of the first j jobs
	for j := 1; j <= n; j++ {
		opt[j] = max(opt[j-1], jobs[idx[j-1]].V+opt[p[j]])
	}
	var chosen []int
	for j := n; j > 0; { // walk back through the table
		if jobs[idx[j-1]].V+opt[p[j]] >= opt[j-1] { // job j is in an optimal set
			chosen = append(chosen, idx[j-1])
			j = p[j]
		} else {
			j--
		}
	}
	// endregion weighted-intervals
	slices.Reverse(chosen)
	return opt[n], chosen
}
