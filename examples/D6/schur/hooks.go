package schur

// A QPoly is a polynomial in one variable q, as the list of its
// coefficients from q^0 up.
type QPoly []int64

func (a QPoly) trim() QPoly {
	for len(a) > 0 && a[len(a)-1] == 0 {
		a = a[:len(a)-1]
	}
	return a
}

// Mul returns the product a·b.
func (a QPoly) Mul(b QPoly) QPoly {
	if len(a) == 0 || len(b) == 0 {
		return nil
	}
	r := make(QPoly, len(a)+len(b)-1)
	for i, x := range a {
		for j, y := range b {
			r[i+j] += x * y
		}
	}
	return r.trim()
}

// Div returns a/b and reports whether the division is exact. The constant
// term of b must be 1.
func (a QPoly) Div(b QPoly) (QPoly, bool) {
	a = append(QPoly(nil), a.trim()...)
	b = b.trim()
	if len(b) == 0 || b[0] != 1 {
		panic("schur: the divisor must have constant term 1")
	}
	if len(a) == 0 {
		return nil, true
	}
	if len(a) < len(b) {
		return nil, false
	}
	q := make(QPoly, len(a)-len(b)+1)
	for i := range q {
		q[i] = a[i]
		for j := 1; j < len(b) && j <= i; j++ {
			q[i] -= b[j] * q[i-j]
		}
	}
	return q, q.Mul(b).Equal(a)
}

// Equal reports whether a and b are the same polynomial.
func (a QPoly) Equal(b QPoly) bool {
	a, b = a.trim(), b.trim()
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

// QInt returns [m]_q = 1 + q + ... + q^{m-1}, with [0]_q = 0.
func QInt(m int) QPoly {
	if m <= 0 {
		return nil
	}
	r := make(QPoly, m)
	for i := range r {
		r[i] = 1
	}
	return r
}

// N returns n(λ), the sum of (i - 1)λ_i.
func (l Partition) N() int {
	s := 0
	for i := 1; i <= len(l); i++ {
		s += (i - 1) * l.Part(i)
	}
	return s
}

// Hook returns the hook length (λ_i - j) + (λ'_j - i) + 1 of the cell (i, j).
func (l Partition) Hook(i, j int) int {
	return l.Part(i) - j + l.Conjugate().Part(j) - i + 1
}

// PrincipalByTableaux returns s_λ(1, q, ..., q^{n-1}). A tableau with the
// entries t contributes q to the power of the sum of the t - 1.
func PrincipalByTableaux(lam Partition, n int) QPoly {
	var r QPoly
	Tableaux(lam, nil, n, func(t map[[2]int]int) {
		w := 0
		for _, v := range t {
			w += v - 1
		}
		for len(r) <= w {
			r = append(r, 0)
		}
		r[w]++
	})
	return r.trim()
}

// HookContent returns q^{n(λ)} times the product of [n + c]_q over the
// product of [h]_q, over the cells of λ with content c and hook length h.
func HookContent(lam Partition, n int) QPoly {
	// region hook-content
	num := make(QPoly, lam.N()+1)
	num[lam.N()] = 1
	den := QPoly{1}
	for i := 1; i <= len(lam); i++ {
		for j := 1; j <= lam.Part(i); j++ {
			num = num.Mul(QInt(n + j - i)) // the content of (i, j) is j - i
			den = den.Mul(QInt(lam.Hook(i, j)))
		}
	}
	q, ok := num.Div(den)
	// endregion
	if !ok {
		panic("schur: the hook-content quotient is not a polynomial")
	}
	return q
}

// PlanePartitions returns the polynomial whose coefficient of q^k is the
// number of plane partitions of k with at most a rows, at most b columns
// and entries at most c.
func PlanePartitions(a, b, c int) QPoly {
	r := make(QPoly, a*b*c+1)
	p := make([][]int, a)
	for i := range p {
		p[i] = make([]int, b)
	}
	var rec func(k, sum int)
	rec = func(k, sum int) {
		if k == a*b {
			r[sum]++
			return
		}
		i, j := k/b, k%b
		hi := c
		if i > 0 {
			hi = min(hi, p[i-1][j])
		}
		if j > 0 {
			hi = min(hi, p[i][j-1])
		}
		for v := 0; v <= hi; v++ {
			p[i][j] = v
			rec(k+1, sum+v)
		}
	}
	rec(0, 0)
	return r.trim()
}

// MacMahon returns the product of [i + j + c - 1]_q / [i + j - 1]_q over
// 1 ≤ i ≤ a and 1 ≤ j ≤ b. This is MacMahon's box product after the
// product over k telescopes.
func MacMahon(a, b, c int) QPoly {
	num, den := QPoly{1}, QPoly{1}
	for i := 1; i <= a; i++ {
		for j := 1; j <= b; j++ {
			num = num.Mul(QInt(i + j + c - 1))
			den = den.Mul(QInt(i + j - 1))
		}
	}
	q, ok := num.Div(den)
	if !ok {
		panic("schur: the box product is not a polynomial")
	}
	return q
}
