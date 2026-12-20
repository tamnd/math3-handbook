// Package radical computes the Jacobson radical of small algebras for
// Chapter 12 of A6 Modules. An algebra of finite dimension over F_p or Q is
// given by its structure constants. Over Q the radical is the kernel of the
// trace form; over F_p it is found by a search over the nilpotent elements.
// The package also lifts an idempotent modulo a nilpotent ideal by the step
// a -> 3a^2 - 2a^3. Each result is checked before it is returned.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package radical

import (
	"errors"
	"fmt"
	"math/big"
)

// AlgFp is an algebra of dimension N over the field F_P. Table[i][j] is the
// product e_i e_j of two basis elements, written in the basis.
type AlgFp struct {
	P, N  int
	Table [][][]int
	terms [][][][2]int // the nonzero entries of Table[i][j], as (k, c)
}

// NewAlgFp returns the algebra with the given structure constants.
func NewAlgFp(p int, table [][][]int) *AlgFp {
	a := &AlgFp{P: p, N: len(table), Table: table}
	a.terms = make([][][][2]int, a.N)
	for i := range table {
		a.terms[i] = make([][][2]int, a.N)
		for j := range table[i] {
			for k, c := range table[i][j] {
				if c %= p; c < 0 {
					c += p
				}
				if c != 0 {
					a.terms[i][j] = append(a.terms[i][j], [2]int{k, c})
				}
			}
		}
	}
	return a
}

// Mul returns the product x y.
func (a *AlgFp) Mul(x, y []int) []int {
	z := make([]int, a.N)
	for i, xi := range x {
		if xi == 0 {
			continue
		}
		for j, yj := range y {
			if yj == 0 {
				continue
			}
			c := xi * yj % a.P
			for _, t := range a.terms[i][j] {
				z[t[0]] = (z[t[0]] + c*t[1]) % a.P
			}
		}
	}
	return z
}

// IsNilpotent reports whether x^m = 0 for some m. In dimension N it is
// enough to look at the powers up to x^(N+1).
func (a *AlgFp) IsNilpotent(x []int) bool {
	y := x
	for range a.N + 1 {
		if isZeroInt(y) {
			return true
		}
		y = a.Mul(y, x)
	}
	return isZeroInt(y)
}

// Commutative reports whether e_i e_j = e_j e_i for all i and j.
func (a *AlgFp) Commutative() bool {
	for i := range a.N {
		for j := range a.N {
			for k := range a.N {
				if (a.Table[i][j][k]-a.Table[j][i][k])%a.P != 0 {
					return false
				}
			}
		}
	}
	return true
}

// Elements returns all P^N elements of the algebra.
func (a *AlgFp) Elements() [][]int {
	all := [][]int{make([]int, a.N)}
	for i := range a.N {
		var next [][]int
		for _, x := range all {
			for c := range a.P {
				y := append([]int(nil), x...)
				y[i] = c
				next = append(next, y)
			}
		}
		all = next
	}
	return all
}

// RadicalFp returns a basis of J(A), found by @alg:jrad-radical: x lies in
// J(A) exactly when a x is nilpotent for every a in A.
func RadicalFp(a *AlgFp) ([][]int, error) {
	// region search
	all := a.Elements()
	comm := a.Commutative()
	var rad [][]int
	for _, x := range all {
		if !a.IsNilpotent(x) {
			continue // each element of J(A) is nilpotent
		}
		in := true
		for _, r := range all {
			if comm {
				break // then r x is nilpotent with x
			}
			if !a.IsNilpotent(a.Mul(r, x)) {
				in = false
				break
			}
		}
		if in {
			rad = append(rad, x)
		}
	}
	// endregion
	return CheckRadicalFp(a, rad)
}

// CheckRadicalFp checks that the set S is a subspace of A, a two-sided
// ideal and nilpotent, and returns a basis of S.
func CheckRadicalFp(a *AlgFp, s [][]int) ([][]int, error) {
	basis := rrefFp(s, a.P)
	size := 1
	for range basis {
		size *= a.P
	}
	if size != len(s) {
		return nil, fmt.Errorf("radical: %d elements do not form a subspace", len(s))
	}
	for _, b := range basis {
		for i := range a.N {
			e := unitInt(a.N, i)
			if !inSpanFp(basis, a.Mul(e, b), a.P) || !inSpanFp(basis, a.Mul(b, e), a.P) {
				return nil, errors.New("radical: the set is not a two-sided ideal")
			}
		}
	}
	if _, err := LayersFp(a, basis); err != nil {
		return nil, err
	}
	return basis, nil
}

