// Package cocycle computes with the 3-cocycles of Chapter 1 of F14. A
// finite group is given by its multiplication table, with the neutral
// element 0. A map from G × G × G to the roots of unity of order m is
// given by its exponents modulo m. The package checks the pentagon, forms
// coboundaries, and computes the invariant N of a cocycle on a cyclic group.
package cocycle

// Group is the multiplication table of a finite group: g[a][b] is the
// product ab, and 0 is the neutral element.
type Group [][]int

// Map3 is a map G × G × G → Z/m, the exponents of roots of unity.
type Map3 func(a, b, c int) int

// Cyclic returns the group Z/n with addition.
func Cyclic(n int) Group {
	g := make(Group, n)
	for a := range g {
		g[a] = make([]int, n)
		for b := range g[a] {
			g[a][b] = (a + b) % n
		}
	}
	return g
}

// Routes returns the exponents of the long and of the short route of the
// pentagon at (a, b, c, d), before the reduction modulo m.
func Routes(g Group, w Map3, a, b, c, d int) (long, short int) {
	// region pentagon
	ab, bc, cd := g[a][b], g[b][c], g[c][d]
	long = w(a, b, c) + w(a, bc, d) + w(b, c, d)
	short = w(ab, c, d) + w(a, b, cd)
	// endregion
	return long, short
}

// Pentagon reports whether the two routes agree modulo m for all a, b, c
// and d. If they do not, it returns the first quadruple where they differ.
func Pentagon(g Group, w Map3, m int) (bad [4]int, ok bool) {
	for a := range g {
		for b := range g {
			for c := range g {
				for d := range g {
					long, short := Routes(g, w, a, b, c, d)
					if (long-short)%m != 0 {
						return [4]int{a, b, c, d}, false
					}
				}
			}
		}
	}
	return bad, true
}

// Normalized reports whether w(a, 1, b) = 1 for all a and b.
func Normalized(g Group, w Map3, m int) bool {
	for a := range g {
		for b := range g {
			if w(a, 0, b)%m != 0 {
				return false
			}
		}
	}
	return true
}

// Carry returns the exponents of the cocycle a·κ(b, c)·k of Z/n, where κ is
// the carry of the addition modulo n.
func Carry(n, k int) Map3 {
	return func(a, b, c int) int {
		if b+c >= n {
			return a * k
		}
		return 0
	}
}

// Coboundary returns the exponents of the coboundary of the map with the
// exponents beta.
func Coboundary(g Group, beta [][]int) Map3 {
	return func(a, b, c int) int {
		return beta[b][c] + beta[a][g[b][c]] - beta[g[a][b]][c] - beta[a][b]
	}
}

// Invariant returns the exponent of N(w), the product of w(1, j, 1) over
// all j in Z/n, reduced modulo m.
func Invariant(n int, w Map3, m int) int {
	s := 0
	for j := 0; j < n; j++ {
		s += w(1%n, j, 1%n)
	}
	return ((s % m) + m) % m
}
