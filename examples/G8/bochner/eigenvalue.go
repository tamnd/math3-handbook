// Package bochner computes eigenvalues of the Laplace operator on spheres of revolution, and harmonic 1-forms on a
// torus with any metric (Section 12.8 of G8).
package bochner

import "math"

// Profile is the metric W(s)^2 ds^2 + A(s)^2 dtheta^2 on a sphere of revolution, with the poles at s = 0 and s = L.
type Profile struct {
	A, W func(s float64) float64
	L    float64
}

// Spheroid has the half axes 1, 1, c.
func Spheroid(c float64) Profile {
	return Profile{A: math.Sin, W: func(s float64) float64 { return math.Hypot(math.Cos(s), c*math.Sin(s)) }, L: math.Pi}
}

// Wave is the metric ds^2 + A^2 dtheta^2 with A = (sin s + e sin 3s)/(1 + 3e).
func Wave(e float64) Profile {
	return Profile{A: func(s float64) float64 { return (math.Sin(s) + e*math.Sin(3*s)) / (1 + 3*e) },
		W: func(float64) float64 { return 1 }, L: math.Pi}
}

// Table returns A^2 at the points t = 0, h/2, h, ... of the variable t with dt = (W/A) ds. The table starts and ends
// at the distance eps from the poles in s.
func (p Profile) Table(h, eps float64) []float64 {
	f := func(s float64) float64 { return p.A(s) / p.W(s) }
	k := h / 2
	var a []float64
	for s := eps; ; {
		a = append(a, p.A(s)*p.A(s))
		if s >= p.L-eps && len(a)%2 == 1 {
			return a
		}
		k1 := f(s)
		k2 := f(s + k/2*k1)
		k3 := f(s + k/2*k2)
		s += k / 6 * (k1 + 2*k2 + 2*k3 + f(s+k*k3))
	}
}

// region below

// Below counts the eigenvalues less than lam for the angular frequency m. It
// solves u” = (m^2 - lam A^2) u with u = 1, u' = m at the first pole and
// counts the zeros of u, with the zero that can follow the end of the table.
func Below(a2 []float64, h, m, lam float64) int {
	u, v, zeros := 1.0, m, 0
	for i := 0; i+2 < len(a2); i += 2 {
		q0, q1, q2 := m*m-lam*a2[i], m*m-lam*a2[i+1], m*m-lam*a2[i+2]
		u1, v1 := v, q0*u
		u2, v2 := v+h/2*v1, q1*(u+h/2*u1)
		u3, v3 := v+h/2*v2, q1*(u+h/2*u2)
		u4, v4 := v+h*v3, q2*(u+h*u3)
		old := u
		u += h / 6 * (u1 + 2*u2 + 2*u3 + u4)
		v += h / 6 * (v1 + 2*v2 + 2*v3 + v4)
		if (u < 0) != (old < 0) {
			zeros++
		}
	}
	if (v+m*u)*u < 0 {
		zeros++
	}
	return zeros
}

// endregion

// Eigenvalue returns the j-th eigenvalue, j = 1, 2, ..., for the angular frequency m, by bisection.
func Eigenvalue(a2 []float64, h float64, m, j int) float64 {
	lo, hi := -1.0, 1.0
	for Below(a2, h, float64(m), hi) < j {
		lo, hi = hi, 2*hi+1
	}
	for hi-lo > 1e-12*hi {
		mid := (lo + hi) / 2
		if mid == lo || mid == hi {
			break
		}
		if Below(a2, h, float64(m), mid) < j {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// First returns the least positive eigenvalue and its angular frequency. For m = 0 the first eigenvalue is 0, with the
// constants, so the second one counts. For m > 1 the eigenvalues are greater than for m = 1.
func First(p Profile, h float64) (lam float64, m int) {
	a2 := p.Table(h, 1e-5)
	even, odd := Eigenvalue(a2, h, 0, 2), Eigenvalue(a2, h, 1, 1)
	if even < odd {
		return even, 0
	}
	return odd, 1
}
