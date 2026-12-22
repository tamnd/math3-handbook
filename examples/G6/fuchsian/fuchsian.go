// Package fuchsian reduces points of the upper half-plane to the modular
// domain and computes the genus of the modular curves X_0(N), the algorithms
// of G6 Chapter 10. Reduce uses the maps S and T (alg:fuch-reduce), and Genus
// counts in the projective line over Z/N (alg:fuch-genus).
package fuchsian

import (
	"math"
	"math/cmplx"
)

// region reduce

// Reduce moves z into the modular domain F. It returns the image w and the
// matrix [a, b, c, d] with w = (az + b)/(cz + d). The tolerance is for
// rounding errors on the boundary arc of F.
func Reduce(z complex128) (complex128, [4]int) {
	w, m := z, [4]int{1, 0, 0, 1}
	for {
		n := int(math.Round(real(w)))
		w -= complex(float64(n), 0)
		m[0], m[1] = m[0]-n*m[2], m[1]-n*m[3]
		if cmplx.Abs(w) >= 1-1e-12 {
			return w, m
		}
		w = -1 / w
		m = [4]int{-m[2], -m[3], m[0], m[1]}
	}
}

// endregion

// region genus

// Genus returns the index mu of Gamma_0(n), the numbers of elliptic points of
// order 2 and 3 and of cusps, and the genus of X_0(n).
func Genus(n int) (mu, nu2, nu3, cusps, g int) {
	index := map[[2]int]int{}
	var points [][2]int
	for c := range n {
		for d := range n {
			_, old := index[[2]int{c, d}]
			if old || gcd(gcd(c, d), n) != 1 {
				continue
			}
			for u := 1; u <= n; u++ {
				if gcd(u, n) == 1 {
					index[[2]int{u * c % n, u * d % n}] = len(points)
				}
			}
			points = append(points, [2]int{c, d})
		}
	}
	at := func(c, d int) int { return index[[2]int{c, (d%n + n) % n}] }
	seen := make([]bool, len(points))
	for i, p := range points {
		c, d := p[0], p[1]
		if at(d, -c) == i {
			nu2++
		}
		if at(d, d-c) == i {
			nu3++
		}
		if !seen[i] {
			cusps++
		}
		for k := i; !seen[k]; k = at(c, d) {
			seen[k] = true
			d += c
		}
	}
	mu = len(points)
	return mu, nu2, nu3, cusps, (12 + mu - 3*nu2 - 4*nu3 - 6*cusps) / 12
}

// endregion

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
