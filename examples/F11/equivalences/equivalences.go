// Package equivalences has the programs of F11 Chapter 3. It works with maps between finite sets
// {0, ..., n-1}. It lists the fibers of a map, runs the three tests for an equivalence (one point in each
// fiber, a left and a right inverse, one two-sided inverse), counts retract pairs, builds the total map of a
// family of maps, and lists the pullback of two maps.
//
// In a finite set two elements are equal or not, so each fiber is a finite set and the three tests become
// tests on numbers. A finite model shows examples. It proves no theorem of type theory.
package equivalences

// A map f from {0, ..., n-1} to {0, ..., m-1} is a slice f of length n with values in {0, ..., m-1}. The
// size m of the codomain is passed apart, since a slice does not record it.

// region fibers

// Fibers returns the fibers of f : {0, ..., n-1} -> {0, ..., m-1}. The entry b lists, in increasing order,
// the points x with f[x] = b. The entry is empty when b has no preimage.
func Fibers(f []int, m int) [][]int {
	out := make([][]int, m)
	for b := range out {
		out[b] = []int{}
	}
	for x, b := range f {
		out[b] = append(out[b], x)
	}
	return out
}

// ContractibleFibers reports whether every fiber of f has exactly one point. This is the finite form of
// a contractible map.
func ContractibleFibers(f []int, m int) bool {
	for _, fib := range Fibers(f, m) {
		if len(fib) != 1 {
			return false
		}
	}
	return true
}

// endregion

// Compose returns the map "first f, then g", which sends x to g[f[x]].
func Compose(f, g []int) []int {
	out := make([]int, len(f))
	for x, y := range f {
		out[x] = g[y]
	}
	return out
}

// IsIdentity reports whether f[x] = x for every x.
func IsIdentity(f []int) bool {
	for x, y := range f {
		if x != y {
			return false
		}
	}
	return true
}

// LeftInverse returns a map g : {0, ..., m-1} -> {0, ..., n-1} with g[f[x]] = x for every x, and true, if
// such a map exists. Points outside the image of f go to 0. If n = 0 and m > 0, no map into the empty set
// exists.
func LeftInverse(f []int, m int) ([]int, bool) {
	n := len(f)
	if n == 0 {
		return []int{}, m == 0
	}
	g := make([]int, m)
	seen := make([]bool, m)
	for x, b := range f {
		if seen[b] {
			return nil, false
		}
		seen[b] = true
		g[b] = x
	}
	return g, true
}

// RightInverse returns a map h : {0, ..., m-1} -> {0, ..., n-1} with f[h[b]] = b for every b, and true, if
// such a map exists. It picks the least point of each fiber.
func RightInverse(f []int, m int) ([]int, bool) {
	h := make([]int, m)
	for b, fib := range Fibers(f, m) {
		if len(fib) == 0 {
			return nil, false
		}
		h[b] = fib[0]
	}
	return h, true
}

// BiInvertible reports whether f has a left inverse and a right inverse. The two may differ as maps.
func BiInvertible(f []int, m int) bool {
	_, l := LeftInverse(f, m)
	_, r := RightInverse(f, m)
	return l && r
}

// HasInverse returns one map g that is a left and a right inverse of f, and true, if such a map exists.
func HasInverse(f []int, m int) ([]int, bool) {
	g, ok := LeftInverse(f, m)
	if !ok || len(g) != m || !IsIdentity(Compose(g, f)) {
		return nil, false
	}
	return g, true
}

// AllMaps returns the m^n maps from {0, ..., n-1} to {0, ..., m-1}, in the order of the numbers with n
// digits in base m, with the digit of 0 first.
func AllMaps(n, m int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	if m == 0 {
		return nil
	}
	var out [][]int
	f := make([]int, n)
	for {
		out = append(out, append([]int(nil), f...))
		i := 0
		for i < n && f[i] == m-1 {
			f[i] = 0
			i++
		}
		if i == n {
			return out
		}
		f[i]++
	}
}

