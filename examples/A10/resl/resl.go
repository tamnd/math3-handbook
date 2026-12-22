// Package resl computes with free resolutions over finite dimensional local
// algebras over a field with p elements, as in Chapter 3 of A10 Homological
// Algebra. It finds minimal resolutions, lifts of maps between resolutions
// and homotopies between two lifts. Every step is linear algebra over F_p.
//
// An element of the free module R^n is a vector of n blocks. Each block has
// the coordinates of an element of R in the fixed basis of the algebra.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package resl

import "errors"

// Algebra is a local algebra R of dimension Dim over the field with P
// elements. Its basis element 0 is the unit, and the other basis elements
// span the maximal ideal. Mul[i][j] has the coordinates of the product of
// the basis elements i and j.
type Algebra struct {
	P   int64
	Dim int
	Mul [][][]int64
}

// Map is a linear map from R^m to R^Rank. Cols[j] is the image of the basis
// element j of R^m, so m is the length of Cols.
type Map struct {
	Rank int
	Cols [][]int64
}

// ErrNoSolution says that a system of linear equations has no solution. For
// a lift this means that the target is not exact, or that the maps in
// degree 0 do not lift the same map.
var ErrNoSolution = errors.New("resl: no solution")

// Truncated returns the algebra F_p[x_1, ..., x_n]/(x_i^{e_i}) with the
// monomials as its basis. The number of the monomial with the exponents
// a_1, ..., a_n is a_1 + e_1 a_2 + e_1 e_2 a_3 + ...
func Truncated(p int64, e ...int) Algebra {
	dim := 1
	for _, x := range e {
		dim *= x
	}
	a := Algebra{P: p, Dim: dim, Mul: make([][][]int64, dim)}
	for i := range a.Mul {
		a.Mul[i] = make([][]int64, dim)
		for j := range a.Mul[i] {
			a.Mul[i][j] = make([]int64, dim)
			if k, ok := addExponents(i, j, e); ok {
				a.Mul[i][j][k] = 1
			}
		}
	}
	return a
}

// addExponents returns the number of the product of the monomials i and j,
// and false when the product is 0.
func addExponents(i, j int, e []int) (int, bool) {
	k, unit := 0, 1
	for _, x := range e {
		s := i%x + j%x
		if s >= x {
			return 0, false
		}
		k += s * unit
		unit *= x
		i /= x
		j /= x
	}
	return k, true
}

// Scale returns the product of the basis element i of R and the vector v.
func (a Algebra) Scale(i int, v []int64) []int64 {
	w := make([]int64, len(v))
	for s := 0; s < len(v); s += a.Dim {
		for j := 0; j < a.Dim; j++ {
			if v[s+j] == 0 {
				continue
			}
			for k, c := range a.Mul[i][j] {
				w[s+k] = (w[s+k] + v[s+j]*c) % a.P
			}
		}
	}
	return w
}

// Apply returns the image of the vector v under f.
func (a Algebra) Apply(f Map, v []int64) []int64 {
	w := make([]int64, f.Rank*a.Dim)
	for j, col := range f.Cols {
		for i := 0; i < a.Dim; i++ {
			if c := v[j*a.Dim+i]; c != 0 {
				w = a.sub(w, a.Scale(i, col), a.P-c)
			}
		}
	}
	return w
}

// sub returns v - c w.
func (a Algebra) sub(v, w []int64, c int64) []int64 {
	r := make([]int64, len(v))
	for i := range v {
		r[i] = (v[i] + (a.P-c%a.P)*w[i]) % a.P
	}
	return r
}

// Matrix returns the images of the basis b_i e_j of R^m over F_p, in the
// order of the blocks.
func (a Algebra) Matrix(f Map) [][]int64 {
	var m [][]int64
	for _, col := range f.Cols {
		for i := 0; i < a.Dim; i++ {
			m = append(m, a.Scale(i, col))
		}
	}
	return m
}

// Span is a subspace of a space over F_p. Each row has the entry 1 at its
// pivot, and each vector that is added is reduced by the rows before it.
// With tag[i], the program remembers how row i was made from the vectors.
type Span struct {
	p     int64
	rows  [][]int64
	tag   [][]int64
	pivot []int
}

// reduce subtracts multiples of the rows from v, and the same multiples of
// the tags from t.
func (s *Span) reduce(v, t []int64) {
	for i, row := range s.rows {
		c := v[s.pivot[i]]
		if c == 0 {
			continue
		}
		for j := range v {
			v[j] = (v[j] + (s.p-c)*row[j]) % s.p
		}
		for j := range t {
			t[j] = (t[j] + (s.p-c)*s.tag[i][j]) % s.p
		}
	}
}

