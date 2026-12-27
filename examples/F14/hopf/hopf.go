// Package hopf stores finite-dimensional Hopf algebras over a field with p
// elements as tables. It checks all axioms on the basis, so a table that
// passes is a Hopf algebra. This is the program of F14, Chapter 4.
package hopf

import (
	"errors"
	"slices"
)

// Vector is an element: its coefficients in the basis, from 0 to p - 1.
type Vector []int

// Hopf is a vector space of dimension N over the field with P elements, with
// the maps of a Hopf algebra given on the basis. An element of the tensor
// square is a Vector of length N*N, and the entry i*N + j belongs to e_i ⊗ e_j.
type Hopf struct {
	P, N     int
	Mul      [][]Vector // Mul[i][j] = e_i e_j
	One      Vector
	Comul    []Vector // Comul[i] = Δ(e_i), of length N*N
	Counit   Vector
	Antipode []Vector // Antipode[i] = S(e_i)
}

func newHopf(p, n int) *Hopf {
	h := &Hopf{P: p, N: n, One: make(Vector, n), Counit: make(Vector, n)}
	for range n {
		row := make([]Vector, n)
		for j := range row {
			row[j] = make(Vector, n)
		}
		h.Mul = append(h.Mul, row)
		h.Comul = append(h.Comul, make(Vector, n*n))
		h.Antipode = append(h.Antipode, make(Vector, n))
	}
	return h
}

func power(q, k, p int) int {
	r := 1
	for range k {
		r = r * q % p
	}
	return r
}

// Product returns xy.
func (h *Hopf) Product(x, y Vector) Vector {
	z := make(Vector, h.N)
	for i, a := range x {
		for j, b := range y {
			for k, c := range h.Mul[i][j] {
				z[k] = (z[k] + a*b%h.P*c) % h.P
			}
		}
	}
	return z
}

// Coproduct returns Δ(x).
func (h *Hopf) Coproduct(x Vector) Vector { return apply(h.Comul, x, h.P) }

// S returns the antipode of x.
func (h *Hopf) S(x Vector) Vector { return apply(h.Antipode, x, h.P) }

// apply returns the value at x of the linear map with the given columns.
func apply(columns []Vector, x Vector, p int) Vector {
	y := make(Vector, len(columns[0]))
	for i, a := range x {
		for k, c := range columns[i] {
			y[k] = (y[k] + a*c) % p
		}
	}
	return y
}

func (h *Hopf) basis(i int) Vector {
	e := make(Vector, h.N)
	e[i] = 1
	return e
}

// Tensor returns x ⊗ y.
func (h *Hopf) Tensor(x, y Vector) Vector {
	z := make(Vector, len(x)*len(y))
	for i, a := range x {
		for j, b := range y {
			z[i*len(y)+j] = a * b % h.P
		}
	}
	return z
}

// squareProduct multiplies in H ⊗ H.
func (h *Hopf) squareProduct(x, y Vector) Vector {
	z := make(Vector, h.N*h.N)
	for i, a := range x {
		for j, b := range y {
			if a*b == 0 {
				continue
			}
			t := h.Tensor(h.Mul[i/h.N][j/h.N], h.Mul[i%h.N][j%h.N])
			for k, c := range t {
				z[k] = (z[k] + a*b%h.P*c) % h.P
			}
		}
	}
	return z
}

// Taft returns Taft's algebra of dimension n*n over the field with p elements.
// The number q must be a primitive n-th root of unity modulo p.
func Taft(n, q, p int) *Hopf {
	h := newHopf(p, n*n)
	// region taft
	at := func(i, j int) int { return i*n + j%n } // the place of x^i g^j
	h.One[at(0, 0)] = 1
	for i := range n {
		for j := range n {
			for k := range n - i { // (x^i g^j)(x^k g^l) = q^(jk) x^(i+k) g^(j+l)
				for l := range n {
					h.Mul[at(i, j)][at(k, l)][at(i+k, j+l)] = power(q, j*k, p)
				}
			}
		}
	}
	g, x := h.basis(at(0, 1)), h.basis(at(1, 0))
	h.extend(at, n,
		h.Tensor(g, g), h.sum(h.Tensor(h.One, x), h.Tensor(x, g)), // Δ(g), Δ(x)
		h.basis(at(0, n-1)), h.scale(p-1, h.basis(at(1, n-1)))) // S(g), S(x)
	// endregion
	return h
}

func (h *Hopf) sum(x, y Vector) Vector {
	z := make(Vector, len(x))
	for i := range x {
		z[i] = (x[i] + y[i]) % h.P
	}
	return z
}

func (h *Hopf) scale(c int, x Vector) Vector {
	z := make(Vector, len(x))
	for i := range x {
		z[i] = c * x[i] % h.P
	}
	return z
}

// extend fills Δ, ε and S on all x^i g^j from the values on g and x.
func (h *Hopf) extend(at func(i, j int) int, n int, dg, dx, sg, sx Vector) {
	for i := range n {
		for j := range n {
			d, s := h.Tensor(h.One, h.One), h.One
			for range i {
				d, s = h.squareProduct(d, dx), h.Product(sx, s)
			}
			for range j {
				d, s = h.squareProduct(d, dg), h.Product(sg, s)
			}
			h.Comul[at(i, j)], h.Antipode[at(i, j)] = d, s
		}
	}
	for j := range n {
		h.Counit[at(0, j)] = 1
	}
}

// Group returns the group algebra of a finite group. The entry table[i][j] is
// the number of the product, and the unit has the number 0.
func Group(table [][]int, p int) *Hopf {
	h := newHopf(p, len(table))
	h.One[0] = 1
	for i, row := range table {
		h.Counit[i] = 1
		h.Comul[i][i*h.N+i] = 1
		for j, k := range row {
			h.Mul[i][j][k] = 1
			if k == 0 {
				h.Antipode[i][j] = 1
			}
		}
	}
	return h
}

