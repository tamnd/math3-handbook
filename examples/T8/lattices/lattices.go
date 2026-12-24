// Package lattices finds good common denominators and small integer relations
// with a search and with the LLL algorithm, for Chapter 1 of T8.
//
// A real number is stored as the integer part of its product with Scale. The
// LLL algorithm works with integers only, so it has no rounding errors.
package lattices

import "math/big"

// Scale is the factor 10^50 of the stored real numbers.
var Scale = new(big.Int).Exp(big.NewInt(10), big.NewInt(50), nil)

// Root returns the k-th root of n >= 0 as a stored real number.
func Root(n int64, k int) *big.Int {
	target := new(big.Int).Exp(Scale, big.NewInt(int64(k)), nil)
	target.Mul(target, big.NewInt(n))
	low, high := new(big.Int), new(big.Int).Mul(Scale, big.NewInt(n+1))
	one := big.NewInt(1)
	for new(big.Int).Sub(high, low).Cmp(one) > 0 {
		mid := new(big.Int).Add(low, high)
		mid.Rsh(mid, 1)
		if new(big.Int).Exp(mid, big.NewInt(int64(k)), nil).Cmp(target) <= 0 {
			low = mid
		} else {
			high = mid
		}
	}
	return low
}

// Float returns a stored real number as a float64.
func Float(x *big.Int) float64 {
	f, _ := new(big.Rat).SetFrac(x, Scale).Float64()
	return f
}

// Nearest returns the integer p nearest to a stored real number and the
// stored difference x - p.
func Nearest(x *big.Int) (p, diff *big.Int) {
	p = nearest(x, Scale)
	return p, new(big.Int).Sub(x, new(big.Int).Mul(p, Scale))
}

// Combine returns q[0]*alpha[0] + q[1]*alpha[1] + ... for stored numbers.
func Combine(q []int64, alpha []*big.Int) *big.Int {
	sum := new(big.Int)
	for i, a := range alpha {
		sum.Add(sum, new(big.Int).Mul(big.NewInt(q[i]), a))
	}
	return sum
}

// Error returns the largest distance from q*alpha[i] - beta[i] to the nearest
// integer. With beta = nil it is the error of the common denominator q.
func Error(q int64, alpha, beta []*big.Int) *big.Int {
	worst := new(big.Int)
	for i, a := range alpha {
		x := new(big.Int).Mul(big.NewInt(q), a)
		if beta != nil {
			x.Sub(x, beta[i])
		}
		if _, d := Nearest(x); d.CmpAbs(worst) > 0 {
			worst = d.Abs(d)
		}
	}
	return worst
}

// Best returns the best common denominators up to limit: each q with a
// smaller error than all the smaller denominators.
func Best(alpha []*big.Int, limit int64) []int64 {
	var best []int64
	low := new(big.Int).Set(Scale)
	for q := int64(1); q <= limit; q++ {
		if e := Error(q, alpha, nil); e.Cmp(low) < 0 {
			best, low = append(best, q), e
		}
	}
	return best
}

// nearest returns an integer nearest to a/b, for b > 0.
func nearest(a, b *big.Int) *big.Int {
	n := new(big.Int).Lsh(a, 1)
	return n.Div(n.Add(n, b), new(big.Int).Lsh(b, 1))
}

// subtract replaces v by v - t*w.
func subtract(v []*big.Int, t *big.Int, w []*big.Int) {
	for i := range v {
		v[i] = new(big.Int).Sub(v[i], new(big.Int).Mul(t, w[i]))
	}
}

// Dot returns the scalar product of v and w.
func Dot(v, w []*big.Int) *big.Int {
	sum := new(big.Int)
	for i := range v {
		sum.Add(sum, new(big.Int).Mul(v[i], w[i]))
	}
	return sum
}

