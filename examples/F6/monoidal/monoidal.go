// Package monoidal computes with the monoidal structures of Chapter 10 of
// F6. A finite-dimensional graded vector space over Q is given by the
// parity of each basis vector, and a linear map by a matrix of rationals.
// The tensor product of maps is the Kronecker product. The associator and
// the braiding are signed permutation matrices, and the package checks the
// pentagon, the hexagons and the symmetry on given spaces, with the plain
// swap for even spaces and the sign rule for graded ones. It also curries
// and uncurries maps of finite sets, given as tables.
package monoidal

import (
	"math/big"
)

// Matrix is a matrix of rationals, stored by rows.
type Matrix [][]*big.Rat

// Zero returns the n × m zero matrix.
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

// Identity returns the n × n identity matrix.
func Identity(n int) Matrix {
	a := Zero(n, n)
	for i := range a {
		a[i][i].SetInt64(1)
	}
	return a
}

// FromInts returns the matrix with the given integer entries.
func FromInts(rows [][]int64) Matrix {
	a := make(Matrix, len(rows))
	for i, r := range rows {
		a[i] = make([]*big.Rat, len(r))
		for j, x := range r {
			a[i][j] = big.NewRat(x, 1)
		}
	}
	return a
}

// Rows returns the number of rows of a.
func (a Matrix) Rows() int { return len(a) }

// Cols returns the number of columns of a. A matrix with no rows has none.
func (a Matrix) Cols() int {
	if len(a) == 0 {
		return 0
	}
	return len(a[0])
}

// Mul returns the product a b.
func Mul(a, b Matrix) Matrix {
	c := Zero(a.Rows(), b.Cols())
	t := new(big.Rat)
	for i := range c {
		for j := range c[i] {
			for k := range b {
				c[i][j].Add(c[i][j], t.Mul(a[i][k], b[k][j]))
			}
		}
	}
	return c
}

