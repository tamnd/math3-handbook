// Package tate computes Tate cohomology groups of finite groups, Herbrand quotients and the transfer.
//
// A group is a multiplication table. A module is Z^r modulo a sublattice L that the group keeps, and the group acts by
// integer matrices. The Tate groups come from the normalized standard complete resolution: normalized cochains in the
// degrees q >= 0, normalized chains in the degrees q <= -1, and the norm map between the degrees -1 and 0. The
// program cuts this complex to the degrees -4 to 4, so it gives the Tate groups in the degrees -3 to 3.
package tate

import (
	"errors"
	"math/big"
)

// Group is a finite group given by its multiplication table. Element 0 is the identity.
type Group struct {
	Mul [][]int
	Inv []int
}

// Order returns the number of elements.
func (g Group) Order() int { return len(g.Mul) }

func fromTable(mul [][]int) Group {
	n := len(mul)
	inv := make([]int, n)
	for a := range n {
		for b := range n {
			if mul[a][b] == 0 {
				inv[a] = b
			}
		}
	}
	return Group{mul, inv}
}

// Cyclic returns Z/n. Element k is the class of k.
func Cyclic(n int) Group {
	mul := make([][]int, n)
	for a := range n {
		mul[a] = make([]int, n)
		for b := range n {
			mul[a][b] = (a + b) % n
		}
	}
	return fromTable(mul)
}

// Product returns a x b. Element i*|b| + j is the pair (i, j).
func Product(a, b Group) Group {
	na, nb := a.Order(), b.Order()
	mul := make([][]int, na*nb)
	for x := range na * nb {
		mul[x] = make([]int, na*nb)
		for y := range na * nb {
			mul[x][y] = a.Mul[x/nb][y/nb]*nb + b.Mul[x%nb][y%nb]
		}
	}
	return fromTable(mul)
}

// S3 returns the symmetric group on {0, 1, 2}. The elements are the permutations in the order
// id, (0 1), (0 2), (1 2), (0 1 2), (0 2 1), and the product pq is the map x -> p(q(x)).
func S3() Group {
	perms := [][3]int{{0, 1, 2}, {1, 0, 2}, {2, 1, 0}, {0, 2, 1}, {1, 2, 0}, {2, 0, 1}}
	mul := make([][]int, 6)
	for a := range 6 {
		mul[a] = make([]int, 6)
		for b := range 6 {
			var c [3]int
			for x := range 3 {
				c[x] = perms[a][perms[b][x]]
			}
			for k := range 6 {
				if perms[k] == c {
					mul[a][b] = k
				}
			}
		}
	}
	return fromTable(mul)
}

// Q8 returns the quaternion group. The elements are 1, i, j, k, -1, -i, -j, -k in this order.
func Q8() Group {
	// unit[a][b] is the product of the units a, b in {1, i, j, k}, as a unit and a sign flip.
	unit := [4][4]int{{0, 1, 2, 3}, {1, 0, 3, 2}, {2, 3, 0, 1}, {3, 2, 1, 0}}
	flip := [4][4]int{{0, 0, 0, 0}, {0, 1, 0, 1}, {0, 1, 1, 0}, {0, 0, 1, 1}}
	mul := make([][]int, 8)
	for a := range 8 {
		mul[a] = make([]int, 8)
		for b := range 8 {
			s := (a/4 + b/4 + flip[a%4][b%4]) % 2
			mul[a][b] = 4*s + unit[a%4][b%4]
		}
	}
	return fromTable(mul)
}

// Module is Z^Rank modulo the lattice spanned by the columns of Rel, with the action g -> Act[g].
// Act[g] is a Rank x Rank integer matrix. Rel is nil for a lattice.
type Module struct {
	Rank int
	Act  [][][]int64
	Rel  [][]int64
}

func identity(n int) [][]int64 {
	m := zeros(n, n)
	for i := range n {
		m[i][i] = 1
	}
	return m
}

func zeros(r, c int) [][]int64 {
	m := make([][]int64, r)
	for i := range m {
		m[i] = make([]int64, c)
	}
	return m
}

// Trivial returns Z^r with the trivial action.
func Trivial(g Group, r int) Module {
	act := make([][][]int64, g.Order())
	for x := range act {
		act[x] = identity(r)
	}
	return Module{Rank: r, Act: act}
}

