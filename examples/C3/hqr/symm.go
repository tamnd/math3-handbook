package hqr

import (
	"math"
	"sort"
)

// Wilkinson returns the eigenvalue of the trailing 2 by 2 block with rows (a, b) and (b, c) that is closer to c.
func Wilkinson(a, b, c float64) float64 {
	if b == 0 {
		return c
	}
	delta := (a - c) / 2
	sg := 1.0
	if delta < 0 {
		sg = -1
	}
	return c - b*b/(delta+sg*math.Hypot(delta, b))
}

// SymStep does one implicit symmetric QR step with shift mu on rows lo to hi of the tridiagonal matrix with diagonal
// d and off-diagonal e: a rotation of rows and columns lo, lo + 1 made from the first column of T - mu I, then
// rotations that chase the bulge down.
func SymStep(d, e []float64, lo, hi int, mu float64) {
	x, z := d[lo]-mu, e[lo]
	for k := lo; k < hi; k++ {
		r := math.Hypot(x, z)
		c, s := 1.0, 0.0
		if r != 0 {
			c, s = x/r, -z/r
		}
		if k > lo {
			e[k-1] = r
		}
		a, b, dd := d[k], e[k], d[k+1]
		d[k] = c*c*a - 2*c*s*b + s*s*dd
		d[k+1] = s*s*a + 2*c*s*b + c*c*dd
		e[k] = c*s*(a-dd) + (c*c-s*s)*b
		if k+1 < hi {
			z = -s * e[k+1]
			e[k+1] *= c
			x = e[k]
		}
	}
}

// SymmetricQR returns the eigenvalues, in increasing order, of the symmetric tridiagonal matrix with diagonal d and
// off-diagonal e by implicit QR steps with the Wilkinson shift (alg:qra-symmetric-qr), and the number of steps.
// d and e are not changed.
func SymmetricQR(d0, e0 []float64) ([]float64, int, error) {
	n := len(d0)
	d, e := append([]float64(nil), d0...), append([]float64(nil), e0...)
	steps := 0
	for hi := n - 1; hi > 0; {
		if math.Abs(e[hi-1]) <= Eps*(math.Abs(d[hi-1])+math.Abs(d[hi])) {
			e[hi-1] = 0
			hi--
			continue
		}
		lo := hi - 1
		for lo > 0 && math.Abs(e[lo-1]) > Eps*(math.Abs(d[lo-1])+math.Abs(d[lo])) {
			lo--
		}
		if lo > 0 {
			e[lo-1] = 0
		}
		if steps > 30*n {
			return nil, steps, ErrNoConvergence
		}
		SymStep(d, e, lo, hi, Wilkinson(d[hi-1], e[hi-1], d[hi]))
		steps++
	}
	sort.Float64s(d)
	return d, steps, nil
}

// DivideConquer returns the eigenvalues in increasing order and the eigenvectors, as the columns of Q, of the
// symmetric tridiagonal matrix with diagonal d and off-diagonal e, by Cuppen's method (alg:qra-divide-conquer).
// The matrix is split in the middle by a rank-one change, the halves are solved recursively, and the eigenvalues
// of D + rho z zᵀ are the roots of the secular equation, found by a safeguarded Newton method. The eigenvectors
// use the vector z-hat of Gu and Eisenstat.
func DivideConquer(d, e []float64) ([]float64, [][]float64) {
	n := len(d)
	if n == 1 {
		return []float64{d[0]}, [][]float64{{1}}
	}
	m := n / 2
	beta := e[m-1]
	d1 := append([]float64(nil), d[:m]...)
	d2 := append([]float64(nil), d[m:]...)
	d1[m-1] -= beta
	d2[0] -= beta
	l1, Q1 := DivideConquer(d1, e[:m-1])
	l2, Q2 := DivideConquer(d2, e[m:])
	Q := zeros(n)
	lam := append(l1, l2...)
	z := make([]float64, n)
	for i := 0; i < m; i++ {
		copy(Q[i][:m], Q1[i])
	}
	for i := 0; i < n-m; i++ {
		copy(Q[m+i][m:], Q2[i])
	}
	for j := 0; j < m; j++ {
		z[j] = Q1[m-1][j]
	}
	for j := 0; j < n-m; j++ {
		z[m+j] = Q2[0][j]
	}
	sg := 1.0
	if beta < 0 {
		sg = -1
		for i := range lam {
			lam[i] = -lam[i]
		}
	}
	w, U := RankOne(lam, z, math.Abs(beta), Q)
	for i := range w {
		w[i] *= sg
	}
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(a, b int) bool { return w[idx[a]] < w[idx[b]] })
	ws, V := make([]float64, n), zeros(n)
	for c, j := range idx {
		ws[c] = w[j]
		for i := 0; i < n; i++ {
			V[i][c] = U[i][j]
		}
	}
	return ws, V
}

