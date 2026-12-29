package lattices

// A Boolean function of n variables is stored as a bit mask f over the 2^n points of {0, 1}^n: the point x, read as
// a number whose bit i is the value of the variable i, has the value f>>x & 1.

// IsMonotoneBool reports whether f(x) <= f(y) whenever x <= y in each coordinate. It suffices to test the pairs x < y
// that differ in one coordinate.
func IsMonotoneBool(n int, f uint64) bool {
	for x := range 1 << n {
		for i := range n {
			if x>>i&1 == 0 && f>>x&1 == 1 && f>>(x|1<<i)&1 == 0 {
				return false
			}
		}
	}
	return true
}

// MonotoneFunctions returns the monotone Boolean functions of n variables, for n <= 4. Their number is the
// Dedekind number of n, and the two constant functions are among them.
func MonotoneFunctions(n int) []uint64 {
	// region monotone
	var out []uint64
	for f := range uint64(1) << (1 << n) {
		if IsMonotoneBool(n, f) {
			out = append(out, f)
		}
	}
	return out
	// endregion
}

// FreeDistributive returns the elements of the free distributive lattice on n generators, as the monotone Boolean
// functions of n variables other than the two constants. The generator i is the function x -> x_i.
func FreeDistributive(n int) []uint64 {
	var out []uint64
	top := uint64(1)<<(1<<n) - 1
	for _, f := range MonotoneFunctions(n) {
		if f != 0 && f != top {
			out = append(out, f)
		}
	}
	return out
}

// Projection returns the Boolean function x -> x_i of n variables.
func Projection(n, i int) uint64 {
	var f uint64
	for x := range 1 << n {
		if x>>i&1 == 1 {
			f |= 1 << x
		}
	}
	return f
}

// Subspaces returns the subspaces of the vector space of dimension n over the field with two elements. A vector is
// a number below 2^n, and a subspace is the bit mask of its vectors: it contains 0 and is closed under addition,
// which is the exclusive or of the numbers.
func Subspaces(n int) []uint64 {
	var out []uint64
	for s := uint64(1); s < 1<<(1<<n); s += 2 { // bit 0 set: the subspace contains 0
		closed := true
		for u := range 1 << n {
			for v := range 1 << n {
				if s>>u&1 == 1 && s>>v&1 == 1 && s>>(u^v)&1 == 0 {
					closed = false
				}
			}
		}
		if closed {
			out = append(out, s)
		}
	}
	return out
}

// SubgroupOf returns the subgroup of g that the given elements generate, as a bit mask over the indices of g.
func SubgroupOf(g []Perm, gens ...Perm) uint {
	if len(gens) == 0 {
		return 1 // the identity comes first in g
	}
	index := map[string]int{}
	for i, p := range g {
		index[key(p)] = i
	}
	var s uint
	for _, h := range Generate(gens...) {
		s |= 1 << index[key(h)]
	}
	return s
}

// V4 returns the Klein four-group as permutations of {0, 1, 2, 3}.
func V4() []Perm { return Generate(Perm{1, 0, 3, 2}, Perm{2, 3, 0, 1}) }
