package explicit

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
)

// Mangoldt returns the list of Λ(0) = 0, Λ(1), ..., Λ(n).
func Mangoldt(n int) []float64 {
	list := make([]float64, 1, n+1)
	arith.Blocks(n, 1<<16, func(b *arith.Block) { list = append(list, b.Lambda...) })
	return list
}

// Psi returns ψ(x) for the list of Mangoldt, and Psi0 takes half of the last term if x is a prime power.
func Psi(x float64, lambda []float64) float64 {
	sum := 0.0
	for n := int(x); n > 0; n-- {
		sum += lambda[n]
	}
	return sum
}

// Psi0 returns the mean of the limits of ψ at x from the left and from the right.
func Psi0(x float64, lambda []float64) float64 {
	sum := Psi(x, lambda)
	if x == math.Floor(x) {
		sum -= lambda[int(x)] / 2
	}
	return sum
}

// Wave returns x^ρ/ρ + x^ρ'/ρ' for the pair ρ = 1/2 + iγ, ρ' = 1/2 - iγ.
func Wave(x, gamma float64) float64 {
	rho := complex(0.5, gamma)
	return 2 * real(cmplx.Exp(rho*complex(math.Log(x), 0))/rho)
}

// PsiFromZeros returns the right side of the explicit formula at x > 1 with the pairs of zeros in the list.
func PsiFromZeros(x float64, gammas []float64) float64 {
	// region psi
	sum := x - math.Log(2*math.Pi) - math.Log(1-1/(x*x))/2
	for _, g := range gammas {
		sum -= Wave(x, g)
	}
	return sum
	// endregion
}

// SmoothPsi returns the mean of ψ(x e^u) over |u| <= m d, where u is a sum of m independent numbers that are
// uniform on [-d, d]. The list must contain the heights of all zeros up to T, and these zeros must have the real
// part 1/2. The bound is for the part of the zeros above T.
func SmoothPsi(x, d float64, m int, T float64, gammas []float64) (value, bound float64) {
	// region smooth
	factor := func(s complex128) complex128 { // the mean of e^{su}
		z := s * complex(d, 0)
		return cmplx.Pow(cmplx.Sinh(z)/z, complex(float64(m), 0))
	}
	value = x*real(factor(1)) - math.Log(2*math.Pi)
	for k := 1.0; k <= 40; k++ { // the trivial zeros
		value += math.Pow(x, -2*k) / (2 * k) * real(factor(complex(-2*k, 0)))
	}
	for _, g := range gammas {
		rho := complex(0.5, g)
		value -= 2 * real(cmplx.Exp(rho*complex(math.Log(x), 0))/rho*factor(rho))
	}
	bound = x * math.Pow(math.Cosh(d)/(d*T), float64(m)) * T * TailBound(T, gammas)
	return value, bound
	// endregion
}

// PsiChi returns the sum of χ(n)Λ(n) for n <= x.
func PsiChi(x float64, c *characters.Character, lambda []float64) complex128 {
	var sum complex128
	for n := 1; n <= int(x); n++ {
		sum += c.At(n) * complex(lambda[n], 0)
	}
	return sum
}

// Kernel returns (1/2πi) times the integral of y^s/s from b - iT to b + iT, by Simpson's rule with n steps.
func Kernel(y, b, T float64, n int) float64 {
	f := func(t float64) float64 { // the real part of y^s/s, and the imaginary part is odd in t
		s := complex(b, t)
		return real(cmplx.Exp(s*complex(math.Log(y), 0)) / s)
	}
	n += n % 2
	h := T / float64(n)
	sum := f(0) + f(T)
	for i := 1; i < n; i++ {
		sum += float64(2+2*(i%2)) * f(float64(i)*h)
	}
	return sum * h / 3 / math.Pi
}

// Bump is the weight (4(u-A)(B-u)/(B-A)²)³ on [A, B] and 0 outside. It is of class C².
type Bump struct{ A, B float64 }

// At returns the weight at u.
func (w Bump) At(u float64) float64 {
	if u <= w.A || u >= w.B {
		return 0
	}
	v := 4 * (u - w.A) * (w.B - u) / ((w.B - w.A) * (w.B - w.A))
	return v * v * v
}

// Mellin returns the Mellin transform of the weight at s, the integral of w(u) u^{s-1}, by Simpson's rule with 2n steps.
func (w Bump) Mellin(s complex128, n int) complex128 {
	h := (w.B - w.A) / float64(2*n)
	var sum complex128
	for i := 1; i < 2*n; i++ {
		u := w.A + float64(i)*h
		sum += complex(float64(2+2*(i%2))*w.At(u), 0) * cmplx.Exp((s-1)*complex(math.Log(u), 0))
	}
	return sum * complex(h/3, 0)
}
