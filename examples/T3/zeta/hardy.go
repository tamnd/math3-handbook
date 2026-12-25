package zeta

import (
	"math"
	"math/cmplx"
)

// Theta returns ϑ(t), the argument of π^{-it/2} Γ(1/4 + it/2) that is continuous in t and 0 at t = 0.
func Theta(t float64) float64 {
	return imag(LogGamma(complex(0.25, t/2))) - t/2*math.Log(math.Pi)
}

// HardyZ returns Z(t) = e^{iϑ(t)} ζ(1/2 + it), which is real.
func HardyZ(t float64) float64 {
	z := Zeta(complex(0.5, t))
	sin, cos := math.Sincos(Theta(t))
	return cos*real(z) - sin*imag(z)
}

// SignZ returns the sign of Z(t) for t > 0 if the bounds for the errors prove it, and 0 if they do not. The value of ζ
// comes from EulerMaclaurin with N and K. The angle comes from the main term of Stirling's formula at z = 1/4 + it/2,
// and its error is at most 1/(6|z|).
func SignZ(t float64, N, K int) int {
	// region sign
	v, bound := EulerMaclaurin(complex(0.5, t), N, K)
	z := complex(0.25, t/2)
	sin, cos := math.Sincos(imag(StirlingMain(z)) - t/2*math.Log(math.Pi))
	x := cos*real(v) - sin*imag(v)
	bound += cmplx.Abs(v) / (6 * cmplx.Abs(z))
	switch {
	case x > bound:
		return 1
	case x < -bound:
		return -1
	}
	return 0
	// endregion
}

// SignChange looks for a zero of f between a and b, where f(a) and f(b) have opposite signs, by bisection.
func SignChange(f func(float64) float64, a, b float64) float64 {
	// region bisect
	fa := f(a)
	for b-a > 1e-13*b {
		m := (a + b) / 2
		if m == a || m == b {
			break
		}
		if fm := f(m); (fm < 0) == (fa < 0) {
			a = m
		} else {
			b = m
		}
	}
	return (a + b) / 2
	// endregion
}

// Zeros returns the numbers t in [a, b] at which Z changes its sign on a grid with steps of length h. Two zeros in one
// step are missed. The step 0.05 finds all 649 zeros with 0 < t < 1000.
func Zeros(a, b, h float64) []float64 {
	// region zeros
	var zeros []float64
	n := int(math.Ceil((b - a) / h))
	t, z := a, HardyZ(a)
	for i := 1; i <= n; i++ {
		u := math.Min(a+float64(i)*h, b)
		w := HardyZ(u)
		if (z < 0) != (w < 0) {
			zeros = append(zeros, SignChange(HardyZ, t, u))
		}
		t, z = u, w
	}
	return zeros
	// endregion
}

// RiemannSiegel returns the main sum of the formula of Riemann and Siegel for Z(t), t > 0, and the sum with the first
// correction. The errors have the sizes t^{-1/4} and t^{-3/4}.
func RiemannSiegel(t float64) (main, corrected float64) {
	// region siegel
	a := math.Sqrt(t / (2 * math.Pi))
	m := math.Floor(a)
	th := Theta(t)
	for n := 1.0; n <= m; n++ {
		main += 2 / math.Sqrt(n) * math.Cos(th-t*math.Log(n))
	}
	p := a - m
	c := math.Cos(2*math.Pi*(p*p-p-1.0/16)) / math.Cos(2*math.Pi*p) / math.Sqrt(a)
	if int(m)%2 == 0 {
		c = -c
	}
	return main, main + c
	// endregion
}

// XiProduct returns ξ(1/2 + it) from the product of thm:anzf-product, with the pairs of zeros 1/2 ± iγ for the γ in
// the list. The numbers γ must be the ordinates of all zeros up to some height, and these zeros must lie on the line.
func XiProduct(t float64, gammas []float64) float64 {
	p := 0.5
	for _, g := range gammas {
		p *= (g*g - t*t) / (g*g + 0.25)
	}
	return p
}
