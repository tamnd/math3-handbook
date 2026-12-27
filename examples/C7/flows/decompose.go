package flows

import "slices"

// Part is a path from s to t, or a cycle if its first and last vertices are equal. It carries the flow Amount.
type Part struct {
	Vertices []int
	Amount   int
}

// Decompose writes a flow from s to t with a value of at least 0 as a sum of cycles and paths. It takes out the cycles
// first. Then each arc with flow lies on a path from s to t. Each part empties at least one arc.
func Decompose(d Network, flow []int, s, t int) []Part {
	left := slices.Clone(flow)
	var parts []Part
	take := func(arcs []int) {
		x := Infinite
		for _, i := range arcs {
			x = min(x, left[i])
		}
		walk := []int{d.Arcs[arcs[0]].From}
		for _, i := range arcs {
			left[i] -= x
			walk = append(walk, d.Arcs[i].To)
		}
		parts = append(parts, Part{walk, x})
	}
	for arcs := cycle(d, left); arcs != nil; arcs = cycle(d, left) {
		take(arcs)
	}
	for {
		v, arcs := s, []int{}
		for v != t {
			i := 0
			for i < len(d.Arcs) && (d.Arcs[i].From != v || left[i] == 0) {
				i++
			}
			if i == len(d.Arcs) {
				return parts // nothing leaves s any more
			}
			arcs = append(arcs, i)
			v = d.Arcs[i].To
		}
		take(arcs)
	}
}

// cycle returns the arcs of a cycle on which the flow is positive, or nil.
func cycle(d Network, flow []int) []int {
	state := make([]int, d.N) // 0: new, 1: on the path of the search, 2: finished
	var path []int
	var visit func(v int) []int
	visit = func(v int) []int {
		state[v] = 1
		for i, a := range d.Arcs {
			if a.From != v || flow[i] == 0 {
				continue
			}
			path = append(path, i)
			if state[a.To] == 1 {
				first := slices.IndexFunc(path, func(j int) bool { return d.Arcs[j].From == a.To })
				return path[first:]
			}
			if state[a.To] == 0 {
				if c := visit(a.To); c != nil {
					return c
				}
			}
			path = path[:len(path)-1]
		}
		state[v] = 2
		return nil
	}
	for v := range d.N {
		if state[v] == 0 {
			if c := visit(v); c != nil {
				return c
			}
		}
	}
	return nil
}
