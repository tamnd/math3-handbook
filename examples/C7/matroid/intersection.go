package matroid

import "slices"

// Round is one search of the algorithm.
type Round struct {
	Start   []int // the common independent set I at the start of the search
	Path    []int // the shortest path, or nothing in the last round
	Reached []int // in the last round: the elements that the search has reached
}

// Intersect returns a largest common independent set I of two matroids on the same elements, a set S with
// |I| = r1(S) + r2(E \ S), and the rounds.
func Intersect(m1, m2 Matroid) (I, S []int, rounds []Round) {
	return IntersectFrom(m1, m2, nil)
}

// IntersectFrom does the same from a given common independent set.
func IntersectFrom(m1, m2 Matroid, I []int) ([]int, []int, []Round) {
	var rounds []Round
	for {
		path, reached := search(m1, m2, I)
		rounds = append(rounds, Round{I, path, reached})
		if path == nil {
			return I, Without(m1.Size(), reached), rounds
		}
		for i, e := range path { // in, out, in, out, ..., in
			if i%2 == 0 {
				I = Exchange(I, -1, e)
			} else {
				I = Exchange(I, e, -1)
			}
		}
	}
}

// search looks for a shortest path from the elements x with I + x independent in m1 to those with I + x independent
// in m2. If there is none, it returns the elements that it has reached.
func search(m1, m2 Matroid, I []int) (path, reached []int) {
	n := m1.Size()
	from := make([]int, n) // the element before e on the path; -1 at the start, -2 if e is not reached
	var queue []int
	// region search
	for e := range n {
		from[e] = -2
		if !slices.Contains(I, e) && m1.Independent(Exchange(I, -1, e)) {
			from[e], queue = -1, append(queue, e)
		}
	}
	for k := 0; k < len(queue); k++ {
		e := queue[k]
		inside := slices.Contains(I, e)
		if !inside && m2.Independent(Exchange(I, -1, e)) {
			for v := e; v >= 0; v = from[v] {
				path = append([]int{v}, path...)
			}
			return path, nil
		}
		for f := range n {
			if from[f] != -2 || slices.Contains(I, f) == inside {
				continue
			}
			if inside && m1.Independent(Exchange(I, e, f)) || !inside && m2.Independent(Exchange(I, f, e)) {
				from[f], queue = e, append(queue, f)
			}
		}
	}
	// endregion search
	slices.Sort(queue)
	return nil, queue
}

// Greedy goes once through the elements in the given order and keeps the set independent in both matroids.
func Greedy(m1, m2 Matroid, order []int) (I []int) {
	for _, e := range order {
		if J := Exchange(I, -1, e); m1.Independent(J) && m2.Independent(J) {
			I = J
		}
	}
	return I
}

// Arc is an arc of the exchange graph.
type Arc struct{ From, To int }

// ExchangeGraph returns the arcs y -> x of the first matroid, the arcs x -> y of the second one, and the starts and the
// ends of the paths.
func ExchangeGraph(m1, m2 Matroid, I []int) (first, second []Arc, starts, ends []int) {
	rest := Without(m1.Size(), I)
	for _, y := range I {
		for _, x := range rest {
			if m1.Independent(Exchange(I, y, x)) {
				first = append(first, Arc{y, x})
			}
			if m2.Independent(Exchange(I, y, x)) {
				second = append(second, Arc{x, y})
			}
		}
	}
	for _, x := range rest {
		if m1.Independent(Exchange(I, -1, x)) {
			starts = append(starts, x)
		}
		if m2.Independent(Exchange(I, -1, x)) {
			ends = append(ends, x)
		}
	}
	return first, second, starts, ends
}
