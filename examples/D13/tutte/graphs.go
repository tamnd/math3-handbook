package tutte

// The edges of a multigraph are pairs of vertices; edge e goes from its tail edges[e][0] to its head edges[e][1].
// A pair with equal ends is a loop. The vertices are 0, ..., nv - 1.

// reaches reports whether there is a directed path from u to v along the edges in s, each used from tail to head.
func reaches(nv int, edges [][2]int, s Set, u, v int) bool {
	seen := make([]bool, nv)
	stack := []int{u}
	seen[u] = true
	for len(stack) > 0 {
		w := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if w == v {
			return true
		}
		for e, ab := range edges {
			if s.Has(e) && ab[0] == w && !seen[ab[1]] {
				seen[ab[1]] = true
				stack = append(stack, ab[1])
			}
		}
	}
	return false
}

// orient returns the edges with the edges in flip reversed.
func orient(edges [][2]int, flip Set) [][2]int {
	out := make([][2]int, len(edges))
	for e, ab := range edges {
		if flip.Has(e) {
			ab[0], ab[1] = ab[1], ab[0]
		}
		out[e] = ab
	}
	return out
}

// AcyclicOrientations returns the number of orientations of the multigraph without a directed cycle. A loop is a
// directed cycle in each orientation, so a graph with a loop has none.
func AcyclicOrientations(nv int, edges [][2]int) int64 {
	var c int64
	all := Full(len(edges))
	for flip := Set(0); flip <= all; flip++ {
		d := orient(edges, flip)
		ok := true
		for _, ab := range d { // a directed cycle through the edge ab exists when the head reaches the tail
			if reaches(nv, d, all, ab[1], ab[0]) {
				ok = false
				break
			}
		}
		if ok {
			c++
		}
		if len(edges) == 0 {
			break
		}
	}
	return c
}

// TotallyCyclic returns the number of orientations in which each edge lies on a directed cycle. A loop is a
// directed cycle by itself.
func TotallyCyclic(nv int, edges [][2]int) int64 {
	var c int64
	all := Full(len(edges))
	for flip := Set(0); flip <= all; flip++ {
		d := orient(edges, flip)
		ok := true
		for _, ab := range d {
			if !reaches(nv, d, all, ab[1], ab[0]) {
				ok = false
				break
			}
		}
		if ok {
			c++
		}
		if len(edges) == 0 {
			break
		}
	}
	return c
}

// Flows returns the number of nowhere-zero flows of the oriented multigraph with values in the group
// Z_{orders[0]} × ... × Z_{orders[t-1]}. A flow gives each edge a group element, and at each vertex the sum over the
// edges with this head equals the sum over the edges with this tail; a loop adds the same element to both sums.
func Flows(nv int, edges [][2]int, orders []int) int64 {
	size := 1
	for _, o := range orders {
		size *= o
	}
	elem := func(x int) []int { // the coordinates of the group element with number x
		c := make([]int, len(orders))
		for i, o := range orders {
			c[i] = x % o
			x /= o
		}
		return c
	}
	if size == 1 { // the trivial group has no nonzero element
		if len(edges) == 0 {
			return 1
		}
		return 0
	}
	vals := make([]int, len(edges))
	for i := range vals {
		vals[i] = 1
	}
	var count int64
	for {
		ok := true
		net := make([][]int, nv) // the inflow minus the outflow at each vertex
		for v := range net {
			net[v] = make([]int, len(orders))
		}
		for e, ab := range edges {
			c := elem(vals[e])
			for i, o := range orders {
				net[ab[1]][i] = (net[ab[1]][i] + c[i]) % o
				net[ab[0]][i] = (net[ab[0]][i] - c[i] + o) % o
			}
		}
		for v := range net {
			for i := range orders {
				if net[v][i] != 0 {
					ok = false
				}
			}
		}
		if ok {
			count++
		}
		e := 0 // the next list of nonzero values, as a number in base size - 1
		for e < len(vals) && vals[e] == size-1 {
			vals[e] = 1
			e++
		}
		if e == len(vals) {
			return count
		}
		vals[e]++
	}
}

// Colorings returns the number of maps from the vertices to {0, ..., k - 1} that give the two ends of each edge
// different colors. A loop allows none.
func Colorings(nv int, edges [][2]int, k int) int64 {
	if k == 0 {
		if nv == 0 {
			return 1
		}
		return 0
	}
	col := make([]int, nv)
	var count int64
	for {
		ok := true
		for _, ab := range edges {
			if col[ab[0]] == col[ab[1]] {
				ok = false
				break
			}
		}
		if ok {
			count++
		}
		v := 0
		for v < nv && col[v] == k-1 {
			col[v] = 0
			v++
		}
		if v == nv {
			return count
		}
		col[v]++
	}
}

// Components returns the number of components of the graph with all nv vertices and the edges in s.
func Components(nv int, edges [][2]int, s Set) int {
	parent := make([]int, nv)
	for v := range parent {
		parent[v] = v
	}
	var find func(int) int
	find = func(v int) int {
		for parent[v] != v {
			v = parent[v]
		}
		return v
	}
	c := nv
	for e, ab := range edges {
		if s.Has(e) {
			if x, y := find(ab[0]), find(ab[1]); x != y {
				parent[x] = y
				c--
			}
		}
	}
	return c
}

// Reliability returns the coefficients of the polynomial in p whose value is the probability that the graph with
// all vertices and the edges that work is connected, when each edge works with probability p, independently. The sum
// runs over the sets A of edges with one component: p^|A| (1 - p)^(|E| - |A|).
func Reliability(nv int, edges [][2]int) []int64 {
	m := len(edges)
	out := make([]int64, m+1)
	for a := Set(0); a <= Full(m); a++ {
		if Components(nv, edges, a) == 1 {
			k := a.Len()
			for i := 0; i <= m-k; i++ { // p^k (1 - p)^(m - k)
				sign := int64(1 - 2*(i%2))
				out[k+i] += sign * binom(m-k, i)
			}
		}
		if m == 0 {
			break
		}
	}
	return out
}

// ReliabilityFromT returns the coefficients of p^r (1 - p)^(|E| - r) T(M; 1, 1/(1 - p)), written as the sum over j of
// s_j p^r (1 - p)^(|E| - r - j), where s_j is the coefficient of y^j in T(M; 1, y).
func ReliabilityFromT(t Poly, n, r int) []int64 {
	out := make([]int64, n+1)
	for j := 0; j <= n-r; j++ {
		var s int64
		for i := range t {
			s += t.Coeff(i, j)
		}
		for i := 0; i <= n-r-j; i++ {
			sign := int64(1 - 2*(i%2))
			out[r+i] += s * sign * binom(n-r-j, i)
		}
	}
	return out
}