// Dual returns the dual Hopf algebra, in the dual basis.
func Dual(h *Hopf) *Hopf {
	d := newHopf(h.P, h.N)
	copy(d.One, h.Counit)
	copy(d.Counit, h.One)
	for i := range h.N {
		for j := range h.N {
			d.Antipode[i][j] = h.Antipode[j][i]
			for k := range h.N {
				d.Mul[i][j][k] = h.Comul[k][i*h.N+j]
				d.Comul[k][i*h.N+j] = h.Mul[i][j][k]
			}
		}
	}
	return d
}

// Check tests the axioms of a Hopf algebra on the basis.
func (h *Hopf) Check() error {
	n, p := h.N, h.P
	for i := range n {
		e, d := h.basis(i), h.Comul[i]
		if !slices.Equal(h.Product(h.One, e), e) || !slices.Equal(h.Product(e, h.One), e) {
			return errors.New("the unit law fails")
		}
		left, right := make(Vector, n), make(Vector, n)          // (ε ⊗ 1)Δ and (1 ⊗ ε)Δ
		twice, other := make(Vector, n*n*n), make(Vector, n*n*n) // (Δ ⊗ 1)Δ and (1 ⊗ Δ)Δ
		sl, sr := make(Vector, n), make(Vector, n)               // S * 1 and 1 * S
		for ab, c := range d {
			a, b := ab/n, ab%n
			left[b] = (left[b] + c*h.Counit[a]) % p
			right[a] = (right[a] + c*h.Counit[b]) % p
			for uv, f := range h.Comul[a] {
				twice[uv*n+b] = (twice[uv*n+b] + c*f) % p
			}
			for uv, f := range h.Comul[b] {
				other[a*n*n+uv] = (other[a*n*n+uv] + c*f) % p
			}
			sl = h.sum(sl, h.scale(c, h.Product(h.Antipode[a], h.basis(b))))
			sr = h.sum(sr, h.scale(c, h.Product(h.basis(a), h.Antipode[b])))
		}
		if !slices.Equal(left, e) || !slices.Equal(right, e) {
			return errors.New("the counit law fails")
		}
		if !slices.Equal(twice, other) {
			return errors.New("the coassociative law fails")
		}
		unit := h.scale(h.Counit[i], h.One)
		if !slices.Equal(sl, unit) || !slices.Equal(sr, unit) {
			return errors.New("the antipode axiom fails")
		}
		for j := range n {
			ef := h.Mul[i][j]
			for k := range n {
				if !slices.Equal(h.Product(ef, h.basis(k)), h.Product(e, h.Mul[j][k])) {
					return errors.New("the associative law fails")
				}
			}
			if !slices.Equal(h.Coproduct(ef), h.squareProduct(d, h.Comul[j])) {
				return errors.New("the coproduct does not respect products")
			}
			if h.counit(ef) != h.Counit[i]*h.Counit[j]%p {
				return errors.New("the counit does not respect products")
			}
		}
	}
	if !slices.Equal(h.Coproduct(h.One), h.Tensor(h.One, h.One)) || h.counit(h.One) != 1 {
		return errors.New("the coproduct or the counit does not respect 1")
	}
	return nil
}

func (h *Hopf) counit(x Vector) int {
	s := 0
	for i, a := range x {
		s = (s + a*h.Counit[i]) % h.P
	}
	return s
}

// AntipodeOrder returns the smallest m ≥ 1 such that the m-th power of S is
// the identity.
func (h *Hopf) AntipodeOrder() int {
	for m := 1; ; m++ {
		same := true
		for i := range h.N {
			x := h.basis(i)
			for range m {
				x = h.S(x)
			}
			same = same && slices.Equal(x, h.basis(i))
		}
		if same {
			return m
		}
	}
}

// GroupLikes tests all p^N elements and returns the group-like ones.
func (h *Hopf) GroupLikes() []Vector {
	var found []Vector
	x := make(Vector, h.N)
	for {
		if h.counit(x) == 1 && slices.Equal(h.Coproduct(x), h.Tensor(x, x)) {
			found = append(found, slices.Clone(x))
		}
		i := 0
		for i < h.N && x[i] == h.P-1 {
			x[i] = 0
			i++
		}
		if i == h.N {
			return found
		}
		x[i]++
	}
}

// ShearRank returns the rank of the map x ⊗ y ↦ Σ x_1 ⊗ x_2 y. It does not
// use the antipode.
func (h *Hopf) ShearRank() int {
	var rows []Vector
	for i := range h.N {
		for j := range h.N {
			rows = append(rows, h.squareProduct(h.Comul[i], h.Tensor(h.One, h.basis(j))))
		}
	}
	return rank(rows, h.P)
}

func rank(rows []Vector, p int) int {
	r := 0
	for c := range rows[0] {
		pivot := r
		for pivot < len(rows) && rows[pivot][c] == 0 {
			pivot++
		}
		if pivot == len(rows) {
			continue
		}
		rows[r], rows[pivot] = rows[pivot], rows[r]
		inverse := power(rows[r][c], p-2, p)
		for i := r + 1; i < len(rows); i++ {
			f := rows[i][c] * inverse % p
			for k := range rows[i] {
				rows[i][k] = ((rows[i][k]-f*rows[r][k])%p + p) % p
			}
		}
		r++
	}
	return r
}

// Commutative reports whether xy = yx for all x and y.
func (h *Hopf) Commutative() bool {
	for i := range h.N {
		for j := range h.N {
			if !slices.Equal(h.Mul[i][j], h.Mul[j][i]) {
				return false
			}
		}
	}
	return true
}
