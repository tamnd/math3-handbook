package logarithms

import (
	"errors"
	"math"
	"math/cmplx"
)

// Places returns the terms of the height of p/q, with gcd(p, q) = 1 and q > 0:
// the term of the infinite place, and log l^k for each prime power l^k in q.
func Places(p, q int64) (infinite float64, finite map[int64]float64) {
	finite = map[int64]float64{}
	infinite = max(0, math.Log(math.Abs(float64(p))/float64(q)))
	for l := int64(2); q > 1; l++ {
		for q%l == 0 {
			finite[l] += math.Log(float64(l))
			q /= l
		}
	}
	return infinite, finite
}

// Roots isolates the roots of the polynomial with the integer coefficients
// a[0] + a[1]x + ... by the method of Weierstrass. If the returned discs do
// not meet, then each contains exactly one root.
func Roots(a []int64) (z []complex128, radius []float64, err error) {
	d := len(a) - 1
	lead := complex(float64(a[d]), 0)
	z, radius = make([]complex128, d), make([]float64, d)
	size := 0.0
	for _, c := range a {
		size += math.Abs(float64(c))
	}
	for i := range z {
		z[i] = cmplx.Pow(complex(0.4, 0.9), complex(float64(i), 0))
	}
	step := func(i int) complex128 {
		v, w := complex(0, 0), lead
		for k := d; k >= 0; k-- {
			v = v*z[i] + complex(float64(a[k]), 0)
		}
		for j := range z {
			if j != i {
				w *= z[i] - z[j]
			}
		}
		return v / w
	}
	for n := 0; n < 400; n++ {
		for i := range z {
			z[i] -= step(i)
		}
	}
	for i := range z {
		w := cmplx.Abs(lead)
		for j := range z {
			if j != i {
				w *= cmplx.Abs(z[i] - z[j])
			}
		}
		// The second term is a bound for the rounding errors.
		round := 1e-14 * size * math.Pow(max(1, cmplx.Abs(z[i])), float64(d))
		radius[i] = float64(d) * (cmplx.Abs(step(i)) + round/w)
	}
	for i := range z {
		for j := 0; j < i; j++ {
			if !(cmplx.Abs(z[i]-z[j]) > radius[i]+radius[j]) {
				return z, radius, errors.New("logarithms: the discs meet")
			}
		}
	}
	return z, radius, nil
}

// Mahler returns an interval for the Mahler measure of a polynomial with
// distinct roots.
func Mahler(a []int64) (lo, hi float64, err error) {
	z, r, err := Roots(a)
	lead := math.Abs(float64(a[len(a)-1]))
	lo, hi = lead, lead
	for i := range z {
		lo *= max(1, cmplx.Abs(z[i])-r[i])
		hi *= max(1, cmplx.Abs(z[i])+r[i])
	}
	return lo, hi, err
}

// SmallHeight counts the algebraic numbers of degree 1 and of degree 2 with
// height at most t.
func SmallHeight(t float64) (rational, quadratic int) {
	b := int64(math.Exp(2 * t))
	for q := int64(1); q <= b; q++ {
		for p := -b; p <= b; p++ {
			if gcd(max(p, -p), q) == 1 && math.Log(float64(max(p, -p, q))) <= t {
				rational++
			}
		}
	}
	for a := int64(1); a <= b; a++ {
		for m := -2 * b; m <= 2*b; m++ {
			for c := -b; c <= b; c++ {
				disc := m*m - 4*a*c
				s := int64(math.Round(math.Sqrt(math.Max(0, float64(disc)))))
				if gcd(gcd(a, max(m, -m)), max(c, -c)) != 1 || s*s == disc {
					continue
				}
				if _, hi, err := Mahler([]int64{c, m, a}); err == nil && math.Log(hi) <= 2*t {
					quadratic += 2
				}
			}
		}
	}
	return rational, quadratic
}
