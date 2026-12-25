// Package lexh computes with short exact sequences of complexes of finite
// dimensional vector spaces over the field with p elements, as in Chapter 2
// of A10 Homological Algebra. It finds the matrix of the connecting morphism,
// the cone of a morphism and the Bockstein homomorphisms of a complex of free
// groups. The complexes are those of the package chcx of Chapter 1, with
// entries that are read modulo p.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package lexh

import "github.com/tamnd/math3-handbook/examples/A10/chcx"

// Matrix is the integer matrix of the package chcx.
type Matrix = chcx.Matrix

// Sequence is a sequence of complexes A -> B -> C over the field with p
// elements. F[i] and G[i] are the matrices of the two morphisms in degree i.
type Sequence struct {
	A, B, C chcx.Complex
	F, G    map[int]Matrix
}

func mod(x, p int64) int64 { return ((x % p) + p) % p }

// inverse returns the inverse of x modulo the prime p.
func inverse(x, p int64) int64 {
	r, x := int64(1), mod(x, p)
	for e := p - 2; e > 0; e /= 2 {
		if e%2 == 1 {
			r = r * x % p
		}
		x = x * x % p
	}
	return r
}

// reduce returns the reduced row echelon form of m modulo p and the columns
// of its pivots. It uses only the first cols columns for pivots.
func reduce(m Matrix, cols int, p int64) (Matrix, []int) {
	a := make(Matrix, len(m))
	for i, row := range m {
		a[i] = make([]int64, len(row))
		for j, x := range row {
			a[i][j] = mod(x, p)
		}
	}
	var pivots []int
	for j := 0; j < cols && len(pivots) < len(a); j++ {
		r := len(pivots)
		t := r
		for t < len(a) && a[t][j] == 0 {
			t++
		}
		if t == len(a) {
			continue
		}
		a[r], a[t] = a[t], a[r]
		inv := inverse(a[r][j], p)
		for k := range a[r] {
			a[r][k] = a[r][k] * inv % p
		}
		for i := range a {
			if c := a[i][j]; i != r && c != 0 {
				for k := range a[i] {
					a[i][k] = mod(a[i][k]-c*a[r][k], p)
				}
			}
		}
		pivots = append(pivots, j)
	}
	return a, pivots
}

// Solve returns one solution x of m x = v modulo p. The second value reports
// whether there is one. For a matrix without rows it returns no entries.
func Solve(m Matrix, v []int64, p int64) ([]int64, bool) {
	if len(m) == 0 {
		return nil, true
	}
	n := len(m[0])
	a := make(Matrix, len(m))
	for i := range m {
		a[i] = append(append([]int64(nil), m[i]...), v[i])
	}
	a, pivots := reduce(a, n, p)
	for i := len(pivots); i < len(a); i++ {
		if a[i][n] != 0 {
			return nil, false
		}
	}
	x := make([]int64, n)
	for r, j := range pivots {
		x[j] = a[r][n]
	}
	return x, true
}

// Apply returns the vector m v modulo p.
func Apply(m Matrix, v []int64, p int64) []int64 {
	w := make([]int64, len(m))
	for i, row := range m {
		for j, x := range row {
			w[i] = mod(w[i]+mod(x, p)*mod(v[j], p), p)
		}
	}
	return w
}

// kernel returns a basis of the vectors v of length n with m v = 0 modulo p.
func kernel(m Matrix, n int, p int64) [][]int64 {
	a, pivots := reduce(m, n, p)
	isPivot := make([]bool, n)
	for _, j := range pivots {
		isPivot[j] = true
	}
	var basis [][]int64
	for j := 0; j < n; j++ {
		if isPivot[j] {
			continue
		}
		v := make([]int64, n)
		v[j] = 1
		for r, k := range pivots {
			v[k] = mod(-a[r][j], p)
		}
		basis = append(basis, v)
	}
	return basis
}

// columns returns the matrix with the given number of rows whose columns are
// the vectors vs, followed by the columns of m.
func columns(vs [][]int64, m Matrix, rows int) Matrix {
	a := make(Matrix, rows)
	for i := range a {
		for _, v := range vs {
			a[i] = append(a[i], v[i])
		}
		a[i] = append(a[i], m[i]...)
	}
	return a
}

// Basis returns cocycles of degree i of c modulo p whose classes form a basis
// of the cohomology of degree i of c modulo p.
func Basis(c chcx.Complex, i int, p int64) [][]int64 {
	z := kernel(c.D(i), c.Dim(i), p)
	d := c.D(i - 1)
	low := c.Dim(i - 1)
	// The coboundaries come first, so a pivot in a later column is a
	// cocycle that is new modulo the coboundaries and the ones before.
	m := make(Matrix, c.Dim(i))
	for r := range m {
		m[r] = append(m[r], d[r]...)
		for _, v := range z {
			m[r] = append(m[r], v[r])
		}
	}
	_, pivots := reduce(m, low+len(z), p)
	var basis [][]int64
	for _, j := range pivots {
		if j >= low {
			basis = append(basis, z[j-low])
		}
	}
	return basis
}

// Induced returns the matrix of the morphism that f, a morphism a -> b of
// complexes in degree i, induces on the cohomology of degree i modulo p.
func Induced(a, b chcx.Complex, f Matrix, i int, p int64) Matrix {
	from, to := Basis(a, i, p), Basis(b, i, p)
	h := chcx.Zero(len(to), len(from))
	for j, v := range from {
		x, _ := Solve(columns(to, b.D(i-1), b.Dim(i)), Apply(f, v, p), p)
		for r := range to {
			h[r][j] = x[r]
		}
	}
	return h
}

// Delta returns the matrix of the connecting morphism from the cohomology of
// C in degree i to the cohomology of A in degree i+1, for a short exact
// sequence s.
func Delta(s Sequence, i int, p int64) Matrix {
	basisC, basisA := Basis(s.C, i, p), Basis(s.A, i+1, p)
	delta := chcx.Zero(len(basisA), len(basisC))
	// region delta
	for j, c := range basisC {
		b, _ := Solve(s.G[i], c, p)
		a, _ := Solve(s.F[i+1], Apply(s.B.D(i), b, p), p)
		x, _ := Solve(columns(basisA, s.A.D(i), s.A.Dim(i+1)), a, p)
		for r := range basisA {
			delta[r][j] = x[r]
		}
	}
	// endregion
	return delta
}

// Bockstein returns the matrix of the Bockstein homomorphism from the
// cohomology of c modulo p in degree i to the one in degree i+1, for a
// complex c of free groups and a prime p.
func Bockstein(c chcx.Complex, i int, p int64) Matrix {
	from, to := Basis(c, i, p), Basis(c, i+1, p)
	beta := chcx.Zero(len(to), len(from))
	for j, v := range from {
		a := make([]int64, c.Dim(i+1))
		for r, row := range c.D(i) {
			for k, x := range row {
				a[r] += x * v[k]
			}
			a[r] /= p // exact, since v is a cocycle modulo p
		}
		x, _ := Solve(columns(to, c.D(i), c.Dim(i+1)), a, p)
		for r := range to {
			beta[r][j] = x[r]
		}
	}
	return beta
}
