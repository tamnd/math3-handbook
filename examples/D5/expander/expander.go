// Package expander holds the programs of D5 Coding Theory, Chapter 12 (Expander codes and linear-time decoding):
// random bipartite graphs, the exact expansion of small sets of left vertices, the bit flipping algorithm, and codes
// on the edges of a graph.
//
// A bipartite graph has the positions 0, ..., N-1 on the left and the checks 0, ..., M-1 on the right. The text counts
// both from 1. The text prints the parts of this file between a line "// region <name>" and the next line
// "// endregion".
package expander

import (
	"math/bits"
	"math/rand/v2"
	"slices"
)

// Graph is a simple bipartite graph. Left[i] lists the checks of position i, and Right[j] lists the positions of
// check j.
type Graph struct {
	Left, Right [][]int
}

// New builds the graph with m checks from the lists of checks of the positions.
func New(m int, left [][]int) *Graph {
	g := &Graph{Left: left, Right: make([][]int, m)}
	for i, checks := range left {
		for _, j := range checks {
			g.Right[j] = append(g.Right[j], i)
		}
	}
	return g
}

// Random joins each of n positions to c different checks out of m, chosen uniformly and independently.
func Random(n, m, c int, rng *rand.Rand) *Graph {
	left := make([][]int, n)
	for i := range left {
		for len(left[i]) < c {
			if j := rng.IntN(m); !slices.Contains(left[i], j) {
				left[i] = append(left[i], j)
			}
		}
	}
	return New(m, left)
}

// Regular returns a random graph with n positions of degree c and nc/d checks of degree d, for c <= nc/d. The graph
// is random but not exactly uniform among all such graphs.
func Regular(n, c, d int, rng *rand.Rand) *Graph {
	m := n * c / d
	// region random
	ends := make([]int, n*c) // position i owns the places ic, ..., ic+c-1
	for k := range ends {
		ends[k] = k % m // each check appears d times
	}
	rng.Shuffle(len(ends), func(a, b int) { ends[a], ends[b] = ends[b], ends[a] })
	for k := 0; k < len(ends); k++ {
		first := k - k%c
		if slices.Contains(ends[first:k], ends[k]) { // a double edge: exchange and start again
			l := rng.IntN(len(ends))
			ends[k], ends[l] = ends[l], ends[k]
			k = -1
		}
	}
	// endregion
	left := make([][]int, n)
	for i := range left {
		left[i] = ends[i*c : (i+1)*c : (i+1)*c]
	}
	return New(m, left)
}

// Split replaces each check on more than d positions by checks on at most d of these positions.
func Split(g *Graph, d int) *Graph {
	left := make([][]int, len(g.Left))
	m := 0
	for _, positions := range g.Right {
		for part := range slices.Chunk(positions, d) {
			for _, i := range part {
				left[i] = append(left[i], m)
			}
			m++
		}
	}
	return New(m, left)
}

// neighbours returns the checks that are joined to at least one position of the set.
func neighbours(g *Graph, set []int) map[int]bool {
	near := map[int]bool{}
	for _, i := range set {
		for _, j := range g.Left[i] {
			near[j] = true
		}
	}
	return near
}

// LossySets lists all sets of s >= 1 positions with c|S| - |N(S)| >= loss. All positions must have the same degree c.
// The search is exact, by exr:expc-peel.
func LossySets(g *Graph, s, loss int) [][]int {
	c := len(g.Left[0])
	need := make([]int, s+1) // need[r]: the loss that some subset of size r must have
	need[s] = loss
	for r := s; r > 1; r-- {
		need[r-1] = need[r] - max(0, 2*need[r]/r)
	}
	var sets [][]int
	if need[1] <= 0 {
		for i := range g.Left {
			sets = append(sets, []int{i})
		}
	}
	// region search
	for r := 2; r <= s; r++ {
		var larger [][]int
		seen := map[string]bool{}
		for _, set := range sets {
			near := neighbours(g, set)
			shared := make([]int, len(g.Left)) // how many checks of i are in near
			for j := range near {
				for _, i := range g.Right[j] {
					shared[i]++
				}
			}
			for i := range g.Left {
				if c*(r-1)-len(near)+shared[i] < need[r] || slices.Contains(set, i) {
					continue
				}
				t := append(slices.Clone(set), i)
				slices.Sort(t)
				if k := key(t); !seen[k] {
					seen[k] = true
					larger = append(larger, t)
				}
			}
		}
		sets = larger
	}
	// endregion
	return sets
}

