// Package sorting holds the sorting and selection algorithms of D12,
// Chapter 2: heapsort, quicksort, counting sort, radix sort, bucket sort,
// the simultaneous minimum and maximum, randomized selection and the median
// of medians. Arrays are indexed from 0, and the functions that compare keys
// return the number of comparisons that they make.
package sorting

import "math/rand"

// SiftDown moves a[i] down the max-heap a[0:n] until it is at least as
// large as its children. The subtrees of the children of i must be heaps.
// It returns the number of key comparisons.
// region sift-down
func SiftDown(a []int, i, n int) int {
	c := 0
	for {
		l, r, big := 2*i+1, 2*i+2, i
		if l < n {
			c++
			if a[l] > a[big] {
				big = l
			}
		}
		if r < n {
			c++
			if a[r] > a[big] {
				big = r
			}
		}
		if big == i {
			return c
		}
		a[i], a[big] = a[big], a[i]
		i = big
	}
}

// endregion

// BuildHeap turns a into a max-heap, from the last parent back to the root.
// region heapsort
func BuildHeap(a []int) int {
	c := 0
	for i := len(a)/2 - 1; i >= 0; i-- {
		c += SiftDown(a, i, len(a))
	}
	return c
}

// Heapsort sorts a in place: it builds a heap, then moves the maximum
// to the end of the heap and shrinks the heap by one, n - 1 times.
func Heapsort(a []int) int {
	c := BuildHeap(a)
	for n := len(a) - 1; n > 0; n-- {
		a[0], a[n] = a[n], a[0]
		c += SiftDown(a, 0, n)
	}
	return c
}

// endregion

// Partition rearranges a[lo..hi] around the pivot x = a[hi] and returns the
// final place q of the pivot: then a[lo..q-1] <= x < a[q+1..hi].
// It makes hi - lo comparisons.
// region partition
func Partition(a []int, lo, hi int) (int, int) {
	x, i := a[hi], lo-1
	for j := lo; j < hi; j++ {
		// a[lo..i] <= x < a[i+1..j-1]
		if a[j] <= x {
			i++
			a[i], a[j] = a[j], a[i]
		}
	}
	a[i+1], a[hi] = a[hi], a[i+1]
	return i + 1, hi - lo
}

// endregion

// Quicksort sorts a in place with a pivot chosen uniformly at random.
// region quicksort
func Quicksort(a []int, rnd *rand.Rand) int {
	return quicksort(a, 0, len(a)-1, rnd)
}

func quicksort(a []int, lo, hi int, rnd *rand.Rand) int {
	if lo >= hi {
		return 0
	}
	k := lo + rnd.Intn(hi-lo+1)
	a[k], a[hi] = a[hi], a[k]
	q, c := Partition(a, lo, hi)
	return c + quicksort(a, lo, q-1, rnd) + quicksort(a, q+1, hi, rnd)
}

// endregion

// QuicksortLast is quicksort with the last element as the pivot. On a
// uniformly random permutation its mean cost is that of Quicksort.
func QuicksortLast(a []int) int {
	var rec func(lo, hi int) int
	rec = func(lo, hi int) int {
		if lo >= hi {
			return 0
		}
		q, c := Partition(a, lo, hi)
		return c + rec(lo, q-1) + rec(q+1, hi)
	}
	return rec(0, len(a)-1)
}

// Item is a record with an integer key and a value that the key sorts.
type Item struct {
	Key int
	Val string
}

// CountingSort returns the items of a sorted by key, for keys in 0..k-1.
// Items with equal keys keep their order, so the sort is stable.
// region counting-sort
func CountingSort(a []Item, k int) []Item {
	count := make([]int, k+1)
	for _, x := range a {
		count[x.Key+1]++
	}
	for v := 1; v <= k; v++ {
		count[v] += count[v-1] // count[v] = number of keys < v
	}
	out := make([]Item, len(a))
	for _, x := range a {
		out[count[x.Key]] = x
		count[x.Key]++
	}
	return out
}

// endregion

// RadixSort sorts numbers in 0..base^d - 1 by d stable counting passes,
// on the last digit first.
// region radix-sort
func RadixSort(a []int, base, d int) []int {
	out, p := append([]int(nil), a...), 1
	for pass := 0; pass < d; pass++ {
		count := make([]int, base+1)
		for _, x := range out {
			count[x/p%base+1]++
		}
		for v := 1; v <= base; v++ {
			count[v] += count[v-1]
		}
		next := make([]int, len(out))
		for _, x := range out {
			g := x / p % base
			next[count[g]] = x
			count[g]++
		}
		out, p = next, p*base
	}
	return out
}

