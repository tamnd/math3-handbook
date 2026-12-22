// Package algebras computes the numbers that the front and back matter of A9 print for the algebras that run through
// the book: the brackets, centers, derived algebras, Killing forms and derivations of the small algebras, the
// dimensions and Killing forms of the classical algebras, the roots of sl_3, so_4, so_5 and sp_4, the root systems of
// rank 2 and of E_8 with their Weyl groups, the weights of one module of sl_3, and the numbers in the answers to the
// test "Are you ready?".
package algebras

import "math/big"

// This file serves A9, front matter, "The algebras of this book": exact matrices over the rationals and the
// invariants of a Lie algebra of matrices.

// Matrix is a matrix with rational entries, stored by rows.
type Matrix [][]*big.Rat

// Zero returns the n x m zero matrix.
func Zero(n, m int) Matrix {
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]*big.Rat, m)
		for j := range a[i] {
			a[i][j] = new(big.Rat)
		}
	}
	return a
}

// FromInts builds a matrix from rows of integers.
func FromInts(rows [][]int64) Matrix {
	a := Zero(len(rows), len(rows[0]))
	for i, r := range rows {
		for j, x := range r {
			a[i][j].SetInt64(x)
		}
	}
	return a
}

// Unit returns the n x n matrix unit E_ij, with indices from 1 as on the page.
func Unit(n, i, j int) Matrix {
	a := Zero(n, n)
	a[i-1][j-1].SetInt64(1)
	return a
}

// Identity returns the n x n identity matrix.
func Identity(n int) Matrix {
	a := Zero(n, n)
	for i := 0; i < n; i++ {
		a[i][i].SetInt64(1)
	}
	return a
}

// Mul returns the product ab.
func Mul(a, b Matrix) Matrix {
	c := Zero(len(a), len(b[0]))
	t := new(big.Rat)
	for i := range a {
		for j := range b[0] {
			for k := range b {
				c[i][j].Add(c[i][j], t.Mul(a[i][k], b[k][j]))
			}
		}
	}
	return c
}

// Add returns a + s b.
func Add(a, b Matrix, s int64) Matrix {
	c := Zero(len(a), len(a[0]))
	t := new(big.Rat)
	r := big.NewRat(s, 1)
	for i := range a {
		for j := range a[i] {
			c[i][j].Add(a[i][j], t.Mul(r, b[i][j]))
		}
	}
	return c
}

// Transpose returns the transpose of a.
func Transpose(a Matrix) Matrix {
	c := Zero(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			c[j][i].Set(a[i][j])
		}
	}
	return c
}

// Bracket returns the commutator [a, b] = ab - ba.
func Bracket(a, b Matrix) Matrix { return Add(Mul(a, b), Mul(b, a), -1) }

// Trace returns the trace of a square matrix.
func Trace(a Matrix) *big.Rat {
	s := new(big.Rat)
	for i := range a {
		s.Add(s, a[i][i])
	}
	return s
}

// TraceOfProduct returns tr(ab) without forming the product.
func TraceOfProduct(a, b Matrix) *big.Rat {
	s := new(big.Rat)
	t := new(big.Rat)
	for i := range a {
		for k := range b {
			if a[i][k].Sign() != 0 && b[k][i].Sign() != 0 {
				s.Add(s, t.Mul(a[i][k], b[k][i]))
			}
		}
	}
	return s
}

