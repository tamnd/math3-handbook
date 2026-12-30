package lattices

// Table holds the join and the meet of each pair of elements of a finite lattice.
type Table struct {
	N          int
	Join, Meet [][]int
}

// Tables returns the join and meet tables of p, and false if p is not a lattice.
func (p *Poset) Tables() (*Table, bool) {
	t := &Table{N: p.N, Join: make([][]int, p.N), Meet: make([][]int, p.N)}
	for a := range p.N {
		t.Join[a] = make([]int, p.N)
		t.Meet[a] = make([]int, p.N)
		for b := range p.N {
			j, ok1 := p.Join(a, b)
			m, ok2 := p.Meet(a, b)
			if !ok1 || !ok2 {
				return nil, false
			}
			t.Join[a][b], t.Meet[a][b] = j, m
		}
	}
	return t, true
}

func (t *Table) leq(a, b int) bool { return t.Join[a][b] == b }

// IsModular reports whether x ∨ (y ∧ z) = (x ∨ y) ∧ z for all x <= z and all y.
func (t *Table) IsModular() bool {
	// region modular
	for x := range t.N {
		for z := range t.N {
			if !t.leq(x, z) {
				continue
			}
			for y := range t.N {
				if t.Join[x][t.Meet[y][z]] != t.Meet[t.Join[x][y]][z] {
					return false
				}
			}
		}
	}
	return true
	// endregion
}

// IsDistributive reports whether x ∧ (y ∨ z) = (x ∧ y) ∨ (x ∧ z) for all x, y and z.
func (t *Table) IsDistributive() bool {
	for x := range t.N {
		for y := range t.N {
			for z := range t.N {
				if t.Meet[x][t.Join[y][z]] != t.Join[t.Meet[x][y]][t.Meet[x][z]] {
					return false
				}
			}
		}
	}
	return true
}

// FindN5 returns five elements o, a, b, c, i that form a pentagon sublattice, with o < a < b < i, o < c < i,
// a ∨ c = b ∨ c = i and a ∧ c = b ∧ c = o. It returns nil if there are none.
func (t *Table) FindN5() []int {
	// region find-n5
	for a := range t.N {
		for b := range t.N {
			if a == b || !t.leq(a, b) {
				continue // we need a < b
			}
			for c := range t.N {
				i, o := t.Join[a][c], t.Meet[b][c]
				if t.Join[b][c] == i && t.Meet[a][c] == o && i != b && o != a && c != i && c != o {
					return []int{o, a, b, c, i}
				}
			}
		}
	}
	return nil
	// endregion
}

// FindM3 returns five elements o, a, b, c, i that form a diamond sublattice: a, b and c are distinct, the join of any
// two of them is i and the meet of any two is o. It returns nil if there are none.
func (t *Table) FindM3() []int {
	for a := range t.N {
		for b := a + 1; b < t.N; b++ {
			i, o := t.Join[a][b], t.Meet[a][b]
			if i == a || i == b {
				continue // a and b are comparable
			}
			for c := b + 1; c < t.N; c++ {
				if t.Join[a][c] == i && t.Join[b][c] == i && t.Meet[a][c] == o && t.Meet[b][c] == o {
					return []int{o, a, b, c, i}
				}
			}
		}
	}
	return nil
}

// CountLattices returns the number of lattices with n elements up to isomorphism, and how many of them are modular
// and distributive. For n >= 2 a lattice is a bottom, a top and an ordered set of n - 2 elements between them. The
// search lists the ordered sets on n - 2 elements in which i < j implies i comes before j, keeps those that give a
// lattice, and keeps one lattice of each isomorphism class by a canonical code.
func CountLattices(n int) (all, modular, distributive int) {
	if n <= 1 {
		return 1, 1, 1
	}
	k := n - 2
	below := make([]uint, k) // below[j] is the set of interior elements strictly below j
	seen := map[uint64]bool{}
	var rec func(j int)
	rec = func(j int) {
		if j == k {
			// region count
			p := withBounds(k, below)
			t, ok := p.Tables()
			if !ok {
				return
			}
			c := canonical(k, below)
			if seen[c] {
				return
			}
			seen[c] = true
			all++
			if t.IsModular() {
				modular++
			}
			if t.IsDistributive() {
				distributive++
			}
			// endregion
			return
		}
		for s := uint(0); s < 1<<j; s++ {
			closed := true // s must contain everything below its elements
			for i := range j {
				if s>>i&1 == 1 && below[i]&^s != 0 {
					closed = false
				}
			}
			if closed {
				below[j] = s
				rec(j + 1)
			}
		}
	}
	rec(0)
	return
}

// withBounds builds the ordered set 0 < interior < k + 1; the interior element i becomes i + 1.
func withBounds(k int, below []uint) *Poset {
	p, _ := New(k+2, func(a, b int) bool {
		switch {
		case a == b || a == 0 || b == k+1:
			return true
		case b == 0 || a == k+1:
			return false
		}
		return below[b-1]>>(a-1)&1 == 1
	})
	return p
}

// canonical returns the least code of the order on the interior over all renumberings of its elements.
func canonical(k int, below []uint) uint64 {
	perm := make([]int, k)
	for i := range perm {
		perm[i] = i
	}
	best := ^uint64(0)
	var rec func(m int)
	rec = func(m int) {
		if m == k {
			var c uint64
			for a := range k {
				for b := range k {
					if below[b]>>a&1 == 1 {
						c |= 1 << (perm[a]*k + perm[b])
					}
				}
			}
			best = min(best, c)
			return
		}
		for i := m; i < k; i++ {
			perm[m], perm[i] = perm[i], perm[m]
			rec(m + 1)
			perm[m], perm[i] = perm[i], perm[m]
		}
	}
	rec(0)
	return best
}
