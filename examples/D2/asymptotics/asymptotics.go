// Package asymptotics compares exact counts of D2, Chapter 11 with their
// asymptotic forms. The exact values are big integers from the series and
// recurrences of the earlier chapters, and the forms are logarithms in
// float64, so that numbers with hundreds of digits cause no overflow.
package asymptotics

import (
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/D2/labelled"
	"github.com/tamnd/math3-handbook/examples/D2/series"
)

// LogBig returns the natural logarithm of x > 0. It keeps the leading 64 bits
// of x, so the relative error is about 2^-52.
func LogBig(x *big.Int) float64 {
	if x.Sign() <= 0 {
		panic("asymptotics: LogBig of a number <= 0")
	}
	shift := max(x.BitLen()-64, 0)
	y := new(big.Int).Rsh(x, uint(shift))
	f, _ := new(big.Float).SetInt(y).Float64()
	return math.Log(f) + float64(shift)*math.Ln2
}

// Ratio returns exp(logForm) / exact, the ratio of an asymptotic form to
// the exact value.
func Ratio(exact *big.Int, logForm float64) float64 {
	return math.Exp(logForm - LogBig(exact))
}

// Catalan returns C_0, ..., C_{n-1}, from C_{k+1} = 2(2k + 1) C_k / (k + 2).
func Catalan(n int) []*big.Int {
	c := make([]*big.Int, n)
	c[0] = big.NewInt(1)
	for k := 0; k+1 < n; k++ {
		t := new(big.Int).Mul(c[k], big.NewInt(int64(2*(2*k+1))))
		c[k+1] = t.Quo(t, big.NewInt(int64(k+2)))
	}
	return c
}

// egfCounts returns n! [x^n] s for the exponential generating function s.
func egfCounts(s series.Series) []*big.Int {
	a, ok := labelled.Counts(s)
	if !ok {
		panic("asymptotics: a count is not an integer")
	}
	return a
}

// Fubini returns the numbers of ordered set partitions of [k] for k < n,
// from the series 1/(2 - e^x).
func Fubini(n int) []*big.Int {
	ex := series.Exp(series.X(n))
	return egfCounts(series.Inv(series.Sub(series.FromInts(n, 2), ex)))
}

// Bell returns B_0, ..., B_{n-1} from the series exp(e^x - 1).
func Bell(n int) []*big.Int {
	ex := series.Exp(series.X(n))
	return egfCounts(series.Exp(series.Sub(ex, series.One(n))))
}

// Involutions returns t_0, ..., t_{n-1} from the series exp(x + x^2/2).
func Involutions(n int) []*big.Int {
	x := series.X(n)
	half := series.Scale(big.NewRat(1, 2), series.Mul(x, x))
	return egfCounts(series.Exp(series.Add(x, half)))
}

// The logarithms of the asymptotic forms of the chapter.

// LogStirling is the logarithm of sqrt(2 pi n) (n/e)^n.
func LogStirling(n int) float64 {
	x := float64(n)
	return 0.5*math.Log(2*math.Pi*x) + x*(math.Log(x)-1)
}

// LogCatalan is the logarithm of 4^n / (sqrt(pi) n^(3/2)).
func LogCatalan(n int) float64 {
	x := float64(n)
	return x*math.Log(4) - 0.5*math.Log(math.Pi) - 1.5*math.Log(x)
}

// LogMotzkin is the logarithm of 3 sqrt(3) 3^n / (2 sqrt(pi) n^(3/2)).
func LogMotzkin(n int) float64 {
	x := float64(n)
	return math.Log(3*math.Sqrt(3)/(2*math.Sqrt(math.Pi))) + x*math.Log(3) - 1.5*math.Log(x)
}

// LogSchroeder is the logarithm of c (3 + 2 sqrt 2)^n n^(-3/2) with
// c = sqrt(1 - rho^2) / (4 rho sqrt(pi)) and rho = 3 - 2 sqrt 2.
func LogSchroeder(n int) float64 {
	x := float64(n)
	rho := 3 - 2*math.Sqrt2
	c := math.Sqrt(1-rho*rho) / (4 * rho * math.Sqrt(math.Pi))
	return math.Log(c) - x*math.Log(rho) - 1.5*math.Log(x)
}

// LogFubini is the logarithm of n! / (2 (log 2)^(n+1)).
func LogFubini(n int) float64 {
	lf, _ := math.Lgamma(float64(n + 1))
	return lf - math.Ln2 - float64(n+1)*math.Log(math.Ln2)
}

// LogHardyRamanujan is the logarithm of exp(pi sqrt(2n/3)) / (4 sqrt(3) n).
func LogHardyRamanujan(n int) float64 {
	x := float64(n)
	return math.Pi*math.Sqrt(2*x/3) - math.Log(4*math.Sqrt(3)*x)
}

// LogRootedTrees is the logarithm of Otter's form C beta^n n^(-3/2) for the
// unlabelled rooted trees, with the constants of Otter (1948).
func LogRootedTrees(n int) float64 {
	x := float64(n)
	return math.Log(0.4399240125710253) + x*math.Log(2.9557652856519949) - 1.5*math.Log(x)
}
