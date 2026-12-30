// Package hyperbolic computes the examples of C17 Chapter 10, "Hyperbolic
// polynomials and hyperbolic programming".
//
// It works in exact rational arithmetic. It restricts a polynomial in n
// variables to a line, t -> p(x - t e), counts the real roots of the result
// with the theorem of Sturm after the square-free decomposition of Yun,
// finds the eigenvalues lambda_j(x) by bisection, and forms directional
// derivatives D_e p.
package hyperbolic

import (
	"fmt"
	"math/big"
	"slices"
	"sort"
)

// Term is the monomial Coef * x_1^Exp[0] * ... * x_n^Exp[n-1].
type Term struct {
	Coef *big.Rat
	Exp  []int
}

// MPoly is a polynomial in N variables, a sum of terms.
type MPoly struct {
	N     int
	Terms []Term
}

// Elementary returns the elementary symmetric polynomial e_k(x_1, ..., x_n).
func Elementary(n, k int) MPoly {
	p := MPoly{N: n}
	exp := make([]int, n)
	var rec func(i, left int)
	rec = func(i, left int) {
		if left == 0 {
			p.Terms = append(p.Terms, Term{rat(1), slices.Clone(exp)})
			return
		}
		if n-i < left {
			return
		}
		exp[i] = 1
		rec(i+1, left-1)
		exp[i] = 0
		rec(i+1, left)
	}
	rec(0, k)
	return p
}

// Eval returns p(x).
func (p MPoly) Eval(x []*big.Rat) *big.Rat {
	s := new(big.Rat)
	t := new(big.Rat)
	for _, tm := range p.Terms {
		t.Set(tm.Coef)
		for i, k := range tm.Exp {
			for range k {
				t.Mul(t, x[i])
			}
		}
		s.Add(s, t)
	}
	return s
}

// Restrict returns the polynomial t -> p(x - t e) in one variable.
func (p MPoly) Restrict(x, e []*big.Rat) Poly {
	lin := make([]Poly, p.N)
	for i := range lin {
		lin[i] = Poly{new(big.Rat).Set(x[i]), new(big.Rat).Neg(e[i])}.trim()
	}
	r := Poly{}
	for _, tm := range p.Terms {
		f := Poly{new(big.Rat).Set(tm.Coef)}
		for i, k := range tm.Exp {
			for range k {
				f = Mul(f, lin[i])
			}
		}
		r = Add(r, f)
	}
	return r
}

// Derivative returns the directional derivative D_e p = sum_i e_i dp/dx_i.
func (p MPoly) Derivative(e []*big.Rat) MPoly {
	sum := map[string]*Term{}
	var keys []string
	for _, tm := range p.Terms {
		for i, k := range tm.Exp {
			if k == 0 || e[i].Sign() == 0 {
				continue
			}
			exp := slices.Clone(tm.Exp)
			exp[i]--
			c := new(big.Rat).Mul(tm.Coef, rat(int64(k)))
			c.Mul(c, e[i])
			key := fmt.Sprint(exp)
			if old, ok := sum[key]; ok {
				old.Coef.Add(old.Coef, c)
			} else {
				sum[key] = &Term{c, exp}
				keys = append(keys, key)
			}
		}
	}
	out := MPoly{N: p.N}
	for _, key := range keys {
		if sum[key].Coef.Sign() != 0 {
			out.Terms = append(out.Terms, *sum[key])
		}
	}
	return out
}

// IsHyperbolicAt reports whether every complex root of t -> p(x - t e) is
// real, counted with multiplicity. When p(e) != 0 this is the condition of
// the definition of a hyperbolic polynomial at the point x.
func IsHyperbolicAt(p MPoly, x, e []*big.Rat) bool {
	f := p.Restrict(x, e)
	return f.Deg() >= 0 && CountReal(f) == f.Deg()
}

// Eigenvalues returns the roots of t -> p(x - t e), each as often as its
// multiplicity, in decreasing order and to within tol. The flag ok is false
// when some root is not real; then only the real roots are returned.
func Eigenvalues(p MPoly, x, e []*big.Rat, tol *big.Rat) (lam []float64, ok bool) {
	f := p.Restrict(x, e)
	if f.Deg() < 0 {
		return nil, false
	}
	for _, fac := range SquareFree(f) {
		for _, r := range RealRoots(fac.Part, tol) {
			for range fac.Mult {
				lam = append(lam, r)
			}
		}
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(lam)))
	return lam, len(lam) == f.Deg()
}
