// Package planarity draws graphs in the plane for D3 Chapter 12: the faces and the genus of a rotation system
// (alg:kur-faces), the planarity test of Demoucron, Malgrange and Pertuiset (alg:kur-dmp), a Kuratowski subgraph
// of a graph that is not planar (alg:kur-certificate), and Tutte's barycentric drawing in exact arithmetic
// (alg:kur-tutte-embedding).
package planarity

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// Rotation is a rotation system: Rotation[v] lists the neighbours of v in their cyclic order around v.
type Rotation [][]int

// Faces returns the face walks of the rotation system r. A face is a list of darts (u, v), where the dart after
// (u, v) is (v, w) and w follows u in the cyclic order around v. A vertex without neighbours gives no dart.
func Faces(r Rotation) [][][2]int {
	n := len(r)
	pos := make([]map[int]int, n) // pos[v][u] is the place of u in the list of v
	for v := range r {
		pos[v] = make(map[int]int, len(r[v]))
		for i, u := range r[v] {
			pos[v][u] = i
		}
	}
	// region faces
	used := make([]map[int]bool, n)
	for v := range used {
		used[v] = make(map[int]bool)
	}
	var faces [][][2]int
	for u := range r {
		for _, v := range r[u] {
			if used[u][v] {
				continue
			}
			var face [][2]int
			for a, b := u, v; !used[a][b]; {
				used[a][b] = true
				face = append(face, [2]int{a, b})
				w := r[b][(pos[b][a]+1)%len(r[b])] // the neighbour after a around b
				a, b = b, w
			}
			faces = append(faces, face)
		}
	}
	// endregion
	return faces
}

// Genus returns the genus of the rotation system r: the sum over the components of (2 - n + m - f)/2, where an
// isolated vertex counts as one face. A plane drawing has genus 0.
func Genus(r Rotation) int {
	n, m, f := len(r), 0, len(Faces(r))
	for v := range r {
		m += len(r[v])
		if len(r[v]) == 0 {
			f++
		}
	}
	m /= 2
	c := len(components(n, adjOf(r)))
	return (2*c - n + m - f) / 2
}

func adjOf(r Rotation) [][]int {
	adj := make([][]int, len(r))
	for v := range r {
		adj[v] = append([]int(nil), r[v]...)
	}
	return adj
}

func adjOfGraph(g *graphs.Graph) [][]int {
	adj := make([][]int, g.N())
	for v := range adj {
		adj[v] = append([]int(nil), g.Neighbors(v)...)
	}
	return adj
}

func components(n int, adj [][]int) [][]int {
	seen := make([]bool, n)
	var out [][]int
	for s := 0; s < n; s++ {
		if seen[s] {
			continue
		}
		comp, stack := []int{s}, []int{s}
		seen[s] = true
		for len(stack) > 0 {
			v := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			for _, w := range adj[v] {
				if !seen[w] {
					seen[w] = true
					comp = append(comp, w)
					stack = append(stack, w)
				}
			}
		}
		out = append(out, comp)
	}
	return out
}

// blocks returns the edge sets of the blocks of the graph adj (Tarjan's lowpoints with a stack of edges).
func blocks(n int, adj [][]int) [][][2]int {
	num, low := make([]int, n), make([]int, n)
	for v := range num {
		num[v] = -1
	}
	var stack [][2]int
	var out [][][2]int
	t := 0
	var dfs func(v, parent int)
	dfs = func(v, parent int) {
		num[v], low[v] = t, t
		t++
		for _, w := range adj[v] {
			if num[w] == -1 {
				stack = append(stack, [2]int{v, w})
				dfs(w, v)
				low[v] = min(low[v], low[w])
				if low[w] >= num[v] { // v separates the subtree of w: pop one block
					var b [][2]int
					for {
						e := stack[len(stack)-1]
						stack = stack[:len(stack)-1]
						b = append(b, e)
						if e == [2]int{v, w} {
							break
						}
					}
					out = append(out, b)
				}
			} else if w != parent && num[w] < num[v] {
				stack = append(stack, [2]int{v, w})
				low[v] = min(low[v], num[w])
			}
		}
	}
	for v := 0; v < n; v++ {
		if num[v] == -1 {
			dfs(v, -1)
		}
	}
	return out
}

// Embed returns a rotation system of genus 0 for g and true when g is planar, and nil and false when it is not.
// It runs the test of Demoucron, Malgrange and Pertuiset on each block and joins the drawings of the blocks at the
// cut vertices.
func Embed(g *graphs.Graph) (Rotation, bool) {
	return embed(g.N(), adjOfGraph(g))
}

