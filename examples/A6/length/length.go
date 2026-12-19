// Package length computes lengths and Fitting decompositions for Chapter 9 of
// A6 Modules. It finds the length and the composition factors of a finite
// abelian group from its invariant factors, the length of F_p[x]/(f), and the
// Fitting decomposition of a square matrix over Q from the ranks of its powers.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package length

import "math/big"

// Factors returns the composition factors of the group Z/d_1 + ... + Z/d_k,
// with inv = [d_1, ..., d_k] and each d_i >= 1, as a map from each prime p to
// the number of factors Z/p. It follows the algorithm alg:flen-length.
func Factors(inv []int64) map[int64]int {
	c := map[int64]int{}
	// region factors
	for _, d := range inv {
		m := d
		for p := int64(2); p*p <= m; p++ {
			for m%p == 0 {
				m /= p
				c[p]++
			}
		}
		if m > 1 {
			c[m]++ // the last prime factor is larger than the square root
		}
	}
	// endregion
	return c
}

// GroupLength returns the length of Z/d_1 + ... + Z/d_k, the number of prime
// factors of d_1 d_2 ... d_k counted with multiplicity.
func GroupLength(inv []int64) int {
	l := 0
	for _, k := range Factors(inv) {
		l += k
	}
	return l
}

// PolyLength returns the length of F_p[x]/(f) as an F_p[x]-module, for a prime
// p and a polynomial f that is not 0 modulo p, with f[i] the coefficient of
// x^i. It divides f by the monic polynomials of degree 1, 2, ... in turn. The
// first divisor of each degree that it finds is irreducible, since the factors
// of smaller degree are already gone.
func PolyLength(f []int64, p int64) int {
	g := trim(reduce(f, p))
	l := 0
	for d := 1; d < len(g); d++ {
		h := make([]int64, d+1)
		h[d] = 1
		for {
			for {
				q, r := divmod(g, h, p)
				if len(r) > 0 {
					break
				}
				g = q
				l++
			}
			if d >= len(g) || !next(h, p) {
				break
			}
		}
	}
	return l
}

// next steps the lower coefficients of the monic h to the next polynomial, in
// the order of base p numbers. It returns false after the last one.
func next(h []int64, p int64) bool {
	for i := 0; i < len(h)-1; i++ {
		h[i]++
		if h[i] < p {
			return true
		}
		h[i] = 0
	}
	return false
}

func reduce(f []int64, p int64) []int64 {
	g := make([]int64, len(f))
	for i, a := range f {
		g[i] = ((a % p) + p) % p
	}
	return g
}

func trim(f []int64) []int64 {
	for len(f) > 0 && f[len(f)-1] == 0 {
		f = f[:len(f)-1]
	}
	return f
}

// inverse returns the inverse of a modulo the prime p, by Fermat's theorem.
func inverse(a, p int64) int64 {
	r, b := int64(1), a%p
	for e := p - 2; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = r * b % p
		}
		b = b * b % p
	}
	return r
}

// divmod divides f by h != 0 over F_p, with trimmed coefficients in [0, p).
func divmod(f, h []int64, p int64) ([]int64, []int64) {
	r := append([]int64(nil), f...)
	if len(r) < len(h) {
		return nil, r
	}
	q := make([]int64, len(r)-len(h)+1)
	u := inverse(h[len(h)-1], p)
	for i := len(q) - 1; i >= 0; i-- {
		c := r[i+len(h)-1] * u % p
		q[i] = c
		for j, b := range h {
			r[i+j] = ((r[i+j]-c*b)%p + p) % p
		}
	}
	return q, trim(r)
}

// Matrix is a square matrix over Q.
type Matrix [][]*big.Rat

// NewMatrix converts an integer matrix to a Matrix.
func NewMatrix(a [][]int64) Matrix {
	m := make(Matrix, len(a))
	for i, row := range a {
		m[i] = make([]*big.Rat, len(row))
		for j, x := range row {
			m[i][j] = big.NewRat(x, 1)
		}
	}
	return m
}

func identity(d int) Matrix {
	m := make(Matrix, d)
	for i := range m {
		m[i] = make([]*big.Rat, d)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
		m[i][i].SetInt64(1)
	}
	return m
}

func mul(a, b Matrix) Matrix {
	c := identity(len(a))
	t := new(big.Rat)
	for i := range a {
		for j := range b[0] {
			s := new(big.Rat)
			for k := range b {
				s.Add(s, t.Mul(a[i][k], b[k][j]))
			}
			c[i][j] = s
		}
	}
	return c
}

// rref returns the reduced row echelon form of a copy of a, and the pivot
// column of each nonzero row.
func rref(a Matrix) (Matrix, []int) {
	m := make(Matrix, len(a))
	for i := range a {
		m[i] = make([]*big.Rat, len(a[i]))
		for j := range a[i] {
			m[i][j] = new(big.Rat).Set(a[i][j])
		}
	}
	var piv []int
	r := 0
	t := new(big.Rat)
	for c := 0; c < len(m[0]) && r < len(m); c++ {
		k := r
		for k < len(m) && m[k][c].Sign() == 0 {
			k++
		}
		if k == len(m) {
			continue
		}
		m[r], m[k] = m[k], m[r]
		u := new(big.Rat).Inv(m[r][c])
		for j := range m[r] {
			m[r][j].Mul(m[r][j], u)
		}
		for i := range m {
			if i == r || m[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(m[i][c])
			for j := range m[i] {
				m[i][j].Sub(m[i][j], t.Mul(f, m[r][j]))
			}
		}
		piv = append(piv, c)
		r++
	}
	return m, piv
}

// Rank returns the rank of a.
func Rank(a Matrix) int {
	_, piv := rref(a)
	return len(piv)
}

// Fitting returns the least n with rank A^(n+1) = rank A^n, a basis of the
// kernel of A^n and a basis of the image of A^n, as lists of vectors. Then
// Q^d is the direct sum of the two subspaces, and A maps each into itself.
// It follows the algorithm alg:flen-fitting.
func Fitting(a Matrix) (n int, ker, im [][]*big.Rat) {
	d := len(a)
	// region fitting
	p := identity(d)
	rank := d
	for {
		next := mul(p, a)
		r := Rank(next)
		if r == rank {
			break // the images stop, and p is A^n
		}
		n++
		p, rank = next, r
	}
	// endregion
	m, piv := rref(p)
	for _, c := range piv {
		col := make([]*big.Rat, d)
		for i := range col {
			col[i] = new(big.Rat).Set(p[i][c])
		}
		im = append(im, col)
	}
	isPiv := make([]bool, d)
	for _, c := range piv {
		isPiv[c] = true
	}
	for f := 0; f < d; f++ {
		if isPiv[f] {
			continue
		}
		v := make([]*big.Rat, d)
		for i := range v {
			v[i] = new(big.Rat)
		}
		v[f].SetInt64(1)
		for r, c := range piv {
			v[c].Neg(m[r][f])
		}
		ker = append(ker, v)
	}
	return n, ker, im
}
