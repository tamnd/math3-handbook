// Package monodromy computes the monodromy and the genus of a branched
// covering, the algorithms of G6 Chapter 2. Monodromy follows the n roots y
// of F(x, y) = 0 along a polygonal loop in the x-plane and returns the
// permutation of the roots at the basepoint (alg:brc-monodromy). Genus reads
// the genus of the covering surface from the local monodromies by the
// Riemann-Hurwitz formula (alg:brc-genus).
package monodromy

import (
	"errors"
	"fmt"
	"math"
	"math/cmplx"
)

// Curve gives the coefficients a_0(x), ..., a_n(x) of
// F(x, y) = a_0(x) + a_1(x) y + ... + a_n(x) y^n at the point x.
type Curve func(x complex128) []complex128

// eval returns p(y) and p'(y) for p(y) = a_0 + a_1 y + ... + a_n y^n.
func eval(a []complex128, y complex128) (p, dp complex128) {
	for k := len(a) - 1; k >= 0; k-- {
		dp = dp*y + p
		p = p*y + a[k]
	}
	return p, dp
}

// newton refines y towards a root of a. It reports false if the iteration
// does not settle.
func newton(a []complex128, y complex128) (complex128, bool) {
	for i := 0; i < 50; i++ {
		p, dp := eval(a, y)
		if dp == 0 {
			return y, false
		}
		d := p / dp
		y -= d
		if cmplx.Abs(d) <= 1e-14*(1+cmplx.Abs(y)) {
			return y, true
		}
	}
	return y, false
}

// Roots returns the n roots of a_0 + a_1 y + ... + a_n y^n, with a_n != 0,
// by the Weierstrass (Durand-Kerner) iteration followed by Newton's method.
func Roots(a []complex128) ([]complex128, error) {
	n := len(a) - 1
	if n < 1 || a[n] == 0 {
		return nil, errors.New("monodromy: the leading coefficient is zero")
	}
	m := make([]complex128, n+1)
	for k := range a {
		m[k] = a[k] / a[n]
	}
	z := make([]complex128, n)
	w := complex(0.4, 0.9)
	for k := range z {
		z[k] = cmplx.Pow(w, complex(float64(k), 0))
	}
	for it := 0; it < 1000; it++ {
		move := 0.0
		for k := range z {
			p, _ := eval(m, z[k])
			q := complex(1, 0)
			for j := range z {
				if j != k {
					q *= z[k] - z[j]
				}
			}
			if q == 0 {
				q = 1e-12
			}
			d := p / q
			z[k] -= d
			move = math.Max(move, cmplx.Abs(d))
		}
		if move < 1e-15 {
			break
		}
	}
	for k := range z {
		z[k], _ = newton(m, z[k])
	}
	if minDist(z) < 1e-8 {
		return nil, errors.New("monodromy: repeated root at the basepoint")
	}
	return z, nil
}

// minDist returns the least distance between two of the points z.
func minDist(z []complex128) float64 {
	d := math.Inf(1)
	for i := range z {
		for j := i + 1; j < len(z); j++ {
			d = math.Min(d, cmplx.Abs(z[i]-z[j]))
		}
	}
	return d
}

// region loop

// Monodromy follows the roots of F(x, y) = 0 along the closed polygon
// loop[0], loop[1], ..., loop[0] and returns the permutation sigma with
// sigma[j] = k when the root roots[j] at loop[0] ends at roots[k].
func Monodromy(F Curve, loop []complex128) (sigma []int, roots []complex128, err error) {
	roots, err = Roots(F(loop[0]))
	if err != nil {
		return nil, nil, err
	}
	Y := append([]complex128(nil), roots...)
	for s := range loop {
		p, q := loop[s], loop[(s+1)%len(loop)]
		for t, h := 0.0, 1.0/16; t < 1; {
			h = math.Min(h, 1-t)
			a := F(p + complex(t+h, 0)*(q-p))
			Z, ok := make([]complex128, len(Y)), true
			for j := range Y {
				Z[j], ok = newton(a, Y[j])
				if !ok || cmplx.Abs(Z[j]-Y[j]) >= minDist(Y)/2 {
					ok = false
					break
				}
			}
			if !ok {
				if h /= 2; h < 1e-12 {
					x := p + complex(t, 0)*(q-p)
					return nil, nil, fmt.Errorf("monodromy: the loop meets a branch value near %v", x)
				}
				continue
			}
			Y, t, h = Z, t+h, 2*h
		}
	}
	return match(Y, roots)
}

// endregion

// match returns the permutation that sends j to the index of the root
// nearest to Y[j].
func match(Y, roots []complex128) ([]int, []complex128, error) {
	sigma := make([]int, len(Y))
	seen := make([]bool, len(Y))
	for j, y := range Y {
		best := 0
		for k := range roots {
			if cmplx.Abs(y-roots[k]) < cmplx.Abs(y-roots[best]) {
				best = k
			}
		}
		if seen[best] {
			return nil, nil, errors.New("monodromy: two roots end at the same point")
		}
		seen[best], sigma[j] = true, best
	}
	return sigma, roots, nil
}

// Loop returns the closed polygon at x0 that runs to the point
// c = b + r e^{i theta}, once round the circle |x - b| = r counterclockwise
// as a k-gon from c, and back from c to x0.
func Loop(x0, b complex128, r, theta float64, k int) []complex128 {
	loop := []complex128{x0}
	for i := 0; i <= k; i++ {
		loop = append(loop, b+cmplx.Rect(r, theta+2*math.Pi*float64(i)/float64(k)))
	}
	return loop
}