// LayersFp returns the dimensions of A/J, J/J^2, J^2/J^3, ... for the ideal
// J with the given basis. It fails when J is not nilpotent.
func LayersFp(a *AlgFp, j [][]int) ([]int, error) {
	layers := []int{a.N - len(j)}
	pow := j
	for range a.N + 1 {
		if len(pow) == 0 {
			return layers, nil
		}
		var prods [][]int
		for _, x := range pow {
			for _, y := range j {
				prods = append(prods, a.Mul(x, y))
			}
		}
		next := rrefFp(prods, a.P)
		layers = append(layers, len(pow)-len(next))
		pow = next
	}
	return nil, errors.New("radical: the ideal is not nilpotent")
}

// CyclicFp returns the group algebra F_p[C_n] with the basis 1, t, ..., t^(n-1).
func CyclicFp(p, n int) *AlgFp {
	return NewAlgFp(p, groupTable(n, func(i, j int) int { return (i + j) % n }))
}

// GroupFp returns the group algebra F_p[G] for the group with the
// multiplication table mul, in which mul[i][j] is the index of g_i g_j.
func GroupFp(p int, mul [][]int) *AlgFp {
	return NewAlgFp(p, groupTable(len(mul), func(i, j int) int { return mul[i][j] }))
}

// TriangularFp returns the algebra T_n(F_p) of upper triangular matrices,
// with the basis E_ij for i <= j.
func TriangularFp(p, n int) *AlgFp {
	t, _ := triangularTable(n)
	return NewAlgFp(p, t)
}

// S3 returns the multiplication table of S_3, with the elements numbered
// as 1, r, r^2, s, sr, sr^2, where r^3 = s^2 = 1 and r s = s r^2.
func S3() [][]int {
	mul := make([][]int, 6)
	for x := range 6 {
		mul[x] = make([]int, 6)
		for y := range 6 {
			// s^a r^b s^c r^d = s^(a+c) r^(b(-1)^c + d)
			a, b := x/3, x%3
			c, d := y/3, y%3
			if c == 1 {
				b = (3 - b) % 3
			}
			mul[x][y] = 3*((a+c)%2) + (b+d)%3
		}
	}
	return mul
}

func groupTable(n int, mul func(i, j int) int) [][][]int {
	t := make([][][]int, n)
	for i := range n {
		t[i] = make([][]int, n)
		for j := range n {
			t[i][j] = make([]int, n)
			t[i][j][mul(i, j)] = 1
		}
	}
	return t
}

func triangularTable(n int) ([][][]int, [][2]int) {
	var idx [][2]int
	for i := range n {
		for j := i; j < n; j++ {
			idx = append(idx, [2]int{i, j})
		}
	}
	d := len(idx)
	t := make([][][]int, d)
	for a, ij := range idx {
		t[a] = make([][]int, d)
		for b, kl := range idx {
			t[a][b] = make([]int, d)
			if ij[1] == kl[0] {
				for c, m := range idx {
					if m == [2]int{ij[0], kl[1]} {
						t[a][b][c] = 1
					}
				}
			}
		}
	}
	return t, idx
}

// AlgQ is an algebra of dimension N over Q, with Table[i][j] = e_i e_j.
type AlgQ struct {
	N     int
	Table [][][]*big.Rat
}

// NewAlgQ returns the algebra over Q with the given integer structure constants.
func NewAlgQ(table [][][]int) *AlgQ {
	a := &AlgQ{N: len(table)}
	a.Table = make([][][]*big.Rat, a.N)
	for i := range table {
		a.Table[i] = make([][]*big.Rat, a.N)
		for j := range table[i] {
			a.Table[i][j] = make([]*big.Rat, a.N)
			for k, c := range table[i][j] {
				a.Table[i][j][k] = big.NewRat(int64(c), 1)
			}
		}
	}
	return a
}

// Mul returns the product x y.
func (a *AlgQ) Mul(x, y []*big.Rat) []*big.Rat {
	z := zeroRat(a.N)
	t := new(big.Rat)
	for i := range a.N {
		for j := range a.N {
			if x[i].Sign() == 0 || y[j].Sign() == 0 {
				continue
			}
			c := new(big.Rat).Mul(x[i], y[j])
			for k := range a.N {
				z[k].Add(z[k], t.Mul(c, a.Table[i][j][k]))
			}
		}
	}
	return z
}

// RadicalQ returns a basis of J(A) for an algebra A over Q, by
// @alg:jrad-radical: J(A) is the set of x with tr(L_{ax}) = 0 for all a.
func RadicalQ(a *AlgQ) ([][]*big.Rat, error) {
	// region trace
	// T[i][j] = tr(L_{e_i e_j}), the sum over k of the e_k-coefficient
	// of (e_i e_j) e_k.
	t := make([][]*big.Rat, a.N)
	for i := range a.N {
		t[i] = zeroRat(a.N)
		for j := range a.N {
			for k := range a.N {
				prod := a.Mul(a.Table[i][j], unitRat(a.N, k))
				t[i][j].Add(t[i][j], prod[k])
			}
		}
	}
	basis := kernelQ(t) // the x with T x = 0
	// endregion
	return basis, CheckRadicalQ(a, basis)
}

