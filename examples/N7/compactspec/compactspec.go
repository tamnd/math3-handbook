// Package compactspec holds the programs of N7 Chapter 10, the spectral theorem for compact
// self-adjoint operators.
//
// Jacobi finds the eigenvalues and the eigenvectors of a real symmetric matrix by Jacobi's method
// (alg:cst-jacobi). Kernel discretizes the integral operator of a symmetric kernel on L^2[0, 1] by
// the trapezoid rule and returns its eigenvalues and sampled eigenfunctions (alg:cst-kernel).
// RayleighRitz gives the Rayleigh-Ritz lower bounds for the eigenvalues of the operator K of the
// string from the polynomials x^j (1 - x) (alg:cst-rayleigh-ritz).
package compactspec

import (
	"math"
	"sort"
)

// Jacobi returns the eigenvalues of the symmetric matrix a in decreasing order, and for each of
// them a unit eigenvector. The matrix a is not changed.
func Jacobi(a [][]float64) ([]float64, [][]float64) {
	n := len(a)
	b := make([][]float64, n)
	v := make([][]float64, n)
	fro := 0.0
	for i := range n {
		b[i] = append([]float64(nil), a[i]...)
		v[i] = make([]float64, n)
		v[i][i] = 1
		for j := range n {
			fro += a[i][j] * a[i][j]
		}
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for p := range n {
			for q := p + 1; q < n; q++ {
				off += b[p][q] * b[p][q]
			}
		}
		if off <= 1e-28*fro {
			break
		}
		for p := range n {
			for q := p + 1; q < n; q++ {
				if b[p][q] == 0 {
					continue
				}
				// region jacobi
				theta := (b[q][q] - b[p][p]) / (2 * b[p][q])
				t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				if theta < 0 {
					t = -t
				}
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				rotate(b, v, p, q, c, s)
				// endregion
			}
		}
	}
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(i, j int) bool { return b[idx[i]][idx[i]] > b[idx[j]][idx[j]] })
	vals := make([]float64, n)
	vecs := make([][]float64, n)
	for k, i := range idx {
		vals[k] = b[i][i]
		vecs[k] = make([]float64, n)
		for r := range n {
			vecs[k][r] = v[r][i]
		}
	}
	return vals, vecs
}

// rotate replaces b by J^T b J and v by v J, where J is the rotation by c and s in the plane of
// the coordinates p and q.
func rotate(b, v [][]float64, p, q int, c, s float64) {
	n := len(b)
	for i := range n {
		bip, biq := b[i][p], b[i][q]
		b[i][p], b[i][q] = c*bip-s*biq, s*bip+c*biq
	}
	for j := range n {
		bpj, bqj := b[p][j], b[q][j]
		b[p][j], b[q][j] = c*bpj-s*bqj, s*bpj+c*bqj
	}
	for i := range n {
		vip, viq := v[i][p], v[i][q]
		v[i][p], v[i][q] = c*vip-s*viq, s*vip+c*viq
	}
}

// Kernel discretizes the integral operator with the symmetric kernel k on L^2[0, 1] by the
// trapezoid rule on n intervals, with the nodes x_i = i/n. It returns the eigenvalues in
// decreasing order, the nodes, and for each eigenvalue the values at the nodes of an eigenfunction
// f with sum_i w_i f(x_i)^2 = 1, signed so that its largest value is positive.
func Kernel(k func(x, y float64) float64, n int) ([]float64, []float64, [][]float64) {
	h := 1 / float64(n)
	x := make([]float64, n+1)
	w := make([]float64, n+1)
	for i := range n + 1 {
		x[i] = float64(i) * h
		w[i] = h
	}
	w[0], w[n] = h/2, h/2
	// region kernel
	a := make([][]float64, n+1)
	for i := range n + 1 {
		a[i] = make([]float64, n+1)
		for j := range n + 1 {
			a[i][j] = math.Sqrt(w[i]) * k(x[i], x[j]) * math.Sqrt(w[j])
		}
	}
	vals, vecs := Jacobi(a)
	for _, u := range vecs {
		for i := range u {
			u[i] /= math.Sqrt(w[i])
		}
	}
	// endregion
	for _, u := range vecs {
		big := 0
		for i := range u {
			if math.Abs(u[i]) > math.Abs(u[big]) {
				big = i
			}
		}
		if u[big] < 0 {
			for i := range u {
				u[i] = -u[i]
			}
		}
	}
	return vals, x, vecs
}

// polynomials are slices of coefficients, p[k] the coefficient of x^k.

// integral returns the integral of p q over [0, 1].
func integral(p, q []float64) float64 {
	s := 0.0
	for a := range p {
		for b := range q {
			s += p[a] * q[b] / float64(a+b+1)
		}
	}
	return s
}

// applyK returns u = K p, the solution of -(d/dx)^2 u = p with u(0) = u(1) = 0.
func applyK(p []float64) []float64 {
	u := make([]float64, len(p)+2)
	for k, c := range p {
		d := c / float64((k+1)*(k+2))
		u[k+2] = -d
		u[1] += d
	}
	return u
}

// RayleighRitz returns the Rayleigh-Ritz values of K on the span of x^j (1 - x), j = 1, ..., m,
// in decreasing order. By the min-max principle the j-th value is at most 1/(j^2 pi^2).
func RayleighRitz(m int) []float64 {
	phi := make([][]float64, m)
	for j := range m {
		phi[j] = make([]float64, j+3)
		phi[j][j+1], phi[j][j+2] = 1, -1
	}
	// region rayleigh-ritz
	g := make([][]float64, m)
	a := make([][]float64, m)
	for i := range m {
		g[i] = make([]float64, m)
		a[i] = make([]float64, m)
		for j := range m {
			g[i][j] = integral(phi[i], phi[j])
			a[i][j] = integral(phi[i], applyK(phi[j]))
		}
	}
	l := cholesky(g)
	c := lowerSolve(l, transpose(lowerSolve(l, a)))
	vals, _ := Jacobi(c)
	// endregion
	return vals
}

// cholesky returns the lower triangular l with l l^T = g, for g positive definite.
func cholesky(g [][]float64) [][]float64 {
	m := len(g)
	l := make([][]float64, m)
	for i := range m {
		l[i] = make([]float64, m)
		for j := 0; j <= i; j++ {
			s := g[i][j]
			for k := 0; k < j; k++ {
				s -= l[i][k] * l[j][k]
			}
			if i == j {
				l[i][i] = math.Sqrt(s)
			} else {
				l[i][j] = s / l[j][j]
			}
		}
	}
	return l
}

// lowerSolve returns l^{-1} b for lower triangular l.
func lowerSolve(l, b [][]float64) [][]float64 {
	m := len(l)
	y := make([][]float64, m)
	for i := range m {
		y[i] = make([]float64, len(b[0]))
	}
	for c := range b[0] {
		for i := range m {
			s := b[i][c]
			for k := 0; k < i; k++ {
				s -= l[i][k] * y[k][c]
			}
			y[i][c] = s / l[i][i]
		}
	}
	return y
}

func transpose(a [][]float64) [][]float64 {
	t := make([][]float64, len(a[0]))
	for j := range t {
		t[j] = make([]float64, len(a))
		for i := range a {
			t[j][i] = a[i][j]
		}
	}
	return t
}
