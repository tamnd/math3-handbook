// Package parseval computes the examples of N8 Chapter 3: the energy of a
// sampled function against the sum of the squares of its coefficients, the
// Sobolev norm of order s from the coefficients, and the values zeta(2k) from
// the Bernoulli numbers (alg:ltwo-energy, alg:ltwo-sobolev and alg:ltwo-zeta).
//
// The energy of f on the circle is ||f||_2^2 = (1/2 pi) int |f|^2. From M
// samples theta_j = 2 pi j / M it is the mean of |f(theta_j)|^2, and by the
// Parseval identity of the discrete Fourier transform this mean equals the
// sum of |c_n|^2 over n = 0, ..., M-1 for the coefficients c_n of
// fseries.Coefficients.
//
// SobolevNorm returns the square root of sum_{|n| <= N} (1 + n^2)^s |c(n)|^2,
// the truncated norm of H^s.
//
// Bernoulli returns the exact Bernoulli numbers B_0, ..., B_n from the
// recursion sum_{j=0}^{m} binom(m+1, j) B_j = 0 for m >= 1, with B_1 = -1/2,
// and ZetaEven returns zeta(2k) = (-1)^(k+1) 2^(2k-1) pi^(2k) B_{2k} / (2k)!.
package parseval

import (
	"math"
	"math/big"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/N8/fseries"
)

// SampleEnergy returns the mean of |f(theta_j)|^2 over M equally spaced points.
func SampleEnergy(f func(float64) float64, M int) float64 {
	// region energy
	e := 0.0
	for j := 0; j < M; j++ {
		v := f(2 * math.Pi * float64(j) / float64(M))
		e += v * v
	}
	return e / float64(M)
	// endregion
}

// CoefficientEnergy returns the sum of |c_n|^2 over the given coefficients.
func CoefficientEnergy(c []complex128) float64 {
	e := 0.0
	for _, z := range c {
		a := cmplx.Abs(z)
		e += a * a
	}
	return e
}

// DiscreteEnergy returns the sum of |c_n|^2 over all M coefficients of the
// samples, c_{-N}, ..., c_N with M = 2N + 1, which equals SampleEnergy.
func DiscreteEnergy(f func(float64) float64, N int) float64 {
	return CoefficientEnergy(fseries.Coefficients(f, 2*N+1, N))
}

// SobolevNorm returns the H^s norm of the coefficients c(n), |n| <= N.
func SobolevNorm(c func(n int) complex128, s float64, N int) float64 {
	// region sobolev
	sum := 0.0
	for n := -N; n <= N; n++ {
		a := cmplx.Abs(c(n))
		sum += math.Pow(1+float64(n*n), s) * a * a
	}
	return math.Sqrt(sum)
	// endregion
}

// Bernoulli returns B_0, ..., B_n as exact rationals.
func Bernoulli(n int) []*big.Rat {
	// region bernoulli
	B := make([]*big.Rat, n+1)
	B[0] = big.NewRat(1, 1)
	for m := 1; m <= n; m++ {
		// binom(m+1, m) B_m = -sum_{j<m} binom(m+1, j) B_j, and binom(m+1, m) = m+1
		s := new(big.Rat)
		for j := 0; j < m; j++ {
			b := new(big.Rat).SetInt(new(big.Int).Binomial(int64(m+1), int64(j)))
			s.Add(s, b.Mul(b, B[j]))
		}
		B[m] = s.Quo(s.Neg(s), big.NewRat(int64(m+1), 1))
	}
	// endregion
	return B
}

// ZetaEven returns zeta(2k) for k >= 1 from the Bernoulli number B_{2k}.
func ZetaEven(k int) float64 {
	// region zeta
	b, _ := Bernoulli(2 * k)[2*k].Float64()
	fact := 1.0
	for j := 2; j <= 2*k; j++ {
		fact *= float64(j)
	}
	sign := -1.0
	if k%2 == 1 {
		sign = 1
	}
	return sign * math.Pow(2, float64(2*k-1)) * math.Pow(math.Pi, float64(2*k)) * b / fact
	// endregion
}

// SquareCoeff is the coefficient of the square wave: 2/(pi i n) for odd n
// and 0 for even n.
func SquareCoeff(n int) complex128 {
	if n%2 == 0 {
		return 0
	}
	return complex(0, -2/(math.Pi*float64(n)))
}

// PartialSumError returns ||f - S_N f||_2 for the square wave f, the square
// root of the energy of the coefficients with |n| > N.
func PartialSumError(N int) float64 {
	e := 1.0
	for n := -N; n <= N; n++ {
		a := cmplx.Abs(SquareCoeff(n))
		e -= a * a
	}
	return math.Sqrt(e)
}

// FejerError returns ||f - sigma_N f||_2 for the square wave f: the
// coefficients of f - sigma_N f are (|n|/(N+1)) hat f(n) for |n| <= N and
// hat f(n) for |n| > N.
func FejerError(N int) float64 {
	e := PartialSumError(N)
	e *= e
	for n := -N; n <= N; n++ {
		a := cmplx.Abs(SquareCoeff(n)) * math.Abs(float64(n)) / float64(N+1)
		e += a * a
	}
	return math.Sqrt(e)
}

// BaselTail returns pi^2/6 - sum_{n=1}^{N} 1/n^2, summed from the small terms up.
func BaselTail(N int) float64 {
	s := 0.0
	for n := N; n >= 1; n-- {
		s += 1 / (float64(n) * float64(n))
	}
	return math.Pi*math.Pi/6 - s
}
