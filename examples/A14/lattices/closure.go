package lattices

// Subsets of {0, ..., n - 1} are bit masks. A family of subsets is a bit mask over the 2^n subsets: bit X of the
// family is 1 when the subset X is in the family.

// IsClosureSystem reports whether the family fam of subsets of {0, ..., n - 1} is closed under all intersections.
// The intersection of the empty family is the whole set, so the whole set must be in fam. For a finite set it is
// then sufficient that fam is closed under the intersection of two members.
func IsClosureSystem(n int, fam uint64) bool {
	// region closure-system
	full := uint(1)<<n - 1
	if fam>>full&1 == 0 {
		return false
	}
	for x := uint(0); x <= full; x++ {
		for y := uint(0); y <= full; y++ {
			if fam>>x&1 == 1 && fam>>y&1 == 1 && fam>>(x&y)&1 == 0 {
				return false
			}
		}
	}
	return true
	// endregion
}

// ClosureSystems returns all closure systems on {0, ..., n - 1}. It tests all 2^(2^n) families, so n is at most 4.
func ClosureSystems(n int) []uint64 {
	if n > 4 {
		panic("lattices: ClosureSystems needs n <= 4")
	}
	var out []uint64
	m := uint(1) << n
	for fam := uint64(0); fam < 1<<m; fam++ {
		if IsClosureSystem(n, fam) {
			out = append(out, fam)
		}
	}
	return out
}

// Closure returns the closure of x for the closure system fam: the intersection of the members that contain x.
func Closure(n int, fam uint64, x uint) uint {
	full := uint(1)<<n - 1
	c := full
	for y := uint(0); y <= full; y++ {
		if fam>>y&1 == 1 && x&^y == 0 {
			c &= y
		}
	}
	return c
}

// IsClosureOperator reports whether c, given as a table of the images of all subsets, is extensive, monotone and
// idempotent.
func IsClosureOperator(n int, c []uint) bool {
	full := uint(1)<<n - 1
	for x := uint(0); x <= full; x++ {
		if x&^c[x] != 0 || c[c[x]] != c[x] {
			return false
		}
		for y := uint(0); y <= full; y++ {
			if x&^y == 0 && c[x]&^c[y] != 0 {
				return false
			}
		}
	}
	return true
}

// Fixed returns the family of the subsets x with c(x) = x.
func Fixed(n int, c []uint) uint64 {
	var fam uint64
	for x := uint(0); x < 1<<n; x++ {
		if c[x] == x {
			fam |= 1 << x
		}
	}
	return fam
}

// OperatorOf returns the table of the closure operator of the closure system fam.
func OperatorOf(n int, fam uint64) []uint {
	c := make([]uint, 1<<n)
	for x := range c {
		c[x] = Closure(n, fam, uint(x))
	}
	return c
}

// CountClosureOperators counts the closure operators on {0, ..., n - 1} directly. It lists the maps c with
// x a subset of c(x) for each x, and keeps those that are monotone and idempotent. For n = 3 there are 2^12
// such maps, so n is at most 3.
func CountClosureOperators(n int) int {
	if n > 3 {
		panic("lattices: CountClosureOperators needs n <= 3")
	}
	full := uint(1)<<n - 1
	c := make([]uint, 1<<n)
	count := 0
	var choose func(x uint)
	choose = func(x uint) {
		if x > full {
			if IsClosureOperator(n, c) {
				count++
			}
			return
		}
		// c(x) is x together with a subset of the other points.
		rest := full &^ x
		for add := rest; ; add = (add - 1) & rest {
			c[x] = x | add
			choose(x + 1)
			if add == 0 {
				break
			}
		}
	}
	choose(0)
	return count
}
