// Package krylov has the programs of Chapter 10 of C3: the Arnoldi process with modified Gram-Schmidt, the
// Lanczos process with no reorthogonalization, with full reorthogonalization and with selective
// reorthogonalization, the eigenvalues and eigenvectors of a symmetric tridiagonal matrix by the implicit QL
// method, the implicitly restarted Lanczos method of Sorensen for a few of the largest eigenvalues, and
// Golub-Kahan-Lanczos bidiagonalization for a few of the largest singular values.
//
// A matrix enters each program only through a function that returns the product with a vector.
package krylov

import (
	"errors"
	"math"
	"sort"
)

// Op is a linear map given by its product with a vector.
type Op func(x []float64) []float64

// ErrNoConvergence is returned when the tridiagonal eigensolver or the restarted method runs out of steps.
var ErrNoConvergence = errors.New("krylov: no convergence")

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func norm(x []float64) float64 { return math.Sqrt(dot(x, x)) }

// axpy sets y = y + a x.
func axpy(a float64, x, y []float64) {
	for i := range x {
		y[i] += a * x[i]
	}
}

func scaled(a float64, x []float64) []float64 {
	y := make([]float64, len(x))
	for i := range x {
		y[i] = a * x[i]
	}
	return y
}

// Arnoldi runs k steps of the Arnoldi process from v with modified Gram-Schmidt. It returns the orthonormal
// vectors V[0], ..., V[j] and the (j+1) by j Hessenberg matrix H, stored by rows, with A V_j = V_{j+1} H. Here
// j = k unless the process breaks down earlier, at a step j with h_{j+1,j} = 0; then the span of the j vectors
// V[0], ..., V[j-1] is invariant under A, and H is (j+1) by j with last row 0.
func Arnoldi(A Op, v []float64, k int) (V [][]float64, H [][]float64) {
	H = make([][]float64, k+1)
	for i := range H {
		H[i] = make([]float64, k)
	}
	V = [][]float64{scaled(1/norm(v), v)}
	// region arnoldi
	for j := 0; j < k; j++ {
		w := A(V[j])
		for i := 0; i <= j; i++ { // modified Gram-Schmidt
			H[i][j] = dot(V[i], w)
			axpy(-H[i][j], V[i], w)
		}
		H[j+1][j] = norm(w)
		if H[j+1][j] <= 1e-12*hnorm(H, j) { // breakdown: an invariant subspace
			H[j+1][j] = 0
			for i := range H[:j+2] {
				H[i] = H[i][:j+1]
			}
			return V, H[:j+2]
		}
		V = append(V, scaled(1/H[j+1][j], w))
	}
	// endregion
	return V, H
}

// hnorm is the 2-norm of column j of H, which is ||A v_j||.
func hnorm(H [][]float64, j int) float64 {
	s := 0.0
	for i := 0; i <= j+1; i++ {
		s += H[i][j] * H[i][j]
	}
	return math.Sqrt(s)
}

// Reorth selects how Lanczos keeps its vectors orthogonal.
type Reorth int

const (
	None      Reorth = iota // the three-term recurrence and nothing more
	Full                    // Gram-Schmidt against all earlier vectors, twice
	Selective               // against the Ritz vectors that have converged (Parlett and Scott)
)

