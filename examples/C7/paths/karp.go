package paths

// Walks returns the table of the walks: row k has for each vertex v the smallest cost of a walk with exactly k arcs to
// v, for k from 0 to n. The walks start at s, or anywhere if s is −1. The second table has the last arcs of the walks.
func Walks(d Digraph, s int) (cost, last [][]int) {
	for k := 0; k <= d.N; k++ {
		row, arc := make([]int, d.N), make([]int, d.N)
		for v := range row {
			row[v], arc[v] = None, -1
			if k == 0 && (s < 0 || v == s) {
				row[v] = 0
			}
		}
		if k > 0 {
			for i, a := range d.Arcs {
				if c := cost[k-1][a.From]; c != None && c+a.Cost < row[a.To] {
					row[a.To], arc[a.To] = c+a.Cost, i
				}
			}
		}
		cost, last = append(cost, row), append(last, arc)
	}
	return cost, last
}

// Mean is a cycle with its arcs and with the quotient of its cost and its length. It has the smallest mean if Pi is a
// feasible potential for the costs Len·c(a) − Cost.
type Mean struct {
	Cost, Len int
	Arcs      []int
	Pi        []int
}

// MeanCycle returns a cycle with the smallest mean, or false if the digraph has no cycle.
func MeanCycle(d Digraph) (Mean, bool) {
	n := d.N
	cost, last := Walks(d, -1)
	// region karp
	end, num, den := -1, 0, 1 // the best quotient so far is num/den, at the vertex end
	for v := range n {
		if cost[n][v] == None {
			continue
		}
		p, q := cost[n][v]-cost[0][v], n // the largest quotient at v, over k from 0 to n−1
		for k := 1; k < n; k++ {
			if cost[k][v] != None && (cost[n][v]-cost[k][v])*q > p*(n-k) {
				p, q = cost[n][v]-cost[k][v], n-k
			}
		}
		if end < 0 || p*den < num*q {
			end, num, den = v, p, q
		}
	}
	// endregion
	if end < 0 {
		return Mean{}, false
	}
	// Go back along the walk with n arcs to the vertex end until a vertex appears twice.
	var walk []int
	seen := map[int]int{end: 0}
	m := Mean{}
	for k, v := n, end; ; k-- {
		i := last[k][v]
		walk = append(walk, i)
		v = d.Arcs[i].From
		if j, ok := seen[v]; ok {
			for l := len(walk) - 1; l >= j; l-- {
				m.Arcs = append(m.Arcs, walk[l])
				m.Cost += d.Arcs[walk[l]].Cost
			}
			break
		}
		seen[v] = len(walk)
	}
	m.Len = len(m.Arcs)
	for v := range n { // the smallest cost of a walk with at most n−1 arcs to v, for the new costs
		p := None
		for k := range n {
			if cost[k][v] != None {
				p = min(p, m.Len*cost[k][v]-k*m.Cost)
			}
		}
		m.Pi = append(m.Pi, p)
	}
	return m, true
}
