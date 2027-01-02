package structured

import "math"

// Leslie returns the Leslie matrix with the fertilities f[0..m-1] in the first row and the
// survivals s[0..m-2] below the diagonal.
func Leslie(f, s []float64) Mat {
	m := len(f)
	a := Zero(m)
	copy(a[0], f)
	for i := range m - 1 {
		a[i+1][i] = s[i]
	}
	return a
}

// Survivorship returns l[i], the probability to reach the class i+1, with l[0] = 1.
func Survivorship(s []float64, m int) []float64 {
	l := make([]float64, m)
	l[0] = 1
	for i := 1; i < m; i++ {
		l[i] = l[i-1] * s[i-1]
	}
	return l
}

// region eulerlotka
// EulerLotka returns the root x > 0 of sum_i l_i f_i x^(-i) = 1; some l_i f_i must be > 0.
func EulerLotka(f, s []float64) float64 {
	l := Survivorship(s, len(f))
	phi := func(x float64) (sum float64) {
		for i := range f {
			sum += l[i] * f[i] * math.Pow(x, -float64(i+1))
		}
		return sum
	}
	lo, hi := 1e-9, 1+LeslieR0(f, s) // phi(x) <= R0/x for x >= 1
	for range 200 {
		if mid := (lo + hi) / 2; phi(mid) > 1 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// endregion

// LeslieR0 returns sum_i l_i f_i.
func LeslieR0(f, s []float64) float64 {
	l := Survivorship(s, len(f))
	r := 0.0
	for i := range f {
		r += l[i] * f[i]
	}
	return r
}

// LeslieVectors returns the closed forms w_i = l_i lambda^{-(i-1)} and
// v_i = (lambda^{i-1}/l_i) sum_{k >= i} l_k f_k lambda^{-k}, with v_1 = 1, and the
// generation time T = v^T w = sum_k k l_k f_k lambda^{-k}. All survivals must be positive.
func LeslieVectors(f, s []float64) (lambda float64, w, v []float64, gen float64) {
	lambda = EulerLotka(f, s)
	m := len(f)
	l := Survivorship(s, m)
	w, v = make([]float64, m), make([]float64, m)
	for i := range m {
		w[i] = l[i] * math.Pow(lambda, -float64(i))
		for k := i; k < m; k++ {
			v[i] += l[k] * f[k] * math.Pow(lambda, -float64(k+1))
		}
		v[i] *= math.Pow(lambda, float64(i)) / l[i]
		gen += float64(i+1) * l[i] * f[i] * math.Pow(lambda, -float64(i+1))
	}
	return lambda, w, v, gen
}

// region hamilton
// SurvivalElasticity returns e[a-1] = (1/T) sum_{i > a} l_i f_i lambda^{-i}, the elasticity
// of lambda to s_a for a = 1, ..., m-1, from the Euler-Lotka equation.
func SurvivalElasticity(f, s []float64) []float64 {
	lambda, _, _, gen := LeslieVectors(f, s)
	l := Survivorship(s, len(f))
	e := make([]float64, len(s))
	for a := range s {
		for i := a + 1; i < len(f); i++ {
			e[a] += l[i] * f[i] * math.Pow(lambda, -float64(i+1))
		}
		e[a] /= gen
	}
	return e
}

// endregion