// Equal reports whether a and b have the same shape and the same entries.
func Equal(a, b Matrix) bool {
	if a.Rows() != b.Rows() || a.Cols() != b.Cols() {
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

// Kron returns the Kronecker product a ⊗ b. If a is n × m and b is p × q,
// the entry in row i p + k and column j q + l is a[i][j] b[k][l], with all
// indices from 0.
func Kron(a, b Matrix) Matrix {
	// region kronecker
	n, m, p, q := a.Rows(), a.Cols(), b.Rows(), b.Cols()
	c := Zero(n*p, m*q)
	for i := 0; i < n; i++ {
		for j := 0; j < m; j++ {
			for k := 0; k < p; k++ {
				for l := 0; l < q; l++ { // (e_i ⊗ f_k)-th row, (e'_j ⊗ f'_l)-th column
					c[i*p+k][j*q+l].Mul(a[i][j], b[k][l])
				}
			}
		}
	}
	// endregion
	return c
}

// Graded is a graded vector space Q^n with a chosen basis. The entry k is
// the parity, 0 (even) or 1 (odd), of the basis vector e_k. A space with
// only even basis vectors is a plain vector space.
type Graded []int

// Even returns the plain vector space Q^n, with all n basis vectors even.
func Even(n int) Graded { return make(Graded, n) }

// Dim returns the dimension of u.
func (u Graded) Dim() int { return len(u) }

// Tensor returns u ⊗ v. The basis vector e_i ⊗ f_k has the index
// i dim(v) + k, as in Kron, and the parity of e_i plus the parity of f_k.
func Tensor(u, v Graded) Graded {
	w := make(Graded, 0, len(u)*len(v))
	for _, a := range u {
		for _, b := range v {
			w = append(w, (a+b)%2)
		}
	}
	return w
}

// SignedPerm returns the n × n matrix that sends e_j to sign[j] e_{p[j]}.
func SignedPerm(p []int, sign []int64) Matrix {
	a := Zero(len(p), len(p))
	for j, i := range p {
		a[i][j].SetInt64(sign[j])
	}
	return a
}

// Assoc returns the matrix of the associator (u ⊗ v) ⊗ w → u ⊗ (v ⊗ w),
// which sends (e_i ⊗ f_k) ⊗ g_l to e_i ⊗ (f_k ⊗ g_l). It finds the index of
// each basis vector on both sides, so it is the identity matrix exactly
// when the two orders of the basis agree.
func Assoc(u, v, w Graded) Matrix {
	m, n, p := u.Dim(), v.Dim(), w.Dim()
	perm := make([]int, m*n*p)
	sign := make([]int64, m*n*p)
	for i := 0; i < m; i++ {
		for k := 0; k < n; k++ {
			for l := 0; l < p; l++ {
				src := (i*n+k)*p + l // index in (u ⊗ v) ⊗ w
				dst := i*(n*p) + k*p + l
				perm[src], sign[src] = dst, 1
			}
		}
	}
	return SignedPerm(perm, sign)
}

// Braid returns the matrix of the braiding u ⊗ v → v ⊗ u of the sign rule,
// which sends e_i ⊗ f_k to (-1)^(|e_i| |f_k|) f_k ⊗ e_i. For even spaces it
// is the swap, a permutation matrix.
func Braid(u, v Graded) Matrix {
	// region swap
	m, n := u.Dim(), v.Dim()
	perm := make([]int, m*n)
	sign := make([]int64, m*n)
	for i := 0; i < m; i++ {
		for k := 0; k < n; k++ {
			perm[i*n+k] = k*m + i // e_i ⊗ f_k goes to f_k ⊗ e_i
			sign[i*n+k] = 1
			if u[i] == 1 && v[k] == 1 { // two odd vectors pass each other
				sign[i*n+k] = -1
			}
		}
	}
	// endregion
	return SignedPerm(perm, sign)
}

// Pentagon reports whether the pentagon commutes for u, v, w, x: the
// composite α_{u, v, w⊗x} α_{u⊗v, w, x} equals the composite
// (1_u ⊗ α_{v, w, x}) α_{u, v⊗w, x} (α_{u, v, w} ⊗ 1_x).
func Pentagon(u, v, w, x Graded) bool {
	// region pentagon
	uv, vw, wx := Tensor(u, v), Tensor(v, w), Tensor(w, x)
	top := Mul(Assoc(u, v, wx), Assoc(uv, w, x))
	bottom := Mul(Kron(Identity(u.Dim()), Assoc(v, w, x)),
		Mul(Assoc(u, vw, x), Kron(Assoc(u, v, w), Identity(x.Dim()))))
	// endregion
	return Equal(top, bottom)
}

// Triangle reports whether the triangle commutes for u and v, with the
// unit Q of dimension 1: (1_u ⊗ λ_v) α_{u, Q, v} = ρ_u ⊗ 1_v. Both unitors
// have the identity matrix in the chosen bases.
func Triangle(u, v Graded) bool {
	one := Even(1)
	left := Mul(Kron(Identity(u.Dim()), Identity(v.Dim())), Assoc(u, one, v))
	right := Kron(Identity(u.Dim()), Identity(v.Dim()))
	return Equal(left, right)
}

// Hexagons reports whether both hexagons commute for u, v, w. The
// associators have the identity matrix, so the hexagons read
// σ_{u, v⊗w} = (1_v ⊗ σ_{u, w}) (σ_{u, v} ⊗ 1_w) and
// σ_{u⊗v, w} = (σ_{u, w} ⊗ 1_v) (1_u ⊗ σ_{v, w}). The function also checks
// that each associator in the hexagons is the identity.
func Hexagons(u, v, w Graded) bool {
	// region hexagons
	a := Assoc(u, v, w)
	if !Equal(a, Identity(a.Rows())) || !Equal(Assoc(v, w, u), a) || !Equal(Assoc(w, u, v), a) {
		return false
	}
	first := Equal(Braid(u, Tensor(v, w)),
		Mul(Kron(Identity(v.Dim()), Braid(u, w)), Kron(Braid(u, v), Identity(w.Dim()))))
	second := Equal(Braid(Tensor(u, v), w),
		Mul(Kron(Braid(u, w), Identity(v.Dim())), Kron(Identity(u.Dim()), Braid(v, w))))
	// endregion
	return first && second
}

// Symmetric reports whether σ_{v, u} σ_{u, v} is the identity of u ⊗ v.
func Symmetric(u, v Graded) bool {
	return Equal(Mul(Braid(v, u), Braid(u, v)), Identity(u.Dim()*v.Dim()))
}

// Natural reports whether the braiding of plain spaces is natural for the
// maps a and b: σ (a ⊗ b) = (b ⊗ a) σ, where the first swap is that of the
// sources of a and b and the second that of their targets.
func Natural(a, b Matrix) bool {
	left := Mul(Braid(Even(a.Rows()), Even(b.Rows())), Kron(a, b))
	right := Mul(Kron(b, a), Braid(Even(a.Cols()), Even(b.Cols())))
	return Equal(left, right)
}

// A map f from a finite set {0, ..., n-1} to {0, ..., m-1} is the table
// []int of its values. A map f : X × Y → Z has the table of length |X| |Y|,
// with f(x, y) at the index x |Y| + y. A map g : Y → Z is coded as the
// integer g(0) + g(1) |Z| + ... + g(|Y|-1) |Z|^(|Y|-1), so Z^Y is the set
// {0, ..., |Z|^|Y| - 1}.

// Code returns the integer code of the map g : Y → Z with |Z| = z.
func Code(g []int, z int) int {
	c := 0
	for y := len(g) - 1; y >= 0; y-- {
		c = c*z + g[y]
	}
	return c
}

// Decode returns the table of the map Y → Z with code c, where |Y| = y and
// |Z| = z.
func Decode(c, y, z int) []int {
	g := make([]int, y)
	for k := range g {
		g[k] = c % z
		c /= z
	}
	return g
}

// Curry returns the table of the map x ↦ f(x, -) from X to Z^Y, for a map
// f : X × Y → Z with |X| = nx, |Y| = ny and |Z| = nz.
func Curry(f []int, nx, ny, nz int) []int {
	// region curry
	g := make([]int, nx)
	for x := 0; x < nx; x++ {
		g[x] = Code(f[x*ny:(x+1)*ny], nz) // the map y ↦ f(x, y), as an element of Z^Y
	}
	// endregion
	return g
}

// Uncurry returns the table of the map (x, y) ↦ g(x)(y) from X × Y to Z,
// for a map g : X → Z^Y. It is the composite ev ∘ (g × 1_Y).
func Uncurry(g []int, ny, nz int) []int {
	// region uncurry
	f := make([]int, 0, len(g)*ny)
	for _, c := range g {
		for y := 0; y < ny; y++ {
			f = append(f, Eval(c, y, nz)) // ev(g(x), y)
		}
	}
	// endregion
	return f
}

// Eval returns ev(c, y) = c(y) for the map c : Y → Z, given by its code,
// and a point y of Y, where |Z| = z.
func Eval(c, y, z int) int {
	for ; y > 0; y-- {
		c /= z
	}
	return c % z
}

// Pow returns n to the power k, for k ≥ 0.
func Pow(n, k int) int {
	p := 1
	for ; k > 0; k-- {
		p *= n
	}
	return p
}

// AllMaps returns the tables of all maps from {0, ..., n-1} to
// {0, ..., m-1}, in the order of their codes.
func AllMaps(n, m int) [][]int {
	maps := make([][]int, Pow(m, n))
	for c := range maps {
		maps[c] = Decode(c, n, m)
	}
	return maps
}