// Equal reports whether two matrices are equal.
func Equal(a, b Matrix) bool {
	if len(a) != len(b) || len(a[0]) != len(b[0]) {
		return false
	}
	for i := range a {
		for j := range a[i] {
			if a[i][j].Cmp(b[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

// IsZero reports whether every entry of a is 0.
func IsZero(a Matrix) bool {
	for i := range a {
		for j := range a[i] {
			if a[i][j].Sign() != 0 {
				return false
			}
		}
	}
	return true
}

func flatten(a Matrix) []*big.Rat {
	var v []*big.Rat
	for _, r := range a {
		v = append(v, r...)
	}
	return v
}

func copyRows(rows [][]*big.Rat) [][]*big.Rat {
	c := make([][]*big.Rat, len(rows))
	for i, r := range rows {
		c[i] = make([]*big.Rat, len(r))
		for j, x := range r {
			c[i][j] = new(big.Rat).Set(x)
		}
	}
	return c
}

// rref puts a copy of rows in reduced row echelon form and returns it with its pivot columns.
func rref(rows [][]*big.Rat) ([][]*big.Rat, []int) {
	m := copyRows(rows)
	var piv []int
	if len(m) == 0 {
		return m, piv
	}
	r := 0
	t := new(big.Rat)
	for c := 0; c < len(m[0]) && r < len(m); c++ {
		p := -1
		for i := r; i < len(m); i++ {
			if m[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		m[r], m[p] = m[p], m[r]
		inv := new(big.Rat).Inv(m[r][c])
		for j := range m[r] {
			m[r][j].Mul(m[r][j], inv)
		}
		for i := range m {
			if i != r && m[i][c].Sign() != 0 {
				f := new(big.Rat).Set(m[i][c])
				for j := range m[i] {
					m[i][j].Sub(m[i][j], t.Mul(f, m[r][j]))
				}
			}
		}
		piv = append(piv, c)
		r++
	}
	return m, piv
}

// Rank returns the rank of a list of rows.
func Rank(rows [][]*big.Rat) int {
	_, piv := rref(rows)
	return len(piv)
}

// NullSpace returns a basis of the solutions x of rows * x = 0, for vectors x of length n.
func NullSpace(rows [][]*big.Rat, n int) [][]*big.Rat {
	m, piv := rref(rows)
	isPiv := make([]bool, n)
	for _, p := range piv {
		isPiv[p] = true
	}
	var basis [][]*big.Rat
	for f := 0; f < n; f++ {
		if isPiv[f] {
			continue
		}
		v := make([]*big.Rat, n)
		for i := range v {
			v[i] = new(big.Rat)
		}
		v[f].SetInt64(1)
		for i, p := range piv {
			v[p].Neg(m[i][f])
		}
		basis = append(basis, v)
	}
	return basis
}

// Det returns the determinant of a square matrix.
func Det(a Matrix) *big.Rat {
	m := copyRows(a)
	n := len(m)
	d := big.NewRat(1, 1)
	t := new(big.Rat)
	for c := 0; c < n; c++ {
		p := -1
		for i := c; i < n; i++ {
			if m[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			return new(big.Rat)
		}
		if p != c {
			m[c], m[p] = m[p], m[c]
			d.Neg(d)
		}
		d.Mul(d, m[c][c])
		for i := c + 1; i < n; i++ {
			f := new(big.Rat).Quo(m[i][c], m[c][c])
			for j := c; j < n; j++ {
				m[i][j].Sub(m[i][j], t.Mul(f, m[c][j]))
			}
		}
	}
	return d
}

// Algebra is a Lie algebra of n x n matrices, given by a basis. The bracket is the commutator.
type Algebra struct {
	Basis []Matrix
}

// Dim returns the dimension of the algebra.
func (l Algebra) Dim() int { return len(l.Basis) }

// solver finds coordinates in a basis of matrices: it keeps d entries of the matrices on which the basis is
// independent, and the inverse of the basis restricted to them.
type solver struct {
	basis  []Matrix
	places [][2]int
	inv    Matrix
}

func newSolver(basis []Matrix) *solver {
	d := len(basis)
	n, m := len(basis[0]), len(basis[0][0])
	s := &solver{basis: basis}
	var rows [][]*big.Rat
	for i := 0; i < n && len(s.places) < d; i++ {
		for j := 0; j < m && len(s.places) < d; j++ {
			row := make([]*big.Rat, d)
			for k, b := range basis {
				row[k] = b[i][j]
			}
			if Rank(append(copyRows(rows), row)) > len(rows) {
				rows = append(rows, row)
				s.places = append(s.places, [2]int{i, j})
			}
		}
	}
	if len(s.places) < d {
		panic("algebras: the basis is not independent")
	}
	// invert the d x d matrix rows by row reduction of [rows | I]
	aug := make([][]*big.Rat, d)
	for i := range aug {
		aug[i] = make([]*big.Rat, 2*d)
		for k := 0; k < d; k++ {
			aug[i][k] = rows[i][k]
			aug[i][d+k] = new(big.Rat)
		}
		aug[i][d+i] = big.NewRat(1, 1)
	}
	red, _ := rref(aug)
	s.inv = Zero(d, d)
	for i := 0; i < d; i++ {
		for k := 0; k < d; k++ {
			s.inv[i][k].Set(red[i][d+k])
		}
	}
	return s
}

func (s *solver) coords(x Matrix) ([]*big.Rat, bool) {
	d := len(s.basis)
	c := make([]*big.Rat, d)
	t := new(big.Rat)
	for i := 0; i < d; i++ {
		c[i] = new(big.Rat)
		for k, p := range s.places {
			c[i].Add(c[i], t.Mul(s.inv[i][k], x[p[0]][p[1]]))
		}
	}
	y := Zero(len(x), len(x[0]))
	for k, b := range s.basis {
		y = Add(y, scale(b, c[k]), 1)
	}
	return c, Equal(x, y)
}

func (s *solver) mustCoords(x Matrix) []*big.Rat {
	c, ok := s.coords(x)
	if !ok {
		panic("algebras: a bracket left the algebra")
	}
	return c
}

// Coords returns the coordinates of x in the basis, and false when x is not in the span.
func (l Algebra) Coords(x Matrix) ([]*big.Rat, bool) { return newSolver(l.Basis).coords(x) }

func (l Algebra) ad(s *solver, x Matrix) Matrix {
	d := l.Dim()
	a := Zero(d, d)
	for k, b := range l.Basis {
		c := s.mustCoords(Bracket(x, b))
		for i := range c {
			a[i][k].Set(c[i])
		}
	}
	return a
}

// Ad returns the matrix of ad x in the basis: column k holds the coordinates of [x, b_k].
func (l Algebra) Ad(x Matrix) Matrix { return l.ad(newSolver(l.Basis), x) }

// ads returns the matrices of ad b for the basis vectors b.
func (l Algebra) ads() []Matrix {
	s := newSolver(l.Basis)
	out := make([]Matrix, l.Dim())
	for i, b := range l.Basis {
		out[i] = l.ad(s, b)
	}
	return out
}

// Killing returns the matrix of the Killing form tr(ad x ad y) in the basis.
func (l Algebra) Killing() Matrix {
	d := l.Dim()
	ads := l.ads()
	k := Zero(d, d)
	for i := 0; i < d; i++ {
		for j := 0; j < d; j++ {
			k[i][j] = TraceOfProduct(ads[i], ads[j])
		}
	}
	return k
}

// TraceGram returns the matrix of tr(xy) in the basis.
func (l Algebra) TraceGram() Matrix {
	d := l.Dim()
	g := Zero(d, d)
	for i := 0; i < d; i++ {
		for j := 0; j < d; j++ {
			g[i][j] = TraceOfProduct(l.Basis[i], l.Basis[j])
		}
	}
	return g
}

// KillingOverTrace returns c with kappa(x, y) = c tr(xy) on the algebra, and false when there is no such c.
func (l Algebra) KillingOverTrace() (*big.Rat, bool) {
	k, g := l.Killing(), l.TraceGram()
	var c *big.Rat
	for i := range k {
		for j := range k[i] {
			if g[i][j].Sign() == 0 {
				if k[i][j].Sign() != 0 {
					return nil, false
				}
				continue
			}
			q := new(big.Rat).Quo(k[i][j], g[i][j])
			if c == nil {
				c = q
			} else if c.Cmp(q) != 0 {
				return nil, false
			}
		}
	}
	return c, c != nil
}

// CenterDim returns the dimension of the center: the x with [x, b] = 0 for every basis vector b.
func (l Algebra) CenterDim() int {
	var rows [][]*big.Rat
	for _, ad := range l.ads() {
		// column k of ad b is [b, b_k], so x = sum x_k b_k is central exactly when ad b times x is 0
		rows = append(rows, ad...)
	}
	return l.Dim() - Rank(rows)
}

// DerivedDim returns the dimension of the derived algebra [L, L].
func (l Algebra) DerivedDim() int {
	s := newSolver(l.Basis)
	var rows [][]*big.Rat
	for _, a := range l.Basis {
		for _, b := range l.Basis {
			rows = append(rows, s.mustCoords(Bracket(a, b)))
		}
	}
	return Rank(rows)
}

// DerivationDim returns the dimension of the space of derivations: the linear maps D with
// D[x, y] = [Dx, y] + [x, Dy].
func (l Algebra) DerivationDim() int {
	d := l.Dim()
	s := newSolver(l.Basis)
	c := make([][][]*big.Rat, d)
	for i := range c {
		c[i] = make([][]*big.Rat, d)
		for j := range c[i] {
			c[i][j] = s.mustCoords(Bracket(l.Basis[i], l.Basis[j]))
		}
	}
	// The unknown D has entry D[p][q] at index p*d + q, with D b_q = sum_p D[p][q] b_p.
	var rows [][]*big.Rat
	for i := 0; i < d; i++ {
		for j := 0; j < d; j++ {
			for r := 0; r < d; r++ {
				row := make([]*big.Rat, d*d)
				for k := range row {
					row[k] = new(big.Rat)
				}
				for k := 0; k < d; k++ {
					row[r*d+k].Add(row[r*d+k], c[i][j][k])
					row[k*d+i].Sub(row[k*d+i], c[k][j][r])
					row[k*d+j].Sub(row[k*d+j], c[i][k][r])
				}
				rows = append(rows, row)
			}
		}
	}
	return d*d - Rank(rows)
}

// InnerDerivationDim returns the dimension of the space of the maps ad x.
func (l Algebra) InnerDerivationDim() int {
	var rows [][]*big.Rat
	for _, ad := range l.ads() {
		rows = append(rows, flatten(ad))
	}
	return Rank(rows)
}

// IsIdeal reports whether the span of the matrices s is an ideal of l.
func (l Algebra) IsIdeal(s []Matrix) bool {
	sub := newSolver(s)
	for _, a := range l.Basis {
		for _, b := range s {
			if _, ok := sub.coords(Bracket(a, b)); !ok {
				return false
			}
		}
	}
	return true
}

// Affine2 is the two-dimensional algebra with [x, y] = y, as x = E_11 and y = E_12.
func Affine2() Algebra { return Algebra{[]Matrix{Unit(2, 1, 1), Unit(2, 1, 2)}} }

// B2 is the algebra of upper triangular 2 x 2 matrices, with the basis E_11, E_22, E_12.
func B2() Algebra { return Algebra{[]Matrix{Unit(2, 1, 1), Unit(2, 2, 2), Unit(2, 1, 2)}} }

// Heisenberg is the algebra n_3, with the basis x = E_12, y = E_23, z = E_13.
func Heisenberg() Algebra { return Algebra{[]Matrix{Unit(3, 1, 2), Unit(3, 2, 3), Unit(3, 1, 3)}} }

// CrossMatrix returns the matrix of v -> u x v.
func CrossMatrix(u [3]int64) Matrix {
	return FromInts([][]int64{{0, -u[2], u[1]}, {u[2], 0, -u[0]}, {-u[1], u[0], 0}})
}

// SO3 is so_3 with the basis L_i, the matrix of v -> e_i x v.
func SO3() Algebra {
	return Algebra{[]Matrix{CrossMatrix([3]int64{1, 0, 0}), CrossMatrix([3]int64{0, 1, 0}), CrossMatrix([3]int64{0, 0, 1})}}
}

// SL2 is sl_2 with the basis e = E_12, h = E_11 - E_22, f = E_21.
func SL2() Algebra {
	return Algebra{[]Matrix{Unit(2, 1, 2), Add(Unit(2, 1, 1), Unit(2, 2, 2), -1), Unit(2, 2, 1)}}
}

// GL returns gl_n with the basis of the matrix units.
func GL(n int) Algebra {
	var b []Matrix
	for i := 1; i <= n; i++ {
		for j := 1; j <= n; j++ {
			b = append(b, Unit(n, i, j))
		}
	}
	return Algebra{b}
}

// SL returns sl_n with the basis of the page: the E_ij with i != j, then E_ii - E_(i+1)(i+1).
func SL(n int) Algebra {
	var b []Matrix
	for i := 1; i <= n; i++ {
		for j := 1; j <= n; j++ {
			if i != j {
				b = append(b, Unit(n, i, j))
			}
		}
	}
	for i := 1; i < n; i++ {
		b = append(b, Add(Unit(n, i, i), Unit(n, i+1, i+1), -1))
	}
	return Algebra{b}
}

// FormAlgebra returns the algebra of the n x n matrices X with X^T M + M X = 0.
func FormAlgebra(m Matrix) Algebra {
	n := len(m)
	var rows [][]*big.Rat
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			// entry (i, j) of X^T M + M X is sum_k X[k][i] M[k][j] + M[i][k] X[k][j]
			row := make([]*big.Rat, n*n)
			for k := range row {
				row[k] = new(big.Rat)
			}
			for k := 0; k < n; k++ {
				row[k*n+i].Add(row[k*n+i], m[k][j])
				row[k*n+j].Add(row[k*n+j], m[i][k])
			}
			rows = append(rows, row)
		}
	}
	var b []Matrix
	for _, v := range NullSpace(rows, n*n) {
		x := Zero(n, n)
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				x[i][j].Set(v[i*n+j])
			}
		}
		b = append(b, x)
	}
	return Algebra{b}
}

// AntiDiagonal returns the n x n matrix with 1 on the antidiagonal.
func AntiDiagonal(n int) Matrix {
	a := Zero(n, n)
	for i := 0; i < n; i++ {
		a[i][n-1-i].SetInt64(1)
	}
	return a
}

// SO returns so_n as the algebra of the symmetric form with the antidiagonal matrix, so that the diagonal matrices
// in it form a Cartan subalgebra.
func SO(n int) Algebra { return FormAlgebra(AntiDiagonal(n)) }

// SP returns sp_2n as the algebra of the form with the matrix J = [[0, I], [-I, 0]].
func SP(n int) Algebra {
	j := Zero(2*n, 2*n)
	for i := 0; i < n; i++ {
		j[i][n+i].SetInt64(1)
		j[n+i][i].SetInt64(-1)
	}
	return FormAlgebra(j)
}

// Roots returns the roots of an algebra of matrices that contains a Cartan subalgebra of diagonal matrices, the
// dimension of that subalgebra, and the dimension of each root space. A root is written in the coordinates eps_k,
// the functionals that take the first r diagonal entries that are free on the Cartan subalgebra. The function
// checks that the algebra is the sum of the Cartan subalgebra and the root spaces.
func (l Algebra) Roots() (roots [][]*big.Rat, rank int, rootDims []int) {
	n := len(l.Basis[0])
	d := l.Dim()
	// The Cartan subalgebra: the combinations of the basis that are diagonal.
	var off [][]*big.Rat
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if i == j {
				continue
			}
			row := make([]*big.Rat, d)
			for k, b := range l.Basis {
				row[k] = b[i][j]
			}
			off = append(off, row)
		}
	}
	var h []Matrix
	for _, v := range NullSpace(off, d) {
		x := Zero(n, n)
		for k, b := range l.Basis {
			x = Add(x, scale(b, v[k]), 1)
		}
		h = append(h, x)
	}
	rank = len(h)
	// eps: the first r diagonal places whose values on h are independent.
	var places []int
	var prows [][]*big.Rat
	for i := 0; i < n && len(places) < rank; i++ {
		row := make([]*big.Rat, rank)
		for k := range h {
			row[k] = h[k][i][i]
		}
		if Rank(append(copyRows(prows), row)) > len(prows) {
			prows = append(prows, row)
			places = append(places, i)
		}
	}
	// A functional f on h with values f(H_k) has eps-coordinates c with sum_p c_p H_k[place_p] = f(H_k).
	toEps := func(vals []*big.Rat) []*big.Rat {
		rows := make([][]*big.Rat, rank)
		for k := 0; k < rank; k++ {
			rows[k] = make([]*big.Rat, rank+1)
			for p := 0; p < rank; p++ {
				rows[k][p] = prows[p][k]
			}
			rows[k][rank] = vals[k]
		}
		m, _ := rref(rows)
		c := make([]*big.Rat, rank)
		for p := 0; p < rank; p++ {
			c[p] = m[p][rank]
		}
		return c
	}
	type group struct {
		root  []*big.Rat
		cells [][2]int
	}
	var groups []group
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if i == j {
				continue
			}
			vals := make([]*big.Rat, rank)
			for k := range h {
				vals[k] = new(big.Rat).Sub(h[k][i][i], h[k][j][j])
			}
			r := toEps(vals)
			found := false
			for g := range groups {
				if equalVec(groups[g].root, r) {
					groups[g].cells = append(groups[g].cells, [2]int{i, j})
					found = true
					break
				}
			}
			if !found {
				groups = append(groups, group{r, [][2]int{{i, j}}})
			}
		}
	}
	total := rank
	for _, g := range groups {
		isZero := true
		for _, x := range g.root {
			if x.Sign() != 0 {
				isZero = false
			}
		}
		if isZero {
			panic("algebras: an off-diagonal place has weight 0")
		}
		var rows [][]*big.Rat
		for _, b := range l.Basis {
			row := make([]*big.Rat, len(g.cells))
			for c, ij := range g.cells {
				row[c] = b[ij[0]][ij[1]]
			}
			rows = append(rows, row)
		}
		k := Rank(rows)
		if k > 0 {
			roots = append(roots, g.root)
			rootDims = append(rootDims, k)
			total += k
		}
	}
	if total != d {
		panic("algebras: the root spaces do not fill the algebra")
	}
	return roots, rank, rootDims
}

func scale(a Matrix, s *big.Rat) Matrix {
	c := Zero(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			c[i][j].Mul(a[i][j], s)
		}
	}
	return c
}

func equalVec(a, b []*big.Rat) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i].Cmp(b[i]) != 0 {
			return false
		}
	}
	return true
}
