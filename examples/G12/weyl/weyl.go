// Package weyl computes the irreducible representations of a compact group
// with a finite center: the weights with their multiplicities by the quotient
// of two alternating sums, dimensions, the split of a tensor product, and the
// patterns of Gelfand and Tsetlin for U(n). All numbers are whole numbers, and
// nothing is rounded. It holds the listings of G12 Lie Groups, Chapter 9 (The
// Weyl integration and character formulas), Section 9.9.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package weyl

import "sort"

// Weight has the coordinates mu(alpha_i^vee). They belong to the basis of the
// fundamental weights. A group of rank r < 4 uses only the first r of them.
type Weight [4]int

// Group is given by the numbers Cartan[i][j] = alpha_i(alpha_j^vee) of a base.
// So row i is the root alpha_i as a Weight.
type Group struct {
	Cartan []Weight
	// Allowed tells which integral weights of the Lie algebra are weights of
	// the torus. If it is nil, then all are.
	Allowed func(Weight) bool
}

func chain(r int) []Weight {
	c := make([]Weight, r)
	for i := range c {
		c[i][i] = 2
		if i > 0 {
			c[i][i-1], c[i-1][i] = -1, -1
		}
	}
	return c
}

// SU returns the group SU(n) for n = 2, ..., 5.
func SU(n int) Group { return Group{Cartan: chain(n - 1)} }

// Sp returns the group Sp(n) for n = 1, ..., 4. The last root is long.
func Sp(n int) Group {
	c := chain(n)
	if n > 1 {
		c[n-1][n-2] = -2
	}
	return Group{Cartan: c}
}

// SO returns the group SO(m) for m = 3, ..., 9.
func SO(m int) Group {
	n := m / 2
	if m%2 == 1 { // the last root is short
		c := chain(n)
		if n > 1 {
			c[n-2][n-1] = -2
		}
		return Group{c, func(w Weight) bool { return w[n-1]%2 == 0 }}
	}
	c := chain(n - 1) // theta_1 - theta_2, ..., and then theta_{n-1} + theta_n
	last := Weight{}
	last[n-1] = 2
	if n > 2 {
		last[n-3], c[n-3][n-1] = -1, -1
	}
	return Group{append(c, last), func(w Weight) bool { return (w[n-2]+w[n-1])%2 == 0 }}
}

// G2 returns the compact connected group with the root system G2. The first
// root is short.
func G2() Group { return Group{Cartan: []Weight{{2, -1}, {-3, 2}}} }

func (g Group) rank() int { return len(g.Cartan) }

func add(a Weight, m int, b Weight) Weight {
	for i := range a {
		a[i] += m * b[i]
	}
	return a
}

// rho is the weight with rho(alpha_i^vee) = 1 for all i.
func (g Group) rho() (w Weight) {
	for i := range g.Cartan {
		w[i] = 1
	}
	return w
}

// Orbit returns the points w(nu) with the signs det(w). No reflection may fix
// nu.
//
// region orbit
func (g Group) Orbit(nu Weight) map[Weight]int {
	sign := map[Weight]int{nu: 1}
	queue := []Weight{nu}
	for len(queue) > 0 {
		x := queue[0]
		queue = queue[1:]
		for i, alpha := range g.Cartan {
			y := add(x, -x[i], alpha) // the reflection s_i
			if _, seen := sign[y]; !seen {
				sign[y] = -sign[x]
				queue = append(queue, y)
			}
		}
	}
	return sign
}

// endregion

// positive returns the positive roots of the base with the matrix c, each as
// its coefficients in the base. By lem:wgrp-simple-permutes the reflection s_i
// keeps all positive roots other than alpha_i positive.
func positive(c []Weight) []Weight {
	var list []Weight
	seen := map[Weight]bool{}
	visit := func(k Weight) {
		if !seen[k] {
			seen[k] = true
			list = append(list, k)
		}
	}
	for i := range c {
		visit(unit(i))
	}
	for n := 0; n < len(list); n++ {
		for i := range c {
			if k := list[n]; k != unit(i) {
				value := 0 // of the root at alpha_i^vee
				for j := range c {
					value += k[j] * c[j][i]
				}
				k[i] -= value
				visit(k)
			}
		}
	}
	return list
}

func unit(i int) (e Weight) {
	e[i] = 1
	return e
}

// PositiveRoots returns the positive roots as weights.
func (g Group) PositiveRoots() []Weight {
	var roots []Weight
	for _, k := range positive(g.Cartan) {
		var w Weight
		for i, alpha := range g.Cartan {
			w = add(w, k[i], alpha)
		}
		roots = append(roots, w)
	}
	return roots
}

