// Package dict contains the data structures of D12, Chapter 4: a binary heap with
// decrease-key, Dijkstra's algorithm on it, search trees and hash tables.
package dict

// Heap is a binary min-heap of the items 0, ..., n-1, each with an integer key.
// It keeps the position of each item, so that it can lower the key of an item.
// Comparisons counts the comparisons of keys.
type Heap struct {
	h           []int // the items in heap order
	pos         []int // pos[v] is the index of item v in h, or -1
	key         []int
	Comparisons int
}

// NewHeap returns an empty heap for the items 0, ..., n-1.
func NewHeap(n int) *Heap {
	q := &Heap{pos: make([]int, n), key: make([]int, n)}
	for v := range q.pos {
		q.pos[v] = -1
	}
	return q
}

// Len returns the number of items in the heap.
func (q *Heap) Len() int { return len(q.h) }

// Contains reports whether item v is in the heap.
func (q *Heap) Contains(v int) bool { return q.pos[v] >= 0 }

// Key returns the key of item v.
func (q *Heap) Key(v int) int { return q.key[v] }

// Insert adds item v, which must not be in the heap, with the key k.
func (q *Heap) Insert(v, k int) {
	q.h = append(q.h, v)
	q.pos[v] = len(q.h) - 1
	q.DecreaseKey(v, k)
}

// DecreaseKey sets the key of item v to k, which must not be larger than its key,
// and moves v up to its place.
// region decrease-key
func (q *Heap) DecreaseKey(v, k int) {
	q.key[v] = k
	i := q.pos[v]
	for i > 0 {
		p := (i - 1) / 2
		q.Comparisons++
		if q.key[q.h[p]] <= k {
			break
		}
		q.h[i] = q.h[p] // move the parent down
		q.pos[q.h[i]] = i
		i = p
	}
	q.h[i] = v
	q.pos[v] = i
}

// endregion decrease-key

// ExtractMin removes an item with the smallest key and returns it with its key.
// It returns ok = false if the heap is empty.
func (q *Heap) ExtractMin() (v, k int, ok bool) {
	if len(q.h) == 0 {
		return 0, 0, false
	}
	v = q.h[0]
	last := q.h[len(q.h)-1]
	q.h = q.h[:len(q.h)-1]
	q.pos[v] = -1
	if len(q.h) > 0 {
		q.siftDown(last)
	}
	return v, q.key[v], true
}

// siftDown puts item x at the root and moves it down to its place.
func (q *Heap) siftDown(x int) {
	i, n := 0, len(q.h)
	for {
		c := 2*i + 1
		if c >= n {
			break
		}
		if c+1 < n {
			q.Comparisons++
			if q.key[q.h[c+1]] < q.key[q.h[c]] {
				c++
			}
		}
		q.Comparisons++
		if q.key[x] <= q.key[q.h[c]] {
			break
		}
		q.h[i] = q.h[c]
		q.pos[q.h[i]] = i
		i = c
	}
	q.h[i] = x
	q.pos[x] = i
}
