package quotients

// Presentation is a presheaf P as a quotient of sums of representables.
// A is the sum of y(c) over the elements (c, x) of P, and e: A -> P sends
// the arrow g: d -> c of the summand of x to x·g. B is the sum of y(d) over
// the triples (c, x, f) with x in P(c) and f: d -> c not an identity. On the
// summand of (c, x, f), the map U goes to the summand of (d, x·f) by the
// identity, and V goes to the summand of (c, x) by f.
type Presentation struct {
	A, B Presheaf
	E    Map
	U, V Map
	Gens [][2]int // Gens[i] = (c, x): the element of P that the summand i of A gives
	Rels [][3]int // Rels[j] = (c, x, f): the relation that the summand j of B gives
}

// Present returns the presentation of P. The test checks that the
// coequalizer of U and V is P, through the map that e induces.
func (C *Cat) Present(P Presheaf) Presentation {
	var pr Presentation
	var ys []Presheaf
	first := make([][]int, C.Objects) // first[c][x]: the summand of A of (c, x)
	for c := 0; c < C.Objects; c++ {
		first[c] = make([]int, P.Size[c])
		for x := 0; x < P.Size[c]; x++ {
			first[c][x] = len(ys)
			ys = append(ys, C.Representable(c))
			pr.Gens = append(pr.Gens, [2]int{c, x})
		}
	}
	A, inj := C.Sum(ys)
	pr.A = A
	pr.E = make(Map, C.Objects)
	for i, cx := range pr.Gens {
		c, x := cx[0], cx[1]
		for d := 0; d < C.Objects; d++ {
			for k := range inj[i][d] {
				g := C.nth(c, d, k)
				pr.E[d] = setAt(pr.E[d], inj[i][d][k], P.Act[g][x])
			}
		}
	}
	// region relations
	var zs []Presheaf
	for c := 0; c < C.Objects; c++ {
		for x := 0; x < P.Size[c]; x++ {
			for _, f := range C.Into(c) {
				if f != C.Id[c] {
					zs = append(zs, C.Representable(C.Dom[f]))
					pr.Rels = append(pr.Rels, [3]int{c, x, f})
				}
			}
		}
	}
	B, jnj := C.Sum(zs)
	pr.B = B
	pr.U, pr.V = make(Map, C.Objects), make(Map, C.Objects)
	for j, r := range pr.Rels {
		c, x, f := r[0], r[1], r[2]
		d := C.Dom[f]
		i, i2 := first[d][P.Act[f][x]], first[c][x]
		for e := 0; e < C.Objects; e++ {
			for k := range jnj[j][e] {
				h := C.nth(d, e, k) // h: e -> d
				pr.U[e] = setAt(pr.U[e], jnj[j][e][k], inj[i][e][k])
				pr.V[e] = setAt(pr.V[e], jnj[j][e][k], inj[i2][e][C.pos(C.Comp[f][h])])
			}
		}
	}
	// endregion
	for c := 0; c < C.Objects; c++ {
		for _, m := range []*Map{&pr.E, &pr.U, &pr.V} {
			if (*m)[c] == nil {
				(*m)[c] = []int{}
			}
		}
	}
	return pr
}

// nth returns the k-th arrow d -> c, the element k of y(c)(d).
func (C *Cat) nth(c, d, k int) int {
	for _, g := range C.Into(c) {
		if C.Dom[g] == d {
			if k == 0 {
				return g
			}
			k--
		}
	}
	return None
}

// pos returns the position of the arrow g in y(Cod[g])(Dom[g]).
func (C *Cat) pos(g int) int {
	n := 0
	for _, h := range C.Into(C.Cod[g]) {
		if h == g {
			return n
		}
		if C.Dom[h] == C.Dom[g] {
			n++
		}
	}
	return None
}

func setAt(s []int, i, v int) []int {
	for len(s) <= i {
		s = append(s, -1)
	}
	s[i] = v
	return s
}