// coroots returns the coroots of the positive roots by their coefficients in
// the base of the alpha_i^vee. They form a root system with the transposed
// matrix.
func (g Group) coroots() []Weight {
	t := make([]Weight, g.rank())
	for i := range t {
		for j := range t {
			t[i][j] = g.Cartan[j][i]
		}
	}
	return positive(t)
}

func dot(a, b Weight) int {
	s := 0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

// Dimension is the Weyl dimension formula.
func (g Group) Dimension(lambda Weight) int {
	num, den := 1, 1
	for _, k := range g.coroots() {
		num *= dot(k, add(lambda, 1, g.rho()))
		den *= dot(k, g.rho())
	}
	return num / den
}

// level is the sum of the values mu(alpha^vee) over the positive roots. It
// grows by 2 when a root of the base is added.
func (g Group) level() Weight {
	var l Weight
	for _, k := range g.coroots() {
		l = add(l, 1, k)
	}
	return l
}

// descending sorts the keys of m, larger levels first.
func (g Group) descending(m map[Weight]int) []Weight {
	l := g.level()
	keys := make([]Weight, 0, len(m))
	for w := range m {
		keys = append(keys, w)
	}
	sort.Slice(keys, func(i, j int) bool {
		a, b := keys[i], keys[j]
		if x, y := dot(l, a), dot(l, b); x != y {
			return x > y
		}
		for k := range a {
			if a[k] != b[k] {
				return a[k] > b[k]
			}
		}
		return false
	})
	return keys
}

// Character returns the weights of V(lambda) with their multiplicities. The
// weight lambda must be dominant.
//
// region character
func (g Group) Character(lambda Weight) map[Weight]int {
	n := map[Weight]int{} // the numerator times e^(-rho)
	for x, sign := range g.Orbit(add(lambda, 1, g.rho())) {
		n[add(x, -1, g.rho())] = sign
	}
	for _, alpha := range g.PositiveRoots() {
		n = g.divide(n, alpha)
	}
	return n
}

// divide returns n/(1 - e^(-alpha)).
func (g Group) divide(n map[Weight]int, alpha Weight) map[Weight]int {
	q := map[Weight]int{}
	done := map[Weight]bool{}
	for _, x := range g.descending(n) {
		for sum := 0; !done[x]; x = add(x, -1, alpha) {
			done[x] = true
			sum += n[x] // the sum of n over x, x + alpha, x + 2 alpha, ...
			if sum == 0 {
				break
			}
			q[x] = sum
		}
	}
	return q
}

// endregion

// Tensor returns the highest weights of the irreducible parts of the tensor
// product of V(lambda) and V(mu), with their multiplicities.
//
// region tensor
func (g Group) Tensor(lambda, mu Weight) map[Weight]int {
	parts := map[Weight]int{}
	for nu, m := range g.Character(lambda) {
		x := add(add(mu, 1, nu), 1, g.rho())
		if sign := g.toChamber(&x); sign != 0 {
			x = add(x, -1, g.rho())
			parts[x] += sign * m
			if parts[x] == 0 {
				delete(parts, x)
			}
		}
	}
	return parts
}

// toChamber moves x into the open chamber and returns det(w) of the element
// that was used, or 0 if x lies on a mirror.
func (g Group) toChamber(x *Weight) int {
	sign := 1
	for i := 0; i < len(g.Cartan); i++ {
		switch {
		case x[i] == 0:
			return 0
		case x[i] < 0:
			*x = add(*x, -x[i], g.Cartan[i])
			sign, i = -sign, -1 // start again
		}
	}
	return sign
}

// endregion

// Split writes a character as a sum of irreducible ones by taking off the
// highest weights. It is slower than Tensor and serves as a test.
func (g Group) Split(character map[Weight]int) map[Weight]int {
	rest := map[Weight]int{}
	for w, m := range character {
		rest[w] = m
	}
	parts := map[Weight]int{}
	for len(rest) > 0 {
		top := g.descending(rest)[0]
		m := rest[top]
		parts[top] = m
		for w, k := range g.Character(top) {
			rest[w] -= m * k
			if rest[w] == 0 {
				delete(rest, w)
			}
		}
	}
	return parts
}

// Count returns how many irreducible representations have a dimension of at
// most bound. The dimension grows with each coordinate, so the search stops.
func (g Group) Count(bound int) int {
	total := 0
	var search func(i int, w Weight)
	search = func(i int, w Weight) {
		if i == g.rank() {
			if g.Allowed == nil || g.Allowed(w) {
				total++
			}
			return
		}
		for ; g.Dimension(w) <= bound; w[i]++ {
			search(i+1, w)
		}
	}
	search(0, Weight{})
	return total
}
