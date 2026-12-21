// Package characters computes with the characters of a finite group of permutations: the conjugacy classes, the
// permutation characters, the inner product of class functions, exact in the field Q(zeta_m) of the m-th roots of
// unity, and the multiplicities of the irreducible characters in a character.
package characters

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A8/fingroup"
	"github.com/tamnd/math3-handbook/examples/A8/groups"
)

// This file serves A8, Chapter 3, "Characters and the orthogonality relations".

// Cyc is a number a_0 + a_1 z + ... + a_{m-1} z^{m-1} of Q(z), where z = exp(2 pi i / m). The same number has many
// such forms; Reduce gives the one form of degree less than phi(m).
type Cyc struct {
	M int
	C []*big.Rat
}

// Zeta is z^k in Q(z) with z = exp(2 pi i / m).
func Zeta(m, k int) Cyc {
	a := zero(m)
	a.C[((k%m)+m)%m].SetInt64(1)
	return a
}

// Int is the integer n in Q(z) with z = exp(2 pi i / m).
func Int(m int, n int64) Cyc {
	a := zero(m)
	a.C[0].SetInt64(n)
	return a
}

func zero(m int) Cyc {
	a := Cyc{M: m, C: make([]*big.Rat, m)}
	for i := range a.C {
		a.C[i] = new(big.Rat)
	}
	return a
}

// Add is a + b.
func (a Cyc) Add(b Cyc) Cyc {
	s := zero(a.M)
	for i := range s.C {
		s.C[i].Add(a.C[i], b.C[i])
	}
	return s
}

// Sub is a - b.
func (a Cyc) Sub(b Cyc) Cyc {
	s := zero(a.M)
	for i := range s.C {
		s.C[i].Sub(a.C[i], b.C[i])
	}
	return s
}

// Mul is ab, with z^m = 1.
func (a Cyc) Mul(b Cyc) Cyc {
	p := zero(a.M)
	t := new(big.Rat)
	for i, x := range a.C {
		for j, y := range b.C {
			p.C[(i+j)%a.M].Add(p.C[(i+j)%a.M], t.Mul(x, y))
		}
	}
	return p
}

// Scale is ra for a rational r.
func (a Cyc) Scale(r *big.Rat) Cyc {
	s := zero(a.M)
	for i := range s.C {
		s.C[i].Mul(a.C[i], r)
	}
	return s
}

// Conj is the complex conjugate, which sends z^k to z^{-k}.
func (a Cyc) Conj() Cyc {
	s := zero(a.M)
	for i := range s.C {
		s.C[(a.M-i)%a.M].Set(a.C[i])
	}
	return s
}

// cyclotomic is the m-th cyclotomic polynomial, lowest coefficient first: x^m - 1 divided by the cyclotomic
// polynomials of the proper divisors of m.
func cyclotomic(m int) []int64 {
	p := make([]int64, m+1)
	p[0], p[m] = -1, 1
	for d := 1; d < m; d++ {
		if m%d == 0 {
			p = divide(p, cyclotomic(d))
		}
	}
	return p
}

// divide is the quotient p / q of polynomials with integer coefficients, q monic, when q divides p.
func divide(p, q []int64) []int64 {
	r := append([]int64(nil), p...)
	out := make([]int64, len(p)-len(q)+1)
	for i := len(out) - 1; i >= 0; i-- {
		c := r[i+len(q)-1]
		out[i] = c
		for j, x := range q {
			r[i+j] -= c * x
		}
	}
	return out
}

// Reduce is the remainder of a modulo the cyclotomic polynomial of m, with phi(m) coefficients. Two forms give the
// same complex number exactly when they have the same remainder.
func (a Cyc) Reduce() []*big.Rat {
	q := cyclotomic(a.M)
	r := make([]*big.Rat, a.M)
	for i := range r {
		r[i] = new(big.Rat).Set(a.C[i])
	}
	n := len(q) - 1
	t := new(big.Rat)
	for i := a.M - 1; i >= n; i-- {
		c := new(big.Rat).Set(r[i])
		for j, x := range q {
			r[i-n+j].Sub(r[i-n+j], t.Mul(c, big.NewRat(x, 1)))
		}
	}
	return r[:n]
}

// Equal tells whether a and b are the same complex number.
func Equal(a, b Cyc) bool {
	for _, x := range a.Sub(b).Reduce() {
		if x.Sign() != 0 {
			return false
		}
	}
	return true
}

