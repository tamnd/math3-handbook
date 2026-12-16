package greedy

import "slices"

// Job has the processing time P, the deadline D and the weight W.
type Job struct{ P, D, W int }

// EDF returns the order of earliest deadline first.
func EDF(jobs []Job) []int {
	// region edf
	order := make([]int, len(jobs))
	for i := range order {
		order[i] = i
	}
	slices.SortStableFunc(order, func(a, b int) int { return jobs[a].D - jobs[b].D })
	// endregion edf
	return order
}

// MaxLateness returns the largest lateness max(0, finish - deadline) when the jobs run
// in the given order without idle time from time 0.
func MaxLateness(jobs []Job, order []int) int {
	t, worst := 0, 0
	for _, j := range order {
		t += jobs[j].P
		worst = max(worst, t-jobs[j].D)
	}
	return worst
}

// SmithOrder returns the jobs by increasing ratio P/W, which is Smith's rule.
func SmithOrder(jobs []Job) []int {
	order := make([]int, len(jobs))
	for i := range order {
		order[i] = i
	}
	slices.SortStableFunc(order, func(a, b int) int { // P_a/W_a < P_b/W_b without division
		return jobs[a].P*jobs[b].W - jobs[b].P*jobs[a].W
	})
	return order
}

// WeightedCompletion returns the sum of W times the completion time over all jobs.
func WeightedCompletion(jobs []Job, order []int) int {
	t, sum := 0, 0
	for _, j := range order {
		t += jobs[j].P
		sum += jobs[j].W * t
	}
	return sum
}
