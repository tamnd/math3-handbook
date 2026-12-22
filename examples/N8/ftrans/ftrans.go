// Package ftrans computes the examples of N8 Chapter 5: the Fourier transform
// on the line by the trapezoid rule on a truncated interval, the inversion
// integral over [-R, R], and the table of transforms checked at ten points
// (alg:ftr-quadrature, alg:ftr-inverse and alg:ftr-table).
//
// The transform is hat f(xi) = int f(x) e^{-2 pi i x xi} dx. Transform
// replaces the line by [-A, A] and the integral by the trapezoid sum with M
// steps of length h = 2A/M. For e^{-|x|} the sum over all of Z is
// h (1 - q^2) / (1 - 2 q cos(2 pi h xi) + q^2) with q = e^{-h}, the Poisson
// kernel of Chapter 1, and its value at 0 is h coth(h/2) = 2 + h^2/6 + O(h^4).
//
// Inverse returns int_{-R}^{R} g(xi) e^{2 pi i x xi} d xi by the same rule. For
// g = 2/(1 + 4 pi^2 xi^2) its value at x = 0 is (2/pi) arctan(2 pi R).
//
// PeriodCoefficient returns L c_n for the series of period L of e^{-|x|} on
// [-L/2, L/2], which equals (1 - (-1)^n e^{-L/2}) 2/(1 + 4 pi^2 (n/L)^2).
//
// DiscTransform returns the transform J_1(2 pi rho)/rho of the indicator of the
// unit disc at |xi| = rho, with J_1 from its power series, and DiscChord
// returns the same value as 2 int_{-1}^{1} sqrt(1 - x^2) cos(2 pi rho x) dx.
package ftrans

import (
	"math"
	"math/cmplx"
)

// Transform returns the trapezoid approximation of hat f(xi) on [-A, A] with M steps.
func Transform(f func(float64) float64, xi, A float64, M int) complex128 {
	// region quadrature
	h := 2 * A / float64(M)
	var s complex128
	for j := 0; j <= M; j++ {
		x := -A + float64(j)*h
		w := h
		if j == 0 || j == M {
			w = h / 2
		}
		s += complex(w*f(x), 0) * cmplx.Exp(complex(0, -2*math.Pi*x*xi))
	}
	return s
	// endregion
}

// Inverse returns the trapezoid approximation of int_{-R}^{R} g(xi) e^{2 pi i x xi} d xi with M steps.
func Inverse(g func(float64) float64, x, R float64, M int) complex128 {
	// region inverse
	h := 2 * R / float64(M)
	var s complex128
	for j := 0; j <= M; j++ {
		xi := -R + float64(j)*h
		w := h
		if j == 0 || j == M {
			w = h / 2
		}
		s += complex(w*g(xi), 0) * cmplx.Exp(complex(0, 2*math.Pi*x*xi))
	}
	return s
	// endregion
}

// Box is the indicator of [-1/2, 1/2], with the value 1/2 at the ends.
func Box(x float64) float64 {
	switch d := math.Abs(x) - 0.5; {
	case math.Abs(d) < 1e-9:
		return 0.5
	case d < 0:
		return 1
	}
	return 0
}

// Sinc is sin(pi xi)/(pi xi), with the value 1 at 0.
func Sinc(xi float64) float64 {
	if xi == 0 {
		return 1
	}
	return math.Sin(math.Pi*xi) / (math.Pi * xi)
}

// Exp is e^{-|x|}, and ExpHat its transform 2/(1 + 4 pi^2 xi^2).
func Exp(x float64) float64     { return math.Exp(-math.Abs(x)) }
func ExpHat(xi float64) float64 { return 2 / (1 + 4*math.Pi*math.Pi*xi*xi) }

// Gauss is e^{-pi x^2}, its own transform.
func Gauss(x float64) float64 { return math.Exp(-math.Pi * x * x) }

// Cauchy is the density 1/(pi (1 + x^2)), and CauchyHat its transform e^{-2 pi |xi|}.
func Cauchy(x float64) float64     { return 1 / (math.Pi * (1 + x*x)) }
func CauchyHat(xi float64) float64 { return math.Exp(-2 * math.Pi * math.Abs(xi)) }

// Triangle is max(1 - |x|, 0), and TriangleHat its transform (sin(pi xi)/(pi xi))^2.
func Triangle(x float64) float64 { return math.Max(1-math.Abs(x), 0) }
func TriangleHat(xi float64) float64 {
	s := Sinc(xi)
	return s * s
}

// Pair is a row of the table: a function, its transform, and the interval
// [-A, A] and number of steps M of the quadrature.
type Pair struct {
	Name string
	F    func(float64) float64
	Hat  func(float64) float64
	A    float64
	M    int
}

