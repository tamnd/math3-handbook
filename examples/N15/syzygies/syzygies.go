package syzygies

import "math/big"

// Kernel is a basis of the relations of degree d between the vectors g[i] of
// degree deg[i] in n variables. A relation has a polynomial of degree
// d - deg[i] in the component i. The second result is the number of products
// of the g[i] with monomials, so their rank is count - len(rel).
func Kernel(n int, g []Vec, deg []int, d int) (rel []Vec, count int) {
	s := &Space{}
	for i, v := range g {
		for _, m := range Monomials(n, d-deg[i]) {
			c := Vec{Key{i, m}: big.NewRat(1, 1)}
			count++
			if !s.Add(v.Times(m), c) {
				rel = append(rel, c)
			}
		}
	}
	return rel, count
}

// region betti

// Syzygies finds generators of the relations between the vectors g[i] of
// degree deg[i], in n variables and in all degrees up to max.
func Syzygies(n int, g []Vec, deg []int, max int) (rel []Vec, rdeg []int) {
	for d := 0; d <= max; d++ {
		old := &Space{} // the multiples of the relations of smaller degree
		for i, r := range rel {
			for _, m := range Monomials(n, d-rdeg[i]) {
				old.Add(r.Times(m), Vec{})
			}
		}
		all, _ := Kernel(n, g, deg, d)
		for _, r := range all {
			if old.Add(r, Vec{}) {
				rel, rdeg = append(rel, r), append(rdeg, d)
			}
		}
	}
	return rel, rdeg
}

// endregion

// Ranks lists the ranks 1, len(g), ... of the resolution of the quotient by
// the ideal of the polynomials g, as far as it is seen in the degrees up to max.
// The list g must have no superfluous member.
func Ranks(n int, g []Vec, deg []int, max int) []int {
	ranks := []int{1}
	for len(g) > 0 {
		ranks = append(ranks, len(g))
		g, deg = Syzygies(n, g, deg, max)
	}
	return ranks
}

// region quotient

// Quotient is the dimension c_N of the germs in n variables modulo the ideal
// of the polynomials g and modulo all monomials of degree N.
func Quotient(n int, g []Vec, N int) int {
	s, count := &Space{}, 0
	for d := 0; d < N; d++ {
		for _, m := range Monomials(n, d) {
			count++
			for _, f := range g {
				v := f.Times(m)
				for k := range v {
					if k.Degree() >= N {
						delete(v, k)
					}
				}
				s.Add(v, Vec{})
			}
		}
	}
	return count - len(s.pivot)
}

// endregion

// Dimension is the first c_N with c_N = c_(N+1), and N. It is the dimension of
// the germs modulo the ideal of g. For N > limit the result is -1.
func Dimension(n int, g []Vec, limit int) (c, N int) {
	c = Quotient(n, g, 1)
	for N = 1; N <= limit; N++ {
		next := Quotient(n, g, N+1)
		if next == c {
			return c, N
		}
		c = next
	}
	return -1, limit
}
