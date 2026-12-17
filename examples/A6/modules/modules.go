// Package modules computes with modules over rings that need not be
// commutative, as in Chapter 1 of A6 Modules. It finds the commutant of a
// list of matrices over a field, which is the ring of endomorphisms of the
// module that the matrices define, and it lists the submodules of a finite
// module over a finite ring by closure. Later chapters of A6 import it.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package modules

import (
	"errors"
	"sort"

	"github.com/tamnd/math3-handbook/examples/A2/field"
)

// ErrShape says that the matrices are not square of one size.
var ErrShape = errors.New("modules: the matrices must be square of one size")

// Commutant returns a basis of the space of the n by n matrices X over f
// with XA = AX for every A in mats. This space is the ring of endomorphisms
// of the module k^n over the algebra that the matrices generate. The
// unknowns are the n^2 entries of X, read row by row, and each A gives n^2
// linear equations. The basis is the null space of the system, found by
// row reduction. It costs O(m n^6) field operations for m matrices.
func Commutant[E any](f field.Field[E], n int, mats [][][]E) ([][][]E, error) {
	for _, a := range mats {
		if len(a) != n {
			return nil, ErrShape
		}
		for _, row := range a {
			if len(row) != n {
				return nil, ErrShape
			}
		}
	}
	// region commutant
	var eqs [][]E
	for _, a := range mats {
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				// (XA - AX)_{ij} = sum_k X_{ik} A_{kj} - A_{ik} X_{kj}
				row := make([]E, n*n)
				for t := range row {
					row[t] = f.Zero()
				}
				for k := 0; k < n; k++ {
					row[i*n+k] = f.Add(row[i*n+k], a[k][j])
					row[k*n+j] = f.Add(row[k*n+j], f.Neg(a[i][k]))
				}
				eqs = append(eqs, row)
			}
		}
	}
	vecs := NullSpace(f, eqs, n*n)
	// endregion
	basis := make([][][]E, len(vecs))
	for b, v := range vecs {
		x := make([][]E, n)
		for i := range x {
			x[i] = append([]E(nil), v[i*n:(i+1)*n]...)
		}
		basis[b] = x
	}
	return basis, nil
}

// NullSpace returns a basis of the vectors v of length cols over f with
// Av = 0, one vector for each column of A without a pivot. A may have no
// rows, and then the basis is the standard basis.
func NullSpace[E any](f field.Field[E], a [][]E, cols int) [][]E {
	var pivots []int
	var r [][]E
	if len(a) > 0 {
		r, pivots = field.RREF(f, a)
	}
	isPivot := make([]bool, cols)
	for _, p := range pivots {
		isPivot[p] = true
	}
	var basis [][]E
	for free := 0; free < cols; free++ {
		if isPivot[free] {
			continue
		}
		v := make([]E, cols)
		for t := range v {
			v[t] = f.Zero()
		}
		v[free] = f.One()
		for i, p := range pivots {
			v[p] = f.Neg(r[i][free])
		}
		basis = append(basis, v)
	}
	return basis
}

// Finite is a finite module over a finite ring. Its group is
// Z/Mods[0] + ... + Z/Mods[k-1], and the ring acts through generators: the
// generator g sends the column v to Acts[g] v, with entries reduced modulo
// Mods. A subgroup is a submodule when every generator maps it into itself.
// With no generators the ring is Z, and the submodules are the subgroups.
// The entry Acts[g][i][j] must be a multiple of Mods[i]/gcd(Mods[i], Mods[j]),
// so that the map is well defined; New checks this.
type Finite struct {
	Mods []int
	Acts [][][]int
	size int
}

// ErrAction says that a generator does not give a well defined map.
var ErrAction = errors.New("modules: the action is not well defined on the group")

// New returns the finite module with the given group and generators.
func New(mods []int, acts [][][]int) (*Finite, error) {
	size := 1
	for _, m := range mods {
		if m < 1 {
			return nil, ErrShape
		}
		size *= m
	}
	k := len(mods)
	for _, a := range acts {
		if len(a) != k {
			return nil, ErrShape
		}
		for i, row := range a {
			if len(row) != k {
				return nil, ErrShape
			}
			for j, x := range row {
				// e_j has order Mods[j], so Mods[j] x must be 0 modulo Mods[i].
				if (mods[j]*x)%mods[i] != 0 {
					return nil, ErrAction
				}
			}
		}
	}
	return &Finite{Mods: mods, Acts: acts, size: size}, nil
}

// Size returns the number of elements of the module.
func (m *Finite) Size() int { return m.size }

// Vector returns the coordinates of the element with the given index. The
// first coordinate changes fastest.
func (m *Finite) Vector(x int) []int {
	v := make([]int, len(m.Mods))
	for i, q := range m.Mods {
		v[i] = x % q
		x /= q
	}
	return v
}