// Lanczos runs k steps of the Lanczos process for a symmetric A from v. It returns the diagonal alpha[0..j-1],
// the off-diagonal beta[0..j-1] (beta[j-1] couples step j to the next vector) and the vectors V[0..j], where
// j = k unless the process breaks down. With Selective, Purged counts the vectors that were orthogonalized
// against a Ritz vector.
func Lanczos(A Op, v []float64, k int, mode Reorth) (alpha, beta []float64, V [][]float64, purged int) {
	V = [][]float64{scaled(1/norm(v), v)}
	eps := math.Nextafter(1, 2) - 1
	// region lanczos
	for j := 0; j < k; j++ {
		w := A(V[j])
		if j > 0 {
			axpy(-beta[j-1], V[j-1], w)
		}
		alpha = append(alpha, dot(V[j], w))
		axpy(-alpha[j], V[j], w)
		switch mode {
		case Full: // Gram-Schmidt twice against every earlier vector
			for pass := 0; pass < 2; pass++ {
				for _, q := range V {
					axpy(-dot(q, w), q, w)
				}
			}
		case Selective: // against the Ritz vectors whose residual is below sqrt(eps)||T||
			b := norm(w)
			theta, S, _ := TridiagEig(alpha, beta)
			tn := math.Max(math.Abs(theta[0]), math.Abs(theta[len(theta)-1]))
			for i := range theta {
				if b*math.Abs(S[j][i]) <= math.Sqrt(eps)*tn {
					y := make([]float64, len(w))
					for l := 0; l <= j; l++ {
						axpy(S[l][i], V[l], y)
					}
					axpy(-dot(y, w)/dot(y, y), y, w)
					purged++
				}
			}
		}
		beta = append(beta, norm(w))
		if beta[j] == 0 { // breakdown: an invariant subspace
			return alpha, beta, V, purged
		}
		V = append(V, scaled(1/beta[j], w))
	}
	// endregion
	return alpha, beta, V, purged
}

// TridiagEig returns the eigenvalues of the symmetric tridiagonal matrix with diagonal d and off-diagonal e (only
// the first len(d)-1 entries of e are used) in increasing order, and the matrix S, stored by rows, whose columns
// are the eigenvectors. It is the implicit QL method with Wilkinson's shift, as in the routine tql2.
func TridiagEig(d, e []float64) ([]float64, [][]float64, error) {
	n := len(d)
	a := append([]float64(nil), d...)
	b := make([]float64, n)
	copy(b, e[:n-1])
	Z := make([][]float64, n)
	for i := range Z {
		Z[i] = make([]float64, n)
		Z[i][i] = 1
	}
	for l := 0; l < n; l++ {
		for iter := 0; ; iter++ {
			m := l
			for ; m < n-1; m++ {
				dd := math.Abs(a[m]) + math.Abs(a[m+1])
				if math.Abs(b[m]) <= 1e-16*dd {
					break
				}
			}
			if m == l {
				break
			}
			if iter == 60 {
				return nil, nil, ErrNoConvergence
			}
			g := (a[l+1] - a[l]) / (2 * b[l])
			r := math.Hypot(g, 1)
			g = a[m] - a[l] + b[l]/(g+math.Copysign(r, g))
			s, c, p := 1.0, 1.0, 0.0
			i := m - 1
			for ; i >= l; i-- {
				f, bb := s*b[i], c*b[i]
				r = math.Hypot(f, g)
				b[i+1] = r
				if r == 0 {
					a[i+1] -= p
					b[m] = 0
					break
				}
				s, c = f/r, g/r
				g = a[i+1] - p
				r = (a[i]-g)*s + 2*c*bb
				p = s * r
				a[i+1] = g + p
				g = c*r - bb
				for k := 0; k < n; k++ {
					f = Z[k][i+1]
					Z[k][i+1] = s*Z[k][i] + c*f
					Z[k][i] = c*Z[k][i] - s*f
				}
			}
			if r == 0 && i >= l {
				continue
			}
			a[l] -= p
			b[l] = g
			b[m] = 0
		}
	}
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(x, y int) bool { return a[idx[x]] < a[idx[y]] })
	vals := make([]float64, n)
	S := make([][]float64, n)
	for i := range S {
		S[i] = make([]float64, n)
	}
	for c, j := range idx {
		vals[c] = a[j]
		for i := 0; i < n; i++ {
			S[i][c] = Z[i][j]
		}
	}
	return vals, S, nil
}

