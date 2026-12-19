package height

import (
	"errors"
	"math/big"
	"slices"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// ErrNotTwoIsogenyForm is returned for a curve that is not y^2 = x^3 + ax^2 + bx
// with b(a^2 - 4b) != 0 and a, b integers.
var ErrNotTwoIsogenyForm = errors.New("height: the curve is not y^2 = x^3 + ax^2 + bx with b(a^2 - 4b) != 0")

// Squarefree is the squarefree integer d with r = d u^2 for a rational u: the
// class of the nonzero rational r in Q^x / (Q^x)^2. It factors by trial
// division, so it suits small numbers.
func Squarefree(r *big.Rat) int64 {
	n := new(big.Int).Mul(r.Num(), r.Denom()) // r = n / q^2
	d := int64(n.Sign())
	n.Abs(n)
	for p := int64(2); ; p++ {
		P := big.NewInt(p)
		if new(big.Int).Mul(P, P).Cmp(n) > 0 {
			break
		}
		e := 0
		for new(big.Int).Rem(n, P).Sign() == 0 {
			n.Quo(n, P)
			e++
		}
		if e%2 == 1 {
			d *= p
		}
	}
	return d * n.Int64()
}

// TwoIsogenyForm returns a and b for E: y^2 = x^3 + ax^2 + bx.
func TwoIsogenyForm(E *ellcurve.Curve[*big.Rat]) (a, b int64, err error) {
	for _, c := range []*big.Rat{E.A1, E.A3, E.A6} {
		if c.Sign() != 0 {
			return 0, 0, ErrNotTwoIsogenyForm
		}
	}
	if !E.A2.IsInt() || !E.A4.IsInt() || E.A4.Sign() == 0 {
		return 0, 0, ErrNotTwoIsogenyForm
	}
	a, b = E.A2.Num().Int64(), E.A4.Num().Int64()
	if a*a-4*b == 0 {
		return 0, 0, ErrNotTwoIsogenyForm
	}
	return a, b, nil
}

// Alpha is the class of alpha(P) in Q^x / (Q^x)^2: 1 for O, b for T = (0, 0),
// and x otherwise.
func Alpha(E *ellcurve.Curve[*big.Rat], P ellcurve.Point[*big.Rat]) (int64, error) {
	_, b, err := TwoIsogenyForm(E)
	switch {
	case err != nil:
		return 0, err
	case P.Inf:
		return 1, nil
	case P.X.Sign() == 0:
		return Squarefree(big.NewRat(b, 1)), nil
	}
	return Squarefree(P.X), nil
}

// Candidates lists the classes +d and -d for the squarefree divisors d of b:
// the image of alpha lies among them.
func Candidates(b int64) []int64 {
	out := []int64{}
	for d := int64(1); d <= max(b, -b); d++ {
		if b%d == 0 && Squarefree(big.NewRat(d, 1)) == d {
			out = append(out, d, -d)
		}
	}
	slices.Sort(out)
	return out
}

// region alpha
// Image finds the classes d among the candidates that alpha hits, by the
// points O, T and a search for N^2 = d M^4 + a M^2 e^2 + (b/d) e^4 with
// 1 <= M, e <= bound, which gives the point (d M^2/e^2, d M N/e^3).
func Image(E *ellcurve.Curve[*big.Rat], bound int64) ([]int64, error) {
	a, b, err := TwoIsogenyForm(E)
	if err != nil {
		return nil, err
	}
	hit := []int64{1, Squarefree(big.NewRat(b, 1))}
	for _, d := range Candidates(b) {
		for M := int64(1); M <= bound && !slices.Contains(hit, d); M++ {
			for e := int64(1); e <= bound; e++ {
				N2 := d*M*M*M*M + a*M*M*e*e + (b/d)*e*e*e*e
				if N := isqrt(N2); N >= 0 && N*N == N2 {
					hit = append(hit, d)
					break
				}
			}
		}
	}
	slices.Sort(hit)
	return slices.Compact(hit), nil
}

// endregion

func isqrt(n int64) int64 {
	if n < 0 {
		return -1
	}
	return new(big.Int).Sqrt(big.NewInt(n)).Int64()
}
