// Package groupschemes computes with finite affine group schemes over the field
// with p elements. A group scheme is a commutative Hopf algebra that is given by
// tables, its points over a finite algebra R are the homomorphisms to R, and a
// representation is a matrix of functions. This is the program of F14, Chapter 11.
package groupschemes

import (
	"errors"
	"iter"
	"slices"
)

// Vector is a vector over the field with p elements.
type Vector = []int

// Algebra is a finite commutative algebra over the field with P elements, with
// the products of the basis vectors in Mul and the unit in One.
type Algebra struct {
	P   int
	Mul [][]Vector
	One Vector
}

// Quotient returns the algebra K[x]/(x^n - r) with the basis 1, x, ..., x^(n-1),
// where r is given by its coefficients.
func Quotient(p, n int, r ...int) Algebra {
	power := make([]Vector, 2*n) // the vector of x^k
	for k := range power {
		power[k] = make(Vector, n)
		if k < n {
			power[k][k] = 1
			continue
		}
		for i, c := range r {
			for j, y := range power[k-n+i] {
				power[k][j] = mod(power[k][j]+c*y, p)
			}
		}
	}
	a := Algebra{P: p, One: power[0]}
	for i := range n {
		a.Mul = append(a.Mul, power[i:i+n])
	}
	return a
}

// Product returns xy.
func (a Algebra) Product(x, y Vector) Vector {
	z := make(Vector, len(a.One))
	for i, s := range x {
		for j, t := range y {
			if s*t != 0 {
				add(z, s*t, a.Mul[i][j], a.P)
			}
		}
	}
	return z
}

// Elements gives all elements of the algebra. The caller keeps no slice.
func (a Algebra) Elements() iter.Seq[Vector] { return vectors(a.P, len(a.One)) }

// Hopf is a finite commutative Hopf algebra. Delta[k][i][j] is the coefficient of
// e_i ⊗ e_j in Δ(e_k), Counit[k] is ε(e_k), and Antipode[k] is S(e_k).
type Hopf struct {
	Algebra
	Delta    [][]Vector
	Counit   Vector
	Antipode []Vector
}

// Mu returns the algebra K[x]/(x^n - 1) of the group scheme μ_n.
func Mu(n, p int) Hopf {
	h := Hopf{Algebra: Quotient(p, n, 1), Counit: slices.Repeat(Vector{1}, n)}
	for k := range n {
		d := matrix(n, n)
		d[k][k] = 1
		h.Delta = append(h.Delta, d)
		h.Antipode = append(h.Antipode, unit(n, (n-k)%n))
	}
	return h
}

// Alpha returns the algebra K[x]/(x^p) of the group scheme α_p.
func Alpha(p int) Hopf {
	h := Hopf{Algebra: Quotient(p, p), Counit: unit(p, 0)}
	row := Vector{1} // the binomial coefficients of k
	for k := range p {
		d := matrix(p, p)
		for i, c := range row {
			d[i][k-i] = c
		}
		h.Delta = append(h.Delta, d)
		s := unit(p, k)
		s[k] = mod(1-2*(k%2), p) // S(x^k) = (-x)^k
		h.Antipode = append(h.Antipode, s)
		next := append(slices.Clone(row), 1)
		for i := 1; i <= k; i++ {
			next[i] = (row[i-1] + row[i]) % p
		}
		row = next
	}
	return h
}

// Constant returns the functions on a finite group with this multiplication
// table, where the element 0 is the unit of the group.
func Constant(table [][]int, p int) Hopf {
	n := len(table)
	h := Hopf{Algebra: Algebra{P: p, One: slices.Repeat(Vector{1}, n)}, Counit: unit(n, 0)}
	for k := range n {
		m, d := matrix(n, n), matrix(n, n)
		m[k][k] = 1 // e_k e_k = e_k, and the other products are 0
		for i, row := range table {
			d[i][slices.Index(row, k)] = 1
		}
		h.Mul = append(h.Mul, m)
		h.Delta = append(h.Delta, d)
		h.Antipode = append(h.Antipode, unit(n, slices.Index(table[k], 0)))
	}
	return h
}