func embed(n int, adj [][]int) (Rotation, bool) {
	rot := make(Rotation, n)
	for _, b := range blocks(n, adj) {
		if len(b) == 1 { // a bridge
			u, v := b[0][0], b[0][1]
			rot[u] = append(rot[u], v)
			rot[v] = append(rot[v], u)
			continue
		}
		// relabel the block as 0, ..., k-1
		id, back := map[int]int{}, []int{}
		for _, e := range b {
			for _, x := range e {
				if _, ok := id[x]; !ok {
					id[x] = len(back)
					back = append(back, x)
				}
			}
		}
		badj := make([][]int, len(back))
		for _, e := range b {
			u, v := id[e[0]], id[e[1]]
			badj[u] = append(badj[u], v)
			badj[v] = append(badj[v], u)
		}
		r, ok := dmp(badj)
		if !ok {
			return nil, false
		}
		for v, list := range r {
			for _, w := range list {
				rot[back[v]] = append(rot[back[v]], back[w])
			}
		}
	}
	return rot, true
}

// fragment is a fragment of H: its vertices outside H (none for a chord) and its attachments on H.
type fragment struct {
	inner, att []int
}

// dmp runs alg:kur-dmp on a 2-connected graph with at least three vertices.
func dmp(adj [][]int) (Rotation, bool) {
	n, m := len(adj), 0
	for v := range adj {
		m += len(adj[v])
	}
	m /= 2
	if m > 3*n-6 {
		return nil, false
	}
	inH := make([]bool, n)
	edgeH := map[[2]int]bool{}
	key := func(u, v int) [2]int { return [2]int{min(u, v), max(u, v)} }
	addPath := func(p []int) {
		for i, v := range p {
			inH[v] = true
			if i > 0 {
				edgeH[key(p[i-1], v)] = true
			}
		}
	}
	// a cycle: the edge from 0 to its first neighbour, and a shortest path back around it
	a := adj[0][0]
	cyc := path(adj, a, func(v int) bool { return v == 0 }, func(u, v int) bool { return !(u == a && v == 0) },
		func(int) bool { return true })
	addPath(cyc)
	edgeH[key(0, a)] = true
	rev := make([]int, len(cyc))
	for i, v := range cyc {
		rev[len(cyc)-1-i] = v
	}
	faces := [][]int{cyc, rev}
	// region dmp
	for len(edgeH) < m {
		frags := fragments(adj, inH, edgeH)
		best, bestFaces := -1, []int(nil)
		for i, fr := range frags {
			var ok []int // the admissible faces of fr
			for j, f := range faces {
				if containsAll(f, fr.att) {
					ok = append(ok, j)
				}
			}
			if len(ok) == 0 {
				return nil, false // a fragment with no admissible face: G is not planar
			}
			if best == -1 || len(ok) == 1 && len(bestFaces) > 1 {
				best, bestFaces = i, ok
			}
		}
		fr, j := frags[best], bestFaces[0]
		p := fragmentPath(adj, inH, fr)
		f1, f2 := split(faces[j], p) // the path cuts face j into two faces
		faces[j] = f1
		faces = append(faces, f2)
		addPath(p)
	}
	// endregion
	return rotationOf(n, faces), true
}

// split cuts the face f by the path p = a, ..., b, whose ends lie on f and whose inner vertices are not on f. The
// first new face runs along f from a to b and back along p; the second runs along f from b to a and on along p.
func split(f, p []int) ([]int, []int) {
	k, r := len(f), len(p)
	i := 0
	for f[i] != p[0] {
		i++
	}
	g := append(append([]int(nil), f[i:]...), f[:i]...) // f turned so that it starts at a
	j := 0
	for g[j] != p[r-1] {
		j++
	}
	f1 := append([]int(nil), g[:j+1]...)
	for t := r - 2; t >= 1; t-- {
		f1 = append(f1, p[t])
	}
	f2 := append(append([]int(nil), g[j:k]...), g[0])
	f2 = append(f2, p[1:r-1]...)
	return f1, f2
}

func containsAll(f, xs []int) bool {
	on := map[int]bool{}
	for _, v := range f {
		on[v] = true
	}
	for _, x := range xs {
		if !on[x] {
			return false
		}
	}
	return true
}

