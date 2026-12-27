package squeezing

import (
	"math"
	"math/cmplx"
)

// Planar is the function of the computer exercise: on the unit disc
// H = M(1 - h((w - .1)/.6)) with w = |z|^2 (1 + Cq).
// Outside, K = M - H goes on as f(|z|^2) with the slope pi + Eps.
type Planar struct {
	M, Eps, C float64
}

func (p Planar) w(z complex128) (float64, complex128) {
	r, k := real(z)*real(z)+imag(z)*imag(z), 1+p.C*real(z)
	return r * k, complex(2*k, 0)*z + complex(p.C*r, 0)
}

// K is the extended function, Grad its gradient as a complex number.
func (p Planar) K(z complex128) float64 {
	if r := real(z * cmplx.Conj(z)); r > 1 {
		return Growth(r, p.M, p.Eps)
	}
	w, _ := p.w(z)
	return p.M * Step((w-0.1)/0.6)
}

func (p Planar) Grad(z complex128) complex128 {
	if r := real(z * cmplx.Conj(z)); r > 1 {
		a := math.Pi + p.Eps
		return complex(2*a*Step((r-1)/(2*(p.M/a-1))), 0) * z
	}
	w, dw := p.w(z)
	return complex(p.M*StepSlope((w-0.1)/0.6)/0.6, 0) * dw
}

// Value is Phi at a loop with one coordinate, with 64 samples.
func (p Planar) Value(x Loop) float64 {
	s := x.Action()
	for i := 0; i < samples; i++ {
		s -= p.K(x.At(float64(i) / samples)[0]) / samples
	}
	return s
}

const samples = 64

// Residual holds the coefficients 2 pi k x_k - c_k(grad K(x)), as real numbers.
func (p Planar) Residual(x Loop) []float64 {
	c := x[0]
	bigN := len(c) / 2
	g := make([]complex128, samples)
	for i := range g {
		g[i] = p.Grad(x.At(float64(i) / samples)[0])
	}
	out := make([]float64, 0, 2*len(c))
	for i, v := range c {
		k := float64(i - bigN)
		b := complex(0, 0)
		for l, y := range g {
			b += y * cmplx.Exp(complex(0, 2*math.Pi*k*float64(l)/samples)) / samples
		}
		r := complex(2*math.Pi*k, 0)*v - b
		out = append(out, real(r), imag(r))
	}
	return out
}

// Gradient is the gradient of Phi_N for the norm of the text.
func (p Planar) Gradient(x Loop) []float64 {
	r := p.Residual(x)
	bigN := len(x[0]) / 2
	for i := range r {
		if k := i/2 - bigN; k != 0 {
			r[i] /= 2 * math.Pi * math.Abs(float64(k))
		}
	}
	return r
}

// Shift returns x with t added to its real coefficient number i.
func Shift(x Loop, i int, t float64) Loop {
	c := append([]complex128(nil), x[0]...)
	if i%2 == 0 {
		c[i/2] += complex(t, 0)
	} else {
		c[i/2] += complex(0, t)
	}
	return Loop{c}
}

// Newton looks for a zero of Residual near x. A shift of the time gives
// further zeros, so the direction of this shift is added to the matrix.
func (p Planar) Newton(x Loop, steps int) Loop {
	n := 2 * len(x[0])
	for ; steps > 0; steps-- {
		r := p.Residual(x)
		a := make([][]float64, n)
		for i := range a {
			a[i] = append(make([]float64, n), -r[i])
		}
		v, norm := make([]float64, n), 0.0
		for i, c := range x[0] {
			d := complex(0, -float64(i-len(x[0])/2)) * c
			v[2*i], v[2*i+1] = real(d), imag(d)
			norm += real(d * cmplx.Conj(d))
		}
		const h = 1e-5
		for j := 0; j < n; j++ {
			up, down := p.Residual(Shift(x, j, h)), p.Residual(Shift(x, j, -h))
			for i := range a {
				a[i][j] = (up[i]-down[i])/(2*h) + v[i]*v[j]/norm
			}
		}
		for j, d := range solve(a) {
			x = Shift(x, j, d)
		}
	}
	return x
}

// solve is Gaussian elimination with pivots for a matrix with the right
// side in its last column.
func solve(a [][]float64) []float64 {
	n := len(a)
	for i := range a {
		p := i
		for j := i; j < n; j++ {
			if math.Abs(a[j][i]) > math.Abs(a[p][i]) {
				p = j
			}
		}
		a[i], a[p] = a[p], a[i]
		for j := i + 1; j < n; j++ {
			f := a[j][i] / a[i][i]
			for k := i; k <= n; k++ {
				a[j][k] -= f * a[i][k]
			}
		}
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := a[i][n]
		for k := i + 1; k < n; k++ {
			s -= a[i][k] * x[k]
		}
		x[i] = s / a[i][i]
	}
	return x
}

// RayMaximum returns the s on the grid 0, .001, ..., 2 with the largest value
// of Phi at the circle s exp(-2 pi i t).
func (p Planar) RayMaximum(bigN int) (s, value float64) {
	value = math.Inf(-1)
	for i := 0; i <= 2000; i++ {
		x := NewLoop(1, bigN)
		x[0][bigN+1] = complex(float64(i)/1000, 0)
		if v := p.Value(x); v > value {
			s, value = float64(i)/1000, v
		}
	}
	return s, value
}

// Orbit follows the critical point from C = 0 to p.C in six equal steps.
func (p Planar) Orbit(bigN int) Loop {
	start := Planar{p.M, p.Eps, 0}
	s, _ := start.RayMaximum(bigN)
	x := NewLoop(1, bigN)
	x[0][bigN+1] = complex(s, 0)
	for i := 0; i <= 6; i++ {
		x = Planar{p.M, p.Eps, p.C * float64(i) / 6}.Newton(x, 8)
	}
	return x
}

// Flow moves z along the field -i grad H for the time 1 by the method of
// Runge and Kutta. In the unit disc grad H = -grad K.
func (p Planar) Flow(z complex128, steps int) complex128 {
	f := func(z complex128) complex128 { return complex(0, 1) * p.Grad(z) }
	h := complex(1/float64(steps), 0)
	for i := 0; i < steps; i++ {
		a := f(z)
		b := f(z + h/2*a)
		c := f(z + h/2*b)
		d := f(z + h*c)
		z += h / 6 * (a + 2*b + 2*c + d)
	}
	return z
}
