// Package greedy holds the greedy algorithms of D12, Chapter 7: interval scheduling and partitioning,
// earliest deadline first, Smith's rule, Huffman codes, Borůvka's algorithm, the greedy algorithm of a
// matroid, and greedy change.
package greedy

import (
	"container/heap"
	"slices"
)

// Interval is the half-open interval [S, F) of a request.
type Interval struct{ S, F int }

// Schedule returns the indices of a largest set of pairwise disjoint intervals,
// found by the earliest finish time.
func Schedule(iv []Interval) []int {
	idx := make([]int, len(iv))
	for i := range idx {
		idx[i] = i
	}
	slices.SortStableFunc(idx, func(a, b int) int { return iv[a].F - iv[b].F })
	// region schedule
	var chosen []int
	last := -1 << 62        // the finish time of the last chosen interval
	for _, i := range idx { // the intervals by increasing finish time
		if iv[i].S >= last { // compatible with all chosen intervals
			chosen = append(chosen, i)
			last = iv[i].F
		}
	}
	// endregion schedule
	return chosen
}

// Depth returns the largest number of intervals that contain one point.
func Depth(iv []Interval) int {
	best := 0
	for _, a := range iv {
		k := 0
		for _, b := range iv {
			if b.S <= a.S && a.S < b.F {
				k++
			}
		}
		best = max(best, k)
	}
	return best
}

// room is a room of the partition, with the finish time of its last interval.
type room struct{ free, id int }

type rooms []room

func (h rooms) Len() int           { return len(h) }
func (h rooms) Less(i, j int) bool { return h[i].free < h[j].free }
func (h rooms) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *rooms) Push(x any)        { *h = append(*h, x.(room)) }
func (h *rooms) Pop() any {
	old := *h
	r := old[len(old)-1]
	*h = old[:len(old)-1]
	return r
}

// Partition gives each interval a room so that the intervals of one room are disjoint.
// It returns the room of each interval and the number of rooms, which equals Depth(iv).
func Partition(iv []Interval) ([]int, int) {
	idx := make([]int, len(iv))
	for i := range idx {
		idx[i] = i
	}
	slices.SortStableFunc(idx, func(a, b int) int { return iv[a].S - iv[b].S })
	// region partition
	assign := make([]int, len(iv))
	h := &rooms{}
	for _, i := range idx { // the intervals by increasing start time
		if h.Len() > 0 && (*h)[0].free <= iv[i].S { // the room that frees first is free
			r := heap.Pop(h).(room)
			assign[i] = r.id
			heap.Push(h, room{iv[i].F, r.id})
		} else { // open a new room
			assign[i] = h.Len()
			heap.Push(h, room{iv[i].F, h.Len()})
		}
	}
	// endregion partition
	return assign, h.Len()
}