// path returns a shortest path from s to a vertex t with stop(t), through vertices with through(v) and edges with
// use(u, v). The vertex s itself never stops the search.
func path(adj [][]int, s int, stop func(int) bool, use func(u, v int) bool, through func(int) bool) []int {
	prev := map[int]int{s: -1}
	queue := []int{s}
	for len(queue) > 0 {
		u := queue[0]
		queue = queue[1:]
		for _, v := range adj[u] {
			if _, seen := prev[v]; seen || !use(u, v) {
				continue
			}
			prev[v] = u
			if stop(v) {
				var p []int
				for x := v; x != -1; x = prev[x] {
					p = append([]int{x}, p...)
				}
				return p
			}
			if through(v) {
				queue = append(queue, v)
			}
		}
	}
	return nil
}

// fragments returns the fragments of H in G: the chords, and the components of G - V(H) with their attachments.
func fragments(adj [][]int, inH []bool, edgeH map[[2]int]bool) []fragment {
	var out []fragment
	n := len(adj)
	for u := 0; u < n; u++ {
		for _, v := range adj[u] {
			if u < v && inH[u] && inH[v] && !edgeH[[2]int{u, v}] {
				out = append(out, fragment{att: []int{u, v}})
			}
		}
	}
	seen := make([]bool, n)
	for s := 0; s < n; s++ {
		if inH[s] || seen[s] {
			continue
		}
		fr, stack, att := fragment{}, []int{s}, map[int]bool{}
		seen[s] = true
		for len(stack) > 0 {
			v := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			fr.inner = append(fr.inner, v)
			for _, w := range adj[v] {
				if inH[w] {
					if !att[w] {
						att[w] = true
						fr.att = append(fr.att, w)
					}
				} else if !seen[w] {
					seen[w] = true
					stack = append(stack, w)
				}
			}
		}
		out = append(out, fr)
	}
	return out
}

// fragmentPath returns a path in the fragment between two different attachments.
func fragmentPath(adj [][]int, inH []bool, fr fragment) []int {
	if len(fr.inner) == 0 {
		return []int{fr.att[0], fr.att[1]}
	}
	a := fr.att[0]
	inner := map[int]bool{}
	for _, v := range fr.inner {
		inner[v] = true
	}
	return path(adj, a, func(v int) bool { return inH[v] && v != a },
		func(u, v int) bool { return inner[u] || inner[v] }, func(v int) bool { return inner[v] })
}

// rotationOf reads the rotation system off a list of faces, each a cyclic list of vertices oriented so that every
// dart lies on exactly one face: if u, v, w are consecutive on a face, then w follows u around v.
func rotationOf(n int, faces [][]int) Rotation {
	next := make([]map[int]int, n)
	for v := range next {
		next[v] = map[int]int{}
	}
	for _, f := range faces {
		k := len(f)
		for i := range f {
			u, v, w := f[i], f[(i+1)%k], f[(i+2)%k]
			next[v][u] = w
		}
	}
	rot := make(Rotation, n)
	for v := range rot {
		for u0 := range next[v] {
			for u := u0; ; {
				rot[v] = append(rot[v], u)
				if u = next[v][u]; u == u0 {
					break
				}
			}
			break
		}
	}
	return rot
}

// Kuratowski returns the edges of a subgraph of g that is a subdivision of K5 or of K3,3, or nil when g is planar
// (alg:kur-certificate). It removes each edge in turn when the rest is still not planar.
func Kuratowski(g *graphs.Graph) [][2]int {
	n := g.N()
	keep := map[[2]int]bool{}
	for _, e := range g.Edges() {
		keep[[2]int{min(e[0], e[1]), max(e[0], e[1])}] = true
	}
	planar := func() bool {
		adj := make([][]int, n)
		for e := range keep {
			adj[e[0]] = append(adj[e[0]], e[1])
			adj[e[1]] = append(adj[e[1]], e[0])
		}
		_, ok := embed(n, adj)
		return ok
	}
	if planar() {
		return nil
	}
	// region certificate
	for _, e := range g.Edges() {
		k := [2]int{min(e[0], e[1]), max(e[0], e[1])}
		delete(keep, k)
		if planar() {
			keep[k] = true // e is needed: without it the rest is planar
		}
	}
	// endregion
	var out [][2]int
	for _, e := range g.Edges() {
		k := [2]int{min(e[0], e[1]), max(e[0], e[1])}
		if keep[k] {
			out = append(out, k)
		}
	}
	return out
}

