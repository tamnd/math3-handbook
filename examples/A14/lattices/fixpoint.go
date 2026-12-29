package lattices

// IsMonotone reports whether the map f of p to itself preserves the order.
func (p *Poset) IsMonotone(f []int) bool {
	for a := range p.N {
		for b := range p.N {
			if p.Leq[a][b] && !p.Leq[f[a]][f[b]] {
				return false
			}
		}
	}
	return true
}

// FixedPoints returns the elements x with f(x) = x, in increasing order of their numbers.
func FixedPoints(f []int) []int {
	var out []int
	for x, y := range f {
		if x == y {
			out = append(out, x)
		}
	}
	return out
}

// Bottom returns the least element of p, and false if p has none.
func (p *Poset) Bottom() (int, bool) {
	for b := range p.N {
		least := true
		for x := range p.N {
			if !p.Leq[b][x] {
				least = false
				break
			}
		}
		if least {
			return b, true
		}
	}
	return -1, false
}

// LeastFixedPoint returns the least fixed point of a monotone map f of a finite lattice with a least element, and the
// chain 0, f(0), f(f(0)), ... that reaches it. The chain increases, and in a finite set it stops.
func (p *Poset) LeastFixedPoint(f []int) (int, []int) {
	// region kleene
	x, _ := p.Bottom()
	chain := []int{x}
	for f[x] != x {
		x = f[x]
		chain = append(chain, x)
	}
	return x, chain
	// endregion
}

// TarskiLeast returns the meet of the elements x with f(x) <= x, computed as the element below all of them that is
// above every other such lower bound. It returns false if this meet does not exist.
func (p *Poset) TarskiLeast(f []int) (int, bool) {
	var pre []int
	for x := range p.N {
		if p.Leq[f[x]][x] {
			pre = append(pre, x)
		}
	}
	return p.Inf(pre)
}

// Inf returns the greatest lower bound of the set s, and false if s has none.
func (p *Poset) Inf(s []int) (int, bool) {
	var lower []int
	for x := range p.N {
		ok := true
		for _, y := range s {
			if !p.Leq[x][y] {
				ok = false
				break
			}
		}
		if ok {
			lower = append(lower, x)
		}
	}
	for _, g := range lower {
		top := true
		for _, x := range lower {
			if !p.Leq[x][g] {
				top = false
				break
			}
		}
		if top {
			return g, true
		}
	}
	return -1, false
}

// EvenIteration returns the sets X_0, X_1, ..., X_k for the map X -> {0} u (X + 2) on the subsets of {0, ..., m - 1}
// that starts from the empty set, cut at m. A set is a bit mask, and the list stops when the set stops changing.
func EvenIteration(m int) []uint64 {
	mask := uint64(1)<<m - 1
	x := uint64(0)
	out := []uint64{x}
	for {
		y := (1 | x<<2) & mask
		if y == x {
			return out
		}
		x = y
		out = append(out, x)
	}
}
