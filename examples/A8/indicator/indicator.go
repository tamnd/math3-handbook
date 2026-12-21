// Package indicator computes the Frobenius-Schur indicator of the irreducible characters of a finite group from its
// character table and the squaring map on its classes, counts the square roots of the elements of a group of
// permutations, and does the same for the symmetric groups with the tables of Chapter 8.
package indicator

import (
	"fmt"
	"math/big"
	"slices"

	"github.com/tamnd/math3-handbook/examples/A8/characters"
	"github.com/tamnd/math3-handbook/examples/A8/symmetric"
)

// This file serves A8, Chapter 10, "Real and quaternionic representations, and the Frobenius-Schur indicator".

// Indicator is nu(chi) = (1/|G|) sum_g chi(g^2). It sums over the classes: each element g of the class c has g^2 in
// the class Square(c). It reports an error when the result is not an integer, which does not happen for an
// irreducible character.
func Indicator(cl characters.Classes, chi []characters.Cyc) (int64, error) {
	// region indicator
	s := characters.Int(chi[0].M, 0)
	for c, size := range cl.Size {
		s = s.Add(chi[cl.Square(c)].Scale(big.NewRat(int64(size), 1)))
	}
	s = s.Scale(big.NewRat(1, int64(len(cl.G.Elems))))
	// endregion
	r, ok := s.Rational()
	if !ok || !r.IsInt() {
		return 0, fmt.Errorf("indicator %v is not an integer", s.Reduce())
	}
	return r.Num().Int64(), nil
}

// Indicators is the indicator of each row of the table T.
func Indicators(cl characters.Classes, T [][]characters.Cyc) ([]int64, error) {
	nu := make([]int64, len(T))
	for n, chi := range T {
		v, err := Indicator(cl, chi)
		if err != nil {
			return nil, err
		}
		nu[n] = v
	}
	return nu, nil
}

// Roots is, for each class c, the number of elements x of the group with x^2 equal to the representative Rep[c].
func Roots(cl characters.Classes) []int64 {
	r := make([]int64, len(cl.Rep))
	for x := range cl.G.Elems {
		y := cl.G.Table[x][x]
		if y == cl.Rep[cl.Of[y]] {
			r[cl.Of[y]]++
		}
	}
	return r
}

// CheckRoots compares, at each class, the number of square roots with sum_chi nu(chi) chi(g).
func CheckRoots(cl characters.Classes, T [][]characters.Cyc, nu []int64) error {
	r := Roots(cl)
	// region count-roots
	for c := range cl.Rep {
		s := characters.Int(T[0][0].M, 0)
		for n, chi := range T {
			s = s.Add(chi[c].Scale(big.NewRat(nu[n], 1)))
		}
		if !characters.Equal(s, characters.Int(T[0][0].M, r[c])) {
			return fmt.Errorf("class %d: %d square roots, but the sum is %v", c, r[c], s.Reduce())
		}
	}
	// endregion
	return nil
}

// SquareType is the cycle type of sigma^2 for sigma of cycle type rho: a cycle of odd length l stays one cycle of
// length l, and a cycle of even length l splits into two cycles of length l/2.
func SquareType(rho symmetric.Partition) symmetric.Partition {
	var t symmetric.Partition
	for _, l := range rho {
		if l%2 == 1 {
			t = append(t, l)
		} else {
			t = append(t, l/2, l/2)
		}
	}
	slices.SortFunc(t, func(a, b int) int { return b - a })
	return t
}

// SymmetricIndicators is nu(chi^lambda) for each partition lambda of n, in the order of symmetric.Partitions(n),
// from the table of Chapter 8: the sum over the classes C of |C| chi(C^2) / n!.
func SymmetricIndicators(n int) []*big.Rat {
	cl := symmetric.Classes(n)
	_, T := symmetric.Table(n)
	index := map[string]int{}
	for c, k := range cl {
		index[fmt.Sprint(k.Type)] = c
	}
	order := new(big.Rat)
	for _, k := range cl {
		order.Add(order, new(big.Rat).SetInt(k.Size))
	}
	nu := make([]*big.Rat, len(T))
	for i, chi := range T {
		s := new(big.Rat)
		for _, k := range cl {
			v := chi[index[fmt.Sprint(SquareType(k.Type))]]
			s.Add(s, new(big.Rat).Mul(new(big.Rat).SetInt(k.Size), v))
		}
		nu[i] = s.Quo(s, order)
	}
	return nu
}

// PathCount is f^lambda, the number of paths from the empty diagram to lambda in Young's lattice: the sum of f^mu
// over the diagrams mu that come from lambda by taking away one corner box.
func PathCount(lam symmetric.Partition) int64 {
	memo := map[string]int64{}
	var f func(l symmetric.Partition) int64
	f = func(l symmetric.Partition) int64 {
		if len(l) == 0 {
			return 1
		}
		k := fmt.Sprint(l)
		if v, ok := memo[k]; ok {
			return v
		}
		var s int64
		for i := range l {
			if i == len(l)-1 || l[i] > l[i+1] {
				m := append(symmetric.Partition(nil), l...)
				m[i]--
				if m[i] == 0 {
					m = m[:i]
				}
				s += f(m)
			}
		}
		memo[k] = s
		return s
	}
	return f(lam)
}

// Involutions is the number of permutations sigma of n points with sigma^2 = 1, the identity included, by the rule
// a(n) = a(n-1) + (n-1) a(n-2): the point n is fixed, or it is swapped with one of the other n-1 points.
func Involutions(n int) int64 {
	a, b := int64(1), int64(1)
	for k := 2; k <= n; k++ {
		a, b = b, b+int64(k-1)*a
	}
	return b
}