// CheckRadicalQ checks that the span of the basis is a two-sided ideal and
// nilpotent.
func CheckRadicalQ(a *AlgQ, basis [][]*big.Rat) error {
	basis = rrefQ(basis)
	for _, b := range basis {
		for i := range a.N {
			e := unitRat(a.N, i)
			if !inSpanQ(basis, a.Mul(e, b)) || !inSpanQ(basis, a.Mul(b, e)) {
				return errors.New("radical: the span is not a two-sided ideal")
			}
		}
	}
	pow := basis
	for range a.N + 1 {
		if len(pow) == 0 {
			return nil
		}
		var prods [][]*big.Rat
		for _, x := range pow {
			for _, y := range basis {
				prods = append(prods, a.Mul(x, y))
			}
		}
		pow = rrefQ(prods)
	}
	return errors.New("radical: the span is not nilpotent")
}

// TriangularQ returns T_n(Q) with the basis E_ij for i <= j.
func TriangularQ(n int) *AlgQ {
	t, _ := triangularTable(n)
	return NewAlgQ(t)
}

// TruncatedQ returns Q[x]/(x^n) with the basis 1, x, ..., x^(n-1).
func TruncatedQ(n int) *AlgQ {
	t := make([][][]int, n)
	for i := range n {
		t[i] = make([][]int, n)
		for j := range n {
			t[i][j] = make([]int, n)
			if i+j < n {
				t[i][j][i+j] = 1
			}
		}
	}
	return NewAlgQ(t)
}

// CyclicQ returns the group algebra Q[C_n].
func CyclicQ(n int) *AlgQ {
	return NewAlgQ(groupTable(n, func(i, j int) int { return (i + j) % n }))
}

// Ring is a ring with elements of type T, as used by Lift.
type Ring[T any] interface {
	Mul(x, y T) T
	Sub(x, y T) T
	Scale(c int, x T) T // the sum of c copies of x
	Equal(x, y T) bool
}

// Lift returns an idempotent e with e - a in N, by @alg:jrad-lift. The
// predicate inN tells whether an element lies in the ideal N. It fails when
// a^2 - a is not in N, when a step leaves the class a + N, or when no
// idempotent appears within maxSteps steps.
func Lift[T any](r Ring[T], a T, inN func(T) bool, maxSteps int) (T, error) {
	if !inN(r.Sub(r.Mul(a, a), a)) {
		return a, errors.New("radical: a is not idempotent modulo N")
	}
	e := a
	// region lift
	for range maxSteps {
		e2 := r.Mul(e, e)
		if r.Equal(e2, e) {
			break
		}
		e = r.Sub(r.Scale(3, e2), r.Scale(2, r.Mul(e2, e))) // 3e^2 - 2e^3
		if !inN(r.Sub(e, a)) {
			return e, errors.New("radical: a step left the class of a")
		}
	}
	// endregion
	if !r.Equal(r.Mul(e, e), e) {
		return e, fmt.Errorf("radical: no idempotent within %d steps", maxSteps)
	}
	return e, nil
}

// ZMod is the ring Z/M, with elements 0, ..., M-1.
type ZMod struct{ M int }

func (z ZMod) norm(x int) int         { return ((x % z.M) + z.M) % z.M }
func (z ZMod) Mul(x, y int) int       { return z.norm(x * y) }
func (z ZMod) Sub(x, y int) int       { return z.norm(x - y) }
func (z ZMod) Scale(c int, x int) int { return z.norm(c * x) }
func (z ZMod) Equal(x, y int) bool    { return z.norm(x) == z.norm(y) }

// Mat2 is the ring of 2 by 2 matrices over Z/M, with the entries in the
// order [a, b, c, d] for the matrix with rows (a, b) and (c, d).
type Mat2 struct{ M int }

func (m Mat2) norm(x int) int { return ((x % m.M) + m.M) % m.M }

func (m Mat2) Mul(x, y [4]int) [4]int {
	return [4]int{
		m.norm(x[0]*y[0] + x[1]*y[2]), m.norm(x[0]*y[1] + x[1]*y[3]),
		m.norm(x[2]*y[0] + x[3]*y[2]), m.norm(x[2]*y[1] + x[3]*y[3]),
	}
}

func (m Mat2) Sub(x, y [4]int) [4]int {
	return [4]int{m.norm(x[0] - y[0]), m.norm(x[1] - y[1]), m.norm(x[2] - y[2]), m.norm(x[3] - y[3])}
}