// Permutation returns Z[G/H] for a subgroup H, listed by its elements. The basis is the set of left cosets xH.
func Permutation(g Group, h []int) Module {
	n := g.Order()
	coset := make([]int, n) // coset[x] is the number of the coset xH
	for x := range coset {
		coset[x] = -1
	}
	k := 0
	for x := range n {
		if coset[x] < 0 {
			for _, y := range h {
				coset[g.Mul[x][y]] = k
			}
			k++
		}
	}
	rep := make([]int, k)
	for x := n - 1; x >= 0; x-- {
		rep[coset[x]] = x
	}
	act := make([][][]int64, n)
	for x := range n {
		act[x] = zeros(k, k)
		for c := range k {
			act[x][coset[g.Mul[x][rep[c]]]][c] = 1
		}
	}
	return Module{Rank: k, Act: act}
}

// Regular returns Z[G], the module Z[G/H] for H = {1}.
func Regular(g Group) Module { return Permutation(g, []int{0}) }

// region complex
// size returns the rank over Z of the term of degree q of the cut Tate complex.
func size(g Group, m Module, q int) int {
	k := q // cochains of degree q >= 0
	if q < 0 {
		k = -q - 1 // chains of degree -q-1
	}
	s := m.Rank
	for range k {
		s *= g.Order() - 1
	}
	return s
}

// tuple returns the tuple of non-identity elements with the number t; the first entry is the leading digit.
func tuple(g Group, t, k int) []int {
	x := make([]int, k)
	for i := k - 1; i >= 0; i-- {
		x[i] = t%(g.Order()-1) + 1
		t /= g.Order() - 1
	}
	return x
}

// number is the inverse of tuple. It returns -1 if an entry is the identity.
func number(g Group, x []int) int {
	t := 0
	for _, e := range x {
		if e == 0 {
			return -1
		}
		t = t*(g.Order()-1) + e - 1
	}
	return t
}

// Differential returns the matrix of the map from degree q to degree q+1 of the Tate complex of M.
// In degree q >= 0 it is the coboundary of the normalized cochains, between the degrees -1 and 0 it is the norm, and in
// the degrees q <= -2 it is the boundary of the normalized chains, where [g_1|...|g_k] (x) m goes to
// [g_2|...|g_k] (x) g_1^{-1} m + sum_j (-1)^j [...|g_j g_{j+1}|...] (x) m + (-1)^k [g_1|...|g_{k-1}] (x) m.
func Differential(g Group, m Module, q int) [][]int64 {
	r := m.Rank
	out := zeros(size(g, m, q+1), size(g, m, q))
	add := func(row, col int, a [][]int64, c int64) { // adds c*a to the block (row, col)
		if row < 0 || col < 0 {
			return
		}
		for i := range r {
			for j := range r {
				out[row*r+i][col*r+j] += c * a[i][j]
			}
		}
	}
	one := identity(r)
	switch {
	case q == -1:
		for x := range g.Order() {
			add(0, 0, m.Act[x], 1)
		}
	case q >= 0: // the row is the tuple (g_1, ..., g_{q+1}) of the new cochain
		for t := range size(g, m, q+1) / r {
			x := tuple(g, t, q+1)
			add(t, number(g, x[1:]), m.Act[x[0]], 1)
			for j := 0; j < q; j++ {
				y := append(append(append([]int{}, x[:j]...), g.Mul[x[j]][x[j+1]]), x[j+2:]...)
				add(t, number(g, y), one, sign(j+1))
			}
			add(t, number(g, x[:q]), one, sign(q+1))
		}
	default: // the column is the chain [g_1|...|g_k] with k = -q-1
		k := -q - 1
		for t := range size(g, m, q) / r {
			x := tuple(g, t, k)
			add(number(g, x[1:]), t, m.Act[g.Inv[x[0]]], 1)
			for j := 0; j < k-1; j++ {
				y := append(append(append([]int{}, x[:j]...), g.Mul[x[j]][x[j+1]]), x[j+2:]...)
				add(number(g, y), t, one, sign(j+1))
			}
			add(number(g, x[:k-1]), t, one, sign(k))
		}
	}
	return out
}

func sign(j int) int64 {
	if j%2 == 0 {
		return 1
	}
	return -1
}

// endregion

// relations returns the lattice L^(tuples) in degree q, as a block diagonal matrix.
func relations(g Group, m Module, q int) [][]int64 {
	r, s := m.Rank, len(m.Rel[0])
	k := size(g, m, q) / r
	out := zeros(k*r, k*s)
	for t := range k {
		for i := range r {
			for j := range s {
				out[t*r+i][t*s+j] = m.Rel[i][j]
			}
		}
	}
	return out
}

