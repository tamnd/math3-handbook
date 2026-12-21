package lseries

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T4/ecfp"
)

// tail is the integral of exp(-xt) t^a (log t)^k over [1, infinity). The
// change t = e^u turns it into the integral of exp(-x e^u + (a + 1)u) u^k
// over [0, infinity), which Simpson's rule handles on [0, U] once
// x e^U passes 80.
func tail(x, a float64, k int) float64 {
	U := 1.0
	if r := math.Log(80/x) + 1; r > U {
		U = r
	}
	const steps = 4000
	h := U / steps
	f := func(u float64) float64 {
		v := math.Exp(-x*math.Exp(u) + (a+1)*u)
		for range k {
			v *= u
		}
		return v
	}
	s := f(0) + f(U)
	for i := 1; i < steps; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * f(float64(i)*h)
	}
	return s * h / 3
}

// terms is the number of coefficients that the series need for conductor
// N: past it, exp(-2 pi n/sqrt N) is below exp(-45).
func terms(N int64) int {
	return int(45*math.Sqrt(float64(N))/(2*math.Pi)) + 1
}

// region lvalue
// Leading returns 2 * sum of (a_n/n) G_r(2 pi n/sqrt N) over n >= 1, where
// G_0(x) = exp(-x) and G_r(x) is the integral of exp(-xt) (log t)^(r-1)/t
// over [1, infinity), divided by (r - 1)!. When the root number is
// (-1)^r and L(E, s) vanishes to order at least r at s = 1, this is
// L^(r)(E, 1)/r!. For r = 0 it is L(E, 1), and for r = 1 it is L'(E, 1).
func Leading(c ecfp.Curve, N int64, r int) float64 {
	M := terms(N)
	a := Coefficients(c, M)
	fact := 1.0
	for i := 2; i < r; i++ {
		fact *= float64(i)
	}
	s := 0.0
	for n := 1; n <= M; n++ {
		if a[n] == 0 {
			continue
		}
		x := 2 * math.Pi * float64(n) / math.Sqrt(float64(N))
		g := math.Exp(-x)
		if r > 0 {
			g = tail(x, -1, r-1) / fact
		}
		s += float64(a[n]) / float64(n) * g
	}
	return 2 * s
}

// endregion

// Value returns L(E, s) for real s > 0 from the functional equation with
// conductor N and root number w:
// (sqrt N/2 pi)^s Gamma(s) L(E, s) is the sum over n of a_n times the
// integral of exp(-2 pi n t/sqrt N) (t^(s-1) + w t^(1-s)) over [1, infinity).
func Value(c ecfp.Curve, N int64, w int, s float64) float64 {
	M := terms(N)
	a := Coefficients(c, M)
	A := math.Sqrt(float64(N)) / (2 * math.Pi)
	sum := 0.0
	for n := 1; n <= M; n++ {
		if a[n] == 0 {
			continue
		}
		x := float64(n) / A
		sum += float64(a[n]) * (tail(x, s-1, 0) + float64(w)*tail(x, 1-s, 0))
	}
	return sum / (math.Pow(A, s) * math.Gamma(s))
}

// EulerProduct returns the product over the primes p <= X of the local
// factors 1/(1 - a_p p^(-s) + p^(1-2s)) at good p and 1/(1 - a_p p^(-s))
// at bad p, for real s.
func EulerProduct(c ecfp.Curve, X int64, s float64) float64 {
	lg := 0.0
	for _, p := range ecfp.Primes(X) {
		ap, q := float64(Trace(c, p)), float64(p)
		f := 1 - ap*math.Pow(q, -s)
		if c.Good(p) {
			f += math.Pow(q, 1-2*s)
		}
		lg -= math.Log(f)
	}
	return math.Exp(lg)
}

// region feq
// theta is g(t), the sum of a_n exp(-2 pi n t/sqrt N) over n >= 1.
func theta(a []int64, N int64, t float64) float64 {
	s := 0.0
	for n := len(a) - 1; n >= 1; n-- {
		s += float64(a[n]) * math.Exp(-2*math.Pi*float64(n)*t/math.Sqrt(float64(N)))
	}
	return s
}

// Residual returns |g(1/t) - w t^2 g(t)| / |g(1/t)| at t = 1.2. It is near
// 0 when N is the conductor and w the root number, since the functional
// equation of L(E, s) is the identity g(1/t) = w t^2 g(t).
func Residual(c ecfp.Curve, N int64, w int) float64 {
	const t = 1.2
	a := Coefficients(c, int(float64(terms(N))*t)+1)
	g1, g := theta(a, N, 1/t), theta(a, N, t)
	return math.Abs(g1-float64(w)*t*t*g) / math.Abs(g1)
}

// endregion

// RootNumber returns the w in {1, -1} with the smaller Residual, and that
// residual.
func RootNumber(c ecfp.Curve, N int64) (int, float64) {
	rp, rm := Residual(c, N, 1), Residual(c, N, -1)
	if rp < rm {
		return 1, rp
	}
	return -1, rm
}