// Check tests the laws of a commutative Hopf algebra on the basis.
func (h Hopf) Check() error {
	n, id := len(h.One), make([]Vector, len(h.One))
	for i := range n {
		id[i] = unit(n, i)
	}
	eps := Algebra{P: h.P, Mul: [][]Vector{{{1}}}, One: Vector{1}}
	trivial := make(Point, n) // η ∘ ε
	counit := make(Point, n)
	for k, c := range h.Counit {
		trivial[k], counit[k] = make(Vector, n), Vector{c}
		add(trivial[k], c, h.One, h.P)
	}
	if !h.homomorphism(eps, counit) {
		return errors.New("the counit is no homomorphism")
	}
	square := tensor(h.Algebra, h.Algebra)
	delta := make(Point, n)
	for k, d := range h.Delta {
		delta[k] = slices.Concat(d...)
	}
	if !h.homomorphism(square, delta) {
		return errors.New("the coproduct is no homomorphism")
	}
	for i := range n {
		for j := range n {
			if !slices.Equal(h.Mul[i][j], h.Mul[j][i]) {
				return errors.New("the product is not commutative")
			}
			for k := range n {
				if !slices.Equal(h.Product(h.Mul[i][j], id[k]), h.Product(id[i], h.Mul[j][k])) {
					return errors.New("the product is not associative")
				}
			}
		}
	}
	for _, v := range [][2]Point{{trivial, id}, {id, trivial}} {
		if !equal(h.Multiply(h.Algebra, v[0], v[1]), id) {
			return errors.New("the counit law fails")
		}
	}
	for _, v := range [][2]Point{{h.Antipode, id}, {id, h.Antipode}} {
		if !equal(h.Multiply(h.Algebra, v[0], v[1]), trivial) {
			return errors.New("the antipode law fails")
		}
	}
	regular := make(Coaction, n) // the coproduct is a coaction of H on itself
	for i := range n {
		regular[i] = make([]Vector, n)
		for j := range n {
			regular[i][j] = h.Delta[j][i]
		}
	}
	return h.CheckCoaction(regular)
}

// Point is a linear map from a Hopf algebra to an algebra R, given by the images
// of the basis vectors. A point of the group over R is a homomorphism.
type Point = []Vector

// Points returns the points of the group scheme over R.
func (h Hopf) Points(r Algebra) []Point {
	var points []Point
	n := len(r.One)
	for v := range vectors(h.P, len(h.One)*n) {
		g := slices.Collect(slices.Chunk(v, n))
		if h.homomorphism(r, g) {
			g = slices.Collect(slices.Chunk(slices.Clone(v), n))
			points = append(points, g)
		}
	}
	return points
}

// Multiply returns the convolution [g, h'] ∘ Δ, the product of two points over R.
func (h Hopf) Multiply(r Algebra, g, g1 Point) Point {
	out := make(Point, len(h.One))
	for k, d := range h.Delta {
		out[k] = make(Vector, len(r.One))
		for i, row := range d {
			for j, c := range row {
				if c != 0 {
					add(out[k], c, r.Product(g[i], g1[j]), h.P)
				}
			}
		}
	}
	return out
}

func (h Hopf) homomorphism(r Algebra, g Point) bool {
	if !slices.Equal(apply(g, h.One, h.P), r.One) {
		return false
	}
	for i, row := range h.Mul {
		for j, v := range row {
			if !slices.Equal(apply(g, v, h.P), r.Product(g[i], g[j])) {
				return false
			}
		}
	}
	return true
}

// Coaction is the matrix of the coefficients c_ij of ρ(e_j) = Σ e_i ⊗ c_ij.
type Coaction [][]Vector

// CheckCoaction tests Δ(c_ij) = Σ c_ik ⊗ c_kj and ε(c_ij) = δ_ij.
func (h Hopf) CheckCoaction(c Coaction) error {
	n := len(h.One)
	for i := range c {
		for j := range c {
			var eps int
			left, right := make(Vector, n*n), make(Vector, n*n)
			for k, x := range c[i][j] {
				eps = (eps + x*h.Counit[k]) % h.P
				add(left, x, slices.Concat(h.Delta[k]...), h.P)
			}
			if (i == j) != (eps == 1) || i != j && eps != 0 {
				return errors.New("the counit does not act as 1")
			}
			for k := range c {
				for s, x := range c[i][k] {
					add(right[s*n:s*n+n], x, c[k][j], h.P)
				}
			}
			if !slices.Equal(left, right) {
				return errors.New("the matrix does not respect the coproduct")
			}
		}
	}
	return nil
}

