// Package mackey finds the double cosets of two subgroups, checks the Mackey formula for the restriction of an
// induced character, and finds the degrees of the irreducible characters of GL_2(F_p) from the principal series and
// a count of classes.
package mackey

import (
	"github.com/tamnd/math3-handbook/examples/A8/characters"
	"github.com/tamnd/math3-handbook/examples/A8/fingroup"
	"github.com/tamnd/math3-handbook/examples/A8/groups"
	"github.com/tamnd/math3-handbook/examples/A8/induce"
)

// This file serves A8, Chapter 6, "Mackey theory".

// Members is the list of the indices in G of the elements of the subgroup H.
func Members(G, H *fingroup.Group) []int {
	idx := make([]int, len(H.Elems))
	for i, h := range H.Elems {
		idx[i] = G.Index(h)
	}
	return idx
}

// DoubleCosets splits G into the double cosets HgK, for subgroups H and K given by their indices in G. Each double
// coset is a list of indices, and its first entry is the first element of G that it meets.
func DoubleCosets(G *fingroup.Group, H, K []int) [][]int {
	// region double-cosets
	seen := make([]bool, len(G.Elems))
	var out [][]int
	for g := range G.Elems {
		if seen[g] {
			continue
		}
		var dc []int
		for _, h := range H {
			for _, k := range K {
				x := G.Table[G.Table[h][g]][k]
				if !seen[x] {
					seen[x] = true
					dc = append(dc, x)
				}
			}
		}
		out = append(out, dc)
	}
	return out
	// endregion
}

// MackeySum is the right side of the Mackey formula on the classes of K: the sum over the double cosets KsH of the
// characters Ind from K_s = K and sHs^{-1} to K of the conjugate s-psi, where s-psi(k) = psi(s^{-1} k s). The class
// function psi on H is given as a function of the permutation, with values in Q(zeta_m).
func MackeySum(G, H, K *fingroup.Group, m int, psi func(groups.Perm) characters.Cyc) []characters.Cyc {
	clK := characters.ClassesOf(K)
	sum := make([]characters.Cyc, len(clK.Rep))
	for c := range sum {
		sum[c] = characters.Int(m, 0)
	}
	for _, dc := range DoubleCosets(G, Members(G, K), Members(G, H)) {
		s := G.Elems[dc[0]]
		conj := func(k groups.Perm) groups.Perm { return groups.Mul(groups.Inv(s), groups.Mul(k, s)) }
		gens := []groups.Perm{groups.Identity(len(s))}
		for _, k := range K.Elems {
			if H.Index(conj(k)) >= 0 {
				gens = append(gens, k)
			}
		}
		Ks := fingroup.Closure(gens...)
		clKs := characters.ClassesOf(Ks)
		sPsi := characters.FromPerm(clKs, m, func(k groups.Perm) characters.Cyc { return psi(conj(k)) })
		ind := induce.Induce(clK, clKs, induce.Embed(K, Ks), sPsi)
		for c := range sum {
			sum[c] = sum[c].Add(ind[c])
		}
	}
	return sum
}

// GL2 is GL_2(F_p), for a prime p, as a group of permutations of the p^2 - 1 nonzero vectors, together with its
// subgroup B of the upper triangular matrices.
func GL2(p int) (G, B *fingroup.Group) {
	G = fingroup.Closure(groups.Matrix(p, [2][2]int{{0, 1}, {1, 0}}), groups.Matrix(p, [2][2]int{{1, 1}, {0, 1}}),
		groups.Matrix(p, [2][2]int{{root(p), 0}, {0, 1}}))
	B = fingroup.Closure(groups.Matrix(p, [2][2]int{{1, 1}, {0, 1}}), groups.Matrix(p, [2][2]int{{root(p), 0}, {0, 1}}),
		groups.Matrix(p, [2][2]int{{1, 0}, {0, root(p)}}))
	return G, B
}

