// Package minpoly computes the minimal polynomial of a rational matrix by
// the Krylov sequence, and the projections of the primary decomposition,
// for A2, Chapter 5. All arithmetic is exact, over the rational numbers.
package minpoly

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A2/poly"
)

// Matrix is a square matrix with rational entries, stored as rows.
type Matrix [][]*big.Rat

// FromInts returns the matrix with the integer entries a.
func FromInts(a [][]int64) Matrix {
	m := make(Matrix, len(a))
	for i := range a {
		m[i] = make([]*big.Rat, len(a[i]))
		for j, v := range a[i] {
			m[i][j] = big.NewRat(v, 1)
		}
	}
	return m
}

// Zero returns the n by n zero matrix.
func Zero(n int) Matrix {
	m := make(Matrix, n)
	for i := range m {
		m[i] = make([]*big.Rat, n)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
	}
	return m
}

// Identity returns the n by n identity matrix.
func Identity(n int) Matrix {
	m := Zero(n)
	for i := range m {
		m[i][i].SetInt64(1)
	}
	return m
}

// Mul returns the product a b.
func Mul(a, b Matrix) Matrix {
	n, k, p := len(a), len(b), len(b[0])
	c := make(Matrix, n)
	t := new(big.Rat)
	for i := 0; i < n; i++ {
		c[i] = make([]*big.Rat, p)
		for j := 0; j < p; j++ {
			s := new(big.Rat)
			for l := 0; l < k; l++ {
				s.Add(s, t.Mul(a[i][l], b[l][j]))
			}
			c[i][j] = s
		}
	}
	return c
}

// AddScaled returns a + c b.
func AddScaled(a Matrix, c *big.Rat, b Matrix) Matrix {
	r := make(Matrix, len(a))
	for i := range a {
		r[i] = make([]*big.Rat, len(a[i]))
		for j := range a[i] {
			r[i][j] = new(big.Rat).Add(a[i][j], new(big.Rat).Mul(c, b[i][j]))
		}
	}
	return r
}

