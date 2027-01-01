package cyclic

import (
	"fmt"
	"math/big"
)

// Crossed is the crossed product (K, G, c) for the cyclic group G of the powers sigma^0, ..., sigma^{N-1}.
// C[i][j] is c(sigma^i, sigma^j). The product is (a u_i)(b u_j) = a sigma^i(b) c(i, j) u_{i+j mod N}.
type Crossed struct {
	K *Field
	C [][]Elt
}

// AElt is an element sum_i a_i u_i of a crossed product, with a_i in K.
type AElt []Elt

// CyclicFactorSet is the factor set of (K/F, sigma, b) for u_i = u^i: c(i, j) = 1 if i + j < N, and b otherwise.
func CyclicFactorSet(K *Field, b *big.Rat) [][]Elt {
	n := K.N
	c := make([][]Elt, n)
	for i := range c {
		c[i] = make([]Elt, n)
		for j := range c[i] {
			if i+j < n {
				c[i][j] = K.One()
			} else {
				c[i][j] = K.FromRat(b)
			}
		}
	}
	return c
}

// NewCyclic is the cyclic algebra (K/F, sigma, b) as a crossed product. It refuses b = 0.
func NewCyclic(K *Field, b *big.Rat) (*Crossed, error) {
	if b.Sign() == 0 {
		return nil, fmt.Errorf("b must be nonzero")
	}
	return &Crossed{K: K, C: CyclicFactorSet(K, b)}, nil
}

// IsCocycle tests c(s,t) c(st,r) = s(c(t,r)) c(s,tr) for all s, t, r, and that no value is 0.
func (A *Crossed) IsCocycle() bool {
	K, n := A.K, A.K.N
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if K.IsZero(A.C[i][j]) {
				return false
			}
			for k := 0; k < n; k++ {
				lhs := K.Mul(A.C[i][j], A.C[(i+j)%n][k])
				rhs := K.Mul(K.SigmaPow(A.C[j][k], i), A.C[i][(j+k)%n])
				if !K.Equal(lhs, rhs) {
					return false
				}
			}
		}
	}
	return true
}

// Coboundary changes c by d: c'(s,t) = d(s) s(d(t)) d(st)^{-1} c(s,t). The map u'_s -> d(s) u_s is an isomorphism.
func (A *Crossed) Coboundary(d []Elt) *Crossed {
	K, n := A.K, A.K.N
	c := make([][]Elt, n)
	for i := range c {
		c[i] = make([]Elt, n)
		for j := range c[i] {
			x := K.Mul(d[i], K.SigmaPow(d[j], i))
			x = K.Mul(x, K.Inv(d[(i+j)%n]))
			c[i][j] = K.Mul(x, A.C[i][j])
		}
	}
	return &Crossed{K: K, C: c}
}

func (A *Crossed) Zero() AElt {
	x := make(AElt, A.K.N)
	for i := range x {
		x[i] = A.K.Zero()
	}
	return x
}

// Mono is a u_i.
func (A *Crossed) Mono(a Elt, i int) AElt {
	x := A.Zero()
	x[i] = a
	return x
}

// One is the identity c(1,1)^{-1} u_1, where 1 is the index 0.
func (A *Crossed) One() AElt { return A.Mono(A.K.Inv(A.C[0][0]), 0) }

// Embed sends a in K to a times the identity.
func (A *Crossed) Embed(a Elt) AElt { return A.Mono(A.K.Mul(a, A.K.Inv(A.C[0][0])), 0) }

func (A *Crossed) Add(x, y AElt) AElt {
	z := A.Zero()
	for i := range z {
		z[i] = A.K.Add(x[i], y[i])
	}
	return z
}

func (A *Crossed) Sub(x, y AElt) AElt {
	z := A.Zero()
	for i := range z {
		z[i] = A.K.Sub(x[i], y[i])
	}
	return z
}

func (A *Crossed) Mul(x, y AElt) AElt {
	K, n := A.K, A.K.N
	z := A.Zero()
	for i := 0; i < n; i++ {
		if K.IsZero(x[i]) {
			continue
		}
		for j := 0; j < n; j++ {
			if K.IsZero(y[j]) {
				continue
			}
			t := K.Mul(K.Mul(x[i], K.SigmaPow(y[j], i)), A.C[i][j])
			z[(i+j)%n] = K.Add(z[(i+j)%n], t)
		}
	}
	return z
}

func (A *Crossed) Equal(x, y AElt) bool {
	for i := range x {
		if !A.K.Equal(x[i], y[i]) {
			return false
		}
	}
	return true
}

func (A *Crossed) IsZero(x AElt) bool { return A.Equal(x, A.Zero()) }

