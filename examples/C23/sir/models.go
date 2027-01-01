package sir

import "math"

// Endemic returns the endemic equilibrium (S*, I*) of S' = mu - beta S I - mu S,
// I' = beta S I - (gamma + mu) I for R0 = beta/(gamma + mu) > 1, the real part -mu R0/2 of the
// eigenvalues there, and the angular frequency omega (0 if the eigenvalues are real).
func Endemic(beta, gamma, mu float64) (s, i, re, omega float64) {
	r0 := beta / (gamma + mu)
	s, i = 1/r0, mu*(r0-1)/beta
	re = -mu * r0 / 2
	d := mu*(gamma+mu)*(r0-1) - re*re
	if d > 0 {
		omega = math.Sqrt(d)
	}
	return s, i, re, omega
}

// SpectralRadius returns rho(K) for an irreducible matrix K >= 0 by the power method on K + I,
// which is primitive and has the Perron root rho(K) + 1.
func SpectralRadius(k [][]float64) float64 {
	n := len(k)
	x := make([]float64, n)
	for i := range x {
		x[i] = 1
	}
	rho := 0.0
	for range 100000 {
		y := make([]float64, n)
		for i := range n {
			y[i] = x[i]
			for j := range n {
				y[i] += k[i][j] * x[j]
			}
		}
		m := 0.0
		for _, v := range y {
			m = math.Max(m, v)
		}
		for i := range y {
			y[i] /= m
		}
		x = y
		if math.Abs(m-1-rho) < 1e-15 {
			return m - 1
		}
		rho = m - 1
	}
	return rho
}

// region groups
// FinalGroups returns the fractions z_i = 1 - s_i infected in groups with the matrix K, the
// largest solution of z_i = 1 - exp(-sum_j K_ij z_j) in [0, 1]^n. The map is monotone, so
// the iterates from z = (1, ..., 1) decrease to it.
func FinalGroups(k [][]float64) []float64 {
	n := len(k)
	z := make([]float64, n)
	for i := range z {
		z[i] = 1
	}
	for range 10000000 {
		nz, d := make([]float64, n), 0.0
		for i := range n {
			f := 0.0
			for j := range n {
				f += k[i][j] * z[j]
			}
			nz[i] = 1 - math.Exp(-f)
			d = math.Max(d, z[i]-nz[i])
		}
		z = nz
		if d < 1e-15 {
			break
		}
	}
	return z
}

// endregion

// GammaThreshold returns 1 - R0^(-1/(1+v)), the infected fraction at which an epidemic stops
// growing when the susceptibility has a gamma law with mean 1 and variance v.
func GammaThreshold(r0, v float64) float64 {
	return 1 - math.Pow(r0, -1/(1+v))
}

// GammaFinal returns the positive root of (1 - z)^v (1 + v R0 z) = 1 for R0 > 1 and v > 0, by
// the iteration z -> 1 - (1 + v R0 z)^(-1/v) from z = 1, which decreases to it.
func GammaFinal(r0, v float64) float64 {
	z := 1.0
	for range 10000000 {
		nz := 1 - math.Pow(1+v*r0*z, -1/v)
		if z-nz < 1e-15 {
			return nz
		}
		z = nz
	}
	return z
}

// ActivityHerd returns the infected fraction that an epidemic leaves when it stops at the
// threshold, for groups with the shares pi and the activities a that mix in proportion to their
// activity, with K_ij = c a_i a_j pi_j and rho(K) = R0. An epidemic under a smaller contact
// rate leaves the uninfected shares exp(-a_i theta); theta solves c sum_j a_j^2 pi_j
// exp(-a_j theta) = 1, by bisection.
func ActivityHerd(r0 float64, a, pi []float64) float64 {
	m2 := 0.0
	for j := range a {
		m2 += a[j] * a[j] * pi[j]
	}
	c := r0 / m2
	g := func(th float64) float64 {
		s := 0.0
		for j := range a {
			s += a[j] * a[j] * pi[j] * math.Exp(-a[j]*th)
		}
		return c*s - 1
	}
	lo, hi := 0.0, 100.0
	for range 200 {
		mid := (lo + hi) / 2
		if g(mid) > 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	h := 0.0
	for j := range a {
		h += pi[j] * (1 - math.Exp(-a[j]*lo))
	}
	return h
}
