package sheafify

// OpenSets returns the poset of the given open sets of a finite space, as
// bit masks of points, ordered by inclusion, and its open cover topology:
// a sieve covers U when the union of its members is U.
func OpenSets(opens []uint) (*Cat, Topology) {
	C := Poset(len(opens), func(a, b int) bool { return opens[a]&^opens[b] == 0 })
	J := make(Topology, C.Objects)
	for c := range J {
		J[c] = map[Sieve]bool{}
		for _, S := range C.Sieves(c) {
			var u uint
			for _, f := range S.Members() {
				u |= opens[C.Dom[f]]
			}
			if u == opens[c] {
				J[c][S] = true
			}
		}
	}
	return C, J
}

// PosetTopology returns J_X on a poset: a sieve on p covers when it holds
// the arrow x -> p for each x in X below p.
func PosetTopology(C *Cat, X []bool) Topology {
	J := make(Topology, C.Objects)
	for c := range J {
		J[c] = map[Sieve]bool{}
		for _, S := range C.Sieves(c) {
			ok := true
			for _, f := range C.Into(c) {
				if X[C.Dom[f]] && !S.Has(f) {
					ok = false
				}
			}
			if ok {
				J[c][S] = true
			}
		}
	}
	return J
}

// Graphs returns the category with the objects V = 0 and E = 1 and the
// arrows 1_V = 0, 1_E = 1, s = 2 and t = 3 from V to E. A presheaf on it
// is a graph: P(V) holds the vertices, P(E) the edges, and x·s and x·t are
// the source and the target of the edge x.
func Graphs() *Cat {
	N := None
	return &Cat{Objects: 2, Dom: []int{0, 1, 0, 0}, Cod: []int{0, 1, 1, 1}, Id: []int{0, 1},
		Comp: [][]int{{0, N, N, N}, {N, 1, 2, 3}, {2, N, N, N}, {3, N, N, N}}}
}

// Graph returns the presheaf on Graphs of the graph with the given number
// of vertices and the edges e[i] = (source, target).
func Graph(vertices int, e [][2]int) Presheaf {
	P := Presheaf{Size: []int{vertices, len(e)}, Act: make([][]int, 4)}
	P.Act[0] = make([]int, vertices)
	for v := range P.Act[0] {
		P.Act[0][v] = v
	}
	P.Act[1] = make([]int, len(e))
	for i, st := range e {
		P.Act[1][i] = i
		P.Act[2] = append(P.Act[2], st[0])
		P.Act[3] = append(P.Act[3], st[1])
	}
	return P
}

// InjOp returns the opposite of the category of the sets {0, ..., k-1}
// for 1 <= k <= n with the injective maps. Its object k-1 is the set with
// k elements, and an arrow from d to c is an injection from c into d.
func InjOp(n int) *Cat {
	size := make([]int, n)
	for k := range size {
		size[k] = k + 1
	}
	var gens []Fn
	for a := 0; a < n; a++ {
		for b := a; b < n; b++ {
			m := make([]int, a+1)
			var walk func(i int, used uint)
			walk = func(i int, used uint) {
				if i == len(m) {
					gens = append(gens, Fn{a, b, append([]int(nil), m...)})
					return
				}
				for v := 0; v <= b; v++ {
					if used&(1<<uint(v)) == 0 {
						m[i] = v
						walk(i+1, used|1<<uint(v))
					}
				}
			}
			walk(0, 0)
		}
	}
	return Op(Concrete(size, gens))
}

// PairOrbits returns the number of orbits of the symmetric group of
// {0, ..., n-1} on the pairs ((a, b), (c, d)) with a != b and c != d. It
// joins each pair with its images under a transposition and a cycle, which
// generate the group.
func PairOrbits(n int) int {
	code := func(t [4]int) int { return ((t[0]*n+t[1])*n+t[2])*n + t[3] }
	up := make([]int, n*n*n*n)
	for i := range up {
		up[i] = i
	}
	swap := func(v int) int {
		switch v {
		case 0:
			return 1
		case 1:
			return 0
		}
		return v
	}
	cycle := func(v int) int { return (v + 1) % n }
	var tuples [][4]int
	for a := 0; a < n; a++ {
		for b := 0; b < n; b++ {
			for c := 0; c < n; c++ {
				for d := 0; d < n; d++ {
					if a != b && c != d {
						tuples = append(tuples, [4]int{a, b, c, d})
					}
				}
			}
		}
	}
	for _, t := range tuples {
		for _, g := range []func(int) int{swap, cycle} {
			u := [4]int{g(t[0]), g(t[1]), g(t[2]), g(t[3])}
			up[find(up, code(t))] = find(up, code(u))
		}
	}
	roots := map[int]bool{}
	for _, t := range tuples {
		roots[find(up, code(t))] = true
	}
	return len(roots)
}
