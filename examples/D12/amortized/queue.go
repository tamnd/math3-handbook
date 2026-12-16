package amortized

// Queue is a first-in first-out queue made of two stacks.
// Steps counts the pushes and the pops on the two stacks.
type Queue struct {
	in, out []int
	Steps   int
}

// Len returns the number of items in the queue.
func (q *Queue) Len() int { return len(q.in) + len(q.out) }

// Enqueue adds x at the back of the queue.
func (q *Queue) Enqueue(x int) {
	q.in = append(q.in, x)
	q.Steps++
}

// Dequeue removes the item at the front of the queue. It returns false if the queue is empty.
func (q *Queue) Dequeue() (int, bool) {
	// region dequeue
	if len(q.out) == 0 { // move the in-stack onto the out-stack
		for len(q.in) > 0 {
			x := q.in[len(q.in)-1]
			q.in = q.in[:len(q.in)-1]
			q.out = append(q.out, x)
			q.Steps += 2 // one pop and one push
		}
	}
	if len(q.out) == 0 {
		return 0, false
	}
	x := q.out[len(q.out)-1]
	q.out = q.out[:len(q.out)-1]
	q.Steps++
	// endregion dequeue
	return x, true
}
