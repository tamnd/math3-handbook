package finitetopos

// region functional
// FunctionalRelations counts the relations R ⊆ A × B, for |A| = a and
// |B| = b, and among them the relations in which each element of A has
// exactly one partner. These are the graphs of the functions A -> B.
func FunctionalRelations(a, b int) (all, functional int) {
	for R := 0; R < 1<<(a*b); R++ {
		all++
		ok := true
		for x := 0; x < a; x++ {
			partners := 0
			for y := 0; y < b; y++ {
				partners += R >> (x*b + y) & 1
			}
			if partners != 1 {
				ok = false
			}
		}
		if ok {
			functional++
		}
	}
	return all, functional
}

// endregion functional

// region coequalizer
// InverseImage returns f^{-1}(S) as a bit mask, for a function f given by
// its list of values and a set S given as a bit mask.
func InverseImage(f []int, S int) int {
	out := 0
	for x, y := range f {
		if S>>y&1 == 1 {
			out |= 1 << x
		}
	}
	return out
}

// EqualizerOfInverseImages returns the sets S ⊆ Y, with |Y| = ny, such that
// f^{-1}(S) = g^{-1}(S), and the nonempty ones that are minimal among them.
func EqualizerOfInverseImages(ny int, f, g []int) (eq, atoms []int) {
	for S := 0; S < 1<<ny; S++ {
		if InverseImage(f, S) == InverseImage(g, S) {
			eq = append(eq, S)
		}
	}
	for _, S := range eq {
		if S == 0 {
			continue
		}
		minimal := true
		for _, T := range eq {
			if T != 0 && T != S && T&^S == 0 {
				minimal = false
			}
		}
		if minimal {
			atoms = append(atoms, S)
		}
	}
	return eq, atoms
}

// endregion coequalizer

// Classes returns the classes of the smallest equivalence relation on
// 0, ..., ny-1 with f(x) ~ g(x) for each x, as bit masks.
func Classes(ny int, f, g []int) []int {
	rep := make([]int, ny)
	for y := range rep {
		rep[y] = y
	}
	var find func(int) int
	find = func(y int) int {
		if rep[y] != y {
			rep[y] = find(rep[y])
		}
		return rep[y]
	}
	for x := range f {
		rep[find(f[x])] = find(g[x])
	}
	seen := map[int]int{}
	var out []int
	for y := 0; y < ny; y++ {
		r := find(y)
		if _, ok := seen[r]; !ok {
			seen[r] = len(out)
			out = append(out, 0)
		}
		out[seen[r]] |= 1 << y
	}
	return out
}