// Rational is a as a rational number, when it is one.
func (a Cyc) Rational() (*big.Rat, bool) {
	r := a.Reduce()
	for _, x := range r[1:] {
		if x.Sign() != 0 {
			return nil, false
		}
	}
	return r[0], true
}

// Classes holds the conjugacy classes of a group G: Of[i] is the class of G.Elems[i], Rep[c] an element of the class
// c and Size[c] its size. The classes are numbered in the order in which G.Elems first meets them.
type Classes struct {
	G    *fingroup.Group
	Of   []int
	Rep  []int
	Size []int
}

// ClassesOf finds the conjugacy classes of G with its multiplication table.
func ClassesOf(G *fingroup.Group) Classes {
	n := len(G.Elems)
	inv := make([]int, n)
	for i := range n {
		for j := range n {
			if G.Table[i][j] == 0 {
				inv[i] = j
			}
		}
	}
	cl := Classes{G: G, Of: make([]int, n)}
	for i := range cl.Of {
		cl.Of[i] = -1
	}
	for x := range n {
		if cl.Of[x] >= 0 {
			continue
		}
		c := len(cl.Rep)
		cl.Rep, cl.Size = append(cl.Rep, x), append(cl.Size, 0)
		for g := range n {
			y := G.Table[G.Table[g][x]][inv[g]]
			if cl.Of[y] < 0 {
				cl.Of[y] = c
				cl.Size[c]++
			}
		}
	}
	return cl
}

// Square is the class of g^2 for g in the class c.
func (cl Classes) Square(c int) int {
	x := cl.Rep[c]
	return cl.Of[cl.G.Table[x][x]]
}

// PermChar is the character of the permutation representation of G on the points pts, given as a subset of the
// points that the permutations of G move, which G must map to itself: its value at g is the number of points of
// pts that g fixes.
func PermChar(cl Classes, m int, pts []int) []Cyc {
	chi := make([]Cyc, len(cl.Rep))
	for c, x := range cl.Rep {
		var n int64
		for _, p := range pts {
			if cl.G.Elems[x][p] == p {
				n++
			}
		}
		chi[c] = Int(m, n)
	}
	return chi
}

// FromPerm is the class function g -> f(g) for a function f of the permutation g, which must be constant on classes.
func FromPerm(cl Classes, m int, f func(groups.Perm) Cyc) []Cyc {
	chi := make([]Cyc, len(cl.Rep))
	for c, x := range cl.Rep {
		chi[c] = f(cl.G.Elems[x])
	}
	return chi
}

// Inner is the inner product <phi, psi> = (1/|G|) sum over g of phi(g) conj(psi(g)), as a sum over the classes.
func Inner(cl Classes, phi, psi []Cyc) Cyc {
	// region inner
	m := phi[0].M
	s := Int(m, 0)
	for c, size := range cl.Size {
		s = s.Add(phi[c].Mul(psi[c].Conj()).Scale(big.NewRat(int64(size), 1)))
	}
	return s.Scale(big.NewRat(1, int64(len(cl.G.Elems))))
	// endregion
}

// Decompose gives the multiplicity <chi, psi> of each irreducible character psi of irr in the character chi. It
// reports false when one of them is not an integer at least 0, or when the sum of the multiplicities times the
// characters is not chi, so that irr does not hold all the irreducible characters that chi needs.
func Decompose(cl Classes, chi []Cyc, irr [][]Cyc) ([]int64, bool) {
	// region decompose
	mult := make([]int64, len(irr))
	rest := append([]Cyc(nil), chi...)
	for i, psi := range irr {
		r, ok := Inner(cl, chi, psi).Rational()
		if !ok || !r.IsInt() || r.Sign() < 0 {
			return nil, false
		}
		mult[i] = r.Num().Int64()
		for c := range rest {
			rest[c] = rest[c].Sub(psi[c].Scale(r))
		}
	}
	for _, v := range rest {
		if !Equal(v, Int(v.M, 0)) {
			return mult, false
		}
	}
	return mult, true
	// endregion
}

// SymAlt is the pair of characters of the symmetric square and the exterior square of a representation with the
// character chi: (chi(g)^2 + chi(g^2)) / 2 and (chi(g)^2 - chi(g^2)) / 2.
func SymAlt(cl Classes, chi []Cyc) (sym, alt []Cyc) {
	half := big.NewRat(1, 2)
	for c := range chi {
		sq, sq2 := chi[c].Mul(chi[c]), chi[cl.Square(c)]
		sym = append(sym, sq.Add(sq2).Scale(half))
		alt = append(alt, sq.Sub(sq2).Scale(half))
	}
	return sym, alt
}