// Kind returns "K5" or "K3,3" when the edges form a subdivision of that graph, and "" otherwise.
func Kind(edges [][2]int) string {
	adj := map[int][]int{}
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	var branch []int
	for v, list := range adj {
		switch len(list) {
		case 2:
		case 3, 4:
			branch = append(branch, v)
		default:
			return ""
		}
	}
	isBranch := map[int]bool{}
	for _, v := range branch {
		isBranch[v] = true
	}
	// follow each path from a branch vertex to the next branch vertex
	ends := map[[2]int]int{}
	walked := 0
	for _, s := range branch {
		for _, w := range adj[s] {
			prev, v := s, w
			walked++
			for !isBranch[v] {
				nx := adj[v][0]
				if nx == prev {
					nx = adj[v][1]
				}
				prev, v = v, nx
				walked++
			}
			if v == s {
				return ""
			}
			ends[[2]int{min(s, v), max(s, v)}]++
		}
	}
	if walked != 2*len(edges) { // a cycle of vertices of degree 2 is left over
		return ""
	}
	for _, c := range ends {
		if c != 2 { // two paths between the same branch vertices
			return ""
		}
	}
	switch {
	case len(branch) == 5 && len(ends) == 10:
		return "K5"
	case len(branch) == 6 && len(ends) == 9:
		// the branch graph is cubic with 9 edges; it is K3,3 exactly when it has no odd cycle
		color := map[int]int{branch[0]: 1}
		queue := []int{branch[0]}
		for len(queue) > 0 {
			u := queue[0]
			queue = queue[1:]
			for e := range ends {
				for i := 0; i < 2; i++ {
					if e[i] == u {
						v := e[1-i]
						if color[v] == 0 {
							color[v] = -color[u]
							queue = append(queue, v)
						} else if color[v] == color[u] {
							return ""
						}
					}
				}
			}
		}
		if len(color) == 6 {
			return "K3,3"
		}
	}
	return ""
}

// Point is a point of the plane with exact rational coordinates.
type Point struct{ X, Y *big.Rat }

// Tutte returns Tutte's barycentric drawing of a connected graph g (alg:kur-tutte-embedding). The vertices of
// outer go to the points (k, k^2) for k = 0, 1, ..., in their order, which is a convex polygon. Every other vertex
// goes to the average of its neighbours. The positions solve a linear system, which the function solves by
// Gaussian elimination over the rationals.
func Tutte(g *graphs.Graph, outer []int) []Point {
	n := g.N()
	pt := make([]Point, n)
	fixed := make([]bool, n)
	for k, v := range outer {
		pt[v] = Point{big.NewRat(int64(k), 1), big.NewRat(int64(k*k), 1)}
		fixed[v] = true
	}
	// region tutte
	idx, free := map[int]int{}, []int{}
	for v := 0; v < n; v++ {
		if !fixed[v] {
			idx[v] = len(free)
			free = append(free, v)
		}
	}
	k := len(free)
	// row i: deg(v) x_v - (sum of x_w over free neighbours w) = sum of x_w over fixed neighbours w
	a := make([][]*big.Rat, k)
	for i, v := range free {
		a[i] = make([]*big.Rat, k+2)
		for j := range a[i] {
			a[i][j] = new(big.Rat)
		}
		a[i][i].SetInt64(int64(g.Degree(v)))
		for _, w := range g.Neighbors(v) {
			if fixed[w] {
				a[i][k].Add(a[i][k], pt[w].X)
				a[i][k+1].Add(a[i][k+1], pt[w].Y)
			} else {
				a[i][idx[w]].Sub(a[i][idx[w]], big.NewRat(1, 1))
			}
		}
	}
	solve(a)
	for i, v := range free {
		pt[v] = Point{a[i][k], a[i][k+1]}
	}
	// endregion
	return pt
}

// solve brings the augmented matrix a to the identity on the left by Gauss-Jordan elimination. The matrix of a
// Tutte system is positive definite, so a nonzero pivot exists in every column.
func solve(a [][]*big.Rat) {
	k := len(a)
	t := new(big.Rat)
	for c := 0; c < k; c++ {
		p := c
		for a[p][c].Sign() == 0 {
			p++
		}
		a[c], a[p] = a[p], a[c]
		inv := new(big.Rat).Inv(a[c][c])
		for j := range a[c] {
			a[c][j].Mul(a[c][j], inv)
		}
		for r := 0; r < k; r++ {
			if r == c || a[r][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(a[r][c])
			for j := range a[r] {
				a[r][j].Sub(a[r][j], t.Mul(f, a[c][j]))
			}
		}
	}
}

// Heawood returns the Heawood number floor((7 + sqrt(1 + 48g))/2) in integer arithmetic.
func Heawood(g int) int {
	x := 1 + 48*g
	s := 0
	for (s+1)*(s+1) <= x {
		s++
	}
	return (7 + s) / 2
}