// Act returns the matrix over R by which the point g acts, c_ij(g).
func (h Hopf) Act(c Coaction, g Point) [][]Vector {
	m := make([][]Vector, len(c))
	for i, row := range c {
		for _, f := range row {
			m[i] = append(m[i], apply(g, f, h.P))
		}
	}
	return m
}

// Generated returns the dimension of the subalgebra that the c_ij and S(c_ij)
// generate. The representation is faithful if this is the dimension of H.
func (h Hopf) Generated(c Coaction) int {
	var generators []Vector
	for _, f := range slices.Concat(c...) {
		generators = append(generators, f, apply(h.Antipode, f, h.P))
	}
	s := span{p: h.P}
	s.insert(h.One)
	for i := 0; i < len(s.rows); i++ { // the span grows while we go through it
		for _, f := range generators {
			s.insert(h.Product(s.rows[i], f))
		}
	}
	return len(s.rows)
}

// SL2 returns the matrices (a, b, c, d) over R with ad - bc = 1.
func SL2(r Algebra) [][4]Vector {
	var out [][4]Vector
	n := len(r.One)
	for v := range vectors(r.P, 4*n) {
		a, b, c, d := v[:n], v[n:2*n], v[2*n:3*n], v[3*n:]
		det := r.Product(a, d)
		add(det, -1, r.Product(b, c), r.P)
		if slices.Equal(det, r.One) {
			w := slices.Clone(v)
			out = append(out, [4]Vector{w[:n], w[n : 2*n], w[2*n : 3*n], w[3*n:]})
		}
	}
	return out
}

func mod(a, p int) int { return ((a % p) + p) % p }

func add(v Vector, c int, w Vector, p int) {
	for i, x := range w {
		v[i] = mod(v[i]+c*x, p)
	}
}

func unit(n, i int) Vector {
	v := make(Vector, n)
	v[i] = 1
	return v
}

func matrix(m, n int) []Vector {
	a := make([]Vector, m)
	for i := range a {
		a[i] = make(Vector, n)
	}
	return a
}

func equal(g, h []Vector) bool { return slices.EqualFunc(g, h, slices.Equal[Vector]) }

// apply returns the value at v of the linear map with these images of the basis.
func apply(images []Vector, v Vector, p int) Vector {
	out := make(Vector, len(images[0]))
	for i, c := range v {
		add(out, c, images[i], p)
	}
	return out
}

// tensor returns A ⊗ B with the basis e_i ⊗ f_j in the order of the rows.
func tensor(a, b Algebra) Algebra {
	pure := func(x, y Vector) Vector {
		var z Vector
		for _, s := range x {
			for _, t := range y {
				z = append(z, s*t%a.P)
			}
		}
		return z
	}
	t := Algebra{P: a.P, One: pure(a.One, b.One)}
	for i := range a.One {
		for j := range b.One {
			var row []Vector
			for k := range a.One {
				for l := range b.One {
					row = append(row, pure(a.Mul[i][k], b.Mul[j][l]))
				}
			}
			t.Mul = append(t.Mul, row)
		}
	}
	return t
}

// vectors gives all vectors of length n modulo p, always in the same slice.
func vectors(p, n int) iter.Seq[Vector] {
	return func(yield func(Vector) bool) {
		v := make(Vector, n)
		for yield(v) {
			i := 0
			for ; i < n && v[i] == p-1; i++ {
				v[i] = 0
			}
			if i == n {
				return
			}
			v[i]++
		}
	}
}

// span is a subspace with a basis in which each row has a pivot 1 that the later
// rows do not have.
type span struct {
	p      int
	rows   []Vector
	pivots []int
}

func (s *span) insert(v Vector) {
	v = slices.Clone(v)
	for i, row := range s.rows {
		add(v, -v[s.pivots[i]], row, s.p)
	}
	k := slices.IndexFunc(v, func(x int) bool { return x != 0 })
	if k < 0 {
		return
	}
	inverse := 1
	for v[k]*inverse%s.p != 1 {
		inverse++
	}
	scaled := make(Vector, len(v))
	add(scaled, inverse, v, s.p)
	s.rows, s.pivots = append(s.rows, scaled), append(s.pivots, k)
}