func (m Mat2) Scale(c int, x [4]int) [4]int {
	return [4]int{m.norm(c * x[0]), m.norm(c * x[1]), m.norm(c * x[2]), m.norm(c * x[3])}
}

func (m Mat2) Equal(x, y [4]int) bool { return m.Sub(x, y) == [4]int{} }

// linear algebra over F_p

func isZeroInt(x []int) bool {
	for _, v := range x {
		if v != 0 {
			return false
		}
	}
	return true
}

func unitInt(n, i int) []int {
	e := make([]int, n)
	e[i] = 1
	return e
}

func invMod(a, p int) int {
	r := 1
	for e := p - 2; e > 0; e-- {
		r = r * a % p
	}
	return r
}

// rrefFp returns a basis of the span of the rows, in reduced echelon form.
func rrefFp(rows [][]int, p int) [][]int {
	var basis [][]int
	var pivots []int
	for _, r := range rows {
		v := reduceFp(basis, pivots, r, p)
		piv := -1
		for k, c := range v {
			if c != 0 {
				piv = k
				break
			}
		}
		if piv < 0 {
			continue
		}
		inv := invMod(v[piv], p)
		for k := range v {
			v[k] = v[k] * inv % p
		}
		for bi, b := range basis {
			if c := b[piv]; c != 0 {
				for k := range b {
					b[k] = ((b[k]-c*v[k])%p + p) % p
				}
				basis[bi] = b
			}
		}
		basis = append(basis, v)
		pivots = append(pivots, piv)
	}
	return basis
}

func reduceFp(basis [][]int, pivots []int, r []int, p int) []int {
	v := make([]int, len(r))
	for k, c := range r {
		v[k] = ((c % p) + p) % p
	}
	for bi, b := range basis {
		if c := v[pivots[bi]]; c != 0 {
			for k := range v {
				v[k] = ((v[k]-c*b[k])%p + p) % p
			}
		}
	}
	return v
}

func inSpanFp(basis [][]int, x []int, p int) bool {
	return len(rrefFp(append(append([][]int(nil), basis...), x), p)) == len(basis)
}

// linear algebra over Q

func zeroRat(n int) []*big.Rat {
	v := make([]*big.Rat, n)
	for i := range v {
		v[i] = new(big.Rat)
	}
	return v
}

func unitRat(n, i int) []*big.Rat {
	v := zeroRat(n)
	v[i].SetInt64(1)
	return v
}

func copyRat(x []*big.Rat) []*big.Rat {
	v := make([]*big.Rat, len(x))
	for i := range x {
		v[i] = new(big.Rat).Set(x[i])
	}
	return v
}

// rrefQ returns a basis of the span of the rows, in reduced echelon form.
func rrefQ(rows [][]*big.Rat) [][]*big.Rat {
	var basis [][]*big.Rat
	var pivots []int
	t := new(big.Rat)
	for _, r := range rows {
		v := copyRat(r)
		for bi, b := range basis {
			if c := new(big.Rat).Set(v[pivots[bi]]); c.Sign() != 0 {
				for k := range v {
					v[k].Sub(v[k], t.Mul(c, b[k]))
				}
			}
		}
		piv := -1
		for k := range v {
			if v[k].Sign() != 0 {
				piv = k
				break
			}
		}
		if piv < 0 {
			continue
		}
		inv := new(big.Rat).Inv(v[piv])
		for k := range v {
			v[k].Mul(v[k], inv)
		}
		for _, b := range basis {
			if c := new(big.Rat).Set(b[piv]); c.Sign() != 0 {
				for k := range b {
					b[k].Sub(b[k], t.Mul(c, v[k]))
				}
			}
		}
		basis = append(basis, v)
		pivots = append(pivots, piv)
	}
	return basis
}

func inSpanQ(basis [][]*big.Rat, x []*big.Rat) bool {
	return len(rrefQ(append(append([][]*big.Rat(nil), basis...), x))) == len(basis)
}

// kernelQ returns a basis of the x with m x = 0.
func kernelQ(m [][]*big.Rat) [][]*big.Rat {
	n := len(m)
	r := rrefQ(m)
	isPiv := make([]bool, n)
	pivOf := make([]int, len(r))
	for i, row := range r {
		for k := range row {
			if row[k].Sign() != 0 {
				isPiv[k], pivOf[i] = true, k
				break
			}
		}
	}
	var ker [][]*big.Rat
	for f := range n {
		if isPiv[f] {
			continue
		}
		v := unitRat(n, f)
		for i, row := range r {
			v[pivOf[i]].Neg(row[f])
		}
		ker = append(ker, v)
	}
	return ker
}
