package quotients

import "fmt"

// region kernel
// KernelPair returns the kernel pair of m: P -> Q with its two projections.
// At the stage c its elements are the pairs (x, x') in P(c) with
// m(x) = m(x'), and (x, x')·f = (x·f, x'·f).
func (C *Cat) KernelPair(P Presheaf, m Map) (K Presheaf, p1, p2 Map) {
	K = Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	p1, p2 = make(Map, C.Objects), make(Map, C.Objects)
	at := make([]map[[2]int]int, C.Objects)
	for c := 0; c < C.Objects; c++ {
		at[c] = map[[2]int]int{}
		for x := 0; x < P.Size[c]; x++ {
			for y := 0; y < P.Size[c]; y++ {
				if m[c][x] == m[c][y] {
					at[c][[2]int{x, y}] = K.Size[c]
					K.Size[c]++
					p1[c], p2[c] = append(p1[c], x), append(p2[c], y)
				}
			}
		}
	}
	for f := range C.Dom {
		d, c := C.Dom[f], C.Cod[f]
		K.Act[f] = make([]int, K.Size[c])
		for k := 0; k < K.Size[c]; k++ {
			K.Act[f][k] = at[d][[2]int{P.Act[f][p1[c][k]], P.Act[f][p2[c][k]]}]
		}
	}
	return K, p1, p2
}

// endregion

// region quotient
// Quotient returns the quotient q: P -> P/R by a relation r1, r2: R -> P.
// It checks first that the relation is an equivalence relation at each
// stage, with no pair twice. The class of x·f depends only on the class of
// x, since R is a presheaf and r1, r2 are maps.
func (C *Cat) Quotient(P, R Presheaf, r1, r2 Map) (Q Presheaf, q Map, err error) {
	Q = Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	q = make(Map, C.Objects)
	for c := 0; c < C.Objects; c++ {
		n := P.Size[c]
		rel := make([][]bool, n)
		for x := range rel {
			rel[x] = make([]bool, n)
		}
		for z := 0; z < R.Size[c]; z++ {
			x, y := r1[c][z], r2[c][z]
			if rel[x][y] {
				return Q, q, fmt.Errorf("quotients: the pair (%d, %d) is twice in R at %d", x, y, c)
			}
			rel[x][y] = true
		}
		for x := 0; x < n; x++ {
			for y := 0; y < n; y++ {
				if !rel[x][x] || rel[x][y] != rel[y][x] {
					return Q, q, fmt.Errorf("quotients: R is not reflexive and symmetric at %d", c)
				}
				for z := 0; z < n; z++ {
					if rel[x][y] && rel[y][z] && !rel[x][z] {
						return Q, q, fmt.Errorf("quotients: R is not transitive at %d", c)
					}
				}
			}
		}
		q[c] = make([]int, n)
		for x := 0; x < n; x++ {
			q[c][x] = -1
			for y := 0; y < x; y++ {
				if rel[x][y] {
					q[c][x] = q[c][y]
					break
				}
			}
			if q[c][x] < 0 {
				q[c][x] = Q.Size[c]
				Q.Size[c]++
			}
		}
	}
	for f := range C.Dom {
		d, c := C.Dom[f], C.Cod[f]
		Q.Act[f] = make([]int, Q.Size[c])
		for x := 0; x < P.Size[c]; x++ {
			Q.Act[f][q[c][x]] = q[d][P.Act[f][x]]
		}
	}
	return Q, q, C.CheckMap(P, Q, q)
}

// endregion

// Coequalizer returns the coequalizer q: A -> A/~ of two maps u, v: B -> A.
// At each stage, ~ is the equivalence relation that the pairs
// (u(b), v(b)) generate.
func (C *Cat) Coequalizer(B, A Presheaf, u, v Map) (Q Presheaf, q Map) {
	Q = Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	q = make(Map, C.Objects)
	for c := 0; c < C.Objects; c++ {
		parent := make([]int, A.Size[c])
		for x := range parent {
			parent[x] = x
		}
		var find func(int) int
		find = func(x int) int {
			for parent[x] != x {
				parent[x] = parent[parent[x]]
				x = parent[x]
			}
			return x
		}
		for b := 0; b < B.Size[c]; b++ {
			parent[find(u[c][b])] = find(v[c][b])
		}
		class := map[int]int{}
		q[c] = make([]int, A.Size[c])
		for x := 0; x < A.Size[c]; x++ {
			r := find(x)
			if _, ok := class[r]; !ok {
				class[r] = Q.Size[c]
				Q.Size[c]++
			}
			q[c][x] = class[r]
		}
	}
	for f := range C.Dom {
		d, c := C.Dom[f], C.Cod[f]
		Q.Act[f] = make([]int, Q.Size[c])
		for x := 0; x < A.Size[c]; x++ {
			Q.Act[f][q[c][x]] = q[d][A.Act[f][x]]
		}
	}
	return Q, q
}

// SameRelation reports whether r1, r2: R -> P and s1, s2: S -> P give the
// same set of pairs at each stage.
func (C *Cat) SameRelation(P, R Presheaf, r1, r2 Map, S Presheaf, s1, s2 Map) bool {
	for c := 0; c < C.Objects; c++ {
		a, b := map[[2]int]bool{}, map[[2]int]bool{}
		for z := 0; z < R.Size[c]; z++ {
			a[[2]int{r1[c][z], r2[c][z]}] = true
		}
		for z := 0; z < S.Size[c]; z++ {
			b[[2]int{s1[c][z], s2[c][z]}] = true
		}
		if len(a) != len(b) {
			return false
		}
		for k := range a {
			if !b[k] {
				return false
			}
		}
	}
	return true
}
