package fitting

// region core

// Core returns the largest normal subgroup of G in the subgroup h.
func (g *Group) Core(h Set) Set {
	for size := h.Len(); ; {
		d := make(Set, len(h))
		for x := range h {
			d[x] = h[x]
			for _, s := range g.Gens {
				d[x] = d[x] && h[g.Conj(s, x)]
			}
		}
		h = d
		if h.Len() == size {
			return h
		}
		size = h.Len()
	}
}

// PCore returns the preimage in G of O_p(G/N): the core of PN, for a Sylow
// p-subgroup P.
func (g *Group) PCore(p int, n Set) Set {
	pn, _ := g.Span(append(n.List(), g.sylow[p]...)...)
	return g.Core(pn)
}

// Fitting returns the preimage in G of the Fitting subgroup of G/N.
func (g *Group) Fitting(n Set) Set {
	f := n
	for _, p := range primes(len(g.Elems)) {
		f = g.Join(f, g.PCore(p, n))
	}
	return f
}

// Radical returns the solvable radical of G, the last member of the Fitting
// series 1 < F(G) < ...
func (g *Group) Radical() Set {
	r := g.One()
	for {
		f := g.Fitting(r)
		if f.Len() == r.Len() {
			return r
		}
		r = f
	}
}

// endregion

// One returns the trivial subgroup.
func (g *Group) One() Set {
	s, _ := g.Span()
	return s
}

// Minimal returns the subgroups M of c, normal in G, such that M/N is a
// minimal normal subgroup of G/N. Here N and c are normal, and N < c.
func (g *Group) Minimal(n, c Set) (ms []Set) {
	var all []Set
	seen := make(Set, len(n))
	for x := range c {
		if !c[x] || n[x] || seen[x] {
			continue
		}
		for _, y := range g.Class(x) {
			seen[y] = true
		}
		all = append(all, g.Join(n, g.Closure(g.Gens, x)))
	}
	for i, m := range all {
		small := true
		for j, k := range all {
			// Of equal subgroups the first one stays.
			small = small && (!k.In(m) || m.In(k) && i <= j)
		}
		if small {
			ms = append(ms, m)
		}
	}
	return ms
}

// region star

// Layer returns E(G), the derived subgroup of S, where S/Z is the product of
// the minimal normal subgroups of G/Z in C/Z, C = C_G(F) and Z = the
// intersection of C and F.
func (g *Group) Layer() Set {
	f := g.Fitting(g.One())
	c := g.Centralizer(f)
	z := Meet(c, f)
	return g.Derived(g.Join(append(g.Minimal(z, c), z)...))
}

// Star returns the generalized Fitting subgroup F^*(G) = E(G)F(G).
func (g *Group) Star() Set { return g.Join(g.Layer(), g.Fitting(g.One())) }

// endregion

// Socle returns the subgroup that the minimal normal subgroups generate.
func (g *Group) Socle() Set {
	return g.Join(append(g.Minimal(g.One(), g.All()), g.One())...)
}

// Components returns the components of G: the subgroups M' for the minimal
// normal subgroups M/Z(E) of E/Z(E), where E is the layer.
func (g *Group) Components() (ks []Set) {
	e := g.Layer()
	_, gens := g.Span(e.List()...)
	z := Meet(e, g.Centralizer(e))
	inner := *g
	inner.Gens = gens
	for _, m := range inner.Minimal(z, e) {
		ks = append(ks, g.Derived(m))
	}
	return ks
}
