// Package units finds units of number fields and computes regulators, for
// Chapter 7 of T2.
package units

import (
	"math"
	"math/big"
	"math/cmplx"
	"sort"
)

// Roots returns the real roots of the monic polynomial f, largest first, and
// one root from each pair of complex roots. The coefficients of f start with
// the constant term, and the roots of f are different.
func Roots(f []int64) (re []float64, im []complex128) {
	n := len(f) - 1
	z := make([]complex128, n)
	size := 1.0
	for _, c := range f[:n] {
		size = math.Max(size, 1+math.Abs(float64(c)))
	}
	for i := range z {
		z[i] = cmplx.Rect(size/2, 0.4+2*math.Pi*float64(i)/float64(n))
	}
	for range 400 { // the method of Weierstrass
		for i := range z {
			q := complex(1, 0)
			for j := range z {
				if j != i {
					q *= z[i] - z[j]
				}
			}
			z[i] -= eval(f, z[i]) / q
		}
	}
	for _, w := range z {
		if math.Abs(imag(w)) < 1e-9 {
			re = append(re, real(w))
		} else if imag(w) > 0 {
			im = append(im, w)
		}
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(re)))
	return re, im
}

// eval returns the value of the polynomial f at z.
func eval(f []int64, z complex128) complex128 {
	v := complex(0, 0)
	for i := len(f) - 1; i >= 0; i-- {
		v = v*z + complex(float64(f[i]), 0)
	}
	return v
}

// region regulator

// Log returns the logarithmic embedding of the element u(a) of Q(a), where a
// is a root of f. The real embeddings come first.
func Log(f, u []int64) []float64 {
	var v []float64
	re, im := Roots(f)
	for _, x := range re {
		v = append(v, math.Log(cmplx.Abs(eval(u, complex(x, 0)))))
	}
	for _, z := range im {
		v = append(v, 2*math.Log(cmplx.Abs(eval(u, z))))
	}
	return v
}

// Regulator returns the absolute value of the determinant of the logarithms
// of r units, without the last coordinate. Here r is the unit rank.
func Regulator(f []int64, units ...[]int64) float64 {
	r, d := len(units), 1.0
	m := make([][]float64, r)
	for i, u := range units {
		m[i] = Log(f, u)
	}
	for c := range r { // elimination with the largest pivot
		p := c
		for i := c; i < r; i++ {
			if math.Abs(m[i][c]) > math.Abs(m[p][c]) {
				p = i
			}
		}
		m[c], m[p] = m[p], m[c]
		if m[c][c] == 0 {
			return 0
		}
		d *= m[c][c]
		for i := c + 1; i < r; i++ {
			q := m[i][c] / m[c][c]
			for j := c; j < r; j++ {
				m[i][j] -= q * m[c][j]
			}
		}
	}
	return math.Abs(d)
}

// endregion

// An Elem is the element (X + Y*t + Z*t^2)/D of a pure cubic field, where t
// is the cube root of m.
type Elem struct{ X, Y, Z, D int64 }

// Value returns the real number of the element u for the cube root of m.
func (u Elem) Value(m int64) float64 {
	t := math.Cbrt(float64(m))
	return (float64(u.X) + float64(u.Y)*t + float64(u.Z)*t*t) / float64(u.D)
}

// IsUnit reports whether the norm of u is 1. The element u must be an integer
// of the field.
func (u Elem) IsUnit(m int64) bool {
	n := func(c ...int64) *big.Int {
		p := big.NewInt(1)
		for _, x := range c {
			p.Mul(p, big.NewInt(x))
		}
		return p
	}
	s := n(u.X, u.X, u.X)
	s.Add(s, n(m, u.Y, u.Y, u.Y))
	s.Add(s, n(m, m, u.Z, u.Z, u.Z))
	s.Sub(s, n(3, m, u.X, u.Y, u.Z))
	return s.Cmp(n(u.D, u.D, u.D)) == 0
}

// split writes the cube-free number m > 1 as h*k^2 with h and k square-free.
func split(m int64) (h, k int64) {
	h, k = m, 1
	for p := int64(2); p*p <= m; p++ {
		if h%(p*p) == 0 {
			h, k = h/(p*p), k*p
		}
	}
	return h, k
}

// Disc returns the discriminant of the field of the cube root of m.
func Disc(m int64) int64 {
	h, k := split(m)
	if m%9 == 1 || m%9 == 8 {
		return -3 * h * h * k * k
	}
	return -27 * h * h * k * k
}

// Artin returns the lower bound for a unit u > 1 of a cubic field with the
// negative discriminant d, for |d| >= 24.
func Artin(d int64) float64 {
	return math.Cbrt((math.Abs(float64(d)) - 24) / 4)
}

// region cubic

// Fundamental returns the fundamental unit of the field of t, the cube root
// of the cube-free number m > 1. The third basis element is
// (p + q*t + t^2/k)/s.
func Fundamental(m int64) Elem {
	_, k := split(m)
	p, q, s := int64(0), int64(0), int64(1)
	if m%9 == 1 {
		p, q, s = k, k, 3
	} else if m%9 == 8 {
		p, q, s = k, -k, 3
	}
	t, d := math.Cbrt(float64(m)), k*s
	for c := int64(1); ; c++ {
		// The conjugate is X + Y*t*w + Z*t^2*w^2 with a cube root of unity w.
		z := float64(c) / float64(d)
		y0 := z*t - float64(c*q)/float64(s) // near this y the imaginary part is 0
		for y := math.Ceil(y0 - 1.2/t); y <= y0+1.2/t; y++ {
			Y := y + float64(c*q)/float64(s)
			x0 := (Y*t+z*t*t)/2 - float64(c*p)/float64(s)
			for x := math.Ceil(x0 - 1); x <= x0+1; x++ {
				X := x + float64(c*p)/float64(s)
				re, im := X-(Y*t+z*t*t)/2, (Y-z*t)*t*math.Sqrt(3)/2
				u := X + Y*t + z*t*t
				if u <= 1 || (re*re+im*im)*u > 4 { // the exact value is 1
					continue
				}
				e := Elem{int64(x)*d + c*k*p, int64(y)*d + c*k*q, c, d}
				if e.IsUnit(m) {
					return e
				}
			}
		}
	}
}

// endregion

// Pairs returns the solutions of p + q = r in positive numbers p <= q < r up
// to the bound that have no common factor and no prime factors outside s.
func Pairs(s []int64, bound int64) [][3]int64 {
	smooth := []int64{1}
	for _, p := range s {
		for i := 0; i < len(smooth); i++ {
			if smooth[i] <= bound/p {
				smooth = append(smooth, smooth[i]*p)
			}
		}
	}
	in := map[int64]bool{}
	for _, x := range smooth {
		in[x] = true
	}
	var list [][3]int64
	for _, p := range smooth {
		for _, q := range smooth {
			if p <= q && in[p+q] && gcd(p, q) == 1 {
				list = append(list, [3]int64{p, q, p + q})
			}
		}
	}
	sort.Slice(list, func(i, j int) bool { return list[i][2] < list[j][2] })
	return list
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