// IRLM finds the nev largest eigenvalues of a symmetric A by the implicitly restarted Lanczos method: it keeps a
// Lanczos factorization of length m = nev + p with full reorthogonalization, and at each restart applies p
// shifted QR steps to T_m with the p smallest Ritz values as shifts, which keeps a factorization of length nev
// whose first vector is ψ(A)v for ψ(t) = (t − μ_1)···(t − μ_p). It stops when each wanted Ritz pair has a
// residual below tol times |θ|, and returns the Ritz values, largest first, and the number of restarts.
func IRLM(A Op, v []float64, nev, p int, tol float64, maxRestarts int) ([]float64, int, error) {
	m := nev + p
	n := len(v)
	V := [][]float64{scaled(1/norm(v), v)}
	T := make([][]float64, m) // the m by m matrix V^T A V, tridiagonal up to rounding
	for i := range T {
		T[i] = make([]float64, m)
	}
	var f []float64 // the residual vector, A V_j - V_j T_j = f e_j^T
	extend := func(from int) {
		for j := from; j < m; j++ {
			if j > 0 {
				b := norm(f)
				V = append(V[:j], scaled(1/b, f))
				T[j][j-1], T[j-1][j] = b, b
			}
			w := A(V[j])
			for pass := 0; pass < 2; pass++ { // full reorthogonalization, twice
				for i := 0; i <= j; i++ {
					h := dot(V[i], w)
					axpy(-h, V[i], w)
					if i == j {
						T[j][j] += h
					}
				}
			}
			f = w
		}
	}
	extend(0)
	for restart := 0; restart <= maxRestarts; restart++ {
		d := make([]float64, m)
		e := make([]float64, m)
		for i := 0; i < m; i++ {
			d[i] = T[i][i]
			if i+1 < m {
				e[i] = T[i+1][i]
			}
		}
		theta, S, err := TridiagEig(d, e)
		if err != nil {
			return nil, restart, err
		}
		bm := norm(f)
		done := true
		for i := m - nev; i < m; i++ {
			if bm*math.Abs(S[m-1][i]) > tol*math.Abs(theta[i]) {
				done = false
			}
		}
		if done {
			out := make([]float64, nev)
			for i := range out {
				out[i] = theta[m-1-i]
			}
			return out, restart, nil
		}
		// region irlm
		Q := identity(m)
		for _, mu := range theta[:p] { // the p unwanted Ritz values as shifts
			for i := 0; i < m; i++ {
				T[i][i] -= mu
			}
			G := givensQR(T) // T - mu I = G R, then T = R G + mu I
			T = mul(transpose(G), mul(T, G))
			for i := 0; i < m; i++ {
				T[i][i] += mu
			}
			Q = mul(Q, G)
		}
		// V_m Q, of which the first nev columns are kept
		W := make([][]float64, nev+1)
		for c := 0; c <= nev; c++ {
			W[c] = make([]float64, n)
			for i := 0; i < m; i++ {
				axpy(Q[i][c], V[i], W[c])
			}
		}
		// the new residual: f+ = V_m Q e_{nev+1} T+_{nev+1,nev} + f Q_{m,nev}
		fn := scaled(T[nev][nev-1], W[nev])
		axpy(Q[m-1][nev-1], f, fn)
		// endregion
		V = W[:nev]
		f = fn
		for i := 0; i < m; i++ {
			for j := 0; j < m; j++ {
				if i >= nev || j >= nev {
					T[i][j] = 0
				}
			}
		}
		extend(nev)
	}
	return nil, maxRestarts, ErrNoConvergence
}

func identity(m int) [][]float64 {
	I := make([][]float64, m)
	for i := range I {
		I[i] = make([]float64, m)
		I[i][i] = 1
	}
	return I
}

func transpose(A [][]float64) [][]float64 {
	B := make([][]float64, len(A[0]))
	for j := range B {
		B[j] = make([]float64, len(A))
		for i := range A {
			B[j][i] = A[i][j]
		}
	}
	return B
}

func mul(A, B [][]float64) [][]float64 {
	C := make([][]float64, len(A))
	for i := range A {
		C[i] = make([]float64, len(B[0]))
		for k := range B {
			if A[i][k] != 0 {
				axpy(A[i][k], B[k], C[i])
			}
		}
	}
	return C
}

