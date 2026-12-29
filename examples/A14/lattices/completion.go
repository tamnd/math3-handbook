package lattices

// Upper returns the set of the upper bounds of a, where a is a bit mask over the elements of p.
func (p *Poset) Upper(a uint) uint {
	var u uint
	for x := range p.N {
		ok := true
		for y := range p.N {
			if a>>y&1 == 1 && !p.Leq[y][x] {
				ok = false
				break
			}
		}
		if ok {
			u |= 1 << x
		}
	}
	return u
}

// Lower returns the set of the lower bounds of a.
func (p *Poset) Lower(a uint) uint { return p.Dual().Upper(a) }

// Cuts returns the subsets a of p with a = Lower(Upper(a)). Ordered by inclusion, they form the Dedekind-MacNeille
// completion of p. The search tests all 2^N subsets, so N is small.
func (p *Poset) Cuts() []uint {
	// region cuts
	var out []uint
	for a := uint(0); a < 1<<p.N; a++ {
		if p.Lower(p.Upper(a)) == a {
			out = append(out, a)
		}
	}
	return out
	// endregion
}

// Antichain returns the ordered set of n elements with no two comparable.
func Antichain(n int) *Poset {
	p, _ := New(n, func(i, j int) bool { return i == j })
	return p
}
