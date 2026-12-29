// Package stone computes with finite Boolean algebras and their Stone spaces, for Chapter 3 of A14.
//
// The Boolean algebra P(X) of the subsets of X = {0, ..., n-1} has the elements 0, ..., 2^n - 1: the element a is
// the set of the i with bit i of a set. A family of elements of P(X) is a bit mask over the 2^n elements.
package stone

// Algebra is the power set of {0, ..., N-1}.
type Algebra struct {
	N int
}

// Size returns the number of elements, 2^N.
func (b Algebra) Size() int { return 1 << b.N }

// Top returns the largest element, the whole set.
func (b Algebra) Top() int { return b.Size() - 1 }

// Complement returns the complement a' of the element a.
func (b Algebra) Complement(a int) int { return b.Top() &^ a }

// IsUltrafilter tells whether the family f is an ultrafilter: a proper filter that contains exactly one of a and a'
// for each element a.
func (b Algebra) IsUltrafilter(f uint64) bool {
	// region ultrafilter
	in := func(a int) bool { return f>>a&1 == 1 }
	if !in(b.Top()) || in(0) {
		return false
	}
	for a := range b.Size() {
		if in(a) == in(b.Complement(a)) {
			return false
		}
		for c := range b.Size() {
			if in(a) && in(c) && !in(a&c) {
				return false
			}
			if in(a) && a&c == a && !in(c) {
				return false
			}
		}
	}
	return true
	// endregion
}

// Ultrafilters returns all ultrafilters of b, found by a test of every family of elements. So N is at most 4.
func (b Algebra) Ultrafilters() []uint64 {
	var out []uint64
	for f := uint64(0); f < uint64(1)<<b.Size(); f++ {
		if b.IsUltrafilter(f) {
			out = append(out, f)
		}
	}
	return out
}

// Principal returns the principal ultrafilter of the atom {i}: the family of the sets that contain i.
func (b Algebra) Principal(i int) uint64 {
	var f uint64
	for a := range b.Size() {
		if a>>i&1 == 1 {
			f |= 1 << a
		}
	}
	return f
}

// Hom is a homomorphism of P({0, ..., M-1}) to P({0, ..., N-1}), given as the inverse image map of a function
// g from {0, ..., N-1} to {0, ..., M-1}: Hom maps a to the set of the y with g(y) in a.
type Hom struct {
	M, N int
	G    []int
}

// Apply returns the image of the element a.
func (h Hom) Apply(a int) int {
	out := 0
	for y := range h.N {
		if a>>h.G[y]&1 == 1 {
			out |= 1 << y
		}
	}
	return out
}

// Dual returns the dual map h* of an ultrafilter v of the target: the family of the a with h(a) in v.
func (h Hom) Dual(v uint64) uint64 {
	var u uint64
	for a := range 1 << h.M {
		if v>>h.Apply(a)&1 == 1 {
			u |= 1 << a
		}
	}
	return u
}

// Generated returns the size of the subalgebra of P({0, ..., n-1}) that the elements gens generate, found by
// closing the set under union, intersection and complement.
func Generated(n int, gens []int) int {
	b := Algebra{n}
	in := make([]bool, b.Size())
	in[0], in[b.Top()] = true, true
	for _, g := range gens {
		in[g] = true
	}
	for changed := true; changed; {
		changed = false
		for a := range b.Size() {
			for c := range b.Size() {
				if !in[a] || !in[c] {
					continue
				}
				for _, d := range []int{a | c, a & c, b.Complement(a)} {
					if !in[d] {
						in[d], changed = true, true
					}
				}
			}
		}
	}
	count := 0
	for _, ok := range in {
		if ok {
			count++
		}
	}
	return count
}

// Pieces returns the left ends of the 2^n intervals of step n of the Cantor set, in units of 3^-n, in increasing
// order. The interval with left end L is [L/3^n, (L+1)/3^n].
func Pieces(n int) []int {
	ends := []int{0}
	for range n {
		var next []int
		for _, l := range ends {
			next = append(next, 3*l, 3*l+2)
		}
		ends = next
	}
	return ends
}

// Piece returns the left end, in units of 3^-n, of the image of the cylinder [t] under the map of the Cantor cube
// onto the Cantor set that sends x to the sum of 2 x_k 3^-(k+1). The word t has the length n.
func Piece(t []int) int {
	l := 0
	for _, d := range t {
		l = 3*l + 2*d
	}
	return l
}
