package flows

// Round is one round of the algorithm of successive shortest paths: the path, its cost for one unit, the amount that
// was sent, and the potential after the round.
type Round struct {
	Path         []int
	Cost, Amount int
	Potential    []int
}

// Successive sends up to value units from s to t at minimum cost, one shortest path after the other. The potential pi
// must have pi[w] − pi[v] ≤ cost for each arc from v to w with a positive capacity. If all costs are nonnegative, pi
// can be nil. The sum of the amounts is smaller than value only if no larger flow exists.
func Successive(d Network, s, t, value int, pi []int) (*Residual, []Round) {
	r := NewResidual(d)
	pot := make([]int, d.N)
	copy(pot, pi)
	var rounds []Round
	for value > 0 {
		// region successive
		dist, last := r.dijkstra(s, pot) // distances for the reduced costs
		if dist[t] == Infinite {
			break
		}
		for v := range pot {
			pot[v] += min(dist[v], dist[t])
		}
		x := value
		for v := t; v != s; v, _ = r.Ends(last[v]) {
			x = min(x, r.Room[last[v]])
		}
		for v := t; v != s; v, _ = r.Ends(last[v]) {
			r.Push(last[v], x)
		}
		value -= x
		// endregion
		round := Round{Path: []int{t}, Amount: x, Potential: append([]int(nil), pot...)}
		for v := t; v != s; {
			round.Cost += r.Cost(last[v])
			v, _ = r.Ends(last[v])
			round.Path = append([]int{v}, round.Path...)
		}
		rounds = append(rounds, round)
	}
	return r, rounds
}

// dijkstra returns the distances from s in the residual network for the reduced costs, which must be nonnegative, and
// the last arc of a shortest path to each vertex.
func (r *Residual) dijkstra(s int, pot []int) (dist, last []int) {
	n := r.Net.N
	dist, last = make([]int, n), make([]int, n)
	for v := range dist {
		dist[v], last[v] = Infinite, -1
	}
	dist[s] = 0
	done := make([]bool, n)
	for range n {
		v := -1
		for u := range n {
			if !done[u] && dist[u] < Infinite && (v < 0 || dist[u] < dist[v]) {
				v = u
			}
		}
		if v < 0 {
			break
		}
		done[v] = true
		for _, e := range r.Out[v] {
			_, w := r.Ends(e)
			if x := dist[v] + r.Cost(e) + pot[v] - pot[w]; r.Room[e] > 0 && x < dist[w] {
				dist[w], last[w] = x, e
			}
		}
	}
	return dist, last
}

// Bipartite returns the network of the assignment problem: the workers 0, …, n−1, the jobs n, …, 2n−1, the source 2n
// and the sink 2n+1. The arc from worker i to job j is the arc n·i + j.
func Bipartite(cost [][]int) Network {
	n := len(cost)
	d := Network{N: 2*n + 2}
	for i := range n {
		for j := range n {
			d.Arcs = append(d.Arcs, Arc{i, n + j, 1, cost[i][j]})
		}
	}
	for i := range n {
		d.Arcs = append(d.Arcs, Arc{2 * n, i, 1, 0}, Arc{n + i, 2*n + 1, 1, 0})
	}
	return d
}

// Assign returns a cheapest way to give the n workers n different jobs, where cost[i][j] is the cost of worker i in
// job j, and the potential of the workers, the jobs, the source and the sink at the end.
func Assign(cost [][]int) (job, potential []int, total int) {
	n := len(cost)
	d := Bipartite(cost)
	pi := make([]int, d.N) // the start potential: the smallest cost of each job, and the smallest cost of all
	pi[2*n+1] = Infinite
	for j := range n {
		pi[n+j] = cost[0][j]
		for i := range n {
			pi[n+j] = min(pi[n+j], cost[i][j])
		}
		pi[2*n+1] = min(pi[2*n+1], pi[n+j])
	}
	r, rounds := Successive(d, 2*n, 2*n+1, n, pi)
	job = make([]int, n)
	for i, x := range r.Flow()[:n*n] {
		if x == 1 {
			job[i/n] = i % n
			total += cost[i/n][i%n]
		}
	}
	return job, rounds[n-1].Potential, total
}

// Cancelled is a cycle that CancelMean has cancelled: its vertices, its cost for one unit and the amount.
type Cancelled struct {
	Vertices     []int
	Cost, Amount int
}

// CancelMean changes the flow of r, step by step, into a flow of minimum cost with the same excess at each vertex. Each
// step sends as much as possible around a residual cycle with the smallest mean cost, as long as this mean is negative.
func CancelMean(r *Residual) []Cancelled {
	var list []Cancelled
	for {
		arcs := r.minMeanCycle()
		if arcs == nil {
			return list
		}
		x, cost := Infinite, 0
		var vs []int
		for _, e := range arcs {
			v, _ := r.Ends(e)
			vs = append(vs, v)
			x = min(x, r.Room[e])
			cost += r.Cost(e)
		}
		if cost >= 0 {
			return list
		}
		for _, e := range arcs {
			r.Push(e, x)
		}
		list = append(list, Cancelled{vs, cost, x})
	}
}

// minMeanCycle returns the arcs of a residual cycle with the smallest mean cost, or nil. It uses the formula of Karp
// from Section 3.4, for walks that may start at each vertex.
func (r *Residual) minMeanCycle() []int {
	n := r.Net.N
	d := make([][]int, n+1) // d[k][v] is the smallest cost of a walk with exactly k arcs that ends in v
	last := make([][]int, n+1)
	d[0] = make([]int, n)
	for k := 1; k <= n; k++ {
		d[k], last[k] = make([]int, n), make([]int, n)
		for v := range n {
			d[k][v] = Infinite
		}
		for e, room := range r.Room {
			v, w := r.Ends(e)
			if room > 0 && d[k-1][v] < Infinite && d[k-1][v]+r.Cost(e) < d[k][w] {
				d[k][w], last[k][w] = d[k-1][v]+r.Cost(e), e
			}
		}
	}
	best, p, q := -1, 0, 1 // the smallest mean is p/q
	for v := range n {
		if d[n][v] == Infinite {
			continue
		}
		a, b := 0, 0 // the largest quotient for v is a/b
		for k := range n {
			if d[k][v] < Infinite && (b == 0 || (d[n][v]-d[k][v])*b > a*(n-k)) {
				a, b = d[n][v]-d[k][v], n-k
			}
		}
		if best < 0 || a*q < p*b {
			best, p, q = v, a, b
		}
	}
	if best < 0 {
		return nil
	}
	place := map[int]int{} // walk back from best; the first cycle that closes has the mean p/q
	var arcs []int
	for k, v := n, best; ; k-- {
		if first, ok := place[v]; ok {
			arcs = arcs[first:]
			break
		}
		place[v] = len(arcs)
		e := last[k][v]
		arcs = append(arcs, e)
		v, _ = r.Ends(e)
	}
	for i, j := 0, len(arcs)-1; i < j; i, j = i+1, j-1 {
		arcs[i], arcs[j] = arcs[j], arcs[i]
	}
	return arcs
}
