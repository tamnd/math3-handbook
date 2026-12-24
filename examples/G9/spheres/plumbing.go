package spheres

import "math/big"

// region plumbing

// Tree returns the matrix of the intersection form of the plumbing of n
// bundles with the Euler number e along the given edges.
func Tree(n int, e int64, edges [][2]int) [][]*big.Rat {
	a := make([][]*big.Rat, n)
	for i := range a {
		a[i] = make([]*big.Rat, n)
		for j := range a[i] {
			a[i][j] = new(big.Rat)
		}
		a[i][i].SetInt64(e)
	}
	for _, x := range edges {
		a[x[0]][x[1]].SetInt64(1)
		a[x[1]][x[0]].SetInt64(1)
	}
	return a
}

// E8 lists the edges of the graph E_8. Vertex 0 is the middle one, and the
// arms have the lengths 1, 2 and 4.
var E8 = [][2]int{{0, 1}, {0, 2}, {2, 3}, {0, 4}, {4, 5}, {5, 6}, {6, 7}}

// Minors returns the determinants of the upper left blocks of the sizes
// 1, 2, ..., n. It needs that all of them are different from 0.
func Minors(a [][]*big.Rat) []*big.Rat {
	n := len(a)
	b := make([][]*big.Rat, n)
	for i := range b {
		for _, x := range a[i] {
			b[i] = append(b[i], new(big.Rat).Set(x))
		}
	}
	det := big.NewRat(1, 1)
	var list []*big.Rat
	for k := range b {
		det = new(big.Rat).Mul(det, b[k][k])
		list = append(list, det)
		for i := k + 1; i < n; i++ {
			q := new(big.Rat).Quo(b[i][k], b[k][k])
			for j := k; j < n; j++ {
				b[i][j].Sub(b[i][j], new(big.Rat).Mul(q, b[k][j]))
			}
		}
	}
	return list
}

// Solve returns the vector x with a x = y for a matrix with nonzero minors.
func Solve(a [][]*big.Rat, y []int64) []*big.Rat {
	n := len(a)
	b := make([][]*big.Rat, n)
	for i := range b {
		for _, x := range a[i] {
			b[i] = append(b[i], new(big.Rat).Set(x))
		}
		b[i] = append(b[i], big.NewRat(y[i], 1))
	}
	for k := range b {
		p := new(big.Rat).Inv(b[k][k])
		for j := range b[k] {
			b[k][j].Mul(b[k][j], p)
		}
		for i := range b {
			if i == k {
				continue
			}
			q := new(big.Rat).Set(b[i][k])
			for j := range b[i] {
				b[i][j].Sub(b[i][j], new(big.Rat).Mul(q, b[k][j]))
			}
		}
	}
	x := make([]*big.Rat, n)
	for i := range b {
		x[i] = b[i][n]
	}
	return x
}

// endregion