// RankOne returns the eigenvalues of D + rho z zᵀ, with D = diag(d) and rho > 0, and the matrix Q times its
// eigenvectors. Components of z near zero and pairs of nearly equal d_i are deflated first.
func RankOne(d, z []float64, rho float64, Q [][]float64) ([]float64, [][]float64) {
	n := len(d)
	ord := make([]int, n)
	for i := range ord {
		ord[i] = i
	}
	sort.Slice(ord, func(a, b int) bool { return d[ord[a]] < d[ord[b]] })
	ds, zs, Qs := make([]float64, n), make([]float64, n), zeros(n)
	dmax := 0.0
	for c, j := range ord {
		ds[c], zs[c] = d[j], z[j]
		dmax = math.Max(dmax, math.Abs(d[j]))
		for i := 0; i < n; i++ {
			Qs[i][c] = Q[i][j]
		}
	}
	tol := 8 * Eps * math.Max(dmax, rho)
	keep := []int{}
	last := -1
	for j := 0; j < n; j++ {
		if rho*math.Abs(zs[j]) <= tol {
			continue
		}
		if last >= 0 && ds[j]-ds[last] <= tol {
			r := math.Hypot(zs[last], zs[j])
			c, s := zs[j]/r, zs[last]/r
			for i := 0; i < n; i++ {
				a, b := Qs[i][last], Qs[i][j]
				Qs[i][last], Qs[i][j] = c*a-s*b, s*a+c*b
			}
			zs[last], zs[j] = 0, r
			keep = keep[:len(keep)-1]
		}
		keep = append(keep, j)
		last = j
	}
	w := append([]float64(nil), ds...)
	V := Qs
	k := len(keep)
	if k == 0 {
		return w, V
	}
	dk, zk := make([]float64, k), make([]float64, k)
	for a, j := range keep {
		dk[a], zk[a] = ds[j], zs[j]
	}
	org, tau := Secular(dk, zk, rho)
	// gap(i, j) = lambda_i - d_j, computed from the origin of root i.
	gap := func(i, j int) float64 { return (dk[org[i]] - dk[j]) + tau[i] }
	zh := make([]float64, k)
	for j := 0; j < k; j++ {
		p := gap(k-1, j) / rho
		for i := 0; i < k-1; i++ {
			p *= gap(i, j)
		}
		for i := 0; i < k; i++ {
			if i != j {
				p /= dk[i] - dk[j]
			}
		}
		zh[j] = math.Copysign(math.Sqrt(math.Abs(p)), zk[j])
	}
	U := zeros(n)
	for i := range U {
		copy(U[i], V[i])
	}
	for i := 0; i < k; i++ {
		y := make([]float64, k)
		s := 0.0
		for j := 0; j < k; j++ {
			y[j] = zh[j] / -gap(i, j)
			s += y[j] * y[j]
		}
		s = math.Sqrt(s)
		col := keep[i]
		for r := 0; r < n; r++ {
			t := 0.0
			for j := 0; j < k; j++ {
				t += V[r][keep[j]] * y[j]
			}
			U[r][col] = t / s
		}
		w[col] = dk[org[i]] + tau[i]
	}
	return w, U
}

// Secular returns the roots lambda_i = d[org_i] + tau_i of f(lambda) = 1 + rho sum z_j² / (d_j - lambda), for
// increasing d, nonzero z and rho > 0. Root i lies in (d_i, d_{i+1}), and the last in (d_k, d_k + rho ||z||²).
// Each root is measured from the nearer pole and found by Newton's method, safeguarded by bisection.
func Secular(d, z []float64, rho float64) ([]int, []float64) {
	k := len(d)
	org, tau := make([]int, k), make([]float64, k)
	zz := 0.0
	for _, t := range z {
		zz += t * t
	}
	for i := 0; i < k; i++ {
		o, lo, hi := i, 0.0, rho*zz
		if i < k-1 {
			mid := (d[i+1] - d[i]) / 2
			if f(d, z, rho, i, mid) >= 0 {
				hi = mid
			} else {
				o, lo, hi = i+1, -mid, 0
			}
		}
		org[i] = o
		t := (lo + hi) / 2
		for it := 0; it < 200; it++ {
			g, dg := secular(d, z, rho, o, t)
			if g == 0 {
				break
			}
			if g < 0 {
				lo = t
			} else {
				hi = t
			}
			tn := t - g/dg
			if !(tn > lo && tn < hi) {
				tn = (lo + hi) / 2
			}
			if tn == t || hi-lo <= 2*Eps*math.Max(math.Abs(lo), math.Abs(hi)) {
				t = tn
				break
			}
			t = tn
		}
		tau[i] = t
	}
	return org, tau
}

func f(d, z []float64, rho float64, o int, t float64) float64 {
	g, _ := secular(d, z, rho, o, t)
	return g
}

// secular returns f and f' at lambda = d[o] + t, with d_j - lambda computed as (d_j - d_o) - t.
func secular(d, z []float64, rho float64, o int, t float64) (float64, float64) {
	g, dg := 1.0, 0.0
	for j := range d {
		del := (d[j] - d[o]) - t
		q := z[j] / del
		g += rho * z[j] * q
		dg += rho * q * q
	}
	return g, dg
}