// root is the least generator of the cyclic group F_p^x.
func root(p int) int {
	for g := 1; ; g++ {
		x, n := g, 1
		for x != 1 {
			x, n = x*g%p, n+1
		}
		if n == p-1 {
			return g
		}
	}
}

// Entries recovers the matrix of the permutation g made by groups.Matrix: the vector (a, b) has the index ap + b - 1
// in the list of nonzero vectors, so e1 = (1, 0) has the index p - 1 and e2 = (0, 1) the index 0.
func Entries(p int, g groups.Perm) [2][2]int {
	c1, c2 := g[p-1]+1, g[0]+1
	return [2][2]int{{c1 / p, c2 / p}, {c1 % p, c2 % p}}
}

// Det is the determinant of the matrix of g.
func Det(p int, g groups.Perm) int {
	m := Entries(p, g)
	return ((m[0][0]*m[1][1]-m[0][1]*m[1][0])%p + p) % p
}

// GL2Table holds the classes of GL_2(F_p), its characters in the principal series, and the number and the degree of
// the cuspidal characters, which are found from a count and the sum of the squares of the degrees.
type GL2Table struct {
	Classes    characters.Classes
	Principal  [][]characters.Cyc
	Cuspidal   int
	CuspDegree int64
}

// Principal builds the table of GL2Table for a prime p >= 3. It induces alpha x beta from B for i <= j, keeps W
// for i < j, splits Ind(alpha x alpha) into alpha(det) and alpha(det) St, and counts what is left.
func Principal(p int) (GL2Table, bool) {
	G, B := GL2(p)
	cl, clB := characters.ClassesOf(G), characters.ClassesOf(B)
	in := induce.Embed(G, B)
	m, r := p-1, root(p)
	log := make([]int, p)
	for k, x := 0, 1; k < p-1; k, x = k+1, x*r%p {
		log[x] = k
	}
	lin := func(i, a int) characters.Cyc { return characters.Zeta(m, i*log[a]) }
	// region gl2
	var irr [][]characters.Cyc
	for i := range m {
		for j := i; j < m; j++ {
			ab := characters.FromPerm(clB, m, func(b groups.Perm) characters.Cyc {
				e := Entries(p, b)
				return lin(i, e[0][0]).Mul(lin(j, e[1][1]))
			})
			w := induce.Induce(cl, clB, in, ab)
			if i < j {
				irr = append(irr, w)
				continue
			}
			det := characters.FromPerm(cl, m, func(g groups.Perm) characters.Cyc { return lin(i, Det(p, g)) })
			st := make([]characters.Cyc, len(w))
			for c := range w {
				st[c] = w[c].Sub(det[c])
			}
			irr = append(irr, det, st)
		}
	}
	rest := int64(len(cl.G.Elems))
	for _, chi := range irr {
		d, _ := chi[0].Rational()
		rest -= d.Num().Int64() * d.Num().Int64()
	}
	cusp := len(cl.Rep) - len(irr)
	deg := int64(0)
	for deg*deg*int64(cusp) < rest {
		deg++
	}
	// endregion
	t := GL2Table{Classes: cl, Principal: irr, Cuspidal: cusp, CuspDegree: deg}
	one := characters.Int(m, 1)
	for a, chi := range irr {
		for b := a; b < len(irr); b++ {
			want := characters.Int(m, 0)
			if a == b {
				want = one
			}
			if !characters.Equal(characters.Inner(cl, chi, irr[b]), want) {
				return t, false
			}
		}
	}
	return t, deg*deg*int64(cusp) == rest
}

// Degrees lists the degrees of all the irreducible characters in the table t, the principal series first.
func Degrees(t GL2Table) []int64 {
	var out []int64
	for _, chi := range t.Principal {
		d, _ := chi[0].Rational()
		out = append(out, d.Num().Int64())
	}
	for range t.Cuspidal {
		out = append(out, t.CuspDegree)
	}
	return out
}