// Pairs is the table of Section 5.7.
var Pairs = []Pair{
	{"box", Box, Sinc, 1, 2000},
	{"exp", Exp, ExpHat, 40, 80000},
	{"gauss", Gauss, Gauss, 40, 80000},
	{"cauchy", Cauchy, CauchyHat, 10000, 2000000},
	{"triangle", Triangle, TriangleHat, 1, 2000},
}

// Table returns, for each pair, the largest error |T(xi) - hat f(xi)| of the
// quadrature at the ten points xi = 0, 0.25, ..., 2.25.
func Table() []float64 {
	// region table
	errs := make([]float64, len(Pairs))
	for i, p := range Pairs {
		for k := 0; k < 10; k++ {
			xi := 0.25 * float64(k)
			e := cmplx.Abs(Transform(p.F, xi, p.A, p.M) - complex(p.Hat(xi), 0))
			errs[i] = math.Max(errs[i], e)
		}
	}
	return errs
	// endregion
}

// ExpTrapezoidExact is the trapezoid sum of e^{-|x|} e^{-2 pi i x xi} with step h over all of Z.
func ExpTrapezoidExact(xi, h float64) float64 {
	q := math.Exp(-h)
	return h * (1 - q*q) / (1 - 2*q*math.Cos(2*math.Pi*h*xi) + q*q)
}

// PeriodCoefficient returns L c_n for the series of period L of e^{-|x|}, by
// the trapezoid rule with M steps on [-L/2, L/2].
func PeriodCoefficient(L float64, n, M int) float64 {
	xi := float64(n) / L
	return real(Transform(Exp, xi, L/2, M))
}

// PeriodCoefficientExact is (1 - (-1)^n e^{-L/2}) 2/(1 + 4 pi^2 (n/L)^2).
func PeriodCoefficientExact(L float64, n int) float64 {
	s := 1.0
	if n%2 != 0 {
		s = -1
	}
	return (1 - s*math.Exp(-L/2)) * ExpHat(float64(n)/L)
}

// J1 returns the Bessel function J_1(z) from its power series
// sum_k (-1)^k (z/2)^{2k+1} / (k! (k+1)!).
func J1(z float64) float64 {
	t := z / 2
	s := 0.0
	for k := 0; k < 80; k++ {
		s += t
		t *= -(z / 2) * (z / 2) / float64((k+1)*(k+2))
	}
	return s
}

// J1Integral returns J_1(z) = (1/pi) int_0^pi cos(theta - z sin theta) d theta by the trapezoid rule.
func J1Integral(z float64, M int) float64 {
	h := math.Pi / float64(M)
	s := 0.0
	for j := 0; j <= M; j++ {
		th := float64(j) * h
		w := h
		if j == 0 || j == M {
			w = h / 2
		}
		s += w * math.Cos(th-z*math.Sin(th))
	}
	return s / math.Pi
}

// DiscTransform returns J_1(2 pi rho)/rho, with the value pi at rho = 0.
func DiscTransform(rho float64) float64 {
	if rho == 0 {
		return math.Pi
	}
	return J1(2*math.Pi*rho) / rho
}

// DiscChord returns 2 int_{-1}^{1} sqrt(1 - x^2) cos(2 pi rho x) dx, with x = sin t and M steps.
func DiscChord(rho float64, M int) float64 {
	h := math.Pi / float64(M)
	s := 0.0
	for j := 0; j <= M; j++ {
		t := -math.Pi/2 + float64(j)*h
		w := h
		if j == 0 || j == M {
			w = h / 2
		}
		c := math.Cos(t)
		s += w * c * c * math.Cos(2*math.Pi*rho*math.Sin(t))
	}
	return 2 * s
}

// FirstZero returns the first zero of J_1 after 0 by bisection on [3, 4.5].
func FirstZero() float64 {
	a, b := 3.0, 4.5
	for i := 0; i < 100; i++ {
		m := (a + b) / 2
		if J1(a)*J1(m) <= 0 {
			b = m
		} else {
			a = m
		}
	}
	return (a + b) / 2
}

// ExpTransformRn returns the transform of e^{-|x|} on R^n at |xi| = rho,
// 2^n pi^{(n-1)/2} Gamma((n+1)/2) (1 + 4 pi^2 rho^2)^{-(n+1)/2}.
func ExpTransformRn(n int, rho float64) float64 {
	c := math.Pow(2, float64(n)) * math.Pow(math.Pi, float64(n-1)/2) * math.Gamma(float64(n+1)/2)
	return c * math.Pow(1+4*math.Pi*math.Pi*rho*rho, -float64(n+1)/2)
}
