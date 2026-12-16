package sat

// IsThreeCNF reports whether each clause of f has exactly three literals on three
// different variables.
func IsThreeCNF(f CNF) bool {
	for _, c := range f.Clauses {
		if len(c) != 3 || c[0]>>1 == c[1]>>1 || c[0]>>1 == c[2]>>1 || c[1]>>1 == c[2]>>1 {
			return false
		}
	}
	return true
}

// ToThreeSAT returns a formula with exactly three literals on different variables
// in each clause that is satisfiable exactly when f is.
func ToThreeSAT(f CNF) CNF {
	// region sat-to-three-sat
	g := CNF{N: f.N}
	fresh := func() int { g.N++; return g.N - 1 }
	add := func(c ...int) { g.Clauses = append(g.Clauses, c) }
	for _, c := range f.Clauses {
		c, taut := simplify(c)
		if taut {
			continue // a clause with x and not x is always true
		}
		switch k := len(c); {
		case k == 0: // the empty clause is false: all eight clauses on new y, z, w
			y, z, w := fresh(), fresh(), fresh()
			for s := 0; s < 8; s++ {
				add(2*y+(s&1), 2*z+(s>>1&1), 2*w+(s>>2&1))
			}
		case k == 1:
			y, z := fresh(), fresh()
			add(c[0], Pos(y), Pos(z))
			add(c[0], Pos(y), Neg(z))
			add(c[0], Neg(y), Pos(z))
			add(c[0], Neg(y), Neg(z))
		case k == 2:
			y := fresh()
			add(c[0], c[1], Pos(y))
			add(c[0], c[1], Neg(y))
		case k == 3:
			add(c...)
		default: // (l1 or l2 or y1), (not y1 or l3 or y2), ..., (not y or l(k-1) or lk)
			y := fresh()
			add(c[0], c[1], Pos(y))
			for i := 2; i < k-2; i++ {
				z := fresh()
				add(Neg(y), c[i], Pos(z))
				y = z
			}
			add(Neg(y), c[k-2], c[k-1])
		}
	}
	return g
	// endregion sat-to-three-sat
}

// simplify removes repeated literals from c and reports whether c holds a literal
// and its negation.
func simplify(c []int) ([]int, bool) {
	var out []int
	seen := map[int]bool{}
	for _, l := range c {
		if seen[l^1] {
			return nil, true
		}
		if !seen[l] {
			seen[l] = true
			out = append(out, l)
		}
	}
	return out, false
}
