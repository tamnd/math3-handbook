// Package torus computes the examples of N10 Chapter 4. GridPeriod finds the
// period of the cat map A = [[2, 1], [1, 1]] on the grid of points (i/N, j/N)
// of the torus by following the orbits of the points (alg:sst-cat-period),
// and Order finds the order of A modulo N, which it must equal. Pisano is the
// period of the Fibonacci numbers modulo N, and FixedCount counts the fixed
// points of the k-th iterate of the cat map. Conjugacy evaluates the
// conjugacy h with h∘f = 2h (mod 1) from an expanding circle map f of degree
// 2 to the doubling map, by the binary coding of the orbit of x
// (alg:sst-circle-conjugacy).
package torus

import (
	"errors"
	"math"
)

// Cat applies the cat map to the grid point (i, j) modulo N.
func Cat(i, j, n int) (int, int) {
	return (2*i + j) % n, (i + j) % n
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// GridPeriod returns the least k >= 1 such that the cat map to the power k
// fixes every point of the N by N grid, and the number of orbits of each
// length, indexed by the length.
func GridPeriod(n int) (int, map[int]int) {
	// region period
	seen := make([]bool, n*n)
	lengths := map[int]int{}
	period := 1
	for s := 0; s < n*n; s++ {
		if seen[s] {
			continue
		}
		i, j, k := s/n, s%n, 0
		for {
			seen[i*n+j] = true
			i, j = Cat(i, j, n)
			k++
			if i*n+j == s {
				break
			}
		}
		lengths[k]++
		period = period / gcd(period, k) * k
	}
	// endregion period
	return period, lengths
}

// Order returns the least k >= 1 with A^k = I modulo N.
func Order(n int) int {
	a, b, c, d := 1%n, 0, 0, 1%n
	for k := 1; ; k++ {
		a, b, c, d = (2*a+c)%n, (2*b+d)%n, (a+c)%n, (b+d)%n
		if a == 1%n && b == 0 && c == 0 && d == 1%n {
			return k
		}
	}
}

// Pisano returns the period of the Fibonacci numbers modulo N.
func Pisano(n int) int {
	if n == 1 {
		return 1
	}
	a, b := 0, 1
	for k := 1; ; k++ {
		a, b = b, (a+b)%n
		if a == 0 && b == 1 {
			return k
		}
	}
}

// FixedCount returns the number of fixed points of the k-th iterate of the
// cat map on the torus, |det(A^k - I)| = λ^k + λ^{-k} - 2, computed exactly
// from the trace t_k of A^k, with t_0 = 2, t_1 = 3, t_{k+1} = 3t_k - t_{k-1}.
func FixedCount(k int) int64 {
	var t0, t1 int64 = 2, 3
	for i := 0; i < k; i++ {
		t0, t1 = t1, 3*t1-t0
	}
	return t0 - 2
}

// ErrDegree reports a lift that does not satisfy F(0) = 0 and F(1) = 2.
var ErrDegree = errors.New("torus: need a lift with F(0) = 0 and F(1) = 2")

// Conjugacy returns h(x) for x in [0, 1), with n binary digits, for the
// increasing lift F of an expanding circle map of degree 2 with F(0) = 0.
func Conjugacy(F func(float64) float64, x float64, n int) (float64, error) {
	if math.Abs(F(0)) > 1e-12 || math.Abs(F(1)-2) > 1e-12 {
		return 0, ErrDegree
	}
	// region conjugacy
	lo, hi := 0.0, 1.0
	for k := 0; k < 100; k++ {
		m := (lo + hi) / 2
		if F(m) < 1 {
			lo = m
		} else {
			hi = m
		}
	}
	c := (lo + hi) / 2
	y, h, w := x-math.Floor(x), 0.0, 0.5
	for k := 0; k < n; k++ {
		if y >= c {
			h += w
		}
		y = F(y)
		y -= math.Floor(y)
		w /= 2
	}
	// endregion conjugacy
	return h, nil
}
