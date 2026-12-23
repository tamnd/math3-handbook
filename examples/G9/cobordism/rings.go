package cobordism

import (
	"math/big"
	"sort"
)

// region ranks
// Monomials returns, for n = 0, ..., top, the number of monomials of degree n
// in generators that have the degrees in the list, one for each degree.
func Monomials(top int, degrees []int) []*big.Int {
	count := make([]*big.Int, top+1)
	for n := range count {
		count[n] = new(big.Int)
	}
	count[0].SetInt64(1)
	for _, d := range degrees {
		for n := d; n <= top; n++ {
			count[n].Add(count[n], count[n-d])
		}
	}
	return count
}

// endregion

// Unoriented returns the dimensions of the groups N_0, ..., N_top over F_2.
func Unoriented(top int) []*big.Int {
	var degrees []int
	for d := 1; d <= top; d++ {
		if d&(d+1) != 0 {
			degrees = append(degrees, d)
		}
	}
	return Monomials(top, degrees)
}

// Oriented returns the ranks of the groups Omega_0, ..., Omega_top.
func Oriented(top int) []*big.Int {
	var degrees []int
	for d := 4; d <= top; d += 4 {
		degrees = append(degrees, d)
	}
	return Monomials(top, degrees)
}

// region combination
// Term is an integer times a product of complex projective spaces. The list
// Factors has the complex dimensions of the factors.
type Term struct {
	Coeff   int64
	Factors []int
}

// Class returns the class of a sum of terms in the ring of Omega modulo
// torsion, as the coefficients of the monomials in the classes of CP^2, CP^4,
// and so on. The key of a monomial has one byte for each factor, in order.
func Class(sum []Term) map[string]int64 {
	class := map[string]int64{}
	for _, t := range sum {
		var key []byte
		torsion := false
		for _, m := range t.Factors {
			torsion = torsion || m%2 != 0
			if m > 0 {
				key = append(key, byte(m))
			}
		}
		if torsion {
			continue
		}
		sort.Slice(key, func(i, j int) bool { return key[i] < key[j] })
		class[string(key)] += t.Coeff
		if class[string(key)] == 0 {
			delete(class, string(key))
		}
	}
	return class
}

// endregion

// SignatureOf returns the signature of a class: each monomial has 1.
func SignatureOf(class map[string]int64) (s int64) {
	for _, c := range class {
		s += c
	}
	return s
}

// Pontryagin returns the numbers p_1^2 and p_2 of a product of complex
// projective spaces of the real dimension 8, from the classes
// (1 + a^2)^(m+1) of the factors.
func Pontryagin(factors []int) (p1sq, p2 int64) {
	// A polynomial in the generators a_i has the exponents of a_i^2 as keys.
	type exps [4]int
	total := map[exps]int64{{}: 1}
	for i, m := range factors {
		next := map[exps]int64{}
		for e, c := range total {
			for j := 0; 2*j <= m; j++ {
				f := e
				f[i] = j
				next[f] += c * new(big.Int).Binomial(int64(m+1), int64(j)).Int64()
			}
		}
		total = next
	}
	degree := func(e exps) int { return e[0] + e[1] + e[2] + e[3] }
	for e, c := range total {
		top := true
		for i, m := range factors {
			top = top && 2*e[i] == m
		}
		if degree(e) == 2 && top {
			p2 += c
		}
		if degree(e) != 1 {
			continue
		}
		for f, d := range total {
			if degree(f) != 1 {
				continue
			}
			all := true
			for i, m := range factors {
				all = all && 2*(e[i]+f[i]) == m
			}
			if all {
				p1sq += c * d
			}
		}
	}
	return p1sq, p2
}

// Decompose returns the numbers x and y such that a closed oriented manifold
// of dimension 8 with the given Pontryagin numbers has the class
// x [CP^2 x CP^2] + y [CP^4] modulo torsion.
func Decompose(p1sq, p2 int64) (x, y *big.Rat) {
	a, b := Pontryagin([]int{2, 2})
	c, d := Pontryagin([]int{4})
	det := a*d - b*c
	return big.NewRat(p1sq*d-p2*c, det), big.NewRat(a*p2-b*p1sq, det)
}
