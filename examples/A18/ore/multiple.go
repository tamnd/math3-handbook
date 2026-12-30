// Package ore has the programs of A18 Chapter 2. It finds common left multiples p a = q b in the Weyl algebra A_1
// over the rational numbers by linear algebra in the Bernstein filtration, and it computes in the ring K[t; sigma],
// where K = Q(s), sigma(s) = s^2 and t a = sigma(a) t.
package ore

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A18/weyl"
)

// Bernstein returns the monomials x^i d^j of A_1 with i + j <= m, a basis of the space B_m.
func Bernstein(m int) []weyl.Mono {
	var out []weyl.Mono
	for s := 0; s <= m; s++ {
		for i := s; i >= 0; i-- {
			out = append(out, weyl.Mono{A: []int{i}, B: []int{s - i}})
		}
	}
	return out
}

func mono(u weyl.Mono) weyl.Elem { return weyl.Term(0, big.NewRat(1, 1), u.A, u.B) }

// system returns the matrix of the linear map (p, q) -> p a - q b from B_m x B_m to B_{m+d}, where d bounds the
// Bernstein degrees of a and b. Column k < len(B_m) belongs to the k-th monomial of p, the others to q.
func system(a, b weyl.Elem, m int) ([][]*big.Rat, []weyl.Mono) {
	d := max(a.BernsteinDegree(), b.BernsteinDegree())
	rows := Bernstein(m + d)
	cols := Bernstein(m)
	mat := make([][]*big.Rat, len(rows))
	for i := range mat {
		mat[i] = make([]*big.Rat, 2*len(cols))
	}
	for k, u := range cols {
		pa := weyl.Mul(mono(u), a)
		qb := weyl.Mul(mono(u), b)
		for i, r := range rows {
			mat[i][k] = pa.Coeff(r.A, r.B)
			mat[i][len(cols)+k] = new(big.Rat).Neg(qb.Coeff(r.A, r.B))
		}
	}
	return mat, cols
}

// kernel brings mat to reduced row echelon form and returns a basis of its kernel.
func kernel(mat [][]*big.Rat) [][]*big.Rat {
	if len(mat) == 0 {
		return nil
	}
	nc := len(mat[0])
	pivots := []int{}
	r := 0
	for c := 0; c < nc && r < len(mat); c++ {
		p := -1
		for i := r; i < len(mat); i++ {
			if mat[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		mat[r], mat[p] = mat[p], mat[r]
		inv := new(big.Rat).Inv(mat[r][c])
		for j := c; j < nc; j++ {
			mat[r][j] = new(big.Rat).Mul(mat[r][j], inv)
		}
		for i := range mat {
			if i == r || mat[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(mat[i][c])
			for j := c; j < nc; j++ {
				mat[i][j] = new(big.Rat).Sub(mat[i][j], new(big.Rat).Mul(f, mat[r][j]))
			}
		}
		pivots = append(pivots, c)
		r++
	}
	isPivot := map[int]int{}
	for i, c := range pivots {
		isPivot[c] = i
	}
	var basis [][]*big.Rat
	for free := 0; free < nc; free++ {
		if _, ok := isPivot[free]; ok {
			continue
		}
		v := make([]*big.Rat, nc)
		for j := range v {
			v[j] = new(big.Rat)
		}
		v[free].SetInt64(1)
		for c, i := range isPivot {
			v[c] = new(big.Rat).Neg(mat[i][free])
		}
		basis = append(basis, v)
	}
	return basis
}

// KernelDim returns the dimension of the space of pairs (p, q) in B_m x B_m with p a = q b.
func KernelDim(a, b weyl.Elem, m int) int {
	mat, _ := system(a, b, m)
	return len(kernel(mat))
}

// CommonLeftMultiple returns p, q in B_m, not both zero, with p a = q b, for the least m <= maxM for which such a
// pair exists. The last result is m, or -1 when there is no pair up to maxM.
func CommonLeftMultiple(a, b weyl.Elem, maxM int) (weyl.Elem, weyl.Elem, int) {
	for m := 0; m <= maxM; m++ {
		mat, cols := system(a, b, m)
		ker := kernel(mat)
		if len(ker) == 0 {
			continue
		}
		v := ker[len(ker)-1]
		p, q := weyl.Zero(1, 0), weyl.Zero(1, 0)
		for k, u := range cols {
			p = weyl.Add(p, weyl.Scale(v[k], mono(u)))
			q = weyl.Add(q, weyl.Scale(v[len(cols)+k], mono(u)))
		}
		return p, q, m
	}
	return weyl.Zero(1, 0), weyl.Zero(1, 0), -1
}
