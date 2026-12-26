// Package volterra solves Volterra integral equations of the second kind by the
// methods of volume N24, Chapter 1: iterated kernels, the trapezoid rule, the
// function of Mittag-Leffler, and renewal densities.
package volterra

import "math"

// A Kernel is a function k(t, s) for 0 <= s <= t.
type Kernel func(t, s float64) float64

// Solve returns u(iT/m) for i = 0, ..., m, where u = g + Ku and the integral
// is replaced by the trapezoid rule.
//
// region solve
func Solve(g func(float64) float64, k Kernel, T float64, m int) []float64 {
	d := T / float64(m)
	u := make([]float64, m+1)
	u[0] = g(0)
	for i := 1; i <= m; i++ {
		t := float64(i) * d
		sum := k(t, 0) * u[0] / 2
		for j := 1; j < i; j++ {
			sum += k(t, float64(j)*d) * u[j]
		}
		u[i] = (g(t) + d*sum) / (1 - d*k(t, t)/2)
	}
	return u
}

// endregion

// Iterate returns the first n iterated kernels on the grid with the step T/m.
// The entry [l-1][i][j] is an approximation of k_l(i*T/m, j*T/m) for j <= i.
func Iterate(k Kernel, T float64, m, n int) [][][]float64 {
	d := T / float64(m)
	grid := func(f func(i, j int) float64) [][]float64 {
		a := make([][]float64, m+1)
		for i := range a {
			a[i] = make([]float64, i+1)
			for j := range a[i] {
				a[i][j] = f(i, j)
			}
		}
		return a
	}
	first := grid(func(i, j int) float64 { return k(float64(i)*d, float64(j)*d) })
	all := [][][]float64{first}
	for l := 1; l < n; l++ {
		last := all[l-1]
		all = append(all, grid(func(i, j int) float64 {
			if i == j {
				return 0
			}
			sum := (first[i][i]*last[i][j] + first[i][j]*last[j][j]) / 2
			for x := j + 1; x < i; x++ {
				sum += first[i][x] * last[x][j]
			}
			return d * sum
		}))
	}
	return all
}

// MittagLeffler returns E_b(x) for real x and 0 < b <= 2. For x < -5 it needs
// b < 1, and it uses the integral over the negative axis there. The power
// series would lose many digits by cancellation.
func MittagLeffler(b, x float64) float64 {
	if x < -5 && b < 1 {
		return negativeAxis(b, math.Pow(-x, 1/b))
	}
	sum, sign := 1.0, 1.0
	for n := 1; n < 2000; n++ {
		if x < 0 {
			sign = -sign
		}
		lg, _ := math.Lgamma(float64(n)*b + 1)
		term := math.Exp(float64(n)*math.Log(math.Abs(x)) - lg)
		sum += sign * term
		if term < 1e-18*math.Abs(sum) || x == 0 {
			break
		}
	}
	return sum
}

// negativeAxis returns E_b(-t^b) for t > 0 and 0 < b < 1, with the trapezoid
// rule for the variable y = log x in the integral over x > 0.
func negativeAxis(b, t float64) float64 {
	const d = 0.02
	sum := 0.0
	for y := -40 / b; y < math.Log(745/t); y += d {
		x := math.Exp(y)
		p := math.Exp(b * y)
		sum += math.Exp(-x*t) * p / (p*p + 2*p*math.Cos(math.Pi*b) + 1)
	}
	return d * sum * math.Sin(math.Pi*b) / math.Pi
}

// RenewalDensity returns the solution h of h = f + f * h at the points i*T/m.
func RenewalDensity(f func(float64) float64, T float64, m int) []float64 {
	k := func(t, s float64) float64 { return f(t - s) }
	return Solve(f, k, T, m)
}

// Erlang returns the density of the sum of n independent exponential times with
// the rate c.
func Erlang(n int, c float64) func(float64) float64 {
	return func(t float64) float64 {
		if t == 0 {
			if n == 1 {
				return c
			}
			return 0
		}
		lg, _ := math.Lgamma(float64(n))
		return math.Exp(float64(n)*math.Log(c) + float64(n-1)*math.Log(t) - c*t - lg)
	}
}

// ErlangRenewal returns the renewal density for the life law Erlang(n, c) in
// closed form. The sum is over the n-th roots of unity.
func ErlangRenewal(n int, c, t float64) float64 {
	sum := 0.0
	for j := 0; j < n; j++ {
		a := 2 * math.Pi * float64(j) / float64(n)
		sum += math.Exp(c*t*(math.Cos(a)-1)) * math.Cos(a+c*t*math.Sin(a))
	}
	return c * sum / float64(n)
}