// MinNeighbours returns the smallest number of neighbours of a set of s positions, and one such set. All positions
// must have the same degree.
func MinNeighbours(g *Graph, s int) (int, []int) {
	c := len(g.Left[0])
	for loss := c * (s - 1); ; loss-- {
		if sets := LossySets(g, s, loss); len(sets) > 0 {
			return c*s - loss, sets[0]
		}
	}
}

// Grow starts from the given set and adds positions one by one, each time one with the fewest new neighbours. It
// returns the numbers of neighbours of the sets of sizes len(set), ..., s. They are upper bounds for the smallest
// numbers.
func Grow(g *Graph, set []int, s int) []int {
	near := make([]bool, len(g.Right))
	in := make([]bool, len(g.Left))
	fresh := make([]int, len(g.Left)) // the number of checks of i that are not near
	for i, checks := range g.Left {
		fresh[i] = len(checks)
	}
	total := 0
	put := func(i int) {
		in[i] = true
		total += fresh[i]
		for _, j := range g.Left[i] {
			if !near[j] {
				near[j] = true
				for _, k := range g.Right[j] {
					fresh[k]--
				}
			}
		}
	}
	for _, i := range set {
		put(i)
	}
	sizes := []int{total}
	for r := len(set); r < s; r++ {
		best := -1
		for i, f := range fresh {
			if !in[i] && (best < 0 || f < fresh[best]) {
				best = i
			}
		}
		put(best)
		sizes = append(sizes, total)
	}
	return sizes
}

func key(set []int) string {
	b := make([]byte, 0, 3*len(set))
	for _, i := range set {
		b = append(b, byte(i>>16), byte(i>>8), byte(i))
	}
	return string(b)
}

// Rank returns the rank over F_2 of the check matrix of the graph.
func Rank(g *Graph) int {
	words := (len(g.Left) + 63) / 64
	pivots := map[int][]uint64{} // a reduced row for each pivot column
	for _, positions := range g.Right {
		row := make([]uint64, words)
		for _, i := range positions {
			row[i/64] ^= 1 << (i % 64)
		}
		for {
			w := slices.IndexFunc(row, func(x uint64) bool { return x != 0 })
			if w < 0 {
				break
			}
			b := 64*w + bits.TrailingZeros64(row[w])
			p, ok := pivots[b]
			if !ok {
				pivots[b] = row
				break
			}
			for k := range row {
				row[k] ^= p[k]
			}
		}
	}
	return len(pivots)
}

// Flip runs the bit flipping algorithm on the word y, which it changes. It returns the number of unsatisfied checks at
// the start and after each flip. The last entry is 0 exactly when y ends as a codeword.
func Flip(g *Graph, y []bool) []int {
	odd := make([]bool, len(g.Right)) // the unsatisfied checks
	bad := make([]int, len(g.Left))   // the number of unsatisfied checks of each position
	u := 0
	for i, wrong := range y {
		if wrong {
			for _, j := range g.Left[i] {
				odd[j] = !odd[j]
			}
		}
	}
	for j, positions := range g.Right {
		if odd[j] {
			u++
			for _, i := range positions {
				bad[i]++
			}
		}
	}
	trace := []int{u}
	// region flip
	ready := func(i int) bool { return 2*bad[i] > len(g.Left[i]) }
	var queue []int
	for i := range y {
		if ready(i) {
			queue = append(queue, i)
		}
	}
	for ; len(queue) > 0; queue = queue[1:] {
		i := queue[0]
		if !ready(i) {
			continue // an earlier flip has changed its checks
		}
		y[i] = !y[i]
		for _, j := range g.Left[i] {
			odd[j] = !odd[j]
			change := -1
			if odd[j] {
				change = 1
			}
			u += change
			for _, k := range g.Right[j] {
				bad[k] += change
				if change == 1 && ready(k) {
					queue = append(queue, k)
				}
			}
		}
		trace = append(trace, u)
	}
	// endregion
	return trace
}

// Tanner returns a check matrix of the code on the edges of a graph. The graph is given by its edges, and inner is a
// check matrix over F_2 of the inner code. The edges at a vertex get the columns of inner in the order of the list.
// Every vertex must lie on as many edges as inner has columns.
func Tanner(vertices int, edges [][2]int, inner [][]int) [][]int {
	h := [][]int{}
	for v := range vertices {
		// region tanner
		var at []int // the edges at v
		for e, uv := range edges {
			if uv[0] == v || uv[1] == v {
				at = append(at, e)
			}
		}
		for _, check := range inner {
			row := make([]int, len(edges))
			for k, e := range at {
				row[e] = check[k]
			}
			h = append(h, row)
		}
		// endregion
	}
	return h
}
