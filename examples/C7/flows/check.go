package flows

// Excess returns, for each vertex, what the flow brings in minus what it takes away. It returns nil if some arc has a
// negative flow or more than its capacity.
func Excess(d Network, flow []int) []int {
	ex := make([]int, d.N)
	for i, a := range d.Arcs {
		if flow[i] < 0 || flow[i] > a.Cap {
			return nil
		}
		ex[a.From] -= flow[i]
		ex[a.To] += flow[i]
	}
	return ex
}

// IsFlow tells if the flow has the excess 0 at each vertex other than s and t.
func IsFlow(d Network, flow []int, s, t int) bool {
	ex := Excess(d, flow)
	for v := range ex {
		if ex[v] != 0 && v != s && v != t {
			return false
		}
	}
	return ex != nil
}

// Leaving returns the sum of the capacities of the arcs that leave the set.
func Leaving(d Network, in []bool) int {
	sum := 0
	for _, a := range d.Arcs {
		if in[a.From] && !in[a.To] {
			sum += a.Cap
		}
	}
	return sum
}

// Total returns the cost of a flow.
func Total(d Network, flow []int) int {
	sum := 0
	for i, a := range d.Arcs {
		sum += flow[i] * a.Cost
	}
	return sum
}

// Proves tells if the potential proves that the flow has minimum cost: the reduced cost is nonnegative on each arc
// with room and nonpositive on each arc with flow.
func Proves(d Network, flow, pi []int) bool {
	for i, a := range d.Arcs {
		reduced := a.Cost + pi[a.From] - pi[a.To]
		if flow[i] < a.Cap && reduced < 0 || flow[i] > 0 && reduced > 0 {
			return false
		}
	}
	return true
}

// AllCuts calls visit with each of the 2^(n−1) − 1 cuts of a graph with n ≤ 20 vertices, as the side without the
// vertex n−1, and with its capacity.
func AllCuts(n int, edges []Edge, visit func(side []bool, value int)) {
	for m := 1; m < 1<<(n-1); m++ {
		in := make([]bool, n)
		for v := range in {
			in[v] = m>>v&1 == 1
		}
		visit(in, CutValue(edges, in))
	}
}

// PairCuts returns the table of the smallest cuts between each two vertices, from the list of all cuts.
func PairCuts(n int, edges []Edge) [][]int {
	table := make([][]int, n)
	for v := range table {
		table[v] = make([]int, n)
		for w := range table[v] {
			table[v][w] = Infinite
		}
	}
	AllCuts(n, edges, func(side []bool, value int) {
		for v := range side {
			for w := range side {
				if side[v] != side[w] {
					table[v][w] = min(table[v][w], value)
				}
			}
		}
	})
	return table
}
