package weyl

import (
	"math/big"
)

// Poly is a polynomial in k[x_1, ..., x_n] with coefficients in Q, or integers mod P when P > 0. The keys are the
// exponent vectors written as Mono with B empty.
type Poly struct {
	N int
	P int64
	c map[string]*big.Rat
}

// NewPoly returns the monomial c x^a.
func NewPoly(p int64, c *big.Rat, a []int) Poly {
	f := Poly{N: len(a), P: p, c: map[string]*big.Rat{}}
	f.add(a, c)
	return f
}

func (f Poly) add(a []int, r *big.Rat) {
	e := Elem{N: f.N, P: f.P, c: f.c}
	e.addTerm(Mono{A: append([]int(nil), a...), B: make([]int, f.N)}, r)
}

// IsZero reports whether f = 0.
func (f Poly) IsZero() bool { return len(f.c) == 0 }

// Coeff returns the coefficient of x^a in f.
func (f Poly) Coeff(a []int) *big.Rat {
	return Elem{N: f.N, P: f.P, c: f.c}.Coeff(a, make([]int, f.N))
}

// Apply returns the polynomial e(f), where x_i acts by multiplication and d_i by the derivative in x_i.
func Apply(e Elem, f Poly) Poly {
	r := Poly{N: f.N, P: f.P, c: map[string]*big.Rat{}}
	fe := Elem{N: f.N, P: f.P, c: f.c}
	for _, t := range e.Terms() {
		for _, s := range fe.Terms() {
			// d^b x^c = prod over i of c_i (c_i - 1) ... (c_i - b_i + 1) x_i^(c_i - b_i)
			c := new(big.Rat).Mul(t.C, s.C)
			out := make([]int, f.N)
			zero := false
			for i := 0; i < f.N; i++ {
				ci, bi := s.M.A[i], t.M.B[i]
				if bi > ci {
					zero = true
					break
				}
				ff := new(big.Int).MulRange(int64(ci-bi+1), int64(ci))
				if bi == 0 {
					ff = big.NewInt(1)
				}
				c.Mul(c, new(big.Rat).SetInt(ff))
				out[i] = ci - bi + t.M.A[i]
			}
			if !zero {
				r.add(out, c)
			}
		}
	}
	return r
}
