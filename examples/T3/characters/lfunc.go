package characters

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

// Hurwitz returns the finite sum of prop:anch-continuation for ζ(s, a) - 1/(s - 1) with the parameters N >= 0 and
// K >= 0, and the bound for its error. It needs 0 < a <= 1, N + a > 0 and Re s > -2K - 1. The point s = 1 is allowed.
func Hurwitz(s complex128, a float64, N, K int) (value complex128, bound float64) {
	// region hurwitz
	for n := 0; n < N; n++ {
		value += zeta.Power(float64(n)+a, s)
	}
	x := float64(N) + a
	p := zeta.Power(x, s)
	value += pole(s, x) + p/2
	c := p * s / complex(2*x, 0)
	for k := 1; k <= K; k++ {
		value += complex(zeta.Bernoulli(2*k), 0) * c
		b := s + complex(float64(2*k-1), 0)
		c *= b * (b + 1) / complex(x*x*float64((2*k+1)*(2*k+2)), 0)
	}
	m := float64(2*K + 1)
	bound = math.Abs(zeta.Bernoulli(2*K+2)) * cmplx.Abs(c) * cmplx.Abs(s+complex(m, 0)) / (real(s) + m)
	return value, bound
	// endregion
}

// pole returns (x^{1-s} - 1)/(s - 1), and -log x at s = 1.
func pole(s complex128, x float64) complex128 {
	w := (1 - s) * complex(math.Log(x), 0)
	if cmplx.Abs(w) > 0.1 || s != 1 && cmplx.Abs(s-1) > 0.1 {
		return (cmplx.Exp(w) - 1) / (s - 1)
	}
	var sum, term complex128 = 0, 1
	for k := 1; k <= 14; k++ { // (e^w - 1)/w
		sum += term
		term *= w / complex(float64(k+1), 0)
	}
	return -complex(math.Log(x), 0) * sum
}

// HurwitzZeta returns ζ(s, a) for 0 < a <= 1, s != 1 and Re s > -30.
func HurwitzZeta(s complex128, a float64) complex128 {
	v, _ := Hurwitz(s, a, int(cmplx.Abs(s)/2)+12, 20)
	return v + 1/(s-1)
}

// LValue returns L(s, χ) for a character that is not principal and for Re s > -2K - 1, with the parameters N and K, and
// a bound for the error. The poles of the Hurwitz zeta functions cancel, so s = 1 is allowed.
func LValue(s complex128, c *Character, N, K int) (value complex128, bound float64) {
	// region lvalue
	q := c.Modulus
	for a := 1; a <= q; a++ {
		if c.Phase(a) >= 0 {
			v, b := Hurwitz(s, float64(a)/float64(q), N, K)
			value += c.At(a) * v
			bound += b
		}
	}
	p := zeta.Power(float64(q), s)
	return p * value, cmplx.Abs(p) * bound
	// endregion
}

// L returns L(s, χ) for a character that is not principal and Re s > -30.
func L(s complex128, c *Character) complex128 {
	v, _ := LValue(s, c, int(cmplx.Abs(s)/2)+12, 20)
	return v
}

// DirichletSum returns the sum of χ(n)n^{-s} for n <= x.
func DirichletSum(s complex128, c *Character, x int) complex128 {
	var sum complex128
	for n := 1; n <= x; n++ {
		if v := c.At(n); v != 0 {
			sum += v * zeta.Power(float64(n), s)
		}
	}
	return sum
}

// RootNumber returns W(χ) = g(χ)/(i^a √q) for a primitive character, where a is its parity.
func RootNumber(c *Character) complex128 {
	w := GaussSum(c, 1) / complex(math.Sqrt(float64(c.Modulus)), 0)
	if c.Parity() == 1 {
		w /= 1i
	}
	return w
}

// logFactor returns the logarithm of (q/π)^{(s+a)/2} Γ((s+a)/2).
func logFactor(s complex128, c *Character) complex128 {
	z := (s + complex(float64(c.Parity()), 0)) / 2
	return z*complex(math.Log(float64(c.Modulus)/math.Pi), 0) + zeta.LogGamma(z)
}

// Xi returns ξ(s, χ) = (q/π)^{(s+a)/2} Γ((s+a)/2) L(s, χ) for a primitive character modulo q > 1. For Re s < 1/2 it uses
// the functional equation.
func Xi(s complex128, c *Character) complex128 {
	if real(s) < 0.5 {
		return RootNumber(c) * XiDirect(1-s, c.Conj())
	}
	return XiDirect(s, c)
}

// XiDirect returns ξ(s, χ) from the definition, without the functional equation. The number (s+a)/2 must not lie
// in (-∞, 0].
func XiDirect(s complex128, c *Character) complex128 {
	return cmplx.Exp(logFactor(s, c)) * L(s, c)
}

// HardyZ returns the function t ↦ Z(t, χ) for a primitive character χ. It is real, and |Z(t, χ)| = |L(1/2 + it, χ)|.
func HardyZ(c *Character) func(t float64) float64 {
	// region hardy
	w := cmplx.Sqrt(RootNumber(c))
	return func(t float64) float64 {
		s := complex(0.5, t)
		f := cmplx.Exp(complex(0, imag(logFactor(s, c)))) // the factor of ξ(s, χ), without its absolute value
		return real(f * L(s, c) / w)
	}
	// endregion
}

// Zeros returns the numbers t in [a, b] at which Z(t, χ) changes its sign on a grid with steps of length h. Two zeros
// in one step are missed.
func Zeros(c *Character, a, b, h float64) []float64 {
	z := HardyZ(c)
	var zeros []float64
	t, v := a, z(a)
	for i := 1; t < b; i++ {
		u := min(a+float64(i)*h, b)
		w := z(u)
		if (v < 0) != (w < 0) {
			zeros = append(zeros, zeta.SignChange(z, t, u))
		}
		t, v = u, w
	}
	return zeros
}

// Winding returns the number of times that f goes around 0 when its argument runs once around the rectangle with the
// corners lo and hi, counterclockwise, with n steps on each side. It also returns the largest change of the angle of f
// in one step. The result is a count of zeros only if no change of the angle in a step is as large as π.
func Winding(f func(complex128) complex128, lo, hi complex128, n int) (turns, step float64) {
	corner := []complex128{lo, complex(real(hi), imag(lo)), hi, complex(real(lo), imag(hi)), lo}
	v := f(lo)
	for i := 0; i < 4; i++ {
		for j := 1; j <= n; j++ {
			u := f(corner[i] + (corner[i+1]-corner[i])*complex(float64(j)/float64(n), 0))
			d := cmplx.Phase(u / v)
			turns += d / (2 * math.Pi)
			step = max(step, math.Abs(d))
			v = u
		}
	}
	return turns, step
}
