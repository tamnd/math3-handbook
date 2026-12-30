// Package anthyphairesis holds the computations of F12, Chapter 3: the anthyphairesis (mutual subtraction) of two
// whole numbers and of a quadratic irrational and 1, the side and diagonal numbers of the Pythagoreans, and the
// areas of the regular polygons with 4, 8, 16, ... sides inscribed in the unit circle that Euclid uses in XII.2.
// The anthyphairesis and the side and diagonal numbers use exact integer arithmetic.
package anthyphairesis

import (
	"errors"
	"math"
	"math/big"
)

// Numbers returns the anthyphairesis of the whole numbers a, b >= 1. Quotient i is the number of times that the
// less number is taken from the greater at step i, until one number measures the other. The last nonzero
// remainder is the greatest common measure, which Numbers returns as gcd.
func Numbers(a, b int64) (quotients []int64, gcd int64, err error) {
	if a < 1 || b < 1 {
		return nil, 0, errors.New("anthyphairesis: numbers must be at least 1")
	}
	if a < b {
		a, b = b, a
	}
	// region numbers
	for {
		quotients = append(quotients, a/b) // how often b fits into a
		r := a % b                         // what is left of a
		if r == 0 {
			return quotients, b, nil // b measures a: the last remainder is the common measure
		}
		a, b = b, r // go on with the less number and the remainder
	}
	// endregion
}

// Quadratic is the real number (P + Q*sqrt(N))/R. N is at least 2 and not a square, and R is not zero.
type Quadratic struct {
	P, Q, R, N *big.Int
}

// NewQuadratic returns (p + q*sqrt(n))/r. It reports an error when n is a square or r is zero.
func NewQuadratic(p, q, r, n int64) (Quadratic, error) {
	if r == 0 {
		return Quadratic{}, errors.New("anthyphairesis: zero denominator")
	}
	if n < 2 {
		return Quadratic{}, errors.New("anthyphairesis: n must be at least 2")
	}
	bn := big.NewInt(n)
	s := new(big.Int).Sqrt(bn)
	if new(big.Int).Mul(s, s).Cmp(bn) == 0 {
		return Quadratic{}, errors.New("anthyphairesis: n is a square")
	}
	return Quadratic{big.NewInt(p), big.NewInt(q), big.NewInt(r), bn}, nil
}

// floor returns the greatest integer that is not more than x, in exact arithmetic. Let t = Q*sqrt(N). Then t is
// irrational when Q is not zero, so with m = floor(t) no multiple of R lies in the open interval from P+m to P+t,
// and floor((P+t)/R) = floor((P+m)/R) for R > 0.
func (x Quadratic) floor() *big.Int {
	p, q, r := new(big.Int).Set(x.P), new(big.Int).Set(x.Q), new(big.Int).Set(x.R)
	if r.Sign() < 0 {
		p.Neg(p)
		q.Neg(q)
		r.Neg(r)
	}
	q2n := new(big.Int).Mul(q, q)
	q2n.Mul(q2n, x.N)
	m := new(big.Int).Sqrt(q2n)
	if q.Sign() < 0 {
		m.Neg(m)
		m.Sub(m, big.NewInt(1))
	}
	num := new(big.Int).Add(p, m)
	fl := new(big.Int)
	md := new(big.Int)
	fl.DivMod(num, r, md) // Euclidean division; r > 0, so fl is the floor
	return fl
}

// next returns 1/(x - a) for the integer a = floor(x), reduced by the common factor of P, Q and R.
func (x Quadratic) next(a *big.Int) Quadratic {
	// x - a = (P - a*R + Q*sqrt(N))/R, and R/(p + Q*sqrt(N)) = R*(p - Q*sqrt(N))/(p^2 - Q^2 N).
	p := new(big.Int).Mul(a, x.R)
	p.Sub(x.P, p)
	np := new(big.Int).Mul(x.R, p)
	nq := new(big.Int).Mul(x.R, x.Q)
	nq.Neg(nq)
	nr := new(big.Int).Mul(p, p)
	q2n := new(big.Int).Mul(x.Q, x.Q)
	q2n.Mul(q2n, x.N)
	nr.Sub(nr, q2n)
	g := new(big.Int).GCD(nil, nil, new(big.Int).Abs(np), new(big.Int).Abs(nq))
	g.GCD(nil, nil, g, new(big.Int).Abs(nr))
	if g.Sign() > 0 {
		np.Quo(np, g)
		nq.Quo(nq, g)
		nr.Quo(nr, g)
	}
	return Quadratic{np, nq, nr, x.N}
}

// Anthyphairesis returns the first steps quotients of the anthyphairesis of x and 1: the number of times that 1
// goes into x, then the number of times that the remainder goes into 1, and so on. For a quadratic irrational the
// process never ends (X.2), so the caller gives the number of steps.
func (x Quadratic) Anthyphairesis(steps int) []int64 {
	out := make([]int64, 0, steps)
	for i := 0; i < steps; i++ {
		a := x.floor()
		out = append(out, a.Int64())
		x = x.next(a)
	}
	return out
}

// SideDiagonal returns the first k side numbers a_n and diagonal numbers d_n, with a_1 = d_1 = 1,
// a_{n+1} = a_n + d_n and d_{n+1} = 2 a_n + d_n.
func SideDiagonal(k int) (a, d []*big.Int) {
	if k < 1 {
		return nil, nil
	}
	a = []*big.Int{big.NewInt(1)}
	d = []*big.Int{big.NewInt(1)}
	for n := 1; n < k; n++ {
		an := new(big.Int).Add(a[n-1], d[n-1])
		dn := new(big.Int).Lsh(a[n-1], 1)
		dn.Add(dn, d[n-1])
		a = append(a, an)
		d = append(d, dn)
	}
	return a, d
}

// PolygonAreas returns the areas of the regular polygons with 4, 8, ..., 2^(k+1) sides inscribed in a circle of
// radius 1. The polygon with 2m sides is made of m kites with diagonals 1 and s_m, where s_m is the side of the
// polygon with m sides, so its area is m*s_m/2; and s_{2m}^2 = 2 - sqrt(4 - s_m^2), computed as
// s_m^2/(2 + sqrt(4 - s_m^2)) to avoid the loss of digits in a difference. The start is m = 2, s_2 = 2.
func PolygonAreas(k int) []float64 {
	out := make([]float64, 0, k)
	m, s2 := 2.0, 4.0 // s2 is the square of the side
	for i := 0; i < k; i++ {
		out = append(out, m*math.Sqrt(s2)/2)
		s2 = s2 / (2 + math.Sqrt(4-s2))
		m *= 2
	}
	return out
}
