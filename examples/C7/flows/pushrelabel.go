package flows

// Event is one step of the algorithm of push and relabel: a push of Amount along a residual arc from V to W, or a
// relabel of V to the height Amount, with W = −1.
type Event struct{ V, W, Amount int }

// Counts are the numbers of the relabels, the saturating pushes and the other pushes.
type Counts struct{ Relabels, Full, Other int }

// Rule says which active vertex comes next, and if the program uses gaps in the heights.
type Rule struct{ Highest, Gaps bool }

// Run is a run of push and relabel: the residual network at the end, the final heights, the counts and the steps.
type Run struct {
	*Residual
	Height []int
	Count  Counts
	Log    []Event
}

// PushRelabel finds a largest flow from s to t. It takes the active vertex that has waited longest, or, with
// rule.Highest, an active vertex with the largest height.
func PushRelabel(d Network, s, t int, rule Rule) Run {
	r := Run{Residual: NewResidual(d), Height: make([]int, d.N)}
	height, excess := r.Height, make([]int, d.N)
	next := make([]int, d.N) // the place in Out[v] where the search for an arc goes on
	var active []int
	push := func(e, x int) {
		v, w := r.Ends(e)
		r.Push(e, x)
		excess[v] -= x
		excess[w] += x
		if w != s && w != t && excess[w] == x {
			active = append(active, w)
		}
	}
	height[s] = d.N
	for _, e := range r.Out[s] {
		if _, w := r.Ends(e); w != s && r.Room[e] > 0 {
			push(e, r.Room[e])
		}
	}
	for len(active) > 0 {
		k := 0
		for i, v := range active {
			if rule.Highest && height[v] > height[active[k]] {
				k = i
			}
		}
		v := active[k]
		active = append(active[:k], active[k+1:]...)
		// region discharge
		for excess[v] > 0 {
			if next[v] == len(r.Out[v]) { // no residual arc of v leads down: relabel
				old := height[v]
				height[v] = 2 * d.N
				for _, e := range r.Out[v] {
					if _, w := r.Ends(e); r.Room[e] > 0 {
						height[v] = min(height[v], height[w]+1)
					}
				}
				next[v] = 0
				r.relabeled(v, old, rule)
				continue
			}
			e := r.Out[v][next[v]]
			r.Seen++
			if _, w := r.Ends(e); r.Room[e] > 0 && height[v] == height[w]+1 {
				x := min(excess[v], r.Room[e])
				r.pushed(v, w, x, x == r.Room[e])
				push(e, x)
			} else {
				next[v]++ // this arc is of no use before the next relabel of v
			}
		}
		// endregion
	}
	return r
}

// relabeled notes a relabel of v. With rule.Gaps it looks if v was the last vertex at its old height below N. Then no
// vertex above this height reaches t any more, and all those below the height N go up to N+1. They keep their place in
// the search for an arc, so their next relabel can leave the height as it is.
func (r *Run) relabeled(v, old int, rule Rule) {
	n := r.Net.N
	r.Seen += len(r.Out[v])
	r.Count.Relabels++
	if rule.Gaps && old < n {
		gap := true
		for _, h := range r.Height {
			gap = gap && h != old
		}
		for w, h := range r.Height {
			if gap && old < h && h < n {
				r.Height[w] = n + 1
			}
		}
	}
	r.Log = append(r.Log, Event{v, -1, r.Height[v]})
}

// pushed notes a push from v to w.
func (r *Run) pushed(v, w, x int, full bool) {
	if full {
		r.Count.Full++
	} else {
		r.Count.Other++
	}
	r.Log = append(r.Log, Event{v, w, x})
}
