// Package zeros counts and locates the zeros of a holomorphic function
// inside a closed curve, as in N5 Chapter 7. Count follows the change of
// the argument of f along a polygon (alg:argp-count), which by the argument
// principle is 2 pi times the number of zeros inside. PowerSums computes the
// sums of the p-th powers of the zeros inside a circle by the trapezoid rule
// and Polynomial turns them into the monic polynomial with those zeros by
// Newton's identities (alg:argp-power-sums).
package zeros

import (
	"errors"
	"math"
	"math/cmplx"
)

// Func is a function of one complex variable.
type Func func(z complex128) complex128

// ErrZeroOnPath is returned when f vanishes, or nearly so, on the curve.
var ErrZeroOnPath = errors.New("zeros: f is zero on the curve or too close to it")

// maxDepth bounds the number of times one step may be halved.
const maxDepth = 40

// step returns the change of arg f along the segment from a to b. It halves
// the segment while the angle between f(a) and f(b) exceeds pi/4.
func step(f Func, a, b, fa, fb complex128, depth int) (float64, error) {
	if fa == 0 || fb == 0 {
		return 0, ErrZeroOnPath
	}
	d := cmplx.Phase(fb / fa)
	if math.Abs(d) <= math.Pi/4 {
		return d, nil
	}
	if depth >= maxDepth {
		return 0, ErrZeroOnPath
	}
	m := (a + b) / 2
	fm := f(m)
	d1, err := step(f, a, m, fa, fm, depth+1)
	if err != nil {
		return 0, err
	}
	d2, err := step(f, m, b, fm, fb, depth+1)
	return d1 + d2, err
}

// Count returns the number of zeros, minus the number of poles, of f inside
// the closed polygon with the given vertices, traversed in order. Each edge
// starts with n equal steps; steps on which arg f turns by more than pi/4
// are halved until it does not.
func Count(f Func, vertices []complex128, n int) (int, error) {
	if len(vertices) < 3 || n < 1 {
		return 0, errors.New("zeros: need at least 3 vertices and n >= 1")
	}
	// region count
	total := 0.0
	for i, a := range vertices {
		b := vertices[(i+1)%len(vertices)]
		z0, f0 := a, f(a)
		for k := 1; k <= n; k++ {
			z1 := a + (b-a)*complex(float64(k)/float64(n), 0)
			f1 := f(z1)
			d, err := step(f, z0, z1, f0, f1, 0)
			if err != nil {
				return 0, err
			}
			total += d
			z0, f0 = z1, f1
		}
	}
	return int(math.Round(total / (2 * math.Pi))), nil
	// endregion
}

// PowerSums returns s_0, ..., s_pmax, where s_p is the sum of the p-th
// powers of the zeros of f inside the circle |z - c| = r, each counted with
// its order (poles count with minus their order). It applies the trapezoid
// rule with n points to (1/(2 pi i)) times the integral of z^p f'(z)/f(z).
func PowerSums(f, df Func, c complex128, r float64, n, pmax int) ([]complex128, error) {
	if r <= 0 || n < 1 || pmax < 0 {
		return nil, errors.New("zeros: need r > 0, n >= 1 and pmax >= 0")
	}
	// region sums
	s := make([]complex128, pmax+1)
	for k := 0; k < n; k++ {
		w := cmplx.Rect(r, 2*math.Pi*float64(k)/float64(n))
		z := c + w
		fz := f(z)
		if fz == 0 {
			return nil, ErrZeroOnPath
		}
		q := df(z) / fz * w / complex(float64(n), 0)
		zp := complex(1, 0)
		for p := 0; p <= pmax; p++ {
			s[p] += zp * q
			zp *= z
		}
	}
	// endregion
	return s, nil
}

// Polynomial returns the coefficients a_0, ..., a_m (with a_m = 1) of the
// monic polynomial of degree m whose roots have the power sums s_1, ..., s_m.
// It uses Newton's identities k e_k = sum_{i=1}^{k} (-1)^(i-1) e_{k-i} s_i
// for the elementary symmetric functions e_k of the roots.
func Polynomial(s []complex128, m int) ([]complex128, error) {
	if m < 0 || m >= len(s) {
		return nil, errors.New("zeros: need 0 <= m < len(s)")
	}
	// region newton
	e := make([]complex128, m+1)
	e[0] = 1
	for k := 1; k <= m; k++ {
		var t complex128
		sign := complex(1, 0)
		for i := 1; i <= k; i++ {
			t += sign * e[k-i] * s[i]
			sign = -sign
		}
		e[k] = t / complex(float64(k), 0)
	}
	a := make([]complex128, m+1)
	for k := 0; k <= m; k++ {
		if k%2 == 0 {
			a[m-k] = e[k]
		} else {
			a[m-k] = -e[k]
		}
	}
	// endregion
	return a, nil
}
