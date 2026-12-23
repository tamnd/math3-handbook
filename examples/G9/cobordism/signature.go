// Package cobordism computes the numbers of Chapter 8 of volume G9: the
// signature of an integral form, the sizes of the cobordism groups, and the
// class of a combination of products of projective spaces.
package cobordism

import (
	"errors"
	"math/big"
)

// ErrForm says that a matrix is not square or not symmetric.
var ErrForm = errors.New("cobordism: the matrix is not symmetric")

func rational(a [][]int64) ([][]*big.Rat, error) {
	q := make([][]*big.Rat, len(a))
	for i := range a {
		if len(a[i]) != len(a) {
			return nil, ErrForm
		}
		q[i] = make([]*big.Rat, len(a))
		for j := range a {
			q[i][j] = big.NewRat(a[i][j], 1)
		}
	}
	for i := range a {
		for j := range i {
			if a[i][j] != a[j][i] {
				return nil, ErrForm
			}
		}
	}
	return q, nil
}

// region signature
// Signature returns the numbers of positive and of negative squares of the
// quadratic form with the symmetric matrix a. Their sum is the rank.
func Signature(a [][]int64) (pos, neg int, err error) {
	q, err := rational(a)
	if err != nil {
		return 0, 0, err
	}
	for len(q) > 0 {
		r, c := pivot(q)
		if r < 0 {
			return pos, neg, nil
		}
		if r != c {
			add(q, r, c, big.NewRat(1, 1))
		}
		p := q[r][r]
		if p.Sign() > 0 {
			pos++
		} else {
			neg++
		}
		for i := range q {
			if i != r {
				m := new(big.Rat).Quo(q[i][r], p)
				add(q, i, r, m.Neg(m))
			}
		}
		q = remove(q, r)
	}
	return pos, neg, nil
}

// pivot returns the place of a diagonal entry that is not 0. If there is
// none, it returns the place of another entry that is not 0, or -1, -1.
func pivot(q [][]*big.Rat) (r, c int) {
	r, c = -1, -1
	for i := range q {
		if q[i][i].Sign() != 0 {
			return i, i
		}
		for j := range i {
			if q[i][j].Sign() != 0 {
				r, c = i, j
			}
		}
	}
	return r, c
}

// add replaces the basis vector i by itself plus m times the basis vector j:
// first in the rows, then in the columns.
func add(q [][]*big.Rat, i, j int, m *big.Rat) {
	for k := range q {
		q[i][k] = new(big.Rat).Add(q[i][k], new(big.Rat).Mul(m, q[j][k]))
	}
	for k := range q {
		q[k][i] = new(big.Rat).Add(q[k][i], new(big.Rat).Mul(m, q[k][j]))
	}
}

// endregion

// remove deletes the row r and the column r.
func remove(q [][]*big.Rat, r int) [][]*big.Rat {
	q = append(q[:r:r], q[r+1:]...)
	for i := range q {
		q[i] = append(q[i][:r:r], q[i][r+1:]...)
	}
	return q
}

// Sum returns the orthogonal sum of forms.
func Sum(forms ...[][]int64) [][]int64 {
	n := 0
	for _, f := range forms {
		n += len(f)
	}
	s := make([][]int64, n)
	for i := range s {
		s[i] = make([]int64, n)
	}
	at := 0
	for _, f := range forms {
		for i := range f {
			copy(s[at+i][at:], f[i])
		}
		at += len(f)
	}
	return s
}

// Tensor returns the matrix of the tensor product of two forms.
func Tensor(a, b [][]int64) [][]int64 {
	n := len(b)
	t := make([][]int64, len(a)*n)
	for i := range t {
		t[i] = make([]int64, len(a)*n)
		for j := range t[i] {
			t[i][j] = a[i/n][j/n] * b[i%n][j%n]
		}
	}
	return t
}

// Slide replaces the basis vector i by itself plus m times the basis vector j,
// as the slide of a handle does.
func Slide(a [][]int64, i, j int, m int64) {
	for k := range a {
		a[i][k] += m * a[j][k]
	}
	for k := range a {
		a[k][i] += m * a[k][j]
	}
}

// E8 returns the matrix of the graph E_8, with the entries 2 on the diagonal
// and -1 for each edge.
func E8() [][]int64 {
	a := make([][]int64, 8)
	for i := range a {
		a[i] = make([]int64, 8)
		a[i][i] = 2
	}
	for _, e := range [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 6}, {4, 7}} {
		a[e[0]][e[1]], a[e[1]][e[0]] = -1, -1
	}
	return a
}

// Hyperbolic returns the form of the product of two spheres of dimension 2.
func Hyperbolic() [][]int64 { return [][]int64{{0, 1}, {1, 0}} }
