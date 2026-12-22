package sl2

// This file serves A9, Chapter 2, Section 2.8: the polynomials of degree m in x and y over F_p.

// PolyMod returns the matrices of e = x d/dy, h = x d/dx - y d/dy and f = y d/dx over F_p on the
// monomials x^(m-i) y^i, for i = 0, ..., m.
func PolyMod(m, p int) (e, h, f [][]int) {
	zero := func() [][]int {
		a := make([][]int, m+1)
		for i := range a {
			a[i] = make([]int, m+1)
		}
		return a
	}
	e, h, f = zero(), zero(), zero()
	for i := 0; i <= m; i++ {
		h[i][i] = ((m-2*i)%p + p) % p
		if i > 0 {
			e[i-1][i] = i % p
		}
		if i < m {
			f[i+1][i] = (m - i) % p
		}
	}
	return e, h, f
}

// span reduces the vectors over F_p to a basis in echelon form.
func span(vs [][]int, p int) [][]int {
	var basis [][]int
	for _, v := range vs {
		w := append([]int(nil), v...)
		for _, b := range basis {
			l := lead(b)
			for c := w[l]; c != 0; c = w[l] {
				for j := range w {
					w[j] = ((w[j]-c*b[j])%p + p) % p
				}
			}
		}
		if l := lead(w); l < len(w) {
			inv := 1
			for inv*w[l]%p != 1 {
				inv++
			}
			for j := range w {
				w[j] = w[j] * inv % p
			}
			basis = append(basis, w)
		}
	}
	return basis
}

func lead(v []int) int {
	for i, x := range v {
		if x != 0 {
			return i
		}
	}
	return len(v)
}

// Generated returns the dimension of the submodule that v generates under the matrices ms over F_p.
func Generated(v []int, p int, ms ...[][]int) int {
	basis := span([][]int{v}, p)
	for {
		all := append([][]int(nil), basis...)
		for _, b := range basis {
			for _, m := range ms {
				w := make([]int, len(b))
				for i := range w {
					for j := range b {
						w[i] = (w[i] + m[i][j]*b[j]) % p
					}
				}
				all = append(all, w)
			}
		}
		next := span(all, p)
		if len(next) == len(basis) {
			return len(basis)
		}
		basis = next
	}
}