// region count

// RetractPairs counts the pairs (s, r) with s : {0, ..., a-1} -> {0, ..., b-1},
// r : {0, ..., b-1} -> {0, ..., a-1} and r[s[x]] = x for every x.
func RetractPairs(a, b int) int {
	count := 0
	for _, s := range AllMaps(a, b) {
		for _, r := range AllMaps(b, a) {
			if IsIdentity(Compose(s, r)) {
				count++
			}
		}
	}
	return count
}

// CountEquivalences counts the maps {0, ..., n-1} -> {0, ..., n-1} with exactly one point in each fiber.
func CountEquivalences(n int) int {
	count := 0
	for _, f := range AllMaps(n, n) {
		if ContractibleFibers(f, n) {
			count++
		}
	}
	return count
}

// endregion

// Family is a family of maps g_x : P(x) -> Q(x) over the base {0, ..., k-1}, with k = len(P). The fiber
// P(x) is {0, ..., P[x]-1}, the fiber Q(x) is {0, ..., Q[x]-1}, and G[x] is the map g_x.
type Family struct {
	P, Q []int
	G    [][]int
}

// Pair is an element (x, u) of a total space: a point x of the base and a point u of the fiber over x.
type Pair struct{ X, U int }

// Total returns the points of the total space of the sizes s, in the order of the base and then the fiber.
func Total(s []int) []Pair {
	var out []Pair
	for x, size := range s {
		for u := 0; u < size; u++ {
			out = append(out, Pair{x, u})
		}
	}
	return out
}

// region tot

// Tot returns the total map (x, u) |-> (x, g_x(u)), from the total space of P to the total space of Q, as a
// map between the indices of the two lists of Total.
func (F Family) Tot() []int {
	index := map[Pair]int{}
	for i, w := range Total(F.Q) {
		index[w] = i
	}
	src := Total(F.P)
	out := make([]int, len(src))
	for i, w := range src {
		out[i] = index[Pair{w.X, F.G[w.X][w.U]}]
	}
	return out
}

// endregion

// Pullback returns the pairs (a, b) with f[a] = g[b], with a first and then b in increasing order.
func Pullback(f, g []int) [][2]int {
	var out [][2]int
	for a, fa := range f {
		for b, gb := range g {
			if fa == gb {
				out = append(out, [2]int{a, b})
			}
		}
	}
	return out
}

// Square is a commuting square of finite sets over f : {0, ..., len(f)-1} -> C and g : {0, ..., len(g)-1} -> C.
// X is {0, ..., len(P1)-1}, with the maps P1 to the domain of f and P2 to the domain of g, and
// f[P1[x]] = g[P2[x]] for every x.
type Square struct {
	F, G, P1, P2 []int
}

// Gap returns the gap map x |-> (P1[x], P2[x]) as a map into the indices of Pullback(F, G).
func (s Square) Gap() []int {
	index := map[[2]int]int{}
	for i, w := range Pullback(s.F, s.G) {
		index[w] = i
	}
	out := make([]int, len(s.P1))
	for x := range s.P1 {
		out[x] = index[[2]int{s.P1[x], s.P2[x]}]
	}
	return out
}

// FiberMapsBijective reports whether, for every a, the map x |-> P2[x] from {x : P1[x] = a} to
// {b : G[b] = F[a]} is a bijection. These are the maps on fibers in the test for a pullback square of
// Section 3.8.
func (s Square) FiberMapsBijective() bool {
	for a := range s.F {
		var src []int
		for x, p := range s.P1 {
			if p == a {
				src = append(src, s.P2[x])
			}
		}
		count := 0
		hit := make(map[int]bool)
		for b, gb := range s.G {
			if gb == s.F[a] {
				count++
				hit[b] = false
			}
		}
		if len(src) != count {
			return false
		}
		for _, b := range src {
			if done, ok := hit[b]; !ok || done {
				return false
			}
			hit[b] = true
		}
	}
	return true
}