// Flat lists the N^2 rational coordinates of x: the coordinate of X^k u_i is at index i N + k.
func (A *Crossed) Flat(x AElt) []*big.Rat {
	n := A.K.N
	v := make([]*big.Rat, n*n)
	for i := 0; i < n; i++ {
		for k := 0; k < n; k++ {
			v[i*n+k] = new(big.Rat).Set(x[i][k])
		}
	}
	return v
}

// Unflat is the inverse of Flat.
func (A *Crossed) Unflat(v []*big.Rat) AElt {
	n := A.K.N
	x := A.Zero()
	for i := 0; i < n; i++ {
		for k := 0; k < n; k++ {
			x[i][k].Set(v[i*n+k])
		}
	}
	return x
}

// Basis lists X^k u_i in the order of Flat.
func (A *Crossed) Basis() []AElt {
	n := A.K.N
	var out []AElt
	for i := 0; i < n; i++ {
		for k := 0; k < n; k++ {
			a := A.K.Zero()
			a[k].SetInt64(1)
			out = append(out, A.Mono(a, i))
		}
	}
	return out
}

// LeftMatrix is the matrix over Q of y -> x y.
func (A *Crossed) LeftMatrix(x AElt) [][]*big.Rat {
	B := A.Basis()
	m := NewMat(len(B), len(B))
	for j, e := range B {
		col := A.Flat(A.Mul(x, e))
		for i := range col {
			m[i][j].Set(col[i])
		}
	}
	return m
}

// IsZeroDivisor tells whether x is 0 or y -> x y has a kernel. In a finite dimensional algebra this is the same as
// x not being a unit.
func (A *Crossed) IsZeroDivisor(x AElt) bool { return Det(A.LeftMatrix(x)).Sign() == 0 }

// Inv is the right inverse y of x, with x y = 1; in finite dimension it is also a left inverse.
func (A *Crossed) Inv(x AElt) (AElt, bool) {
	v, ok := Solve(A.LeftMatrix(x), A.Flat(A.One()))
	if !ok {
		return nil, false
	}
	return A.Unflat(v), true
}

// ReducedNorm3 is det over K of y -> y x on A as a left K-space with basis 1, u, u^2, for a cyclic algebra of
// degree 3 with u^3 = b. It returns the entry formula N(a) + b N(c1) + b^2 N(c2) - b Tr(a s(c1) s^2(c2)).
func ReducedNorm3(K *Field, b *big.Rat, x AElt) *big.Rat {
	a, p, q := x[0], x[1], x[2]
	s := func(e Elt, k int) Elt { return K.SigmaPow(e, k) }
	t := K.Mul(K.Mul(a, s(p, 1)), s(q, 2))
	tr := K.Add(K.Add(t, s(t, 1)), s(t, 2))
	if tr[1].Sign() != 0 || tr[2].Sign() != 0 {
		panic("the trace is not rational")
	}
	b2 := new(big.Rat).Mul(b, b)
	r := new(big.Rat).Set(K.Norm(a))
	r.Add(r, new(big.Rat).Mul(b, K.Norm(p)))
	r.Add(r, new(big.Rat).Mul(b2, K.Norm(q)))
	r.Sub(r, new(big.Rat).Mul(b, tr[0]))
	return r
}

// RightMatrixK is the 3 by 3 matrix over K of y -> y x in the left K-basis 1, u, u^2 of a cyclic algebra of degree
// 3: row i holds the coordinates of u^i x.
func RightMatrixK(A *Crossed, x AElt) [][]Elt {
	n := A.K.N
	m := make([][]Elt, n)
	u := A.Mono(A.K.One(), 1%n)
	p := A.One()
	for i := 0; i < n; i++ {
		row := A.Mul(p, x)
		m[i] = []Elt(row)
		p = A.Mul(p, u)
	}
	return m
}

// DetK3 is the determinant of a 3 by 3 matrix over K.
func DetK3(K *Field, m [][]Elt) Elt {
	t := func(a, b, c Elt) Elt { return K.Mul(K.Mul(a, b), c) }
	d := K.Zero()
	d = K.Add(d, t(m[0][0], m[1][1], m[2][2]))
	d = K.Add(d, t(m[0][1], m[1][2], m[2][0]))
	d = K.Add(d, t(m[0][2], m[1][0], m[2][1]))
	d = K.Sub(d, t(m[0][2], m[1][1], m[2][0]))
	d = K.Sub(d, t(m[0][0], m[1][2], m[2][1]))
	d = K.Sub(d, t(m[0][1], m[1][0], m[2][2]))
	return d
}