// region tate
// TateGroup returns the invariant factors d_1 | d_2 | ... of \hat H^q(G, M) = Z/d_1 + Z/d_2 + ..., for -3 <= q <= 3.
// For a lattice, \hat H^q is finite and the kernel in degree q is a saturated sublattice, so \hat H^q is the torsion
// part of the cokernel of the map into degree q; its invariant factors are the Smith invariants greater than 1.
func TateGroup(g Group, m Module, q int) ([]int64, error) {
	if q < -3 || q > 3 {
		return nil, errors.New("tate: the degree must lie between -3 and 3")
	}
	if m.Rel == nil {
		var out []int64
		for _, d := range smith(toBig(Differential(g, m, q-1))) {
			if d.Cmp(big.NewInt(1)) > 0 {
				out = append(out, d.Int64())
			}
		}
		return out, nil
	}
	return homology(Differential(g, m, q-1), Differential(g, m, q), relations(g, m, q), relations(g, m, q+1))
}

// endregion

// Order returns the order of the group Z/d_1 + ... + Z/d_k.
func Order(inv []int64) *big.Int {
	n := big.NewInt(1)
	for _, d := range inv {
		n.Mul(n, big.NewInt(d))
	}
	return n
}

// Herbrand returns h(M) = |\hat H^0(G, M)| / |\hat H^1(G, M)| for a cyclic group G.
func Herbrand(g Group, m Module) (*big.Rat, error) {
	h0, err := TateGroup(g, m, 0)
	if err != nil {
		return nil, err
	}
	h1, err := TateGroup(g, m, 1)
	if err != nil {
		return nil, err
	}
	return new(big.Rat).SetFrac(Order(h0), Order(h1)), nil
}

// region transfer
// RightCosets returns representatives t with G the disjoint union of the cosets Ht. The first one is 1.
func RightCosets(g Group, h []int) []int {
	seen := make([]bool, g.Order())
	var reps []int
	for t := range g.Order() {
		if !seen[t] {
			reps = append(reps, t)
			for _, x := range h {
				seen[g.Mul[x][t]] = true
			}
		}
	}
	return reps
}

// Transfer returns V(x), the product of the elements h(x, t) of H, where t x = h(x, t) t' for the representatives t
// and t'. The product is taken in the order of the representatives; its class modulo [H, H] does not depend on it.
func Transfer(g Group, h []int, reps []int, x int) int {
	inH := make([]bool, g.Order())
	for _, y := range h {
		inH[y] = true
	}
	v := 0
	for _, t := range reps {
		tx := g.Mul[t][x]
		for _, s := range reps {
			if hx := g.Mul[tx][g.Inv[s]]; inH[hx] { // t x = hx s
				v = g.Mul[v][hx]
			}
		}
	}
	return v
}

// endregion

// NormalElements counts the a in F_{2^n} = F_2[x]/(p) for which a, a^2, ..., a^(2^(n-1)) are linearly independent
// over F_2. The bits of p are its coefficients, and p must be irreducible of degree n.
func NormalElements(n int, p uint) int {
	mul := func(a, b uint) uint {
		var c uint
		for ; b != 0; b >>= 1 {
			if b&1 != 0 {
				c ^= a
			}
			a <<= 1
			if a&(1<<n) != 0 {
				a ^= p
			}
		}
		return c
	}
	count := 0
	for a := uint(1); a < 1<<n; a++ {
		vecs, x := make([]uint, n), a
		for i := range n {
			vecs[i], x = x, mul(x, x)
		}
		if rank2(vecs) == n {
			count++
		}
	}
	return count
}

// rank2 is the rank over F_2 of the bit vectors.
func rank2(v []uint) int {
	v = append([]uint{}, v...)
	r := 0
	for bit := uint(1) << 31; bit != 0; bit >>= 1 {
		for i := r; i < len(v); i++ {
			if v[i]&bit != 0 {
				v[r], v[i] = v[i], v[r]
				for j := range v {
					if j != r && v[j]&bit != 0 {
						v[j] ^= v[r]
					}
				}
				r++
				break
			}
		}
	}
	return r
}

// CyclotomicNormalDet returns the determinant of the coordinates of the conjugates sigma_1(a), ..., sigma_{p-1}(a)
// in the basis 1, z, ..., z^(p-2) of Q(z), z = zeta_p, where sigma_k(z) = z^k. The element a is given by its
// coordinates in the same basis. The conjugates form a basis of Q(z) over Q exactly when the determinant is not 0.
func CyclotomicNormalDet(p int, a []int64) *big.Int {
	n := p - 1
	m := zeros(n, n)
	for k := 1; k <= n; k++ {
		for i, c := range a { // z^i goes to z^(ik mod p)
			e := i * k % p
			if e < n {
				m[e][k-1] += c
			} else { // z^(p-1) = -(1 + z + ... + z^(p-2))
				for j := range n {
					m[j][k-1] -= c
				}
			}
		}
	}
	return det(toBig(m))
}