// Add adds v to the span and reports whether the span has grown. The slice
// t is changed to the tag of the reduced vector.
func (s *Span) Add(v, t []int64) bool {
	v = append([]int64(nil), v...)
	s.reduce(v, t)
	for j, x := range v {
		if x == 0 {
			continue
		}
		inv := power(x, s.p-2, s.p)
		for i := range v {
			v[i] = v[i] * inv % s.p
		}
		tag := make([]int64, len(t))
		for i := range t {
			tag[i] = t[i] * inv % s.p
		}
		s.rows, s.tag, s.pivot = append(s.rows, v), append(s.tag, tag), append(s.pivot, j)
		return true
	}
	return false
}

func power(x, e, p int64) int64 {
	r := int64(1) % p
	for ; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = r * x % p
		}
		x = x * x % p
	}
	return r
}

// eliminate returns the span of the images of the basis of R^m, with tags in
// R^m, and a basis of the kernel of f.
func (a Algebra) eliminate(f Map) (*Span, [][]int64) {
	s := &Span{p: a.P}
	var kernel [][]int64
	m := a.Matrix(f)
	for i, v := range m {
		t := make([]int64, len(m))
		t[i] = 1
		if !s.Add(v, t) {
			kernel = append(kernel, t)
		}
	}
	return s, kernel
}

// Kernel returns a basis over F_p of the kernel of f.
func (a Algebra) Kernel(f Map) [][]int64 {
	_, k := a.eliminate(f)
	return k
}

// Solve returns for each vector v of the list a vector x with f(x) = v.
func (a Algebra) Solve(f Map, list [][]int64) ([][]int64, error) {
	s, _ := a.eliminate(f)
	var sol [][]int64
	for _, v := range list {
		v = append([]int64(nil), v...)
		t := make([]int64, len(f.Cols)*a.Dim)
		s.reduce(v, t)
		for _, x := range v {
			if x != 0 {
				return nil, ErrNoSolution
			}
		}
		sol = append(sol, a.sub(make([]int64, len(t)), t, 1))
	}
	return sol, nil
}

// Resolve returns the first n maps of the minimal resolution of R^rank/K.
// The list k is a basis over F_p of the submodule K, which lies in the
// maximal ideal times R^rank.
func (a Algebra) Resolve(rank int, k [][]int64, n int) []Map {
	var res []Map
	// region minimal
	for len(res) < n {
		span := &Span{p: a.P}
		for _, v := range k {
			for i := 1; i < a.Dim; i++ {
				span.Add(a.Scale(i, v), nil) // the span is mK
			}
		}
		d := Map{Rank: rank}
		for _, v := range k {
			if span.Add(v, nil) { // v is new modulo mK
				d.Cols = append(d.Cols, v)
			}
		}
		res = append(res, d)
		k, rank = a.Kernel(d), len(d.Cols)
	}
	// endregion
	return res
}

// ResidueField returns a basis of the maximal ideal. It is the module K for
// the resolution of the field k = R/m.
func (a Algebra) ResidueField() [][]int64 {
	var k [][]int64
	for i := 1; i < a.Dim; i++ {
		v := make([]int64, a.Dim)
		v[i] = 1
		k = append(k, v)
	}
	return k
}

// Lift returns lifts f[0], f[1], ... of the map f0 in degree 0 between the
// complexes with the maps p[0]: P_1 -> P_0, p[1]: P_2 -> P_1, ... and
// q[0]: Q_1 -> Q_0, ..., so that q[n-1] f[n] = f[n-1] p[n-1].
func (a Algebra) Lift(f0 Map, p, q []Map) ([]Map, error) {
	f := []Map{f0}
	for n := 0; n < len(p) && n < len(q); n++ {
		var rhs [][]int64
		for _, c := range p[n].Cols {
			rhs = append(rhs, a.Apply(f[n], c))
		}
		sol, err := a.Solve(q[n], rhs)
		if err != nil {
			return nil, err
		}
		f = append(f, Map{Rank: len(q[n].Cols), Cols: sol})
	}
	return f, nil
}

// Minus returns f - g for two maps with the same source and target.
func (a Algebra) Minus(f, g Map) Map {
	h := Map{Rank: f.Rank}
	for j := range f.Cols {
		h.Cols = append(h.Cols, a.sub(f.Cols[j], g.Cols[j], 1))
	}
	return h
}

// Homotopy returns the maps s[n]: P_n -> Q_{n+1} with
// t[n] = q[n] s[n] + s[n-1] p[n-1], for a morphism t that lifts 0.
func (a Algebra) Homotopy(t, p, q []Map) ([]Map, error) {
	// region homotopy
	var s []Map
	for n := 0; n < len(t) && n < len(q); n++ {
		var rhs [][]int64
		for j, v := range t[n].Cols {
			if n > 0 {
				v = a.sub(v, a.Apply(s[n-1], p[n-1].Cols[j]), 1)
			}
			rhs = append(rhs, v)
		}
		sol, err := a.Solve(q[n], rhs)
		if err != nil {
			return nil, err
		}
		s = append(s, Map{Rank: len(q[n].Cols), Cols: sol})
	}
	// endregion
	return s, nil
}
