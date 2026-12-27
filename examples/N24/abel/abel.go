// Package abel solves Abel's equation and finds functions in the plane from
// their integrals over lines. It has the methods of volume N24, Chapter 4:
// product rules for the kernel (t - s)^(-a), the time of descent on a slide,
// and the formulas of Radon and Cormack.
package abel

import "math"

// weight returns the integral of (t - s)^(-a) over a <= s <= b for b <= t,
// where a and b are lo and hi.
func weight(t, lo, hi, a float64) float64 {
	return (math.Pow(t-lo, 1-a) - math.Pow(t-hi, 1-a)) / (1 - a)
}

// Forward returns the integrals of u(s)(t - s)^(-a) over 0 < s < t for
// t = iT/n, i = 0, ..., n. On each step u is replaced by its value in the
// middle of the step.
func Forward(u func(float64) float64, a, T float64, n int) []float64 {
	h := T / float64(n)
	f := make([]float64, n+1)
	for i := range f {
		for j := 0; j < i; j++ {
			f[i] += u((float64(j)+0.5)*h) * weight(float64(i)*h, float64(j)*h, float64(j+1)*h, a)
		}
	}
	return f
}

// Invert solves the equation with the kernel k(t, s)(t - s)^(-a), where
// f[i-1] is the right side at t = ih for i = 1, ..., n. The entry u[j] of the
// result is the approximation of u at the middle (j + 1/2)h of the step j.
func Invert(k func(t, s float64) float64, a float64, f []float64, h float64) []float64 {
	// region invert
	u := make([]float64, len(f))
	for i := range u {
		t := float64(i+1) * h
		rest := f[i]
		for j := 0; j <= i; j++ {
			lo, hi := float64(j)*h, float64(j+1)*h
			w := k(t, (lo+hi)/2) * weight(t, lo, hi, a)
			if j < i {
				rest -= w * u[j]
			} else {
				u[i] = rest / w
			}
		}
	}
	return u
	// endregion
}

// One is the kernel factor of Abel's own equation.
func One(t, s float64) float64 { return 1 }

// DescentTime returns the time from rest at the height h to the height 0 on a
// curve whose length up to the height y has the derivative ds(y). The
// substitution y = h sin^2(x) removes the root, and the rule takes the middle
// points of n steps.
func DescentTime(ds func(y float64) float64, h, g float64, n int) float64 {
	// region descent
	sum := 0.0
	d := math.Pi / 2 / float64(n)
	for i := 0; i < n; i++ {
		psi := (float64(i) + 0.5) * d
		sum += ds(h*math.Sin(psi)*math.Sin(psi)) * math.Sin(psi) * d
	}
	return math.Sqrt(2*h/g) * sum
	// endregion
}

// Line returns the integral of f over the line x cos(phi) + y sin(phi) = p,
// where f is 0 for |(x, y)| > R. It uses the middle points of n steps.
func Line(f func(x, y float64) float64, phi, p, R float64, n int) float64 {
	if math.Abs(p) >= R {
		return 0
	}
	c, s := math.Cos(phi), math.Sin(phi)
	half := math.Sqrt(R*R - p*p)
	d := 2 * half / float64(n)
	sum := 0.0
	for i := 0; i < n; i++ {
		t := -half + (float64(i)+0.5)*d
		sum += f(p*c-t*s, p*s+t*c)
	}
	return sum * d
}

// Tangents returns the mean of the integrals of f over the lines at the
// distance q from the point (x, y), with m directions.
func Tangents(f func(x, y float64) float64, x, y, q, R float64, m, n int) float64 {
	sum := 0.0
	for i := 0; i < m; i++ {
		phi := 2 * math.Pi * float64(i) / float64(m)
		sum += Line(f, phi, x*math.Cos(phi)+y*math.Sin(phi)+q, R, n)
	}
	return sum / float64(m)
}

// Radon returns f(x, y) from the means mean[j] at the distances jd, by
// Radon's formula. The last entry must be 0.
func Radon(mean []float64, d float64) float64 {
	// region radon
	sum := 0.0
	for j := 0; j+1 < len(mean); j++ {
		q := (float64(j) + 0.5) * d
		sum -= (mean[j+1] - mean[j]) / q
	}
	return sum / math.Pi
	// endregion
}

// Rings finds a radial function from its line integrals F[i] at the distances
// iR/n, i = 0, ..., n-1. The entry j of the result is the value on the ring
// between the radii jR/n and (j+1)R/n, and the function is 0 for r > R.
func Rings(F []float64, R float64) []float64 {
	// region rings
	n := len(F)
	h := R / float64(n)
	chord := func(i, j int) float64 { // the part of the line i inside the radius jh
		return 2 * h * math.Sqrt(float64(j*j-i*i))
	}
	f := make([]float64, n)
	for i := n - 1; i >= 0; i-- { // from the outer ring to the center
		rest := F[i]
		for j := i + 1; j < n; j++ {
			rest -= f[j] * (chord(i, j+1) - chord(i, j))
		}
		f[i] = rest / chord(i, i+1)
	}
	return f
	// endregion
}

// Noise is a generator of pseudo-random numbers with a fixed rule, so that a
// run can be repeated in another language.
type Noise struct{ State int64 }

// Next returns the next number, between -1 and 1.
func (r *Noise) Next() float64 {
	r.State = r.State * 48271 % 2147483647
	return 2*float64(r.State)/2147483647 - 1
}

// Chebyshev returns T_l(x) for |x| <= 1.
func Chebyshev(l int, x float64) float64 {
	return math.Cos(float64(l) * math.Acos(math.Max(-1, math.Min(1, x))))
}

// Cormack returns 2 times the integral of fl(r) T_l(p/r) r (r^2 - p^2)^(-1/2)
// over p < r < R. The variable is t with r^2 = p^2 + t^2.
func Cormack(fl func(r float64) float64, l int, p, R float64, n int) float64 {
	d := math.Sqrt(R*R-p*p) / float64(n)
	sum := 0.0
	for i := 0; i < n; i++ {
		t := (float64(i) + 0.5) * d
		r := math.Hypot(p, t)
		sum += fl(r) * Chebyshev(l, p/r)
	}
	return 2 * sum * d
}

// Coefficient returns the mean of g(x) cos(lx) over 0 < x < 2 pi, with m
// points. For an even function g this is the Fourier coefficient of the
// order l.
func Coefficient(g func(float64) float64, l, m int) float64 {
	sum := 0.0
	for i := 0; i < m; i++ {
		x := 2 * math.Pi * (float64(i) + 0.5) / float64(m)
		sum += g(x) * math.Cos(float64(l)*x)
	}
	return sum / float64(m)
}