// endregion

// BucketSort sorts numbers in [0, 1) with n buckets, each sorted by
// insertion sort, and returns the sizes of the buckets too.
// region bucket-sort
func BucketSort(a []float64) ([]float64, []int) {
	n := len(a)
	b := make([][]float64, n)
	for _, x := range a {
		i := int(x * float64(n))
		b[i] = append(b[i], x)
	}
	out := make([]float64, 0, n)
	sizes := make([]int, n)
	for i, bucket := range b {
		for j := 1; j < len(bucket); j++ {
			for k := j; k > 0 && bucket[k-1] > bucket[k]; k-- {
				bucket[k-1], bucket[k] = bucket[k], bucket[k-1]
			}
		}
		sizes[i] = len(bucket)
		out = append(out, bucket...)
	}
	return out, sizes
}

// endregion

// MinMax returns the least and the largest element of a nonempty a, with
// at most 3n/2 - 2 comparisons: it compares the elements in pairs, then the
// smaller one with the minimum and the larger one with the maximum.
// region min-max
func MinMax(a []int) (lo, hi, c int) {
	n, i := len(a), 0
	if n%2 == 1 {
		lo, hi, i = a[0], a[0], 1
	} else {
		c++
		lo, hi, i = min(a[0], a[1]), max(a[0], a[1]), 2
	}
	for ; i+1 < n; i += 2 {
		x, y := a[i], a[i+1]
		c += 3
		if x > y {
			x, y = y, x
		}
		lo, hi = min(lo, x), max(hi, y)
	}
	return lo, hi, c
}

// endregion

// RandomizedSelect returns the k-th smallest element of a (k = 1 is the
// minimum). It permutes a, and it makes O(n) comparisons in expectation.
// region randomized-select
func RandomizedSelect(a []int, k int, rnd *rand.Rand) (int, int) {
	lo, hi, c := 0, len(a)-1, 0
	for {
		if lo == hi {
			return a[lo], c
		}
		r := lo + rnd.Intn(hi-lo+1)
		a[r], a[hi] = a[hi], a[r]
		q, d := Partition(a, lo, hi)
		c += d
		switch rank := q - lo + 1; {
		case k == rank:
			return a[q], c
		case k < rank:
			hi = q - 1
		default:
			lo, k = q+1, k-rank
		}
	}
}

// endregion

// Select returns the k-th smallest element of a in O(n) comparisons in the
// worst case, with the median of the medians of groups of five as the pivot.
// region select
func Select(a []int, k int) (int, int) {
	n := len(a)
	if n <= 5 {
		b := append([]int(nil), a...)
		c := insertion(b)
		return b[k-1], c
	}
	var meds []int
	c := 0
	for i := 0; i < n; i += 5 {
		g := append([]int(nil), a[i:min(i+5, n)]...)
		c += insertion(g)
		meds = append(meds, g[(len(g)-1)/2])
	}
	x, d := Select(meds, (len(meds)+1)/2)
	c += d
	var less, more []int
	eq := 0
	for _, y := range a {
		c++
		switch {
		case y < x:
			less = append(less, y)
		case y > x:
			more = append(more, y)
		default:
			eq++
		}
	}
	switch {
	case k <= len(less):
		v, d := Select(less, k)
		return v, c + d
	case k <= len(less)+eq:
		return x, c
	default:
		v, d := Select(more, k-len(less)-eq)
		return v, c + d
	}
}

// endregion

// insertion sorts a short slice by insertion sort and counts comparisons.
func insertion(a []int) int {
	c := 0
	for j := 1; j < len(a); j++ {
		for k := j; k > 0; k-- {
			c++
			if a[k-1] <= a[k] {
				break
			}
			a[k-1], a[k] = a[k], a[k-1]
		}
	}
	return c
}

// Inversions counts the pairs i < j with a[i] > a[j], by brute force.
func Inversions(a []int) int {
	c := 0
	for i := range a {
		for j := i + 1; j < len(a); j++ {
			if a[i] > a[j] {
				c++
			}
		}
	}
	return c
}