// givensQR returns the orthogonal factor G of the upper Hessenberg matrix H = G R, as a product of Givens
// rotations; H itself is left unchanged.
func givensQR(H [][]float64) [][]float64 {
	m := len(H)
	R := make([][]float64, m)
	for i := range R {
		R[i] = append([]float64(nil), H[i]...)
	}
	G := identity(m)
	for i := 0; i < m-1; i++ {
		r := math.Hypot(R[i][i], R[i+1][i])
		c, s := 1.0, 0.0
		if r != 0 {
			c, s = R[i][i]/r, R[i+1][i]/r
		}
		for j := 0; j < m; j++ {
			R[i][j], R[i+1][j] = c*R[i][j]+s*R[i+1][j], -s*R[i][j]+c*R[i+1][j]
			G[j][i], G[j][i+1] = c*G[j][i]+s*G[j][i+1], -s*G[j][i]+c*G[j][i+1]
		}
	}
	return G
}

// GKL runs k steps of Golub-Kahan-Lanczos bidiagonalization of the m by n matrix A, given by A and its transpose
// At, from the unit vector v in R^n, with full reorthogonalization. It returns the diagonal alpha and the
// superdiagonal beta of the upper bidiagonal B_k with A V_k = U_k B_k and A^T U_k = V_k B_k^T + beta_k v_{k+1} e_k^T,
// and the vectors U and V.
func GKL(A, At Op, v []float64, k int) (alpha, beta []float64, U, V [][]float64) {
	V = [][]float64{scaled(1/norm(v), v)}
	// region gkl
	for j := 0; j < k; j++ {
		u := A(V[j])
		if j > 0 {
			axpy(-beta[j-1], U[j-1], u)
		}
		for _, q := range U { // reorthogonalize against the earlier u
			axpy(-dot(q, u), q, u)
		}
		alpha = append(alpha, norm(u))
		U = append(U, scaled(1/alpha[j], u))
		w := At(U[j])
		axpy(-alpha[j], V[j], w)
		for _, q := range V { // and against the earlier v
			axpy(-dot(q, w), q, w)
		}
		beta = append(beta, norm(w))
		if beta[j] == 0 {
			return alpha, beta, U, V
		}
		V = append(V, scaled(1/beta[j], w))
	}
	// endregion
	return alpha, beta, U, V
}

// SingularValues returns the singular values of the k by k upper bidiagonal matrix with diagonal alpha and
// superdiagonal beta[0..k-2], largest first. They are the positive eigenvalues of the 2k by 2k symmetric
// tridiagonal matrix with zero diagonal and off-diagonal alpha_1, beta_1, alpha_2, ..., alpha_k.
func SingularValues(alpha, beta []float64) ([]float64, error) {
	k := len(alpha)
	e := make([]float64, 2*k)
	for i := 0; i < k; i++ {
		e[2*i] = alpha[i]
		if i+1 < k {
			e[2*i+1] = beta[i]
		}
	}
	ev, _, err := TridiagEig(make([]float64, 2*k), e)
	if err != nil {
		return nil, err
	}
	s := make([]float64, k)
	for i := range s {
		s[i] = ev[2*k-1-i]
	}
	return s, nil
}

// Orthogonality returns max |v_i^T v_j - δ_ij| over the vectors V.
func Orthogonality(V [][]float64) float64 {
	worst := 0.0
	for i := range V {
		for j := 0; j <= i; j++ {
			g := dot(V[i], V[j])
			if i == j {
				g--
			}
			worst = math.Max(worst, math.Abs(g))
		}
	}
	return worst
}

// Ritz returns the Ritz values of a Lanczos run, the eigenvalues of T_k, in increasing order.
func Ritz(alpha, beta []float64) []float64 {
	theta, _, err := TridiagEig(alpha, beta)
	if err != nil {
		panic(err)
	}
	return theta
}
