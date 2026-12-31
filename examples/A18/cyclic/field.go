// Package cyclic computes in cyclic algebras and crossed products over the rational numbers. The field K is
// Q[X]/(f) for a monic f, with an automorphism sigma given by the image of X. A18, Chapter 6.
package cyclic

import (
	"fmt"
	"math/big"
)

// Field is K = Q[X]/(f) with an automorphism sigma of order N = deg f. Mod holds c_0, ..., c_{N-1} with
// f = X^N + c_{N-1} X^{N-1} + ... + c_0. Sig[j] holds the coordinates of sigma(X^j) in the basis 1, X, ..., X^{N-1}.
type Field struct {
	N   int
	Mod []*big.Rat
	Sig [][]*big.Rat
}

// Elt is an element of K, as its coordinates in the basis 1, X, ..., X^{N-1}.
type Elt []*big.Rat

func rat(a int64) *big.Rat { return new(big.Rat).SetInt64(a) }

// NewField builds Q[X]/(f) from the coefficients c_0, ..., c_{N-1} of the monic f and the coordinates g of
// sigma(X). It checks that f(g) = 0 in K, so that sigma is a ring map, and that sigma has order exactly N.
func NewField(mod []int64, g []int64) (*Field, error) {
	n := len(mod)
	K := &Field{N: n, Mod: make([]*big.Rat, n)}
	for i, c := range mod {
		K.Mod[i] = rat(c)
	}
	gx := K.Zero()
	for i, c := range g {
		gx[i] = rat(c)
	}
	// f(g) = g^N + sum c_i g^i must vanish
	fg := K.Pow(gx, n)
	for i := 0; i < n; i++ {
		fg = K.Add(fg, K.Scale(K.Pow(gx, i), K.Mod[i]))
	}
	if !K.IsZero(fg) {
		return nil, fmt.Errorf("f(g) is not 0")
	}
	K.Sig = make([][]*big.Rat, n)
	p := K.One()
	for j := 0; j < n; j++ {
		K.Sig[j] = p
		p = K.Mul(p, gx)
	}
	x := K.Zero()
	if n > 1 {
		x[1] = rat(1)
	}
	y := x
	for k := 1; k <= n; k++ {
		y = K.Sigma(y)
		if K.Equal(y, x) != (k == n) && n > 1 {
			return nil, fmt.Errorf("sigma does not have order %d", n)
		}
	}
	return K, nil
}

// Zero, One and FromRat give the elements 0, 1 and a rational number q of K.
func (K *Field) Zero() Elt {
	e := make(Elt, K.N)
	for i := range e {
		e[i] = new(big.Rat)
	}
	return e
}

func (K *Field) One() Elt { return K.FromRat(rat(1)) }

func (K *Field) FromRat(q *big.Rat) Elt {
	e := K.Zero()
	e[0].Set(q)
	return e
}

// FromInts gives the element with integer coordinates c.
func (K *Field) FromInts(c ...int64) Elt {
	e := K.Zero()
	for i, x := range c {
		e[i].SetInt64(x)
	}
	return e
}

func (K *Field) Add(a, b Elt) Elt {
	e := K.Zero()
	for i := range e {
		e[i].Add(a[i], b[i])
	}
	return e
}

func (K *Field) Sub(a, b Elt) Elt {
	e := K.Zero()
	for i := range e {
		e[i].Sub(a[i], b[i])
	}
	return e
}

// Scale multiplies a by a rational number q.
func (K *Field) Scale(a Elt, q *big.Rat) Elt {
	e := K.Zero()
	for i := range e {
		e[i].Mul(a[i], q)
	}
	return e
}

// Mul multiplies two polynomials and reduces with X^N = -sum c_i X^i.
func (K *Field) Mul(a, b Elt) Elt {
	n := K.N
	p := make([]*big.Rat, 2*n)
	for i := range p {
		p[i] = new(big.Rat)
	}
	t := new(big.Rat)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			p[i+j].Add(p[i+j], t.Mul(a[i], b[j]))
		}
	}
	for d := 2*n - 1; d >= n; d-- {
		if p[d].Sign() == 0 {
			continue
		}
		for i := 0; i < n; i++ {
			p[d-n+i].Sub(p[d-n+i], t.Mul(p[d], K.Mod[i]))
		}
		p[d].SetInt64(0)
	}
	return Elt(p[:n])
}

func (K *Field) Pow(a Elt, k int) Elt {
	r := K.One()
	for ; k > 0; k-- {
		r = K.Mul(r, a)
	}
	return r
}

func (K *Field) Equal(a, b Elt) bool {
	for i := range a {
		if a[i].Cmp(b[i]) != 0 {
			return false
		}
	}
	return true
}

func (K *Field) IsZero(a Elt) bool { return K.Equal(a, K.Zero()) }

// Sigma applies sigma: sigma(sum a_j X^j) = sum a_j sigma(X^j).
func (K *Field) Sigma(a Elt) Elt {
	e := K.Zero()
	t := new(big.Rat)
	for j := 0; j < K.N; j++ {
		for i := 0; i < K.N; i++ {
			e[i].Add(e[i], t.Mul(a[j], K.Sig[j][i]))
		}
	}
	return e
}

// SigmaPow applies sigma^k for k >= 0.
func (K *Field) SigmaPow(a Elt, k int) Elt {
	k %= K.N
	for ; k > 0; k-- {
		a = K.Sigma(a)
	}
	return a
}

// Norm is a sigma(a) ... sigma^{N-1}(a). It returns the rational number and checks that the product is rational.
func (K *Field) Norm(a Elt) *big.Rat {
	r := K.One()
	for k := 0; k < K.N; k++ {
		r = K.Mul(r, K.SigmaPow(a, k))
	}
	for i := 1; i < K.N; i++ {
		if r[i].Sign() != 0 {
			panic("the norm is not rational")
		}
	}
	return r[0]
}

// MulMatrix is the matrix over Q of y -> a y in the basis 1, X, ..., X^{N-1}; column j is a X^j.
func (K *Field) MulMatrix(a Elt) [][]*big.Rat {
	m := NewMat(K.N, K.N)
	x := K.One()
	for j := 0; j < K.N; j++ {
		c := K.Mul(a, x)
		for i := 0; i < K.N; i++ {
			m[i][j].Set(c[i])
		}
		if K.N > 1 {
			x = K.Mul(x, K.FromInts(0, 1))
		}
	}
	return m
}

// Inv is the inverse of a != 0, by linear algebra.
func (K *Field) Inv(a Elt) Elt {
	sol, ok := Solve(K.MulMatrix(a), K.One())
	if !ok {
		panic("no inverse")
	}
	return Elt(sol)
}
