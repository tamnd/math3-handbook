package pathfollowing

import (
	"errors"
	"math/big"
	"sort"
)

// Rat returns the exact rational value of a float64.
func Rat(v float64) *big.Rat { return new(big.Rat).SetFloat64(v) }

// RatMat returns a matrix of rationals from integers.
func RatMat(a [][]int64) [][]*big.Rat {
	r := make([][]*big.Rat, len(a))
	for i, row := range a {
		r[i] = make([]*big.Rat, len(row))
		for j, v := range row {
			r[i][j] = big.NewRat(v, 1)
		}
	}
	return r
}

func ratDot(a []*big.Rat, x []*big.Rat) *big.Rat {
	s := new(big.Rat)
	for i := range a {
		s.Add(s, new(big.Rat).Mul(a[i], x[i]))
	}
	return s
}

// PositiveDefinite reports whether a symmetric rational matrix is positive definite: the pivots of its
// factorization L D L^T, done in exact arithmetic, are all positive.
func PositiveDefinite(a [][]*big.Rat) bool {
	n := len(a)
	m := make([][]*big.Rat, n)
	for i := range m {
		m[i] = make([]*big.Rat, n)
		for j := range m[i] {
			m[i][j] = new(big.Rat).Set(a[i][j])
		}
	}
	for k := 0; k < n; k++ {
		if m[k][k].Sign() <= 0 {
			return false
		}
		for i := k + 1; i < n; i++ {
			f := new(big.Rat).Quo(m[i][k], m[k][k])
			for j := k; j < n; j++ {
				m[i][j].Sub(m[i][j], new(big.Rat).Mul(f, m[k][j]))
			}
		}
	}
	return true
}

// Bounds are exact bounds Lower <= p* <= Upper on the value p* of a minimization.
type Bounds struct{ Lower, Upper *big.Rat }

// Gap returns Upper - Lower.
func (b Bounds) Gap() *big.Rat { return new(big.Rat).Sub(b.Upper, b.Lower) }

// ErrInfeasible reports a rounded point that is not feasible.
var ErrInfeasible = errors.New("pathfollowing: rounded point is not feasible")

// LPCertificate turns approximate points x of min <c, x> subject to A x <= b and y of its dual
// max -<b, y> subject to A^T y = -c, y >= 0 into exact bounds. It rounds x and y to rationals, checks A x <= b,
// and corrects the n largest entries of y so that A^T y = -c holds exactly; then it checks y >= 0.
func LPCertificate(a [][]*big.Rat, b, c []*big.Rat, x, y Vec) (Bounds, error) {
	m, n := len(a), len(c)
	xr := make([]*big.Rat, n)
	for j := range xr {
		xr[j] = Rat(x[j])
	}
	for i := 0; i < m; i++ {
		if ratDot(a[i], xr).Cmp(b[i]) > 0 {
			return Bounds{}, ErrInfeasible
		}
	}
	yr := make([]*big.Rat, m)
	for i := range yr {
		yr[i] = Rat(y[i])
	}
	idx := make([]int, m)
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(p, q int) bool { return y[idx[p]] > y[idx[q]] })
	basis := idx[:n]
	// the system sum_{i in basis} a_i y_i = -c - sum_{i not in basis} a_i y_i, solved by elimination
	inB := map[int]bool{}
	for _, i := range basis {
		inB[i] = true
	}
	aug := make([][]*big.Rat, n)
	for j := 0; j < n; j++ {
		aug[j] = make([]*big.Rat, n+1)
		for k, i := range basis {
			aug[j][k] = new(big.Rat).Set(a[i][j])
		}
		r := new(big.Rat).Neg(c[j])
		for i := 0; i < m; i++ {
			if !inB[i] {
				r.Sub(r, new(big.Rat).Mul(a[i][j], yr[i]))
			}
		}
		aug[j][n] = r
	}
	for k := 0; k < n; k++ {
		p := k
		for p < n && aug[p][k].Sign() == 0 {
			p++
		}
		if p == n {
			return Bounds{}, errors.New("pathfollowing: singular basis")
		}
		aug[k], aug[p] = aug[p], aug[k]
		for i := 0; i < n; i++ {
			if i != k && aug[i][k].Sign() != 0 {
				f := new(big.Rat).Quo(aug[i][k], aug[k][k])
				for j := k; j <= n; j++ {
					aug[i][j].Sub(aug[i][j], new(big.Rat).Mul(f, aug[k][j]))
				}
			}
		}
	}
	for k, i := range basis {
		yr[i] = new(big.Rat).Quo(aug[k][n], aug[k][k])
	}
	for i := range yr {
		if yr[i].Sign() < 0 {
			return Bounds{}, ErrInfeasible
		}
	}
	return Bounds{Lower: new(big.Rat).Neg(ratDot(b, yr)), Upper: ratDot(c, xr)}, nil
}

// SDPCertificate turns a primal-dual point of an elliptope program with an integer matrix C into exact bounds. It
// rounds X to rationals, puts 1 on its diagonal and copies its upper triangle to the lower one, rounds y, and
// checks that X and S = C - Diag(y) are positive definite.
func SDPCertificate(c [][]*big.Rat, p PD) (Bounds, error) {
	n := len(c)
	x := make([][]*big.Rat, n)
	s := make([][]*big.Rat, n)
	y := make([]*big.Rat, n)
	for i := range x {
		x[i] = make([]*big.Rat, n)
		s[i] = make([]*big.Rat, n)
		y[i] = Rat(p.Y[i])
	}
	upper, lower := new(big.Rat), new(big.Rat)
	for i := 0; i < n; i++ {
		lower.Add(lower, y[i])
		for j := 0; j < n; j++ {
			switch {
			case i == j:
				x[i][j] = big.NewRat(1, 1)
			case i < j:
				x[i][j] = Rat(p.X[i][j])
			default:
				x[i][j] = x[j][i]
			}
			s[i][j] = new(big.Rat).Set(c[i][j])
			upper.Add(upper, new(big.Rat).Mul(c[i][j], x[i][j]))
		}
		s[i][i].Sub(s[i][i], y[i])
	}
	if !PositiveDefinite(x) || !PositiveDefinite(s) {
		return Bounds{}, ErrInfeasible
	}
	return Bounds{Lower: lower, Upper: upper}, nil
}
