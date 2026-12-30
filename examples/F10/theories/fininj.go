package theories

// An injection from {0, ..., m-1} to {0, ..., n-1} is a slice u of
// length m with distinct values below n.

// Injections returns all injections from m elements to n elements.
func Injections(m, n int) [][]int {
	var out [][]int
	u := make([]int, m)
	used := make([]bool, n)
	var rec func(i int)
	rec = func(i int) {
		if i == m {
			out = append(out, append([]int{}, u...))
			return
		}
		for v := 0; v < n; v++ {
			if !used[v] {
				used[v] = true
				u[i] = v
				rec(i + 1)
				used[v] = false
			}
		}
	}
	rec(0)
	return out
}

// Compose returns the map v after u.
func Compose(v, u []int) []int {
	out := make([]int, len(u))
	for i, x := range u {
		out[i] = v[x]
	}
	return out
}

// region square
// Join takes injections i from c to d and j from c to e, with c = len(i)
// = len(j), and returns b and injections i2 from d to b and j2 from e to b
// with i2 i = j2 j. The set b is d together with a copy of the elements of
// e outside the image of j, as in the condition on squares for the
// opposite of finite sets with injections.
func Join(i, j []int, d, e int) (b int, i2, j2 []int) {
	i2 = make([]int, d)
	for x := range i2 {
		i2[x] = x
	}
	j2 = make([]int, e)
	hit := make([]int, e)
	for x := range hit {
		hit[x] = -1
	}
	for x, y := range j {
		hit[y] = x
	}
	b = d
	for y := 0; y < e; y++ {
		if hit[y] >= 0 {
			j2[y] = i[hit[y]] // j(x) goes where i(x) goes
		} else {
			j2[y] = b // a new element of b
			b++
		}
	}
	return b, i2, j2
}

// endregion square

// Binom returns the binomial coefficient n choose k.
func Binom(n, k int) int {
	if k < 0 || k > n {
		return 0
	}
	r := 1
	for i := 1; i <= k; i++ {
		r = r * (n - k + i) / i
	}
	return r
}

// Matchings returns the number of partial injections between a set of m
// elements and a set of n elements: the sum over k of C(m, k) C(n, k) k!.
// It counts the patterns of equalities between an injective m-tuple and
// an injective n-tuple.
func Matchings(m, n int) int {
	total := 0
	f := 1
	for k := 0; k <= m && k <= n; k++ {
		if k > 0 {
			f *= k
		}
		total += Binom(m, k) * Binom(n, k) * f
	}
	return total
}

// Orbits returns the number of orbits of the symmetric group on N points
// on the pairs (u, v) of an injective m-tuple and an injective n-tuple.
// It applies every permutation, so it is meant for N at most 6.
func Orbits(m, n, N int) int {
	us, vs := Injections(m, N), Injections(n, N)
	perms := Injections(N, N)
	key := func(u, v []int) string { return Key(append(append([]int{}, u...), v...)...) }
	seen := map[string]bool{}
	orbits := 0
	for _, u := range us {
		for _, v := range vs {
			if seen[key(u, v)] {
				continue
			}
			orbits++
			for _, p := range perms {
				seen[key(Compose(p, u), Compose(p, v))] = true
			}
		}
	}
	return orbits
}

// Increasing returns the strictly increasing maps from m elements to n
// elements, the embeddings of finite linear orders.
func Increasing(m, n int) [][]int {
	var out [][]int
	for _, u := range Injections(m, n) {
		ok := true
		for k := 1; k < m; k++ {
			if u[k-1] >= u[k] {
				ok = false
			}
		}
		if ok {
			out = append(out, u)
		}
	}
	return out
}

// JoinOrder takes embeddings i from c to d and j from c to e of finite
// linear orders and returns b and embeddings i2, j2 into b with
// i2 i = j2 j. Between two images of c it puts first the new elements of
// d and then those of e.
func JoinOrder(i, j []int, d, e int) (b int, i2, j2 []int) {
	i2, j2 = make([]int, d), make([]int, e)
	x, y := 0, 0
	for k := 0; k <= len(i); k++ {
		di, ej := d, e // the next image of c, or the end
		if k < len(i) {
			di, ej = i[k], j[k]
		}
		for ; x < di; x++ {
			i2[x] = b
			b++
		}
		for ; y < ej; y++ {
			j2[y] = b
			b++
		}
		if k < len(i) {
			i2[x], j2[y] = b, b
			b++
			x++
			y++
		}
	}
	return b, i2, j2
}
