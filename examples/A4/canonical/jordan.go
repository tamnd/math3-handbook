package canonical

import (
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

// Block is a Jordan block J_k(lambda), with k = Size.
type Block struct {
	Lambda *big.Rat
	Size   int
}

// Rank returns the rank of a, by Gaussian elimination over Q.
func Rank(a Matrix) int {
	m := make(Matrix, len(a))
	for i := range a {
		m[i] = make([]*big.Rat, len(a[i]))
		for j := range a[i] {
			m[i][j] = new(big.Rat).Set(a[i][j])
		}
	}
	n := len(m)
	r := 0
	t := new(big.Rat)
	for c := 0; c < n && r < n; c++ {
		p := -1
		for i := r; i < n; i++ {
			if m[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		m[r], m[p] = m[p], m[r]
		for i := r + 1; i < n; i++ {
			if m[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Quo(m[i][c], m[r][c])
			for j := c; j < n; j++ {
				m[i][j].Sub(m[i][j], t.Mul(f, m[r][j]))
			}
		}
		r++
	}
	return r
}

// eval returns p(c).
func eval(p smith.Poly, c *big.Rat) *big.Rat {
	v := new(big.Rat)
	for i := len(p) - 1; i >= 0; i-- {
		v.Mul(v, c)
		v.Add(v, p[i])
	}
	return v
}

// divisors returns the positive divisors of n > 0, by trial division.
func divisors(n *big.Int) []*big.Int {
	var ds []*big.Int
	q, r := new(big.Int), new(big.Int)
	for d := big.NewInt(1); new(big.Int).Mul(d, d).Cmp(n) <= 0; d.Add(d, big.NewInt(1)) {
		if q.QuoRem(n, d, r); r.Sign() == 0 {
			ds = append(ds, new(big.Int).Set(d))
			if q.Cmp(d) != 0 {
				ds = append(ds, new(big.Int).Set(q))
			}
		}
	}
	return ds
}

// RationalRoots returns the distinct rational roots of a nonzero polynomial
// p, in increasing order. It clears the denominators and tries the fractions
// u/v with u dividing the lowest nonzero coefficient and v dividing the
// leading one, as in the rational root test.
func RationalRoots(p smith.Poly) []*big.Rat {
	l := big.NewInt(1)
	for _, c := range p {
		g := new(big.Int).GCD(nil, nil, l, c.Denom())
		l.Mul(l, new(big.Int).Quo(c.Denom(), g))
	}
	z := make([]*big.Int, len(p))
	for i, c := range p {
		z[i] = new(big.Int).Quo(new(big.Int).Mul(c.Num(), l), c.Denom())
	}
	var roots []*big.Rat
	low := 0
	for z[low].Sign() == 0 {
		low++
	}
	if low > 0 {
		roots = append(roots, new(big.Rat))
	}
	for _, u := range divisors(new(big.Int).Abs(z[low])) {
		for _, v := range divisors(new(big.Int).Abs(z[len(z)-1])) {
			for _, s := range []int64{1, -1} {
				c := new(big.Rat).SetFrac(new(big.Int).Mul(u, big.NewInt(s)), v)
				if eval(p, c).Sign() != 0 {
					continue
				}
				dup := false
				for _, r := range roots {
					if r.Cmp(c) == 0 {
						dup = true
					}
				}
				if !dup {
					roots = append(roots, c)
				}
			}
		}
	}
	sort.Slice(roots, func(i, j int) bool { return roots[i].Cmp(roots[j]) < 0 })
	return roots
}

// region jordan
// Jordan returns the Jordan blocks of a, for each rational root lambda of
// the minimal polynomial in increasing order and with the larger blocks
// first. The number of blocks of size at least k is r_{k-1} - r_k, where r_k
// is the rank of (a - lambda I)^k. The second result is false when the
// sizes add up to less than n, that is when the characteristic polynomial
// of a does not split over Q; then the blocks cover only the part of Q^n
// that belongs to the rational eigenvalues.
func Jordan(a Matrix) ([]Block, bool) {
	n := len(a)
	ds := InvariantFactors(a)
	var blocks []Block
	total := 0
	for _, lam := range RationalRoots(ds[len(ds)-1]) {
		b := Zero(n) // b = a - lambda I
		for i := range n {
			for j := range n {
				b[i][j].Set(a[i][j])
			}
			b[i][i].Sub(b[i][i], lam)
		}
		ranks := []int{n}
		power := b
		for {
			r := Rank(power)
			if r == ranks[len(ranks)-1] {
				break
			}
			ranks = append(ranks, r)
			power = Mul(power, b)
		}
		// atLeast[k] = r_{k-1} - r_k blocks have size at least k.
		atLeast := make([]int, len(ranks)+1)
		for k := 1; k < len(ranks); k++ {
			atLeast[k] = ranks[k-1] - ranks[k]
		}
		for k := len(ranks) - 1; k >= 1; k-- {
			for range atLeast[k] - atLeast[k+1] {
				blocks = append(blocks, Block{Lambda: lam, Size: k})
				total += k
			}
		}
	}
	return blocks, total == n
}

// endregion

// JordanMatrix returns the block diagonal matrix of the Jordan blocks, with
// lambda on the diagonal and 1 above it.
func JordanMatrix(blocks []Block) Matrix {
	var ms []Matrix
	for _, b := range blocks {
		m := Zero(b.Size)
		for i := range b.Size {
			m[i][i].Set(b.Lambda)
			if i+1 < b.Size {
				m[i][i+1].SetInt64(1)
			}
		}
		ms = append(ms, m)
	}
	return BlockDiagonal(ms)
}
