// Package induce computes the character induced from a subgroup by the formula of Frobenius, the restriction of a
// character to a subgroup, and the permutation character and the rank of an action on a finite set.
package induce

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A8/characters"
	"github.com/tamnd/math3-handbook/examples/A8/fingroup"
)

// This file serves A8, Chapter 5, "Induction and Frobenius reciprocity".

// Embed gives, for each element of G, its index in the subgroup H, or -1 when the element is not in H. The
// permutations of G and of H must act on the same points.
func Embed(G, H *fingroup.Group) []int {
	in := make([]int, len(G.Elems))
	for x, g := range G.Elems {
		in[x] = H.Index(g)
	}
	return in
}

// Induce is the induced class function Ind psi on the classes cl of G, for a class function psi on the classes clH
// of a subgroup H, where in comes from Embed. On the class C of G its value is |G| / (|H| |C|) times the sum of
// psi(h) over the h in H that lie in C.
func Induce(cl, clH characters.Classes, in []int, psi []characters.Cyc) []characters.Cyc {
	// region induce
	ind := make([]characters.Cyc, len(cl.Rep))
	for c := range ind {
		ind[c] = characters.Int(psi[0].M, 0)
	}
	for x, j := range in {
		if j >= 0 {
			ind[cl.Of[x]] = ind[cl.Of[x]].Add(psi[clH.Of[j]])
		}
	}
	g, h := len(cl.G.Elems), len(clH.G.Elems)
	for c := range ind {
		ind[c] = ind[c].Scale(big.NewRat(int64(g), int64(h*cl.Size[c])))
	}
	return ind
	// endregion
}

// Restrict is the class function Res chi on the classes clH of the subgroup H, for a class function chi on the
// classes cl of G.
func Restrict(cl, clH characters.Classes, chi []characters.Cyc) []characters.Cyc {
	res := make([]characters.Cyc, len(clH.Rep))
	for d, y := range clH.Rep {
		res[d] = chi[cl.Of[cl.G.Index(clH.G.Elems[y])]]
	}
	return res
}

// PermRank is the permutation character pi of G on the points pts, with values in Q(zeta_m), together with the
// rank <pi, pi>, the number of orbits of G on the ordered pairs of points. G must map pts to itself.
func PermRank(cl characters.Classes, m int, pts []int) ([]characters.Cyc, int64) {
	// region perm-char
	pi := make([]characters.Cyc, len(cl.Rep))
	var sum int64
	for c, x := range cl.Rep {
		var fixed int64
		for _, p := range pts {
			if cl.G.Elems[x][p] == p {
				fixed++
			}
		}
		pi[c] = characters.Int(m, fixed)
		sum += int64(cl.Size[c]) * fixed * fixed
	}
	return pi, sum / int64(len(cl.G.Elems))
	// endregion
}
