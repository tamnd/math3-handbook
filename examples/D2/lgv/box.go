package lgv

import "math/big"

// PlanePartitions counts the plane partitions in the a by b by c box: the a
// by b arrays of integers in 0, ..., c that decrease weakly along each row
// and down each column (def:lgv-plane-partition). It runs over the rows: the
// count for a row mu is the sum of the counts of the rows above it that are
// at least mu in each place.
func PlanePartitions(a, b, c int) *big.Int {
	var rows [][]int
	var gen func(row []int, max int)
	gen = func(row []int, max int) {
		if len(row) == b {
			rows = append(rows, append([]int(nil), row...))
			return
		}
		for v := max; v >= 0; v-- {
			gen(append(row, v), v)
		}
	}
	gen(nil, c)
	count := make([]*big.Int, len(rows))
	for i := range count {
		count[i] = big.NewInt(1) // the first row
	}
	for r := 1; r < a; r++ {
		next := make([]*big.Int, len(rows))
		for i, mu := range rows {
			next[i] = new(big.Int)
			for j, nu := range rows {
				if below(mu, nu) {
					next[i].Add(next[i], count[j])
				}
			}
		}
		count = next
	}
	total := new(big.Int)
	for _, x := range count {
		total.Add(total, x)
	}
	return total
}

func below(mu, nu []int) bool {
	for i := range mu {
		if mu[i] > nu[i] {
			return false
		}
	}
	return true
}

// BoxMatrix returns the a by a matrix (C(b + c, b - i + j)) of
// thm:lgv-macmahon-box, the path matrix of the families of a paths that
// encode the plane partitions in the a by b by c box.
func BoxMatrix(a, b, c int) [][]*big.Int {
	m := make([][]*big.Int, a)
	for i := range m {
		m[i] = make([]*big.Int, a)
		for j := range m[i] {
			m[i][j] = Binom(b+c, b-i+j)
		}
	}
	return m
}

// MacMahon returns the product of (i + j + k - 1)/(i + j + k - 2) over
// 1 <= i <= a, 1 <= j <= b, 1 <= k <= c, MacMahon's formula for the number
// of plane partitions in the a by b by c box.
func MacMahon(a, b, c int) *big.Rat {
	// region macmahon
	p := big.NewRat(1, 1)
	for i := 1; i <= a; i++ {
		for j := 1; j <= b; j++ {
			for k := 1; k <= c; k++ {
				p.Mul(p, big.NewRat(int64(i+j+k-1), int64(i+j+k-2)))
			}
		}
	}
	// endregion
	return p
}