// Gram returns the Gram-Schmidt numbers of the rows of b as integers. With
// indices from 0, d[i] is the determinant of the scalar products of the first i
// rows, and l[i][j] = d[j+1]*mu for the coefficient mu of row i along the
// orthogonal vector j. So the square of the length of the orthogonal vector i
// is d[i+1]/d[i]. All divisions are exact.
func Gram(b [][]*big.Int) (d []*big.Int, l [][]*big.Int) {
	d = []*big.Int{big.NewInt(1)}
	for i := range b {
		l = append(l, nil)
		for j := 0; j <= i; j++ {
			u := Dot(b[i], b[j])
			for k := range j {
				u.Mul(u, d[k+1])
				u.Sub(u, new(big.Int).Mul(l[i][k], l[j][k]))
				u.Quo(u, d[k])
			}
			l[i] = append(l[i], u)
		}
		d = append(d, l[i][i])
	}
	return d, l
}

// lovasz tests condition 2 of a reduced basis for the rows k-1 and k. In
// integers it is 4(d[k+1]d[k-1] + l^2) >= 3d[k]^2 with l = l[k][k-1].
func lovasz(d []*big.Int, l [][]*big.Int, k int) bool {
	left := new(big.Int).Mul(d[k+1], d[k-1])
	left.Add(left, new(big.Int).Mul(l[k][k-1], l[k][k-1]))
	right := new(big.Int).Mul(d[k], d[k])
	return left.Lsh(left, 2).Cmp(right.Mul(right, big.NewInt(3))) >= 0
}

// region lll

// LLL replaces the rows of b by an LLL-reduced basis of the same lattice.
// It returns the number of exchanges and the number of passes.
func LLL(b [][]*big.Int) (swaps, passes int) {
	for k := 1; k < len(b); passes++ {
		for j := k - 1; j >= 0; j-- {
			d, l := Gram(b)
			subtract(b[k], nearest(l[k][j], d[j+1]), b[j])
		}
		if d, l := Gram(b); lovasz(d, l, k) {
			k++
			continue
		}
		b[k-1], b[k] = b[k], b[k-1]
		swaps++
		k = max(k-1, 1)
	}
	return swaps, passes
}

// endregion

// Reduced tests both conditions of an LLL-reduced basis.
func Reduced(b [][]*big.Int) bool {
	d, l := Gram(b)
	for i := range b {
		for j := range i {
			if new(big.Int).Lsh(l[i][j], 1).CmpAbs(d[j+1]) > 0 {
				return false
			}
		}
		if i > 0 && !lovasz(d, l, i) {
			return false
		}
	}
	return true
}

// round returns the integer nearest to c times a stored real number.
func round(c int64, x *big.Int) *big.Int {
	return nearest(new(big.Int).Mul(big.NewInt(c), x), Scale)
}

// row returns n zeros.
func row(n int) []*big.Int {
	r := make([]*big.Int, n)
	for i := range r {
		r[i] = new(big.Int)
	}
	return r
}

// DenominatorBasis returns the rows (1, c*alpha), c*e_2, c*e_3, ... with
// rounded entries. A short vector has a good common denominator in front.
func DenominatorBasis(alpha []*big.Int, c int64) [][]*big.Int {
	n := len(alpha) + 1
	b := [][]*big.Int{row(n)}
	b[0][0].SetInt64(1)
	for i, a := range alpha {
		b[0][i+1] = round(c, a)
		b = append(b, row(n))
		b[i+1][i+1].SetInt64(c)
	}
	return b
}

// RelationBasis returns the rows (e_i, c*x_i) with rounded last entries. A
// short vector starts with the coefficients of a possible relation.
func RelationBasis(x []*big.Int, c int64) [][]*big.Int {
	var b [][]*big.Int
	for i := range x {
		r := row(len(x) + 1)
		r[i].SetInt64(1)
		r[len(x)] = round(c, x[i])
		b = append(b, r)
	}
	return b
}

// FirstPower returns the least k >= 1 such that for each i the decimal digits
// of bases[i]^k start with starts[i].
func FirstPower(bases []int64, starts []string) int {
	p := row(len(bases))
	for i := range p {
		p[i].SetInt64(1)
	}
	for k := 1; ; k++ {
		found := true
		for i, b := range bases {
			p[i].Mul(p[i], big.NewInt(b))
			s := p[i].String()
			found = found && len(s) >= len(starts[i]) && s[:len(starts[i])] == starts[i]
		}
		if found {
			return k
		}
	}
}