// Equal reports whether a and b have the same entries.
func Equal(a, b Matrix) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		for j := range a[i] {
			if a[i][j].Cmp(b[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

// IsZero reports whether all entries of a are zero.
func IsZero(a Matrix) bool {
	for i := range a {
		for j := range a[i] {
			if a[i][j].Sign() != 0 {
				return false
			}
		}
	}
	return true
}

// Eval returns p(A) = c_0 I + c_1 A + ... + c_m A^m, by Horner's rule.
func Eval(p poly.Poly, a Matrix) Matrix {
	n := len(a)
	r := Zero(n)
	for i := p.Degree(); i >= 0; i-- {
		r = AddScaled(Mul(r, a), p.Coeff(i), Identity(n))
	}
	return r
}

// Rank returns the rank of a, by exact row reduction.
func Rank(a Matrix) int {
	if len(a) == 0 {
		return 0
	}
	w := make(Matrix, len(a))
	for i := range a {
		w[i] = make([]*big.Rat, len(a[i]))
		for j := range a[i] {
			w[i][j] = new(big.Rat).Set(a[i][j])
		}
	}
	r := 0
	for c := 0; c < len(w[0]) && r < len(w); c++ {
		p := -1
		for i := r; i < len(w); i++ {
			if w[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		w[r], w[p] = w[p], w[r]
		for i := r + 1; i < len(w); i++ {
			if w[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Quo(w[i][c], w[r][c])
			for j := c; j < len(w[i]); j++ {
				w[i][j].Sub(w[i][j], new(big.Rat).Mul(f, w[r][j]))
			}
		}
		r++
	}
	return r
}

// echelon holds reduced vectors, each with the polynomial that produced it
// from the start of the Krylov sequence.
type echelon struct {
	vecs  [][]*big.Rat
	polys []poly.Poly
	pivot []int
}

// reduce subtracts the stored vectors from w, and the same multiples of
// their polynomials from p. Each stored vector has a nonzero pivot entry,
// and the later ones are zero at the pivots of the earlier ones.
func (e *echelon) reduce(w []*big.Rat, p poly.Poly) ([]*big.Rat, poly.Poly) {
	for k, v := range e.vecs {
		c := w[e.pivot[k]]
		if c.Sign() == 0 {
			continue
		}
		f := new(big.Rat).Quo(c, v[e.pivot[k]])
		for j := range w {
			w[j] = new(big.Rat).Sub(w[j], new(big.Rat).Mul(f, v[j]))
		}
		p = poly.Sub(p, poly.Scale(f, e.polys[k]))
	}
	return w, p
}

// Krylov returns the monic polynomial m of least degree with m(T) v = 0,
// where step(w) = T w. It builds v, Tv, T^2 v, ... and reduces each new
// vector against the earlier ones, carrying along the polynomial that
// produced it. The first vector that reduces to zero gives m.
func Krylov(v []*big.Rat, step func([]*big.Rat) []*big.Rat) poly.Poly {
	var e echelon
	// region krylov
	w := v
	for d := 0; ; d++ {
		xd := make([]int64, d+1)
		xd[d] = 1 // w = T^d v comes from the polynomial x^d
		r, p := e.reduce(append([]*big.Rat(nil), w...), poly.New(xd...))
		piv := -1
		for j := range r {
			if r[j].Sign() != 0 {
				piv = j
				break
			}
		}
		if piv < 0 { // T^d v depends on the earlier vectors: p(T) v = 0
			return poly.Monic(p)
		}
		e.vecs, e.polys, e.pivot = append(e.vecs, r), append(e.polys, p), append(e.pivot, piv)
		w = step(w)
	}
	// endregion
}

// LocalMinPoly returns the minimal polynomial of the vector v for A: the
// monic polynomial m of least degree with m(A) v = 0.
func LocalMinPoly(a Matrix, v []*big.Rat) poly.Poly {
	return Krylov(v, func(w []*big.Rat) []*big.Rat { return apply(a, w) })
}

// MinPoly returns the minimal polynomial of A, from the Krylov sequence
// I, A, A^2, ... in the space of n by n matrices.
func MinPoly(a Matrix) poly.Poly {
	n := len(a)
	return Krylov(flatten(Identity(n)), func(w []*big.Rat) []*big.Rat {
		return flatten(Mul(unflatten(w, n), a))
	})
}

// MinPolyByColumns returns the minimal polynomial of A as the least common
// multiple of the minimal polynomials of the vectors e_1, ..., e_n.
func MinPolyByColumns(a Matrix) poly.Poly {
	m := poly.New(1)
	for i := range a {
		e := make([]*big.Rat, len(a))
		for j := range e {
			e[j] = new(big.Rat)
		}
		e[i].SetInt64(1)
		m = poly.LCM(m, LocalMinPoly(a, e))
	}
	return m
}

func apply(a Matrix, v []*big.Rat) []*big.Rat {
	r := make([]*big.Rat, len(a))
	t := new(big.Rat)
	for i := range a {
		s := new(big.Rat)
		for j := range v {
			s.Add(s, t.Mul(a[i][j], v[j]))
		}
		r[i] = s
	}
	return r
}

func flatten(a Matrix) []*big.Rat {
	var v []*big.Rat
	for i := range a {
		v = append(v, a[i]...)
	}
	return v
}

func unflatten(v []*big.Rat, n int) Matrix {
	m := make(Matrix, n)
	for i := range m {
		m[i] = v[i*n : (i+1)*n]
	}
	return m
}

// CharPoly returns the characteristic polynomial det(xI - A), by the
// method of Faddeev and LeVerrier, which is exact over the rationals.
func CharPoly(a Matrix) poly.Poly {
	n := len(a)
	c := make([]*big.Rat, n+1)
	c[n] = big.NewRat(1, 1)
	m := Zero(n) // M_0 = 0
	for k := 1; k <= n; k++ {
		m = AddScaled(Mul(a, m), c[n-k+1], Identity(n)) // M_k = A M_{k-1} + c_{n-k+1} I
		am := Mul(a, m)
		tr := new(big.Rat)
		for i := 0; i < n; i++ {
			tr.Add(tr, am[i][i])
		}
		c[n-k] = tr.Quo(tr, big.NewRat(int64(-k), 1)) // c_{n-k} = -tr(A M_k) / k
	}
	return poly.FromRats(c)
}

// ErrNotCoprime reports that two of the factors have a common factor.
var ErrNotCoprime = errors.New("minpoly: the factors are not coprime")

// ErrNotKilled reports that the product of the factors does not kill A.
var ErrNotKilled = errors.New("minpoly: the product of the factors does not kill A")

// PrimaryProjections returns the projections E_1, ..., E_k of the primary
// decomposition of F^n for A, given coprime factors f_1, ..., f_k whose
// product kills A. Each E_i is u_i(A), where u_i = s_i q_i comes from
// Bézout for q_i = (product of the f_j with j != i) and f_i.
func PrimaryProjections(a Matrix, fs []poly.Poly) ([]Matrix, error) {
	prod := poly.New(1)
	for _, f := range fs {
		prod = poly.Mul(prod, f)
	}
	if !IsZero(Eval(prod, a)) {
		return nil, ErrNotKilled
	}
	// region projections
	es := make([]Matrix, len(fs))
	for i, f := range fs {
		q := poly.New(1)
		for j, g := range fs {
			if j != i {
				q = poly.Mul(q, g)
			}
		}
		g, s, _ := poly.ExtGCD(q, f) // s q + t f = 1
		if g.Degree() != 0 {
			return nil, ErrNotCoprime
		}
		es[i] = Eval(poly.Mul(s, q), a) // u_i = s q is 1 mod f_i and 0 mod f_j
	}
	return es, nil
	// endregion
}
