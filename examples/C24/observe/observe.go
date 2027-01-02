// Package observe computes the examples of C24 Chapter 3, "Observability
// and duality".
//
// It forms the observability matrix with the blocks C, CA, ..., CA^{n-1},
// the observability Gramian M_T, the recovery of the start from an output,
// the dimensions of the four parts of a system, and the construction of Ho
// and Kalman from Markov parameters. It uses the matrices of the package
// linsys of Chapter 2, and it uses duality where it can: O(C, A) is the
// transpose of the controllability matrix of (A^T, C^T), and M_T is the
// Gramian W_T of that pair (thm:obsv-duality).
package observe

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C24/linsys"
)

// TransposeRat returns the transpose of an exact matrix.
func TransposeRat(a linsys.Rat) linsys.Rat {
	t := linsys.NewRat(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			t[j][i].Set(a[i][j])
		}
	}
	return t
}

// ObsvRat returns O(C, A), the transpose of C(A^T, C^T).
func ObsvRat(c, a linsys.Rat) linsys.Rat {
	return TransposeRat(linsys.CtrbRat(TransposeRat(a), TransposeRat(c)))
}

// Gramian returns M_T, the integral of e^{A^T t} C^T C e^{At} over [0, T],
// by Simpson's rule with the even number N of steps.
func Gramian(c, a linsys.Matrix, T float64, N int) linsys.Matrix {
	return linsys.Gramian(linsys.Transpose(a), linsys.Transpose(c), T, N)
}

// Recover returns x^0 = M_T^{-1} times the integral of e^{A^T t} C^T z(t)
// over [0, T] (eq:obsv-recover). Here z is the output minus the known effect
// of the control. The integral uses the Simpson rule of Gramian, so exact
// data give the start up to rounding.
func Recover(c, a linsys.Matrix, T float64, N int, z func(t float64) []float64) []float64 {
	n := len(a)
	h := T / float64(N)
	step := linsys.Expm(linsys.Scale(h, a))
	e := linsys.Identity(n)
	v := make([]float64, n)
	for k := 0; k <= N; k++ {
		w := 2.0
		if k == 0 || k == N {
			w = 1
		} else if k%2 == 1 {
			w = 4
		}
		ce := linsys.Mul(c, e)
		y := z(float64(k) * h)
		for i := 0; i < n; i++ {
			for j := range y {
				v[i] += w * h / 3 * ce[j][i] * y[j]
			}
		}
		e = linsys.Mul(step, e)
	}
	return linsys.Solve(Gramian(c, a, T, N), v)
}

// FourParts returns the dimensions n1, n2, n3 and n4 of the four parts of
// thm:obsv-four-parts: reached and not seen, reached and seen, not reached
// and not seen, and the rest. On R = im C(A, B) the map O(C, A) has the
// image im(O C) and the kernel R cap N, so n1 = rank C - rank(O C).
func FourParts(a, b, c linsys.Rat) (n1, n2, n3, n4 int) {
	n := len(a)
	ctrb, obsv := linsys.CtrbRat(a, b), ObsvRat(c, a)
	n2 = linsys.RankRat(linsys.MulRat(obsv, ctrb))
	n1 = linsys.RankRat(ctrb) - n2
	n3 = n - linsys.RankRat(obsv) - n1
	n4 = n - n1 - n2 - n3
	return n1, n2, n3, n4
}

// Markov returns h_1, ..., h_k with h_j = C A^{j-1} B.
func Markov(a, b, c linsys.Rat, k int) []linsys.Rat {
	h := make([]linsys.Rat, k)
	v := b
	for j := 0; j < k; j++ {
		h[j] = linsys.MulRat(c, v)
		v = linsys.MulRat(a, v)
	}
	return h
}

// Hankel returns H_{r,s}, with the block h_{i+j-1} at the place (i, j), or
// with shift = 1 the matrix H^sigma_{r,s}, with the block h_{i+j}. The slice
// h starts with h_1.
func Hankel(h []linsys.Rat, r, s, shift int) linsys.Rat {
	p, m := len(h[0]), len(h[0][0])
	H := linsys.NewRat(r*p, s*m)
	for i := 0; i < r; i++ {
		for j := 0; j < s; j++ {
			blk := h[i+j+shift]
			for x := 0; x < p; x++ {
				for y := 0; y < m; y++ {
					H[i*p+x][j*m+y].Set(blk[x][y])
				}
			}
		}
	}
	return H
}

// HoKalman returns the system (A, B, C) of eq:obsv-ho-kalman from h_1, ...,
// h_{2K}. It factors H_{K,K} = P Q, where P has the pivot columns of H_{K,K}
// and Q has the nonzero rows of its reduced row echelon form. The result
// realizes the sequence when rank H_{K,K} is the largest rank.
func HoKalman(h []linsys.Rat, K int) (a, b, c linsys.Rat) {
	p, m := len(h[0]), len(h[0][0])
	H, Hs := Hankel(h, K, K, 0), Hankel(h, K, K, 1)
	R, piv := rref(H)
	rho := len(piv)
	P := linsys.NewRat(len(H), rho)
	for i := range H {
		for j, q := range piv {
			P[i][j].Set(H[i][q])
		}
	}
	Q := linsys.Block(R, 0, rho, 0, len(H[0]))
	Pt, Qt := TransposeRat(P), TransposeRat(Q)
	PL := linsys.MulRat(linsys.InverseRat(linsys.MulRat(Pt, P)), Pt)
	QR := linsys.MulRat(Qt, linsys.InverseRat(linsys.MulRat(Q, Qt)))
	a = linsys.MulRat(linsys.MulRat(PL, Hs), QR)
	return a, linsys.Block(Q, 0, rho, 0, m), linsys.Block(P, 0, p, 0, rho)
}

// rref returns the reduced row echelon form of a and its pivot columns. The
// package linsys has the same step, but does not export it.
func rref(a linsys.Rat) (linsys.Rat, []int) {
	m := linsys.Block(a, 0, len(a), 0, len(a[0]))
	var piv []int
	for c := 0; c < len(m[0]) && len(piv) < len(m); c++ {
		r, q := len(piv), len(piv)
		for q < len(m) && m[q][c].Sign() == 0 {
			q++
		}
		if q == len(m) {
			continue
		}
		m[r], m[q] = m[q], m[r]
		inv := new(big.Rat).Inv(m[r][c])
		for j := range m[r] {
			m[r][j].Mul(m[r][j], inv)
		}
		for i := range m {
			if i != r && m[i][c].Sign() != 0 {
				f := new(big.Rat).Set(m[i][c])
				for j := range m[i] {
					m[i][j].Sub(m[i][j], new(big.Rat).Mul(f, m[r][j]))
				}
			}
		}
		piv = append(piv, c)
	}
	return m, piv
}
