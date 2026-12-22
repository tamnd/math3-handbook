package series

// This file serves A9, Chapter 3, Section 3.6: the solvable algebra over F_p with no common eigenvector.

// ModMat is a square matrix with entries in F_p, stored as integers in 0, ..., p-1.
type ModMat [][]int

// ShiftAndDiag returns the p by p matrices x and y of Section 3.6 over F_p: x sends e_i to e_(i+1), with
// the index read mod p, and y sends e_i to i e_i, for i = 0, ..., p-1.
func ShiftAndDiag(p int) (ModMat, ModMat) {
	x := make(ModMat, p)
	y := make(ModMat, p)
	for i := 0; i < p; i++ {
		x[i] = make([]int, p)
		y[i] = make([]int, p)
	}
	for i := 0; i < p; i++ {
		x[(i+1)%p][i] = 1 // column i holds the image of e_i
		y[i][i] = i % p
	}
	return x, y
}

// mulMod returns ab mod p.
func mulMod(a, b ModMat, p int) ModMat {
	n := len(a)
	c := make(ModMat, n)
	for i := range c {
		c[i] = make([]int, n)
		for j := 0; j < n; j++ {
			s := 0
			for k := 0; k < n; k++ {
				s += a[i][k] * b[k][j]
			}
			c[i][j] = s % p
		}
	}
	return c
}

// BracketMod returns [a, b] = ab - ba mod p.
func BracketMod(a, b ModMat, p int) ModMat {
	ab, ba := mulMod(a, b, p), mulMod(b, a, p)
	c := make(ModMat, len(a))
	for i := range c {
		c[i] = make([]int, len(a))
		for j := range c[i] {
			c[i][j] = ((ab[i][j]-ba[i][j])%p + p) % p
		}
	}
	return c
}

// EqualMod reports whether a = b.
func EqualMod(a, b ModMat) bool {
	for i := range a {
		for j := range a[i] {
			if a[i][j] != b[i][j] {
				return false
			}
		}
	}
	return true
}

// CommonEigenvectorsMod returns the nonzero vectors v of F_p^n, with first nonzero entry 1, such that every
// matrix of ms sends v to a multiple of v. It tries all p^n vectors, so n and p must be small.
func CommonEigenvectorsMod(ms []ModMat, p int) [][]int {
	n := len(ms[0])
	var out [][]int
	v := make([]int, n)
	total := 1
	for i := 0; i < n; i++ {
		total *= p
	}
	for code := 1; code < total; code++ {
		c := code
		for i := 0; i < n; i++ {
			v[i] = c % p
			c /= p
		}
		lead := 0
		for v[lead] == 0 {
			lead++
		}
		if v[lead] != 1 {
			continue // one representative of each line
		}
		ok := true
		for _, m := range ms {
			if !isMultipleMod(applyMod(m, v, p), v, p) {
				ok = false
				break
			}
		}
		if ok {
			out = append(out, append([]int(nil), v...))
		}
	}
	return out
}

// applyMod returns mv mod p.
func applyMod(m ModMat, v []int, p int) []int {
	w := make([]int, len(v))
	for i := range m {
		s := 0
		for j := range v {
			s += m[i][j] * v[j]
		}
		w[i] = s % p
	}
	return w
}

// isMultipleMod reports whether w = t v mod p for some t, where v is nonzero.
func isMultipleMod(w, v []int, p int) bool {
	for t := 0; t < p; t++ {
		ok := true
		for i := range v {
			if (t*v[i])%p != w[i] {
				ok = false
				break
			}
		}
		if ok {
			return true
		}
	}
	return false
}