// Index returns the index of the element with the given coordinates.
func (m *Finite) Index(v []int) int {
	x := 0
	for i := len(m.Mods) - 1; i >= 0; i-- {
		q := m.Mods[i]
		x = x*q + ((v[i]%q)+q)%q
	}
	return x
}

// Add returns the index of the sum of two elements.
func (m *Finite) Add(x, y int) int {
	u, v := m.Vector(x), m.Vector(y)
	for i := range u {
		u[i] += v[i]
	}
	return m.Index(u)
}

// Act returns the index of g x, for the generator with index g.
func (m *Finite) Act(g, x int) int {
	v := m.Vector(x)
	a := m.Acts[g]
	w := make([]int, len(v))
	for i := range a {
		s := 0
		for j, c := range a[i] {
			s += c * v[j]
		}
		w[i] = s
	}
	return m.Index(w)
}

// Span returns the submodule generated by the elements xs, as a sorted
// list of indices. It closes the set under sums and under the generators.
func (m *Finite) Span(xs []int) []int {
	// region span
	in := make([]bool, m.size)
	in[0] = true
	set := []int{0}
	queue := append([]int(nil), xs...)
	for len(queue) > 0 {
		x := queue[0]
		queue = queue[1:]
		if in[x] {
			continue
		}
		in[x] = true
		set = append(set, x)
		for _, y := range set { // sums with the elements found so far
			if s := m.Add(x, y); !in[s] {
				queue = append(queue, s)
			}
		}
		for g := range m.Acts { // images under the generators
			if s := m.Act(g, x); !in[s] {
				queue = append(queue, s)
			}
		}
	}
	// endregion
	sort.Ints(set)
	return set
}

// Submodules returns all submodules, each as a sorted list of indices, in
// the order of their sizes and then of their elements. It starts from the
// zero submodule and adds one element at a time to each submodule found,
// so it finds every submodule, since each one is generated by its
// elements. It suits modules with a few hundred elements.
func (m *Finite) Submodules() [][]int {
	key := func(s []int) string {
		b := make([]byte, m.size)
		for _, x := range s {
			b[x] = 1
		}
		return string(b)
	}
	zero := []int{0}
	found := map[string][]int{key(zero): zero}
	queue := [][]int{zero}
	// region submodules
	for len(queue) > 0 {
		s := queue[0]
		queue = queue[1:]
		in := make([]bool, m.size)
		for _, x := range s {
			in[x] = true
		}
		for x := 0; x < m.size; x++ {
			if in[x] {
				continue
			}
			t := m.Span(append(append([]int(nil), s...), x))
			if k := key(t); found[k] == nil {
				found[k] = t
				queue = append(queue, t)
			}
		}
	}
	// endregion
	out := make([][]int, 0, len(found))
	for _, s := range found {
		out = append(out, s)
	}
	sort.Slice(out, func(i, j int) bool {
		if len(out[i]) != len(out[j]) {
			return len(out[i]) < len(out[j])
		}
		for t := range out[i] {
			if out[i][t] != out[j][t] {
				return out[i][t] < out[j][t]
			}
		}
		return false
	})
	return out
}

// CommutingPairClasses returns the number of pairs (A, B) of 2 by 2
// matrices over F_p with AB = BA, and the number of their classes under
// simultaneous conjugation (A, B) -> (gAg^-1, gBg^-1) by invertible g. The
// classes are the k[x, y]-module structures on F_p^2 up to isomorphism.
func CommutingPairClasses(p int) (pairs, classes int) {
	type mat [4]int
	mul := func(x, y mat) mat {
		return mat{(x[0]*y[0] + x[1]*y[2]) % p, (x[0]*y[1] + x[1]*y[3]) % p,
			(x[2]*y[0] + x[3]*y[2]) % p, (x[2]*y[1] + x[3]*y[3]) % p}
	}
	var all, gl []mat
	for t := 0; t < p*p*p*p; t++ {
		x := mat{t % p, t / p % p, t / (p * p) % p, t / (p * p * p)}
		all = append(all, x)
		if (x[0]*x[3]-x[1]*x[2])%p != 0 {
			gl = append(gl, x)
		}
	}
	inv := map[mat]mat{}
	for _, g := range gl {
		for _, h := range gl {
			if mul(g, h) == (mat{1, 0, 0, 1}) {
				inv[g] = h
			}
		}
	}
	seen := map[[2]mat]bool{}
	for _, a := range all {
		for _, b := range all {
			if mul(a, b) != mul(b, a) {
				continue
			}
			pairs++
			if seen[[2]mat{a, b}] {
				continue
			}
			classes++
			for _, g := range gl {
				seen[[2]mat{mul(mul(g, a), inv[g]), mul(mul(g, b), inv[g])}] = true
			}
		}
	}
	return pairs, classes
}
