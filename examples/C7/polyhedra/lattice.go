package polyhedra

import "math/big"

// Generated reports whether the integer vector c in the plane is a sum of vectors of gens with nonnegative integer
// multipliers. The search tries the multipliers up to limit.
func Generated(c [2]int, gens [][2]int, limit int) bool {
	if c == [2]int{} {
		return true
	}
	if len(gens) == 0 {
		return false
	}
	for k := 0; k <= limit; k++ {
		rest := [2]int{c[0] - k*gens[0][0], c[1] - k*gens[0][1]}
		if Generated(rest, gens[1:], limit) {
			return true
		}
	}
	return false
}

// ConeGenerators returns the integer points λu + μv ≠ 0 with 0 ≤ λ, μ ≤ 1, for independent integer vectors u and v of
// the plane. Each integer point of cone{u, v} is a sum of these points with nonnegative integer multipliers.
func ConeGenerators(u, v [2]int) [][2]int {
	det := u[0]*v[1] - u[1]*v[0]
	sign := 1
	if det < 0 {
		sign = -1
	}
	lo, hi := [2]int{}, [2]int{}
	for i := 0; i < 2; i++ {
		lo[i] = min(0, u[i]) + min(0, v[i])
		hi[i] = max(0, u[i]) + max(0, v[i])
	}
	var out [][2]int
	for x := lo[0]; x <= hi[0]; x++ {
		for y := lo[1]; y <= hi[1]; y++ {
			l := sign * (x*v[1] - y*v[0]) // λ·|det| by the rule of Cramer
			m := sign * (u[0]*y - u[1]*x)
			if l >= 0 && m >= 0 && l <= sign*det && m <= sign*det && (x != 0 || y != 0) {
				out = append(out, [2]int{x, y})
			}
		}
	}
	return out
}

// Hermite returns the normal form of an integer matrix whose rows are independent: a matrix H = AU with an integer
// matrix U that has an integer inverse. H is lower triangular with positive entries on the diagonal, zero columns on
// the right, and 0 ≤ H[i][j] < H[i][i] for j < i.
func Hermite(a [][]int64) (h, u [][]*big.Int) {
	m, n := len(a), len(a[0])
	h, u = make([][]*big.Int, m), make([][]*big.Int, n)
	for i := range a {
		for _, v := range a[i] {
			h[i] = append(h[i], big.NewInt(v))
		}
	}
	for i := range u {
		for j := 0; j < n; j++ {
			u[i] = append(u[i], big.NewInt(int64(b2i(i == j))))
		}
	}
	// region hermite
	add := func(j, k int, f *big.Int) { // column j minus f times column k
		for _, m := range [][][]*big.Int{h, u} {
			for i := range m {
				m[i][j].Sub(m[i][j], new(big.Int).Mul(f, m[i][k]))
			}
		}
	}
	swap := func(j, k int) {
		for _, m := range [][][]*big.Int{h, u} {
			for i := range m {
				m[i][j], m[i][k] = m[i][k], m[i][j]
			}
		}
	}
	for i := 0; i < m; i++ {
		for j := i + 1; j < n; j++ { // the algorithm of Euclid on the entries i and j of row i
			for h[i][j].Sign() != 0 {
				add(i, j, new(big.Int).Div(h[i][i], h[i][j]))
				swap(i, j)
			}
		}
		if h[i][i].Sign() < 0 {
			add(i, i, big.NewInt(2)) // column i changes its sign
		}
		for j := 0; j < i; j++ { // Div rounds down, so the rest is from 0 to H[i][i] − 1
			add(j, i, new(big.Int).Div(h[i][j], h[i][i]))
		}
	}
	// endregion
	return h, u
}

func b2i(b bool) int {
	if b {
		return 1
	}
	return 0
}
