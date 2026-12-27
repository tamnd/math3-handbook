package hall

import "slices"

// All returns the list of all elements of the group.
func All(t Group) []int {
	a := make([]int, len(t))
	for i := range a {
		a[i] = i
	}
	return a
}

// NormalClosure returns the smallest normal subgroup that contains s.
func NormalClosure(t Group, s []int) []int {
	seen := map[int]bool{}
	var c []int
	for _, x := range s {
		for g := range t {
			if y := t[t[g][x]][t.Inv(g)]; !seen[y] {
				seen[y] = true
				c = append(c, y)
			}
		}
	}
	return t.Generate(c)
}

// ChiefSeries returns a chief series, from the trivial subgroup to the group.
func ChiefSeries(t Group) [][]int {
	n := []int{0}
	series := [][]int{n}
	for len(n) < len(t) {
		var best []int
		for x := range t {
			if slices.Contains(n, x) {
				continue
			}
			if m := NormalClosure(t, append(slices.Clone(n), x)); best == nil || len(m) < len(best) {
				best = m
			}
		}
		n = best
		series = append(series, n)
	}
	return series
}

// Hall returns a Hall subgroup of a solvable group for the set pi of primes
// (alg:schz-hall). For a group that is not solvable it returns nil.
func Hall(t Group, pi ...int) []int {
	series := ChiefSeries(t)
	for i := 1; i < len(series); i++ {
		if len(Primes(len(series[i])/len(series[i-1]))) != 1 {
			return nil
		}
	}
	// region hall
	k := series[len(series)-1] // the whole group
	for i := len(series) - 1; i > 0; i-- {
		p := Primes(len(series[i]) / len(series[i-1]))[0]
		if !slices.Contains(pi, p) {
			k, _ = Complement(t, k, series[i], series[i-1], p)
		}
	}
	return k
	// endregion
}

// Primes returns the primes that divide n, in increasing order.
func Primes(n int) []int {
	var ps []int
	for p := 2; n > 1; p++ {
		if n%p == 0 {
			ps = append(ps, p)
			for n%p == 0 {
				n /= p
			}
		}
	}
	return ps
}

// Part returns the largest divisor of n with all its primes in pi.
func Part(n int, pi []int) int {
	m := 1
	for _, p := range pi {
		for n%p == 0 {
			n /= p
			m *= p
		}
	}
	return m
}

// Subgroups returns all subgroups. The group must be small.
func Subgroups(t Group) [][]int {
	seen := map[string]bool{key([]int{0}): true}
	list := [][]int{{0}}
	for k := 0; k < len(list); k++ {
		in := make([]bool, len(t))
		for _, x := range list[k] {
			in[x] = true
		}
		for x := range t {
			if in[x] {
				continue
			}
			h := t.Generate(append(slices.Clone(list[k]), x))
			if s := key(h); !seen[s] {
				seen[s] = true
				list = append(list, h)
			}
		}
	}
	return list
}

func key(h []int) string {
	r := make([]rune, len(h))
	for i, x := range h {
		r[i] = rune(x + 1)
	}
	return string(r)
}

// Conjugate returns g h g^-1 for a subgroup h.
func Conjugate(t Group, g int, h []int) []int {
	inv := t.Inv(g)
	c := make([]int, len(h))
	for i, x := range h {
		c[i] = t[t[g][x]][inv]
	}
	slices.Sort(c)
	return c
}

// Classes sorts a list of subgroups into classes of conjugate subgroups. The
// list must contain with a subgroup all its conjugates.
func Classes(t Group, list [][]int) [][][]int {
	seen := map[string]bool{}
	var classes [][][]int
	for _, h := range list {
		if seen[key(h)] {
			continue
		}
		var class [][]int
		for g := range t {
			c := Conjugate(t, g, h)
			if s := key(c); !seen[s] {
				seen[s] = true
				class = append(class, c)
			}
		}
		classes = append(classes, class)
	}
	return classes
}

// Contains reports whether the sorted list h contains all elements of k.
func Contains(h, k []int) bool {
	for _, x := range k {
		if _, ok := slices.BinarySearch(h, x); !ok {
			return false
		}
	}
	return true
}

// NilpotentNumber reports whether every group of order n is nilpotent, by the
// criterion of Pazderski: no prime divisor of n divides p^k - 1 for a prime
// power p^k > 1 that divides n.
func NilpotentNumber(n int) bool {
	ps := Primes(n)
	// region nilpotent
	for _, p := range ps {
		for q := p; n%q == 0; q *= p {
			for _, r := range ps {
				if (q-1)%r == 0 {
					return false
				}
			}
		}
	}
	return true
	// endregion
}
