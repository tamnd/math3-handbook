package lattices

// JoinIrreducibles returns the join-irreducible elements of the finite lattice t: the elements j other than the
// bottom such that j = a ∨ b implies j = a or j = b.
func (t *Table) JoinIrreducibles() []int {
	var out []int
	for j := range t.N {
		if t.isBottom(j) {
			continue
		}
		irreducible := true
		for a := range t.N {
			for b := range t.N {
				if t.Join[a][b] == j && a != j && b != j {
					irreducible = false
				}
			}
		}
		if irreducible {
			out = append(out, j)
		}
	}
	return out
}

func (t *Table) isBottom(j int) bool {
	for a := range t.N {
		if t.Meet[a][j] != j {
			return false
		}
	}
	return true
}

// PrimeFilters returns the prime filters of the finite lattice t as bit masks over its elements. A prime filter is
// a nonempty proper subset F that is closed upward and under meets, such that a ∨ b in F implies a in F or b in F.
// The search tests every subset, so t may have at most 24 elements.
func (t *Table) PrimeFilters() []uint {
	// region prime-filters
	full := uint(1)<<t.N - 1
	var out []uint
	for f := uint(1); f < full; f++ {
		in := func(a int) bool { return f>>a&1 == 1 }
		ok := true
		for a := 0; a < t.N && ok; a++ {
			for b := 0; b < t.N && ok; b++ {
				switch {
				case in(a) && t.leq(a, b) && !in(b): // not closed upward
					ok = false
				case in(a) && in(b) && !in(t.Meet[a][b]): // not closed under meets
					ok = false
				case in(t.Join[a][b]) && !in(a) && !in(b): // not prime
					ok = false
				}
			}
		}
		if ok {
			out = append(out, f)
		}
	}
	return out
	// endregion
}

// Represent returns, for each element a, the set of prime filters that contain a, as a bit mask over the list pf.
func Represent(t *Table, pf []uint) []uint {
	// region represent
	r := make([]uint, t.N)
	for a := range t.N {
		for k, f := range pf {
			if f>>a&1 == 1 {
				r[a] |= 1 << k
			}
		}
	}
	return r
	// endregion
}
