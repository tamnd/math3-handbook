package torus

import (
	"math"
	"math/cmplx"
)

// laurent returns the coefficients c2, ..., c(n-1) of
// wp(z) = z^-2 + sum c_k z^(2k-2), with c2 = g2/20, c3 = g3/28 and
// (2k+1)(k-3) c_k = 3 sum_{m=2}^{k-2} c_m c_{k-m} for k >= 4.
func laurent(g2, g3 complex128, n int) []complex128 {
	c := make([]complex128, n)
	c[2], c[3] = g2/20, g3/28
	for k := 4; k < n; k++ {
		var s complex128
		for m := 2; m <= k-2; m++ {
			s += c[m] * c[k-m]
		}
		c[k] = 3 * s / complex(float64((2*k+1)*(k-3)), 0)
	}
	return c
}

// region wp
// Wp returns wp(z) and wp'(z) for the lattice Z w1 + Z w2 with invariants
// g2 and g3, for z not in the lattice. It moves z into the parallelogram
// centred at 0 and scales the lattice so that its shortest period has
// length 1. It halves z k times until |z| <= 1/3, sums the Laurent series
// and doubles k times by X -> m^2/4 - 2X, Y -> -Y - m(X' - X), with the
// slope m = (12X^2 - g2)/(2Y) of the tangent.
func Wp(z, w1, w2, g2, g3 complex128) (p, dp complex128) {
	w1, w2 = reduce(w1, w2)
	// z = s w1 + t w2 with real s, t; subtract the nearest lattice point.
	det := imag(cmplx.Conj(w1) * w2)
	s := imag(z*cmplx.Conj(w2)) / -det
	t := imag(cmplx.Conj(w1)*z) / det
	z -= complex(math.Round(s), 0)*w1 + complex(math.Round(t), 0)*w2
	// wp(z; L) = r^-2 wp(z/r; L/r), g2(L/r) = r^4 g2, g3(L/r) = r^6 g3.
	r := complex(cmplx.Abs(w1), 0) // the shortest period of a reduced basis
	z /= r
	g2, g3 = g2*r*r*r*r, g3*r*r*r*r*r*r
	k := 0
	for cmplx.Abs(z) > 1.0/3 {
		z /= 2
		k++
	}
	c := laurent(g2, g3, 40) // the terms fall like 9^-k
	z2 := z * z
	p, dp = 1/z2, -2/(z2*z)
	zk := complex(1, 0) // z^(2j-4)
	for j := 2; j < len(c); j++ {
		p += c[j] * zk * z2
		dp += complex(float64(2*j-2), 0) * c[j] * zk * z
		zk *= z2
	}
	for range k {
		m := (12*p*p - g2) / (2 * dp)
		p2 := m*m/4 - 2*p
		dp = -dp - m*(p2-p)
		p = p2
	}
	return p / (r * r), dp / (r * r * r)
}

// endregion

// Point returns the point (x, y) of c at z, for z not in the lattice of c,
// together with the periods it used.
func (c Curve) Point(z complex128) (x, y complex128, err error) {
	w1, w2, err := c.Periods()
	if err != nil {
		return 0, 0, err
	}
	g2, g3, _ := c.Invariants()
	p, dp := Wp(z, w1, w2, complex(g2, 0), complex(g3, 0))
	x, y = c.FromLattice(p, dp)
	return x, y, nil
}

// region log
// Log returns a z with (wp(z), wp'(z)) = (X, Y) for the real point (x, y)
// of c, where (X, Y) = c.ToLattice(x, y). On the branch X >= e1 it bisects
// on (0, w1/2], where wp falls from infinity to e1, and takes w1 - z when
// Y > 0. On the oval e3 <= X <= e2 (only when disc > 0) it bisects on
// w2/2 + [0, w1/2], where wp rises from e3 to e2, and takes w2/2 + w1 - t
// when Y < 0.
func (c Curve) Log(x, y float64) (complex128, error) {
	w1, w2, err := c.Periods()
	if err != nil {
		return 0, err
	}
	g2, g3, _ := c.Invariants()
	X, Y := c.ToLattice(x, y)
	if math.Abs(Y*Y-(4*X*X*X-g2*X-g3)) > 1e-9*(1+Y*Y) {
		return 0, ErrNotOnCurve
	}
	G2, G3 := complex(g2, 0), complex(g3, 0)
	wpAt := func(z complex128) float64 {
		p, _ := Wp(z, w1, w2, G2, G3)
		return real(p)
	}
	h := real(w1) / 2
	e1 := wpAt(complex(h, 0))
	var base complex128 // the bisection runs over base + [lo, hi]
	falling := X >= e1
	if !falling {
		base = complex(0, imag(w2)/2) // only reached when disc > 0
	}
	lo, hi := 0.0, h
	for range 200 {
		mid := (lo + hi) / 2
		if mid == lo || mid == hi {
			break
		}
		v := wpAt(base + complex(mid, 0))
		if (v > X) == falling {
			lo = mid
		} else {
			hi = mid
		}
	}
	t := (lo + hi) / 2
	switch {
	case falling && Y > 0:
		return complex(real(w1)-t, 0), nil
	case falling:
		return complex(t, 0), nil
	case Y < 0:
		return base + complex(real(w1)-t, 0), nil
	}
	return base + complex(t, 0), nil
}

// endregion
